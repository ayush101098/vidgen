#!/usr/bin/env python3
"""
Example: API Client Usage

Demonstrates how to use the VideoGenClient to interact with the API.
"""

import sys
sys.path.insert(0, '/tmp/vidgen')

from src.api.client import VideoGenClient
import json

def main():
    print("=" * 60)
    print("Video Generation API - Client Example")
    print("=" * 60)
    print()
    
    # Create client
    client = VideoGenClient("http://localhost:8000")
    
    # Health check
    print("1. Health Check")
    print("-" * 40)
    health = client.health_check()
    print(json.dumps(health, indent=2))
    print()
    
    if health.get("status") != "healthy":
        print("⚠️  API not healthy. Make sure:")
        print("  1. API server is running: python -m src.api.server")
        print("  2. Ollama is running: ollama serve")
        return
    
    # Generate script
    print("2. Generate Script")
    print("-" * 40)
    
    script = client.generate_script(
        topic="Understanding Blockchain Technology",
        duration=180,
        template="analytical",
        num_segments=5
    )
    
    if script.get("success"):
        print(f"✓ Topic: {script['topic']}")
        print(f"✓ Title: {script['title']}")
        print(f"✓ Duration: {script['total_duration']:.0f}s")
        print(f"✓ Segments: {len(script['segments'])}")
        
        print("\nFirst Segment:")
        seg = script['segments'][0]
        print(f"  Type: {seg['type']}")
        print(f"  Duration: {seg['duration']:.0f}s")
        print(f"  Text: {seg['text'][:80]}...")
        if seg.get('emphasis_text'):
            print(f"  Emphasis: {seg['emphasis_text']}")
    else:
        print(f"✗ Error: {script.get('error')}")
    
    print()
    
    # Generate video (background)
    print("3. Generate Full Video")
    print("-" * 40)
    
    video = client.generate_video(
        topic="Bitcoin: A Digital Currency Revolution",
        template="casual",
        wait=False
    )
    
    if "session_id" in video:
        print(f"✓ Session ID: {video['session_id']}")
        print(f"✓ Status: {video['status']}")
        print(f"✓ Message: {video['message']}")
        
        # Get status
        print("\nChecking Status...")
        status = client.get_status(video['session_id'])
        print(json.dumps(status, indent=2))
    else:
        print(f"✗ Error: {video.get('error')}")
    
    print()
    print("=" * 60)
    print("Example Complete")
    print("=" * 60)
    
    client.close()

if __name__ == "__main__":
    main()
