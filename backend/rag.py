"""
RAG System for Voice Agent
Uses Gemini embeddings and in-memory vector store for FAQ retrieval

Time-crunch decisions:
- In-memory numpy vector store (no persistence)
- Simple cosine similarity (no advanced ranking)
- Embeddings generated once at startup
"""

import numpy as np
from typing import List, Dict, Tuple
import google.generativeai as genai
import os
from knowledge_base.faqs import faqs


class RAGSystem:
    """
    Retrieval-Augmented Generation system using Gemini embeddings
    """
    
    def __init__(self, api_key: str = None):
        """
        Initialize RAG system with Gemini embeddings
        
        Args:
            api_key: Google Gemini API key (defaults to env var)
        """
        # Configure Gemini API
        api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment")
        
        genai.configure(api_key=api_key)
        
        # Load knowledge base
        self.documents = faqs
        self.embeddings = None
        self.embedding_model = "models/text-embedding-004"
        
        # Build vector store at initialization
        print(f"Building vector store with {len(self.documents)} documents...")
        self._build_vector_store()
        print("Vector store ready!")
    
    def _build_vector_store(self):
        """
        Generate embeddings for all FAQ documents and store in numpy array
        
        Time-crunch note: We generate all embeddings at startup.
        In production, this would be cached/persisted and support incremental updates.
        """
        # Combine question and answer for better retrieval
        texts = [
            f"Question: {doc['question']}\nAnswer: {doc['answer']}"
            for doc in self.documents
        ]
        
        # Generate embeddings in batch
        # Note: Gemini API has batch limits, but our 30 FAQs are well within limits
        try:
            result = genai.embed_content(
                model=self.embedding_model,
                content=texts,
                task_type="retrieval_document"
            )
            
            # Convert to numpy array for efficient similarity computation
            self.embeddings = np.array(result['embedding'])
            
        except Exception as e:
            print(f"Error generating embeddings: {e}")
            raise
    
    def retrieve(self, query: str, top_k: int = 3) -> List[Dict]:
        """
        Retrieve top-k most relevant documents for a query
        
        Args:
            query: User's question/query
            top_k: Number of documents to retrieve
            
        Returns:
            List of dicts with 'document', 'score', and 'rank'
        """
        # Generate query embedding
        try:
            result = genai.embed_content(
                model=self.embedding_model,
                content=query,
                task_type="retrieval_query"
            )
            query_embedding = np.array(result['embedding'])
            
        except Exception as e:
            print(f"Error generating query embedding: {e}")
            return []
        
        # Compute cosine similarity
        # Note: Using simple cosine similarity. Production would use more sophisticated ranking.
        similarities = self._cosine_similarity(query_embedding, self.embeddings)
        
        # Get top-k indices
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        # Format results
        results = []
        for rank, idx in enumerate(top_indices, 1):
            results.append({
                'document': self.documents[idx],
                'score': float(similarities[idx]),
                'rank': rank
            })
        
        return results
    
    def _cosine_similarity(self, query_vec: np.ndarray, doc_vecs: np.ndarray) -> np.ndarray:
        """
        Compute cosine similarity between query and all documents
        
        Args:
            query_vec: Query embedding vector (1D)
            doc_vecs: Document embedding matrix (2D)
            
        Returns:
            Array of similarity scores
        """
        # Normalize vectors
        query_norm = query_vec / (np.linalg.norm(query_vec) + 1e-10)
        doc_norms = doc_vecs / (np.linalg.norm(doc_vecs, axis=1, keepdims=True) + 1e-10)
        
        # Compute dot product (cosine similarity for normalized vectors)
        similarities = np.dot(doc_norms, query_norm)
        
        return similarities
    
    def format_context_for_prompt(self, retrieved_docs: List[Dict]) -> str:
        """
        Format retrieved documents into context string for Gemini prompt
        
        Args:
            retrieved_docs: List of retrieved documents with scores
            
        Returns:
            Formatted context string
        """
        if not retrieved_docs:
            return "No relevant information found in knowledge base."
        
        context_parts = ["Here is relevant information from the knowledge base:\n"]
        
        for doc_info in retrieved_docs:
            doc = doc_info['document']
            score = doc_info['score']
            
            context_parts.append(
                f"\n[Relevance: {score:.2f}] "
                f"Category: {doc['category']}\n"
                f"Q: {doc['question']}\n"
                f"A: {doc['answer']}\n"
            )
        
        context_parts.append(
            "\nUse this information to answer the user's question accurately. "
            "If the information doesn't fully answer the question, say so."
        )
        
        return "".join(context_parts)


# Test function for manual verification
def test_rag():
    """
    Test RAG retrieval independently
    Usage: python -c "from rag import test_rag; test_rag()"
    """
    print("Initializing RAG system...")
    rag = RAGSystem()
    
    test_queries = [
        "What are your business hours?",
        "How much does it cost?",
        "What AI models do you use?",
        "Is my data secure?"
    ]
    
    for query in test_queries:
        print(f"\n{'='*60}")
        print(f"Query: {query}")
        print('='*60)
        
        results = rag.retrieve(query, top_k=2)
        
        for result in results:
            doc = result['document']
            print(f"\nRank {result['rank']} (Score: {result['score']:.3f})")
            print(f"Category: {doc['category']}")
            print(f"Q: {doc['question']}")
            print(f"A: {doc['answer'][:100]}...")


if __name__ == "__main__":
    test_rag()
