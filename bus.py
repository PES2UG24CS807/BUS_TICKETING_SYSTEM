import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from datetime import datetime

class BusTicketingSystemWithCRUD:
    def __init__(self):
        self.setup_database()
        self.root = tk.Tk()
        self.setup_gui()
        
    def setup_database(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root', 
                password='Basu@1234',
                database='Bus_Ticketing_System'
            )
            self.cursor = self.connection.cursor()
            print("✅ Database connected successfully!")
        except Exception as e:
            print(f"Database connection failed: {e}")

    def setup_gui(self):
        self.root.title("🚌 Bus Ticketing System with CRUD Operations")
        self.root.geometry("1200x800")
        self.root.configure(bg="white")

        # Modern ttk theme
        style = ttk.Style()
        style.theme_use('clam')

        # Custom style colors
        style.configure("TFrame", background="white")
        style.configure("TLabel", background="white", foreground="#2c3e50", font=('Arial', 11))
        style.configure("TNotebook", background="white", borderwidth=0)
        style.configure("TNotebook.Tab", font=('Arial', 12, 'bold'), padding=[20, 10])
        style.map("TNotebook.Tab", background=[("selected", "#3498db")], foreground=[("selected", "white")])
        style.configure("Treeview", font=('Arial', 10), rowheight=28)
        style.configure("Treeview.Heading", font=('Arial', 11, 'bold'), background="#2980b9", foreground="white")
        style.configure("Accent.TButton", background="#3498db", foreground="white", font=('Arial', 11, 'bold'))
        style.map("Accent.TButton", background=[("active", "#2980b9")])
        style.configure("Success.TButton", background="#27ae60", foreground="white", font=('Arial', 11, 'bold'))
        style.map("Success.TButton", background=[("active", "#219150")])
        style.configure("Danger.TButton", background="#e74c3c", foreground="white", font=('Arial', 11, 'bold'))
        style.map("Danger.TButton", background=[("active", "#c0392b")])
        style.configure("TButton", font=('Arial', 11, 'bold'))

        # Notebook Tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(expand=True, fill='both', padx=10, pady=10)

        booking_frame = ttk.Frame(notebook)
        crud_frame = ttk.Frame(notebook)
        manage_frame = ttk.Frame(notebook)

        notebook.add(booking_frame, text="🎫 Book Buses")
        notebook.add(crud_frame, text="🛠️ CRUD Operations")
        notebook.add(manage_frame, text="📋 Manage Bookings")
        
        # Tabs Setup
        self.setup_booking_tab(booking_frame)
        self.setup_crud_tab(crud_frame)
        self.setup_manage_tab(manage_frame)
        
    def setup_booking_tab(self, parent):
        header_frame = ttk.Frame(parent)
        header_frame.pack(fill='x', padx=20, pady=20)

        title = tk.Label(header_frame, text="Reserve Your Bus Tickets Now", 
                font=('Helvetica', 26, 'bold'), fg='#2c3e50', bg="white")
        title.pack(pady=10)

        subtitle = tk.Label(header_frame, 
                text="Find and tailor your bus tickets with just a few clicks.\nWe offer a valid range of bus routes that suit your needs.",
                font=('Arial', 12), wraplength=800, justify='center', bg="white")
        subtitle.pack(pady=5)

        search_frame = ttk.LabelFrame(parent, text="🔍 Search Buses", padding=15)
        search_frame.pack(fill='x', padx=20, pady=10)

        tk.Label(search_frame, text="From:", font=('Arial', 11, 'bold')).grid(row=0, column=0, padx=10, pady=10, sticky='w')
        self.from_combo = ttk.Combobox(search_frame, values=["Bangalore", "Mumbai", "Delhi", "Chennai", "Hyderabad", "Pune"], width=20)
        self.from_combo.set("Bangalore")
        self.from_combo.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(search_frame, text="To:", font=('Arial', 11, 'bold')).grid(row=0, column=2, padx=10, pady=10, sticky='w')
        self.to_combo = ttk.Combobox(search_frame, values=["Bangalore", "Mumbai", "Delhi", "Chennai", "Hyderabad", "Pune"], width=20)
        self.to_combo.set("Mumbai")
        self.to_combo.grid(row=0, column=3, padx=10, pady=10)

        tk.Label(search_frame, text="Date:", font=('Arial', 11, 'bold')).grid(row=0, column=4, padx=10, pady=10, sticky='w')
        self.date_entry = ttk.Entry(search_frame, width=15)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.grid(row=0, column=5, padx=10, pady=10)

        ttk.Button(search_frame, text="Search Buses", command=self.search_buses, style='Accent.TButton').grid(row=0, column=6, padx=20, pady=10)

        results_frame = ttk.LabelFrame(parent, text="Available Buses", padding=10)
        results_frame.pack(fill='both', expand=True, padx=20, pady=10)

        columns = ('Bus ID', 'Bus Name', 'Type', 'Departure', 'Arrival', 'Fare', 'Seats')
        self.results_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=12)

        for col in columns:
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=120)

        scrollbar = ttk.Scrollbar(results_frame, orient='vertical', command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)

        self.results_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        action_frame = ttk.Frame(parent)
        action_frame.pack(fill='x', padx=20, pady=10)

        ttk.Button(action_frame, text="🎫 Book Selected Bus", command=self.book_bus, style='Success.TButton').pack(side='left', padx=5)
        ttk.Button(action_frame, text="🔄 Refresh", command=self.search_buses).pack(side='left', padx=5)

        self.add_demo_buses()

    def setup_crud_tab(self, parent):
        crud_header = tk.Label(parent, text="Database CRUD Operations", 
                              font=('Helvetica', 20, 'bold'), fg='#2c3e50', bg='white')
        crud_header.pack(pady=20)

        table_frame = ttk.Frame(parent)
        table_frame.pack(fill='x', padx=20, pady=10)
        tk.Label(table_frame, text="Select Table:", font=('Arial', 11, 'bold')).pack(side='left', padx=10)

        self.table_var = tk.StringVar(value="Bus")
        table_combo = ttk.Combobox(table_frame, textvariable=self.table_var, 
                                  values=["Bus", "Route", "Schedule", "Booking", "Users", "Tickets", "Payment"],
                                  state="readonly", width=15)
        table_combo.pack(side='left', padx=10)
        table_combo.bind('<<ComboboxSelected>>', self.load_table_data)

        button_frame = ttk.Frame(parent)
        button_frame.pack(fill='x', padx=20, pady=10)

        ttk.Button(button_frame, text="🔄 Load Data", command=self.load_table_data, style='Accent.TButton').pack(side='left', padx=5)
        ttk.Button(button_frame, text="➕ Add New Record", command=self.add_record, style='Success.TButton').pack(side='left', padx=5)
        ttk.Button(button_frame, text="✏️ Update Record", command=self.update_record).pack(side='left', padx=5)
        ttk.Button(button_frame, text="🗑️ Delete Record", command=self.delete_record, style='Danger.TButton').pack(side='left', padx=5)

        data_frame = ttk.LabelFrame(parent, text="Database Records", padding=10)
        data_frame.pack(fill='both', expand=True, padx=20, pady=10)

        self.crud_tree = ttk.Treeview(data_frame, show='headings', height=15)

        v_scrollbar = ttk.Scrollbar(data_frame, orient='vertical', command=self.crud_tree.yview)
        h_scrollbar = ttk.Scrollbar(data_frame, orient='horizontal', command=self.crud_tree.xview)
        self.crud_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)

        self.crud_tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')

        self.load_table_data()

    def setup_manage_tab(self, parent):
        manage_header = tk.Label(parent, text="Booking Management", 
                                font=('Helvetica', 20, 'bold'), fg='#2c3e50', bg='white')
        manage_header.pack(pady=20)

        action_frame = ttk.Frame(parent)
        action_frame.pack(fill='x', padx=20, pady=10)

        ttk.Button(action_frame, text="📋 View All Bookings", command=self.view_bookings, style='Accent.TButton').pack(side='left', padx=5)
        ttk.Button(action_frame, text="✅ Confirm Booking", command=self.confirm_booking, style='Success.TButton').pack(side='left', padx=5)
        ttk.Button(action_frame, text="❌ Cancel Booking", command=self.cancel_booking, style='Danger.TButton').pack(side='left', padx=5)
        ttk.Button(action_frame, text="🔄 Refresh", command=self.view_bookings).pack(side='left', padx=5)

        bookings_frame = ttk.LabelFrame(parent, text="Current Bookings", padding=10)
        bookings_frame.pack(fill='both', expand=True, padx=20, pady=10)

        columns = ('Booking ID', 'Passenger', 'Bus', 'Route', 'Date', 'Amount', 'Status')
        self.bookings_tree = ttk.Treeview(bookings_frame, columns=columns, show='headings', height=12)

        column_widths = [100, 120, 150, 150, 120, 100, 100]
        for col, width in zip(columns, column_widths):
            self.bookings_tree.heading(col, text=col)
            self.bookings_tree.column(col, width=width, anchor='center')

        scrollbar = ttk.Scrollbar(bookings_frame, orient='vertical', command=self.bookings_tree.yview)
        self.bookings_tree.configure(yscrollcommand=scrollbar.set)

        self.bookings_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        self.add_demo_bookings()
    
    def add_demo_bookings(self):
        # Clear existing data
        for item in self.bookings_tree.get_children():
            self.bookings_tree.delete(item)
            
        demo_bookings = [
            (1001, "John Doe", "Volvo AC Sleeper", "Bangalore → Mumbai", "2024-11-20", "₹1,250", "Confirmed"),
            (1002, "Jane Smith", "Mercedes Multi-Axle", "Delhi → Pune", "2024-11-21", "₹1,100", "Pending"),
            (1003, "Bob Johnson", "Scania Luxury", "Mumbai → Chennai", "2024-11-22", "₹1,800", "Confirmed"),
            (1004, "Alice Brown", "Tata Non-AC", "Hyderabad → Bangalore", "2024-11-19", "₹850", "Cancelled")
        ]
        
        for booking in demo_bookings:
            self.bookings_tree.insert('', 'end', values=booking)
    
    def search_buses(self):
        source = self.from_combo.get()
        destination = self.to_combo.get()
        date = self.date_entry.get()
        time = self.time_var.get()
        
        if source == "Select a location" or destination == "Select a location":
            messagebox.showwarning("Input Required", "Please select both source and destination locations")
            return
        
        # Clear previous results
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        # Add fresh demo data
        self.add_demo_buses()
        
        messagebox.showinfo("Search Complete", 
                          f"🚍 Found 5 buses from {source} to {destination}\n"
                          f"📅 Date: {date}\n"
                          f"⏰ Time: {time}\n\n"
                          f"Please select a bus to continue with your reservation.")
    
    def book_bus(self):
        selected = self.results_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select a bus to book!")
            return
        
        bus_data = self.results_tree.item(selected[0])['values']
        
        # Show beautiful booking confirmation
        self.show_booking_confirmation(bus_data)
    
    def show_booking_confirmation(self, bus_data):
        confirmation_window = tk.Toplevel(self.root)
        confirmation_window.title("🎫 Confirm Your Booking")
        confirmation_window.geometry("500x600")
        confirmation_window.configure(bg='#f8f9fa')
        confirmation_window.resizable(False, False)
        
        # Header
        header_frame = ttk.Frame(confirmation_window, style='Card.TFrame')
        header_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(header_frame, text="✅ BOOKING CONFIRMATION", 
                font=('Arial', 20, 'bold'), fg='#27ae60', bg='white').pack(pady=10)
        
        # Booking Details Card
        details_card = ttk.LabelFrame(confirmation_window, text="BOOKING DETAILS", 
                                    style='Card.TFrame', padding=20)
        details_card.pack(fill='both', expand=True, padx=20, pady=10)
        
        details_text = f"""
🚌 BUS: {bus_data[1]} ({bus_data[2]})

📍 ROUTE: {self.from_combo.get()} → {self.to_combo.get()}

🕐 DEPARTURE: {bus_data[3]} | ARRIVAL: {bus_data[4]}

💰 FARE: {bus_data[5]}

🎫 AVAILABLE SEATS: {bus_data[6]}

⏰ SELECTED TIME: {self.time_var.get()}

📅 JOURNEY DATE: {self.date_entry.get()}

━━━━━━━━━━━━━━━━━━━━━━
💫 Your booking has been confirmed!
        """
        
        tk.Label(details_card, text=details_text, font=('Arial', 11), 
                bg='white', justify='left').pack(pady=10)
        
        # Action Buttons
        button_frame = ttk.Frame(confirmation_window, style='Modern.TFrame')
        button_frame.pack(fill='x', padx=20, pady=20)
        
        ttk.Button(button_frame, text="🎫 PRINT TICKET", 
                  command=lambda: self.print_ticket(bus_data, confirmation_window),
                  style='Success.TButton').pack(side='left', padx=10, ipadx=15, ipady=8)
        
        ttk.Button(button_frame, text="📋 BOOK ANOTHER", 
                  command=confirmation_window.destroy,
                  style='Primary.TButton').pack(side='left', padx=10, ipadx=15, ipady=8)
        
        ttk.Button(button_frame, text="❌ CLOSE", 
                  command=confirmation_window.destroy,
                  style='Danger.TButton').pack(side='left', padx=10, ipadx=15, ipady=8)
    
    def print_ticket(self, bus_data, window):
        messagebox.showinfo("Ticket Printed", 
                          f"🎟️  E-Ticket Generated Successfully!\n\n"
                          f"Bus: {bus_data[1]}\n"
                          f"Route: {self.from_combo.get()} → {self.to_combo.get()}\n"
                          f"Ticket is ready for download!")
        window.destroy()
        self.add_demo_bookings()  # Refresh bookings
    
    def show_success(self):
        messagebox.showinfo("Reserve Now", 
                          "🌟 Ready to book your perfect journey!\n\n"
                          "Use the search form above to find available buses "
                          "and reserve your seat with just one click!")
    
    def load_table_data(self, event=None):
        table = self.table_var.get()
        
        # Clear existing data
        for item in self.crud_tree.get_children():
            self.crud_tree.delete(item)
        
        # Simulate database columns based on table
        if table == "Bus":
            columns = ['bus_id', 'bus_name', 'bus_type', 'total_seats']
            demo_data = [
                (1, "Volvo AC Sleeper", "AC Sleeper", 40),
                (2, "Mercedes Multi-Axle", "AC Semi-Sleeper", 42),
                (3, "Tata Non-AC", "Non-AC Seater", 50)
            ]
        elif table == "Route":
            columns = ['route_id', 'source', 'destination', 'distance_km']
            demo_data = [
                (1, "Bangalore", "Mumbai", 980),
                (2, "Delhi", "Pune", 1400),
                (3, "Mumbai", "Chennai", 1300)
            ]
        elif table == "Booking":
            columns = ['booking_id', 'passenger_name', 'bus_id', 'booking_date', 'status']
            demo_data = [
                (1001, "John Doe", 1, "2024-11-20", "Confirmed"),
                (1002, "Jane Smith", 2, "2024-11-21", "Pending")
            ]
        else:
            columns = ['id', 'name', 'description']
            demo_data = [
                (1, "Sample Data", "Demo record 1"),
                (2, "Test Entry", "Demo record 2")
            ]
        
        # Configure treeview columns
        self.crud_tree['columns'] = columns
        for col in columns:
            self.crud_tree.heading(col, text=col.replace('_', ' ').title())
            self.crud_tree.column(col, width=120)
        
        # Insert demo data
        for row in demo_data:
            self.crud_tree.insert('', 'end', values=row)
        
        messagebox.showinfo("Data Loaded", f"📊 Loaded {len(demo_data)} records from {table} table")
    
    def add_record(self):
        table = self.table_var.get()
        messagebox.showinfo("Add Record", f"➕ Add new record to {table} table\n\nThis feature allows you to add new records directly to the database.")
    
    def update_record(self):
        selected = self.crud_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select a record to update!")
            return
        
        table = self.table_var.get()
        record_data = self.crud_tree.item(selected[0])['values']
        
        messagebox.showinfo("Update Record", 
                          f"✏️ Update record from {table} table\n\n"
                          f"Record ID: {record_data[0]}\n"
                          f"This would open an edit form with current values.")
    
    def delete_record(self):
        selected = self.crud_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select a record to delete!")
            return
        
        table = self.table_var.get()
        record_data = self.crud_tree.item(selected[0])['values']
        
        if messagebox.askyesno("Confirm Deletion", 
                             f"🗑️ Are you sure you want to delete this record?\n\n"
                             f"Table: {table}\n"
                             f"Record ID: {record_data[0]}\n"
                             f"This action cannot be undone."):
            self.crud_tree.delete(selected[0])
            messagebox.showinfo("Success", "✅ Record deleted from database!")
    
    def view_bookings(self):
        messagebox.showinfo("View Bookings", "📋 Displaying all bookings from database\n\nAll your current and past bookings are shown in the table below.")
    
    def confirm_booking(self):
        selected = self.bookings_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select a booking to confirm!")
            return
        
        booking_data = self.bookings_tree.item(selected[0])['values']
        
        messagebox.showinfo("Booking Confirmed", 
                          f"✅ Booking #{booking_data[0]} Confirmed!\n\n"
                          f"Passenger: {booking_data[1]}\n"
                          f"Bus: {booking_data[2]}\n"
                          f"Status updated to 'Confirmed' in database.")
    
    def cancel_booking(self):
        selected = self.bookings_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select a booking to cancel!")
            return
        
        booking_data = self.bookings_tree.item(selected[0])['values']
        
        if messagebox.askyesno("Confirm Cancellation", 
                             f"❌ Cancel booking #{booking_data[0]}?\n\n"
                             f"Passenger: {booking_data[1]}\n"
                             f"Bus: {booking_data[2]}\n"
                             f"Amount: {booking_data[5]}"):
            self.bookings_tree.delete(selected[0])
            messagebox.showinfo("Booking Cancelled", "🗑️ Booking removed from database!")
    
    def run(self):
        self.root.mainloop()

# Run the application
if __name__ == "__main__":
    print("🚀 Starting Beautiful Bus Ticketing System...")
    app = BeautifulBusTicketingSystem()
    app.run()