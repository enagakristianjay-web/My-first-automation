import time
import random
from datetime import datetime

# Stylish ASCII Art Banner
BANNER = """
 █████╗ ██╗    █████╗ ██╗██╗████████╗████████╗
██╔══██╗██║   ██╔══██╗██║██║╚══██╔══╝╚══██╔══╝
███████║██║   ███████║██║██║   ██║      ██║   
██╔══██║██║   ██╔══██║██║██║   ██║      ██║   
██║  ██║██║   ██║  ██║██║██║   ██║      ██║   
╚═╝  ╚═╝╚═╝   ╚═╝  ╚═╝╚═╝╚═╝   ╚═╝      ╚═╝   
 🤖 AI AUTOMATION SPECIALIST DASHBOARD 🤖
==================================================
"""

def print_dashboard():
    print(BANNER)
    print(f"⏰ System Time   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"👤 Developer     : Future AI Automation Engineer")
    print(f"🛠️  Primary Tool  : n8n / Python Workflow Engine")
    print("=" * 50)
    print("\n⚡ RUNNING SYSTEM DIAGNOSTICS...")
    
    # Simulate a progress bar loading
    for i in range(1, 11):
        bar = "█" * i + "░" * (10 - i)
        percent = i * 10
        print(f"\r  [ {bar} ] {percent}% Loaded", end="", flush=True)
        time.sleep(0.1)
    
    print("\n\n✅ STATUS REPORT:")
    print("--------------------------------------------------")
    print(f"  • AI Model Connection   : ONLINE (OpenAI GPT-4o)")
    print(f"  • n8n Webhook Listener : ACTIVE 🟢")
    print(f"  • System Load          : {random.randint(12, 28)}%")
    print(f"  • Active Automations   : {random.randint(3, 8)} Running")
    print("--------------------------------------------------")
    print("\n✨ Portfolio status: 100% Ready to impress recruiters!")

if __name__ == "__main__":
    print_dashboard()
