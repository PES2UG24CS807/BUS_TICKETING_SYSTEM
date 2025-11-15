import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from frontend.main import BusTicketingApp
    print("🚀 Starting Bus Ticketing System...")
    print("📊 Using your existing Bus_Ticketing_System database")
    print("👥 Available logins:")
    print("   • john@example.com / password123")
    print("   • admin@getbus.com / admin123") 
    print("   • vishal@pes.edu / password123")
    print("   • basavaraj@pes.edu / password123")
    
    app = BusTicketingApp()
    app.run()
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("📁 Make sure all __init__.py files exist in backend/ and frontend/ folders")