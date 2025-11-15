import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
from datetime import datetime

# Add parent directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

try:
    from backend.controllers.bus_controller import BusController
    from backend.controllers.booking_controller import BookingController
except ImportError as e:
    print(f"Import error in booking.py: {e}")

class BookingComponent:
    def __init__(self, parent, current_user):
        self.parent = parent
        self.current_user = current_user
        self.bus_controller = BusController()
        self.booking_controller = BookingController()
        self.setup_booking_interface()
    
    def setup_booking_interface(self):
        # Header
        header_frame = ttk.Frame(self.parent, style='Card.TFrame')
        header_frame.pack(fill='x', pady=(0, 20), ipady=20)
        
        tk.Label(header_frame, text="🚌 RESERVE YOUR BUS TICKETS NOW", 
                font=('Arial', 24, 'bold'), fg='#2c3e50', bg='white').pack(pady=10)
        
        # Search Section
        search_card = ttk.LabelFrame(self.parent, text="🔍 SEARCH BUSES", 
                                   style='Card.TFrame', padding=20)
        search_card.pack(fill='x', pady=10)
        
        # Search inputs
        input_frame = ttk.Frame(search_card, style='Card.TFrame')
        input_frame.pack(fill='x')
        
        # From
        tk.Label(input_frame, text="From:", bg='white', font=('Arial', 11)).grid(row=0, column=0, padx=10, pady=10, sticky='w')
        self.from_combo = ttk.Combobox(input_frame, values=["Bangalore", "Mumbai", "Pune", "Hyderabad", "Chennai"], 
                                      width=20, font=('Arial', 11))
        self.from_combo.set("Bangalore")
        self.from_combo.grid(row=0, column=1, padx=10, pady=10)
        
        # To
        tk.Label(input_frame, text="To:", bg='white', font=('Arial', 11)).grid(row=0, column=2, padx=10, pady=10, sticky='w')
        self.to_combo = ttk.Combobox(input_frame, values=["Bangalore", "Mumbai", "Pune", "Hyderabad", "Chennai"], 
                                    width=20, font=('Arial', 11))
        self.to_combo.set("Mumbai")
        self.to_combo.grid(row=0, column=3, padx=10, pady=10)
        
        # Date
        tk.Label(input_frame, text="Date:", bg='white', font=('Arial', 11)).grid(row=0, column=4, padx=10, pady=10, sticky='w')
        self.date_entry = ttk.Entry(input_frame, width=15, font=('Arial', 11))
        self.date_entry.insert(0, "2025-01-20")  # Use your sample date
        self.date_entry.grid(row=0, column=5, padx=10, pady=10)
        
        # Search Button
        ttk.Button(input_frame, text="SEARCH BUSES", 
                  command=self.search_buses, style='Primary.TButton').grid(row=0, column=6, padx=20, pady=10)
        
        # Results Section
        results_card = ttk.LabelFrame(self.parent, text="AVAILABLE BUSES", 
                                    style='Card.TFrame', padding=20)
        results_card.pack(fill='both', expand=True, pady=10)
        
        # Treeview
        columns = ('Schedule ID', 'Bus Name', 'Type', 'Route', 'Departure', 'Arrival', 'Fare', 'Seats')
        self.results_tree = ttk.Treeview(results_card, columns=columns, show='headings', height=10)
        
        column_widths = [100, 150, 100, 150, 120, 120, 80, 80]
        for col, width in zip(columns, column_widths):
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=width, anchor='center')
        
        scrollbar = ttk.Scrollbar(results_card, orient='vertical', command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.results_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Action buttons
        action_frame = ttk.Frame(self.parent, style='Modern.TFrame')
        action_frame.pack(fill='x', pady=10)
        
        ttk.Button(action_frame, text="🎫 BOOK SELECTED BUS", 
                  command=self.book_bus, style='Success.TButton').pack(side='left', padx=5, ipadx=10, ipady=5)
        
        # Load sample data
        self.load_sample_buses()
    
    def load_sample_buses(self):
        # Clear existing data
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
            
        # Add sample data matching your database
        sample_buses = [
            (1, 'VRL Express', 'AC Sleeper', 'Bangalore → Mumbai', '20:00', '16:00', '₹1,200', '35'),
            (2, 'SRS Travels', 'Non-AC Sleeper', 'Bangalore → Pune', '15:00', '06:00', '₹800', '45'),
            (3, 'Orange Tours', 'AC Seater', 'Mumbai → Bangalore', '18:00', '14:00', '₹1,100', '30')
        ]
        
        for bus in sample_buses:
            self.results_tree.insert('', 'end', values=bus)
    
    def search_buses(self):
        source = self.from_combo.get()
        destination = self.to_combo.get()
        date = self.date_entry.get()
        
        success, result = self.bus_controller.search_buses(source, destination, date)
        
        # Clear existing data
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        if success:
            if result:
                for bus in result:
                    self.results_tree.insert('', 'end', values=bus)
                messagebox.showinfo("Success", f"Found {len(result)} buses!")
            else:
                messagebox.showinfo("No Results", "No buses found for this route")
                self.load_sample_buses()
        else:
            messagebox.showerror("Error", result)
            self.load_sample_buses()
    
    def book_bus(self):
        selected = self.results_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a bus to book!")
            return
        
        bus_data = self.results_tree.item(selected[0])['values']
        self.show_booking_dialog(bus_data[0], bus_data)
    
    def show_booking_dialog(self, schedule_id, bus_data):
        dialog = tk.Toplevel(self.parent)
        dialog.title("Confirm Booking")
        dialog.geometry("400x500")
        dialog.configure(bg='#f8f9fa')
        
        tk.Label(dialog, text="🎫 PASSENGER DETAILS", 
                font=('Arial', 16, 'bold'), bg='#f8f9fa').pack(pady=20)
        
        # Bus info
        info_frame = ttk.Frame(dialog, style='Card.TFrame', padding=15)
        info_frame.pack(fill='x', padx=20, pady=10)
        
        bus_info = f"""Bus: {bus_data[1]} ({bus_data[2]})
Route: {bus_data[3]}
Departure: {bus_data[4]} | Arrival: {bus_data[5]}
Fare: {bus_data[6]} per seat"""
        
        tk.Label(info_frame, text=bus_info, font=('Arial', 11), 
                bg='white', justify='left').pack()
        
        # Passenger form
        form_frame = ttk.Frame(dialog, style='Card.TFrame', padding=20)
        form_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        tk.Label(form_frame, text="Passenger Name:", bg='white').grid(row=0, column=0, sticky='w', pady=5)
        passenger_name = ttk.Entry(form_frame, width=25)
        passenger_name.grid(row=0, column=1, pady=5)
        passenger_name.insert(0, self.current_user['username'])
        
        tk.Label(form_frame, text="Age:", bg='white').grid(row=1, column=0, sticky='w', pady=5)
        passenger_age = ttk.Entry(form_frame, width=25)
        passenger_age.grid(row=1, column=1, pady=5)
        passenger_age.insert(0, "25")
        
        tk.Label(form_frame, text="Gender:", bg='white').grid(row=2, column=0, sticky='w', pady=5)
        passenger_gender = ttk.Combobox(form_frame, values=["Male", "Female", "Other"], width=22)
        passenger_gender.grid(row=2, column=1, pady=5)
        passenger_gender.set("Male")
        
        tk.Label(form_frame, text="Seats:", bg='white').grid(row=3, column=0, sticky='w', pady=5)
        seat_count = ttk.Spinbox(form_frame, from_=1, to=10, width=22)
        seat_count.grid(row=3, column=1, pady=5)
        seat_count.set("1")
        
        def confirm_booking():
            try:
                success, result = self.booking_controller.create_booking(
                    self.current_user['id'], schedule_id, 
                    passenger_name.get(), int(passenger_age.get()),
                    passenger_gender.get(), int(seat_count.get())
                )
                
                if success:
                    messagebox.showinfo("Success", f"✅ Booking confirmed!\nBooking ID: {result}")
                    dialog.destroy()
                else:
                    messagebox.showerror("Error", result)
            except Exception as e:
                messagebox.showerror("Error", f"Booking failed: {e}")
        
        ttk.Button(dialog, text="💳 CONFIRM BOOKING", 
                  command=confirm_booking, style='Success.TButton').pack(pady=20, ipadx=10, ipady=5)