import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Add parent directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

try:
    from backend.controllers.booking_controller import BookingController
except ImportError as e:
    print(f"Import error in my_bookings.py: {e}")

class MyBookingsComponent:
    def __init__(self, parent, current_user):
        self.parent = parent
        self.current_user = current_user
        self.booking_controller = BookingController()
        self.setup_bookings_interface()
    
    def setup_bookings_interface(self):
        # Header
        header_frame = ttk.Frame(self.parent, style='Card.TFrame')
        header_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(header_frame, text="📋 MY BOOKINGS", 
                font=('Arial', 20, 'bold'), fg='#2c3e50', bg='white').pack(pady=10)
        
        # Action buttons
        action_frame = ttk.Frame(self.parent, style='Modern.TFrame')
        action_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Button(action_frame, text="🔄 REFRESH", 
                  command=self.load_bookings, style='Primary.TButton').pack(side='left', padx=5)
        
        ttk.Button(action_frame, text="❌ CANCEL SELECTED", 
                  command=self.cancel_booking, style='Danger.TButton').pack(side='left', padx=5)
        
        # Bookings display
        bookings_card = ttk.LabelFrame(self.parent, text="MY BOOKINGS", 
                                     style='Card.TFrame', padding=20)
        bookings_card.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('Booking ID', 'Bus', 'Route', 'Departure', 'Amount', 'Status')
        self.bookings_tree = ttk.Treeview(bookings_card, columns=columns, show='headings', height=12)
        
        column_widths = [100, 150, 200, 150, 100, 100]
        for col, width in zip(columns, column_widths):
            self.bookings_tree.heading(col, text=col)
            self.bookings_tree.column(col, width=width, anchor='center')
        
        scrollbar = ttk.Scrollbar(bookings_card, orient='vertical', command=self.bookings_tree.yview)
        self.bookings_tree.configure(yscrollcommand=scrollbar.set)
        
        self.bookings_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Load initial data
        self.load_bookings()
    
    def load_bookings(self):
        success, result = self.booking_controller.get_user_bookings(self.current_user['id'])
        
        # Clear existing data
        for item in self.bookings_tree.get_children():
            self.bookings_tree.delete(item)
        
        if success:
            if result:
                for booking in result:
                    self.bookings_tree.insert('', 'end', values=booking)
                messagebox.showinfo("Success", f"Loaded {len(result)} bookings")
            else:
                # Add sample data for demo
                sample_bookings = [
                    (101, 'VRL Express', 'Bangalore → Mumbai', '2025-01-20 20:00', '₹1,200', 'Confirmed'),
                    (102, 'SRS Travels', 'Bangalore → Pune', '2025-01-20 15:00', '₹800', 'Confirmed')
                ]
                for booking in sample_bookings:
                    self.bookings_tree.insert('', 'end', values=booking)
                messagebox.showinfo("Info", "Showing sample booking data")
        else:
            messagebox.showerror("Error", result)
    
    def cancel_booking(self):
        selected = self.bookings_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a booking to cancel!")
            return
        
        booking_data = self.bookings_tree.item(selected[0])['values']
        booking_id = booking_data[0]
        
        if messagebox.askyesno("Confirm Cancellation", 
                             f"Cancel booking #{booking_id}?\n\nBus: {booking_data[1]}\nRoute: {booking_data[2]}"):
            success, result = self.booking_controller.cancel_booking(booking_id)
            if success:
                messagebox.showinfo("Success", result)
                self.load_bookings()
            else:
                messagebox.showerror("Error", result)