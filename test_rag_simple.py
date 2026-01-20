"""
Simple test script for RAG system
Run from project root: python test_rag_simple.py
"""

import os
import sys

# Add backend to path
sys.path.insert(0, 'backend')

# Set environment variable
os.environ['GEMINI_API_KEY'] = 'AIzaSyAfJWuqyycde5cmsvTLTiOuAqEzFa_uS-c'

from rag import test_rag

if __name__ == "__main__":
    test_rag()
