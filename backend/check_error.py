
import sys
import traceback

print("Checking imports...")

try:
    print("Importing gemini_live...")
    import gemini_live
    print("✅ gemini_live imported successfully")
except Exception:
    traceback.print_exc()

try:
    print("Importing agent...")
    import agent
    print("✅ agent imported successfully")
except Exception:
    traceback.print_exc()

print("Done checking.")
