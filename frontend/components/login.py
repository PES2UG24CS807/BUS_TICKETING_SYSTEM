import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Add parent directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

try:
    from backend.controllers.auth_controller import AuthController
except ImportError as e:
    print(f"Import error in login.py: {e}")
    # Create a mock controller for demo
    class AuthController:
        def login_user(self, email, password):
            # Demo credentials matching your database
            demo_users = {
                'john@example.com': {'id': 1, 'username': 'John Doe', 'email': 'john@example.com', 'user_type': 'customer'},
                'admin@getbus.com': {'id': 2, 'username': 'Admin User', 'email': 'admin@getbus.com', 'user_type': 'admin'},
                'demo@example.com': {'id': 3, 'username': 'Demo User', 'email': 'demo@example.com', 'user_type': 'customer'},
                'admin@bus.com': {'id': 999, 'username': 'System Admin', 'email': 'admin@bus.com', 'user_type': 'admin'},
                'vishal@pes.edu': {'id': 1, 'username': 'Vishal Metre', 'email': 'vishal@pes.edu', 'user_type': 'customer'},
                'basavaraj@pes.edu': {'id': 2, 'username': 'Basavaraj Jeeragal', 'email': 'basavaraj@pes.edu', 'user_type': 'customer'}
            }
            
            if email in demo_users:
                if (email == 'john@example.com' and password == 'password123') or \
                   (email == 'admin@getbus.com' and password == 'admin123') or \
                   (email == 'demo@example.com' and password == 'demo123') or \
                   (email == 'admin@bus.com' and password == 'admin123') or \
                   (email == 'vishal@pes.edu' and password == 'password123') or \
                   (email == 'basavaraj@pes.edu' and password == 'password123'):
                    return True, demo_users[email]
            
            return False, "Invalid email or password"

class LoginComponent:
    def __init__(self, parent, on_login_success):
        self.parent = parent
        self.on_login_success = on_login_success
        self.auth_controller = AuthController()
        self.setup_login_form()
    
    def setup_login_form(self):
        # Login Frame
        login_frame = ttk.Frame(self.parent, style='Card.TFrame', padding=30)
        login_frame.pack(expand=True, fill='both')
        
        # Title
        title_label = tk.Label(login_frame, text="🔐 USER LOGIN", 
                              font=('Arial', 20, 'bold'), fg='#2c3e50', bg='white')
        title_label.pack(pady=20)
        
        # Email
        tk.Label(login_frame, text="Email Address:", font=('Arial', 12), 
                bg='white').pack(anchor='w', pady=(10, 5))
        self.email_entry = ttk.Entry(login_frame, font=('Arial', 11), width=30)
        self.email_entry.pack(pady=5, fill='x')
        self.email_entry.insert(0, "john@example.com")
        
        # Password
        tk.Label(login_frame, text="Password:", font=('Arial', 12), 
                bg='white').pack(anchor='w', pady=(10, 5))
        self.password_entry = ttk.Entry(login_frame, font=('Arial', 11), 
                                      width=30, show="*")
        self.password_entry.pack(pady=5, fill='x')
        self.password_entry.insert(0, "password123")
        
        # Login Button
        login_btn = ttk.Button(login_frame, text="LOGIN", 
                             command=self.handle_login, style='Primary.TButton')
        login_btn.pack(pady=20, ipadx=20, ipady=8)
        
        # Demo Info
        demo_text = """Available credentials:
• john@example.com / password123 (Customer)
• admin@getbus.com / admin123 (Admin)  
• demo@example.com / demo123 (Customer)
• vishal@pes.edu / password123 (Customer)
• basavaraj@pes.edu / password123 (Customer)"""
        
        demo_label = tk.Label(login_frame, text=demo_text,
                             font=('Arial', 10), bg='white', fg='#666', justify='left')
        demo_label.pack(pady=10)
        
        # Quick login buttons
        quick_frame = ttk.Frame(login_frame, style='Card.TFrame')
        quick_frame.pack(pady=10)
        
        ttk.Button(quick_frame, text="Login as Customer", 
                  command=lambda: self.quick_login("john@example.com", "password123"),
                  style='Primary.TButton').pack(side='left', padx=5)
        
        ttk.Button(quick_frame, text="Login as Admin", 
                  command=lambda: self.quick_login("admin@getbus.com", "admin123"),
                  style='Success.TButton').pack(side='left', padx=5)
    
    def quick_login(self, email, password):
        self.email_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.email_entry.insert(0, email)
        self.password_entry.insert(0, password)
        self.handle_login()
    
    def handle_login(self):
        email = self.email_entry.get()
        password = self.password_entry.get()
        
        if not email or not password:
            messagebox.showerror("Error", "Please fill all fields!")
            return
        
        success, result = self.auth_controller.login_user(email, password)
        
        if success:
            user_type = result.get('user_type', 'customer')
            welcome_msg = f"Welcome back, {result['username']}!"
            if user_type == 'admin':
                welcome_msg += " (Administrator)"
            messagebox.showinfo("Success", welcome_msg)
            self.on_login_success(result)
        else:
            messagebox.showerror("Error", result)