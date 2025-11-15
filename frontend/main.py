import tkinter as tk
from tkinter import ttk
import sys
import os

# Add parent directory to path to import from backend
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

try:
    from frontend.assets.styles import Styles
    from frontend.components.login import LoginComponent
    from frontend.components.booking import BookingComponent
    from frontend.components.crud import CRUDComponent
except ImportError as e:
    print(f"Import error in main.py: {e}")
    # Fallback imports
    from assets.styles import Styles
    from components.login import LoginComponent
    from components.booking import BookingComponent
    from components.crud import CRUDComponent

class BusTicketingApp:
    def __init__(self):
        self.root = tk.Tk()
        self.current_user = None
        self.setup_app()
    
    def setup_app(self):
        self.root.title("🚌 Bus Ticketing System - Reserve Your Tickets Now")
        self.root.geometry("1200x700")
        
        # Configure styles
        Styles.configure_styles()
        
        # Create notebook
        self.notebook = ttk.Notebook(self.root, style='Modern.TNotebook')
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
        # Create tabs
        self.login_tab = ttk.Frame(self.notebook, style='Modern.TFrame')
        self.booking_tab = ttk.Frame(self.notebook, style='Modern.TFrame')
        self.crud_tab = ttk.Frame(self.notebook, style='Modern.TFrame')
        self.bookings_tab = ttk.Frame(self.notebook, style='Modern.TFrame')
        
        self.notebook.add(self.login_tab, text="🔐 Login")
        self.notebook.add(self.booking_tab, text="🎫 Book Tickets")
        self.notebook.add(self.bookings_tab, text="📋 My Bookings")
        self.notebook.add(self.crud_tab, text="🛠️ Database")
        
        # Initially disable other tabs until login
        self.notebook.tab(1, state="disabled")
        self.notebook.tab(2, state="disabled")
        self.notebook.tab(3, state="disabled")
        
        # Setup components
        self.setup_login_component()
    
    def setup_login_component(self):
        self.login_component = LoginComponent(self.login_tab, self.on_login_success)
    
    def on_login_success(self, user_data):
        self.current_user = user_data
        
        # Enable other tabs
        self.notebook.tab(1, state="normal")
        self.notebook.tab(2, state="normal")
        self.notebook.tab(3, state="normal")
        
        # Switch to booking tab
        self.notebook.select(1)
        
        # Setup other components
        self.setup_booking_component()
        self.setup_bookings_component()
        self.setup_crud_component()
    
    def setup_booking_component(self):
        self.booking_component = BookingComponent(self.booking_tab, self.current_user)
    
    def setup_bookings_component(self):
        from frontend.components.my_bookings import MyBookingsComponent
        self.bookings_component = MyBookingsComponent(self.bookings_tab, self.current_user)
    
    def setup_crud_component(self):
        self.crud_component = CRUDComponent(self.crud_tab)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = BusTicketingApp()
    app.run()