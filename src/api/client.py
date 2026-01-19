"""
Client for Video Generation API

Usage:
    client = VideoGenClient()
    response = client.generate_script("Why Money Systems Fail", 180)
    print(response)
"""

import requests
import json
import time
from typing import Dict, Optional, List
from pathlib import Path

class VideoGenClient:
    """Client for interacting with Video Generation API"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
        self.timeout = 300  # 5 minutes
    
    def health_check(self) -> Dict:
        """Check API health"""
        try:
            response = self.session.get(
                f"{self.base_url}/health",
                timeout=5
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ConnectionError:
            return {
                "status": "unreachable",
                "error": f"Cannot connect to {self.base_url}"
            }
    
    def generate_script(
        self,
        topic: str,
        duration: int = 180,
        template: str = "analytical",
        num_segments: int = 5
    ) -> Dict:
        """
        Generate video script
        
        Args:
            topic: Topic for script generation
            duration: Desired duration in seconds
            template: Script template (analytical, casual, educational)
            num_segments: Number of segments
            
        Returns:
            Response with generated script
        """
        payload = {
            "topic": topic,
            "duration": duration,
            "template": template,
            "num_segments": num_segments
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/generate-script",
                json=payload,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def generate_video(
        self,
        topic: str,
        duration: int = 180,
        template: str = "analytical",
        wait: bool = False,
        check_interval: int = 5
    ) -> Dict:
        """
        Generate complete video
        
        Args:
            topic: Topic for video generation
            duration: Desired duration
            template: Script template
            wait: Wait for completion
            check_interval: Status check interval in seconds
            
        Returns:
            Session info or final result
        """
        payload = {
            "topic": topic,
            "duration": duration,
            "template": template
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/generate-video",
                json=payload,
                timeout=10
            )
            response.raise_for_status()
            result = response.json()
            
            if wait and "session_id" in result:
                return self.wait_for_completion(result["session_id"], check_interval)
            
            return result
        
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def get_status(self, session_id: str) -> Dict:
        """Get generation status"""
        try:
            response = self.session.get(
                f"{self.base_url}/status/{session_id}",
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {
                "error": str(e)
            }
    
    def wait_for_completion(
        self,
        session_id: str,
        check_interval: int = 5,
        timeout: int = 3600
    ) -> Dict:
        """
        Wait for video generation to complete
        
        Args:
            session_id: Session ID
            check_interval: Status check interval
            timeout: Maximum wait time in seconds
            
        Returns:
            Final status
        """
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            status = self.get_status(session_id)
            
            if status.get("status") == "completed":
                return status
            elif status.get("status") == "failed":
                return status
            
            print(f"Status: {status.get('status')} ({status.get('progress', 0)}%)")
            time.sleep(check_interval)
        
        return {
            "status": "timeout",
            "error": f"Generation timeout after {timeout}s"
        }
    
    def close(self):
        """Close session"""
        self.session.close()


def example_usage():
    """Example usage of the client"""
    
    client = VideoGenClient()
    
    # Check health
    print("Checking API health...")
    health = client.health_check()
    print(f"Health: {health}\n")
    
    if health.get("status") != "healthy":
        print("⚠️  Ollama not connected. Make sure Ollama is running.")
        print("Start Ollama with: ollama serve")
        return
    
    # Generate script
    print("Generating script...")
    script_response = client.generate_script(
        topic="Why Money Systems Fail",
        duration=180,
        template="analytical",
        num_segments=5
    )
    
    if script_response.get("success"):
        print(f"✓ Script generated")
        print(f"Title: {script_response['title']}")
        print(f"Duration: {script_response['total_duration']:.0f}s")
        print(f"Segments: {len(script_response['segments'])}\n")
        
        # Print first segment
        if script_response['segments']:
            seg = script_response['segments'][0]
            print(f"First segment ({seg['type']}):")
            print(f"  {seg['text'][:100]}...\n")
    else:
        print(f"✗ Error: {script_response.get('error')}\n")
    
    # Generate full video
    print("Starting video generation...")
    video_response = client.generate_video(
        topic="Why Money Systems Fail",
        template="analytical",
        wait=False
    )
    
    if "session_id" in video_response:
        session_id = video_response["session_id"]
        print(f"Session ID: {session_id}")
        print(f"Check status with: client.get_status('{session_id}')\n")
    else:
        print(f"✗ Error: {video_response.get('error')}\n")
    
    client.close()

if __name__ == "__main__":
    example_usage()
