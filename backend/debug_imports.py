
import sys
import importlib.metadata

print(f"Python executable: {sys.executable}")

try:
    version = importlib.metadata.version("livekit-agents")
    print(f"livekit-agents version: {version}")
except Exception as e:
    print(f"Error getting version: {e}")

try:
    import livekit.agents
    print(f"livekit.agents file: {livekit.agents.__file__}")
    print(f"livekit.agents contents: {dir(livekit.agents)}")
except ImportError as e:
    print(f"Error importing livekit.agents: {e}")

# Check for pipeline
try:
    import livekit.agents.pipeline
    print("Found module: livekit.agents.pipeline")
except ImportError as e:
    print(f"Could not import livekit.agents.pipeline: {e}")

# Check for voice_assistant
try:
    import livekit.agents.voice_assistant
    print("Found module: livekit.agents.voice_assistant")
except ImportError as e:
    print(f"Could not import livekit.agents.voice_assistant: {e}")
