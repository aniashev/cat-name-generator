#!/usr/bin/env python3
"""Script to run the Purr-fect Name Generator."""

import uvicorn
from main import app

if __name__ == "__main__":
    print("🐱 Starting Purr-fect Name Generator...")
    print("📱 Application will be available at: http://localhost:8000")
    print("🤖 Powered by Azure OpenAI")
    print("-" * 50)

    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True, log_level="info")
