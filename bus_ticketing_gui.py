import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from datetime import datetime
import hashlib

class BusBookingSystem:
    def __init__(self):
        self.connection = None
        self.cursor = None
        self.current_user = None
        self.setup_database()
        self.setup_gui()
        
    def setup_database(self):
        try:
            # Try different connection configurations
            connection_configs = [
                {
                    'host': 'localhost',
                    'user': 'root',
                    'password': 'Basu@1234',
                    'database': 'Bus_Ticketing_System'  # Changed to your actual database
                },
                {
                    'host': 'localhost',
                    'user': 'root', 
                    'password': '',
                    'database': 'Bus_Ticketing_System'
                },
                {
                    'host': 'localhost',
                    'user': 'root',
                    'password': 'password',
                    'database': 'Bus_Ticketing_System'
                },
                {
                    'host': 'localhost',
                    'user': 'root',
                    'password': 'Basu@1234'
                }
            ]
            
            for config in connection_configs:
                try:
                    print(f"Trying connection with: {config}")
                    self.connection = mysql.connector.connect(**config)
                    self.cursor = self.connection.cursor()
                    
                    # Use your existing database
                    self.cursor.execute("USE Bus_Ticketing_System")
                    
                    print("✅ Database connected successfully!")
                    return
                    
                except mysql.connector.Error as err:
                    print(f"Connection failed: {err}")
                    continue
            
            # If all connections failed
            messagebox.showwarning("Database Connection", 
                                "Could not connect to MySQL. Starting in demo mode with sample data.")
            self.demo_mode = True
            
        except Exception as e:
            print(f"Database setup error: {e}")
            messagebox.showwarning("Database Connection", 
                                "Starting in demo mode. Some features may be limited.")
            self.demo_mode = True

    def hash_password(self, password):
        return hashlib.md5(password.encode()).hexdigest()

    def setup_gui(self):
        self.root = tk.Tk()
        self.root.title("🚌 GETBUS - Bus Booking System")
        self.root.geometry("1200x700")
        self.root.configure(bg='white')  # White background
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        
        # Create tabs
        self.home_tab = tk.Frame(self.notebook, bg='white')
        self.login_tab = tk.Frame(self.notebook, bg='white')
        self.signup_tab = tk.Frame(self.notebook, bg='white')
        self.booking_tab = tk.Frame(self.notebook, bg='white')
        
        self.notebook.add(self.home_tab, text="🏠 Home")
        self.notebook.add(self.login_tab, text="🔐 Login")
        self.notebook.add(self.signup_tab, text="👤 Sign Up")
        self.notebook.add(self.booking_tab, text="🎫 Book Bus")
        
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
        # Setup each tab
        self.setup_home_tab()
        self.setup_login_tab()
        self.setup_signup_tab()
        self.setup_booking_tab()
        
    def setup_home_tab(self):
        # Header
        header_frame = tk.Frame(self.home_tab, bg='#2c3e50', height=100)
        header_frame.pack(fill='x', pady=20)
        
        title_label = tk.Label(header_frame, text="GETBUS", 
                              font=('Arial', 36, 'bold'), 
                              fg='white', bg='#2c3e50')  # White font
        title_label.pack(pady=30)
        
        # Welcome message
        welcome_frame = tk.Frame(self.home_tab, bg='white')
        welcome_frame.pack(fill='both', expand=True, padx=50, pady=20)
        
        welcome_text = """
        🚍 Welcome to GETBUS - Your Premier Bus Booking Platform!
        
        Book buses easily with our simple and secure system.
        
        Features:
        • Easy bus ticket booking
        • Real-time seat availability  
        • Secure user authentication
        • Instant booking confirmation
        
        Get started by creating an account or logging in!
        """
        
        welcome_label = tk.Label(welcome_frame, text=welcome_text,
                                font=('Arial', 14), justify='left',
                                bg='white', fg='black')  # White background, black text for readability
        welcome_label.pack(pady=20)
        
        # Navigation buttons
        nav_frame = tk.Frame(self.home_tab, bg='white')
        nav_frame.pack(pady=30)
        
        tk.Button(nav_frame, text="🚀 Get Started - Login", 
                 font=('Arial', 14, 'bold'), bg='#3498db', fg='white',
                 command=lambda: self.notebook.select(self.login_tab),
                 width=20, height=2).pack(side='left', padx=10)
        
        tk.Button(nav_frame, text="👤 New User - Sign Up", 
                 font=('Arial', 14, 'bold'), bg='#27ae60', fg='white',
                 command=lambda: self.notebook.select(self.signup_tab),
                 width=20, height=2).pack(side='left', padx=10)
    
    def setup_login_tab(self):
        login_frame = tk.Frame(self.login_tab, bg='white', padx=50, pady=50)
        login_frame.pack(expand=True, fill='both')
        
        tk.Label(login_frame, text="🔐 User Login", 
                font=('Arial', 24, 'bold'), bg='white', fg='black').pack(pady=20)  # White bg, black text
        
        # Email
        tk.Label(login_frame, text="Email:", 
                font=('Arial', 14), bg='white', fg='black').pack(pady=10)
        self.login_email = tk.Entry(login_frame, font=('Arial', 14), width=30)
        self.login_email.pack(pady=5)
        self.login_email.insert(0, "john@example.com")
        
        # Password
        tk.Label(login_frame, text="Password:", 
                font=('Arial', 14), bg='white', fg='black').pack(pady=10)
        self.login_password = tk.Entry(login_frame, font=('Arial', 14), 
                                     width=30, show="*")
        self.login_password.pack(pady=5)
        self.login_password.insert(0, "password123")
        
        # Login button
        tk.Button(login_frame, text="Login", 
                 font=('Arial', 16, 'bold'), bg='#3498db', fg='white',
                 command=self.login_user, width=15, height=2).pack(pady=20)
        
        # Signup link
        tk.Button(login_frame, text="New user? Sign up here", 
                 font=('Arial', 12), bg='white', fg='blue',
                 command=lambda: self.notebook.select(self.signup_tab),
                 border=0).pack(pady=10)
    
    def setup_signup_tab(self):
        signup_frame = tk.Frame(self.signup_tab, bg='white', padx=50, pady=50)
        signup_frame.pack(expand=True, fill='both')
        
        tk.Label(signup_frame, text="👤 User Registration", 
                font=('Arial', 24, 'bold'), bg='white', fg='black').pack(pady=20)
        
        # Username
        tk.Label(signup_frame, text="Username:", 
                font=('Arial', 14), bg='white', fg='black').pack(pady=5)
        self.signup_username = tk.Entry(signup_frame, font=('Arial', 14), width=30)
        self.signup_username.pack(pady=5)
        
        # Email
        tk.Label(signup_frame, text="Email:", 
                font=('Arial', 14), bg='white', fg='black').pack(pady=5)
        self.signup_email = tk.Entry(signup_frame, font=('Arial', 14), width=30)
        self.signup_email.pack(pady=5)
        
        # Contact
        tk.Label(signup_frame, text="Contact:", 
                font=('Arial', 14), bg='white', fg='black').pack(pady=5)
        self.signup_contact = tk.Entry(signup_frame, font=('Arial', 14), width=30)
        self.signup_contact.pack(pady=5)
        
        # Password
        tk.Label(signup_frame, text="Password:", 
                font=('Arial', 14), bg='white', fg='black').pack(pady=5)
        self.signup_password = tk.Entry(signup_frame, font=('Arial', 14), 
                                      width=30, show="*")
        self.signup_password.pack(pady=5)
        
        # Confirm Password
        tk.Label(signup_frame, text="Confirm Password:", 
                font=('Arial', 14), bg='white', fg='black').pack(pady=5)
        self.signup_confirm_password = tk.Entry(signup_frame, font=('Arial', 14), 
                                              width=30, show="*")
        self.signup_confirm_password.pack(pady=5)
        
        # Signup button
        tk.Button(signup_frame, text="Create Account", 
                 font=('Arial', 16, 'bold'), bg='#27ae60', fg='white',
                 command=self.signup_user, width=15, height=2).pack(pady=20)
        
        # Login link
        tk.Button(signup_frame, text="Already have an account? Login here", 
                 font=('Arial', 12), bg='white', fg='blue',
                 command=lambda: self.notebook.select(self.login_tab),
                 border=0).pack(pady=10)
    
    def setup_booking_tab(self):
        # Search Section
        search_frame = tk.LabelFrame(self.booking_tab, text="🔍 Search Buses", 
                                   font=('Arial', 14, 'bold'), padx=20, pady=20, bg='white', fg='black')
        search_frame.pack(fill='x', padx=20, pady=10)
        
        # From
        tk.Label(search_frame, text="From:", font=('Arial', 12), bg='white', fg='black').grid(row=0, column=0, padx=10, pady=10)
        self.source_var = tk.StringVar(value="Bangalore")
        self.from_combo = ttk.Combobox(search_frame, textvariable=self.source_var,
                                  values=["Bangalore", "Mumbai", "Delhi", "Chennai", "Hyderabad", "Pune"],
                                  width=20, state="readonly")
        self.from_combo.grid(row=0, column=1, padx=10, pady=10)
        self.from_combo.bind('<<ComboboxSelected>>', self.on_route_selected)
        
        # To
        tk.Label(search_frame, text="To:", font=('Arial', 12), bg='white', fg='black').grid(row=0, column=2, padx=10, pady=10)
        self.dest_var = tk.StringVar(value="Mumbai")
        self.to_combo = ttk.Combobox(search_frame, textvariable=self.dest_var,
                                values=["Bangalore", "Mumbai", "Delhi", "Chennai", "Hyderabad", "Pune"],
                                width=20, state="readonly")
        self.to_combo.grid(row=0, column=3, padx=10, pady=10)
        self.to_combo.bind('<<ComboboxSelected>>', self.on_route_selected)
        
        # Date
        tk.Label(search_frame, text="Date:", font=('Arial', 12), bg='white', fg='black').grid(row=0, column=4, padx=10, pady=10)
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self.date_entry = tk.Entry(search_frame, textvariable=self.date_var, width=15, font=('Arial', 11))
        self.date_entry.grid(row=0, column=5, padx=10, pady=10)
        
        # Search button
        tk.Button(search_frame, text="Search Buses", bg='#3498db', fg='white',
                 command=self.search_buses, width=15).grid(row=0, column=6, padx=20, pady=10)
        
        # Auto-load label
        self.auto_load_label = tk.Label(search_frame, text="🚀 Buses will load automatically when you select route", 
                                       font=('Arial', 10, 'italic'), bg='white', fg='green')
        self.auto_load_label.grid(row=1, column=0, columnspan=7, pady=5)
        
        # Results Section
        results_frame = tk.LabelFrame(self.booking_tab, text="Available Buses", 
                                    font=('Arial', 14, 'bold'), padx=20, pady=20, bg='white', fg='black')
        results_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview for results
        columns = ('Schedule ID', 'Bus Name', 'Type', 'Route', 'Departure', 'Arrival', 'Fare', 'Available Seats')
        self.results_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=10)
        
        column_widths = [100, 150, 100, 150, 120, 120, 100, 120]
        for col, width in zip(columns, column_widths):
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=width, anchor='center')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(results_frame, orient='vertical', command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.results_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Book button
        button_frame = tk.Frame(self.booking_tab, bg='white')
        button_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Button(button_frame, text="🎫 Book Selected Bus", bg='#27ae60', fg='white',
                 command=self.book_bus, width=20, height=2).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="🔄 Refresh Results", bg='#3498db', fg='white',
                 command=self.search_buses, width=15, height=2).pack(side='left', padx=10)
        
        # Load sample data initially
        self.load_sample_buses()
    
    def on_route_selected(self, event=None):
        """Automatically load buses when route is selected"""
        source = self.source_var.get()
        destination = self.dest_var.get()
        
        if source and destination and source != destination:
            self.auto_load_label.config(text="🔄 Loading buses...", fg='orange')
            self.root.after(1000, self.search_buses)  # Load after 1 second
    
    def load_sample_buses(self):
        # Clear existing data
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        # Add sample bus data
        sample_buses = [
            (1, "Volvo AC Sleeper", "AC Sleeper", "Bangalore → Mumbai", "20:00", "08:00", "₹1,250", "15"),
            (2, "Mercedes Multi-Axle", "AC Semi-Sleeper", "Bangalore → Mumbai", "21:00", "09:00", "₹1,100", "22"),
            (3, "Scania Luxury", "Luxury AC", "Bangalore → Mumbai", "19:30", "07:30", "₹1,800", "8"),
        ]
        
        for bus in sample_buses:
            self.results_tree.insert('', 'end', values=bus)
    
    def search_buses(self):
        source = self.source_var.get()
        destination = self.dest_var.get()
        date = self.date_var.get()
        
        if not source or not destination:
            messagebox.showwarning("Input Required", "Please select both source and destination!")
            return
        
        if source == destination:
            messagebox.showwarning("Invalid Route", "Source and destination cannot be the same!")
            return
        
        self.auto_load_label.config(text="🔄 Searching buses...", fg='orange')
        
        try:
            if hasattr(self, 'demo_mode') and self.demo_mode:
                messagebox.showinfo("Demo Mode", "Showing sample bus data. Database search is disabled in demo mode.")
                self.load_sample_buses()
                self.auto_load_label.config(text="✅ Demo buses loaded", fg='green')
                return
            
            # Search in your actual database
            query = """
            SELECT 
                s.schedule_id,
                b.bus_name,
                b.bus_type,
                CONCAT(r.source, ' → ', r.destination) as route,
                TIME(s.departure_time),
                TIME(s.arrival_time),
                s.fare,
                b.total_seats - IFNULL((
                    SELECT COUNT(*) FROM Tickets t 
                    WHERE t.bus_id = b.bus_id AND t.journey_date = DATE(s.departure_time)
                ), 0) as available_seats
            FROM Schedule s
            JOIN Bus b ON s.bus_id = b.bus_id
            JOIN Route r ON s.route_id = r.route_id
            WHERE r.source = %s AND r.destination = %s AND DATE(s.departure_time) = %s
            """
            
            self.cursor.execute(query, (source, destination, date))
            buses = self.cursor.fetchall()
            
            # Clear existing data
            for item in self.results_tree.get_children():
                self.results_tree.delete(item)
            
            if buses:
                for bus in buses:
                    self.results_tree.insert('', 'end', values=(
                        bus[0], bus[1], bus[2], bus[3], bus[4], bus[5], f"₹{bus[6]}", bus[7]
                    ))
                self.auto_load_label.config(text=f"✅ Found {len(buses)} buses for {source} → {destination}", fg='green')
                messagebox.showinfo("Success", f"Found {len(buses)} buses!")
            else:
                # Fallback to sample data
                self.load_sample_buses()
                self.auto_load_label.config(text="ℹ️ Showing sample data - no buses found in database", fg='blue')
                messagebox.showinfo("No Results", "No buses found for this route. Showing sample data.")
                
        except Exception as e:
            messagebox.showerror("Error", f"Search failed: {e}")
            self.load_sample_buses()
            self.auto_load_label.config(text="❌ Search failed - showing sample data", fg='red')
    
    def login_user(self):
        email = self.login_email.get()
        password = self.login_password.get()
        
        if not email or not password:
            messagebox.showerror("Error", "Please fill all fields!")
            return
        
        try:
            if hasattr(self, 'demo_mode') and self.demo_mode:
                # Demo mode login
                if email == "john@example.com" and password == "password123":
                    self.current_user = {'id': 1, 'username': 'John Doe', 'email': 'john@example.com'}
                    messagebox.showinfo("Success", "Welcome back, John Doe! (Demo Mode)")
                    self.notebook.select(self.booking_tab)
                else:
                    messagebox.showerror("Error", "Invalid credentials in demo mode. Use: john@example.com / password123")
                return
            
            # Database login - using your actual Users table
            query = "SELECT user_id, name, email, user_type FROM Users WHERE email = %s AND password = %s"
            self.cursor.execute(query, (email, password))
            user = self.cursor.fetchone()
            
            if user:
                self.current_user = {
                    'id': user[0],
                    'username': user[1],
                    'email': user[2],
                    'user_type': user[3]
                }
                user_type = "Administrator" if user[3] == 'admin' else "Customer"
                messagebox.showinfo("Success", f"Welcome back, {user[1]}! ({user_type})")
                self.notebook.select(self.booking_tab)
            else:
                messagebox.showerror("Error", "Invalid email or password!")
                
        except Exception as e:
            messagebox.showerror("Error", f"Login failed: {e}")
    
    def signup_user(self):
        username = self.signup_username.get()
        email = self.signup_email.get()
        contact = self.signup_contact.get()
        password = self.signup_password.get()
        confirm_password = self.signup_confirm_password.get()
        
        if not all([username, email, contact, password, confirm_password]):
            messagebox.showerror("Error", "Please fill all fields!")
            return
        
        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match!")
            return
        
        if len(contact) != 10 or not contact.isdigit():
            messagebox.showerror("Error", "Please enter a valid 10-digit contact number!")
            return
        
        try:
            if hasattr(self, 'demo_mode') and self.demo_mode:
                messagebox.showinfo("Demo Mode", "User registration is disabled in demo mode. Use existing account: john@example.com / password123")
                return
            
            # Check if email already exists in your Users table
            query = "SELECT * FROM Users WHERE email = %s"
            self.cursor.execute(query, (email,))
            if self.cursor.fetchone():
                messagebox.showerror("Error", "Email already exists!")
                return
            
            # Get next user_id
            query = "SELECT MAX(user_id) FROM Users"
            self.cursor.execute(query)
            result = self.cursor.fetchone()
            next_id = (result[0] or 0) + 1
            
            # Insert new user into your Users table
            query = "INSERT INTO Users (user_id, name, email, phone, password, user_type) VALUES (%s, %s, %s, %s, %s, 'customer')"
            self.cursor.execute(query, (next_id, username, email, contact, password))
            self.connection.commit()
            
            messagebox.showinfo("Success", "Account created successfully! Please login.")
            self.notebook.select(self.login_tab)
            
            # Clear form
            self.signup_username.delete(0, tk.END)
            self.signup_email.delete(0, tk.END)
            self.signup_contact.delete(0, tk.END)
            self.signup_password.delete(0, tk.END)
            self.signup_confirm_password.delete(0, tk.END)
            
        except Exception as e:
            messagebox.showerror("Error", f"Registration failed: {e}")
    
    def book_bus(self):
        if not self.current_user:
            messagebox.showerror("Error", "Please login first!")
            self.notebook.select(self.login_tab)
            return
        
        selected = self.results_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a bus to book!")
            return
        
        bus_data = self.results_tree.item(selected[0])['values']
        
        if hasattr(self, 'demo_mode') and self.demo_mode:
            messagebox.showinfo("Booking Confirmed", 
                              f"Demo Booking Successful!\n\n"
                              f"Bus: {bus_data[1]}\n"
                              f"Route: {bus_data[3]}\n"
                              f"Departure: {bus_data[4]}\n"
                              f"Fare: {bus_data[6]}\n"
                              f"Passenger: {self.current_user['username']}")
            return
        
        # Real booking using your database procedures
        try:
            schedule_id = bus_data[0]
            passenger_name = self.current_user['username']
            
            # Call your BookTicket stored procedure
            query = "CALL BookTicket(%s, %s, %s)"
            self.cursor.execute(query, (self.current_user['id'], schedule_id, 1))
            result = self.cursor.fetchone()
            
            if result:
                booking_id, total_amount = result
                messagebox.showinfo("Booking Confirmed", 
                                  f"✅ Booking Successful!\n\n"
                                  f"Booking ID: {booking_id}\n"
                                  f"Bus: {bus_data[1]}\n"
                                  f"Route: {bus_data[3]}\n"
                                  f"Total Amount: ₹{total_amount}\n"
                                  f"Passenger: {passenger_name}")
            else:
                messagebox.showerror("Error", "Booking failed. Please try again.")
                
        except Exception as e:
            messagebox.showerror("Error", f"Booking failed: {e}")

    def run(self):
        self.root.mainloop()

# Run the application
if __name__ == "__main__":
    print("🚀 Starting Bus Booking System...")
    app = BusBookingSystem()
    app.run()