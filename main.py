import subprocess
import json
import time
import os
from datetime import datetime

def get_log_filename():
    """Generate log filename based on current date"""
    now = datetime.now()
    month_name = now.strftime("%B").lower()
    day = now.strftime("%d").lstrip('0')  # Remove leading zero
    return f"{month_name}_{day}.json"

def load_log_data():
    """Load existing log data from JSON file"""
    log_file = get_log_filename()
    if os.path.exists(log_file):
        try:
            with open(log_file, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}
    return {}

def save_log_data(data):
    """Save log data to JSON file"""
    log_file = get_log_filename()
    with open(log_file, 'w') as f:
        json.dump(data, f, indent=2)

def get_window_info():
    """Run the get_window_info.py script and capture its output"""
    try:
        result = subprocess.run(['python', 'get_window_info.py'], 
                              capture_output=True, text=True, timeout=10)
        return result.stdout.strip()
    except subprocess.TimeoutExpired:
        return "Timeout: Script took too long to execute"
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    """Main function that runs in background, calling get_window_info every minute"""
    print("Starting window tracker in background...")
    print("Press Ctrl+C to stop")
    
    try:
        while True:
            # Get current timestamp
            timestamp = datetime.now().isoformat()
            
            # Get window information
            window_info = get_window_info()
            
            # Load existing log data
            log_data = load_log_data()
            
            # Update log data with new entry
            log_data.update({
                timestamp: {
                    "window_info": window_info,
                    "timestamp": timestamp
                }
            })
            
            # Save updated log data
            save_log_data(log_data)
            
            print(f"[{timestamp}] Logged window info: {window_info[:50]}...")
            
            # Wait for 1 minute (60 seconds)
            time.sleep(60)
            
    except KeyboardInterrupt:
        print("\nStopping window tracker...")
    except Exception as e:
        print(f"Error in main loop: {e}")

if __name__ == "__main__":
    main()