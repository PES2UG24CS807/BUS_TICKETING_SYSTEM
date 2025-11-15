import tkinter as tk
from tkinter import ttk, messagebox
from backend.models.database import Database

class CRUDComponent:
    def __init__(self, parent):
        self.parent = parent
        self.db = Database()
        self.setup_crud_interface()
    
    def setup_crud_interface(self):
        # Header
        header_frame = ttk.Frame(self.parent, style='Card.TFrame')
        header_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(header_frame, text="🛠️ DATABASE MANAGEMENT", 
                font=('Arial', 20, 'bold'), fg='#2c3e50', bg='white').pack(pady=10)
        
        # Control Panel
        control_frame = ttk.LabelFrame(self.parent, text="CONTROL PANEL", 
                                     style='Card.TFrame', padding=20)
        control_frame.pack(fill='x', pady=10)
        
        # Table Selection
        tk.Label(control_frame, text="Select Table:", bg='white').pack(side='left', padx=10)
        self.table_var = tk.StringVar(value="buses")
        table_combo = ttk.Combobox(control_frame, textvariable=self.table_var,
                                 values=["users", "buses", "bookings"], width=15)
        table_combo.pack(side='left', padx=10)
        table_combo.bind('<<ComboboxSelected>>', self.load_table_data)
        
        # CRUD Buttons
        button_frame = ttk.Frame(control_frame, style='Card.TFrame')
        button_frame.pack(side='left', padx=20)
        
        ttk.Button(button_frame, text="LOAD DATA", 
                  command=self.load_table_data, style='Primary.TButton').pack(side='left', padx=5)
        ttk.Button(button_frame, text="ADD RECORD", 
                  command=self.add_record, style='Success.TButton').pack(side='left', padx=5)
        ttk.Button(button_frame, text="DELETE RECORD", 
                  command=self.delete_record, style='Danger.TButton').pack(side='left', padx=5)
        
        # Data Display
        data_frame = ttk.LabelFrame(self.parent, text="DATABASE RECORDS", 
                                  style='Card.TFrame', padding=20)
        data_frame.pack(fill='both', expand=True, pady=10)
        
        self.crud_tree = ttk.Treeview(data_frame, show='headings', height=12)
        
        scrollbar = ttk.Scrollbar(data_frame, orient='vertical', command=self.crud_tree.yview)
        self.crud_tree.configure(yscrollcommand=scrollbar.set)
        
        self.crud_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Load initial data
        self.load_table_data()
    
    def load_table_data(self, event=None):
        table = self.table_var.get()
        
        try:
            query = f"SELECT * FROM {table} LIMIT 50"
            result = self.db.execute_query(query)
            
            # Clear existing data
            for item in self.crud_tree.get_children():
                self.crud_tree.delete(item)
            
            if result:
                # Get column names
                columns = [desc[0] for desc in self.db.execute_query(f"DESCRIBE {table}")]
                self.crud_tree['columns'] = columns
                
                for col in columns:
                    self.crud_tree.heading(col, text=col.title())
                    self.crud_tree.column(col, width=100)
                
                # Insert data
                for row in result:
                    self.crud_tree.insert('', 'end', values=row)
                
                messagebox.showinfo("Success", f"Loaded {len(result)} records from {table}")
            else:
                messagebox.showinfo("Info", f"No data found in {table}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load data: {e}")
    
    def add_record(self):
        table = self.table_var.get()
        messagebox.showinfo("Add Record", f"Add new record to {table} table")
    
    def delete_record(self):
        selected = self.crud_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a record to delete!")
            return
        
        table = self.table_var.get()
        record_data = self.crud_tree.item(selected[0])['values']
        
        if messagebox.askyesno("Confirm Delete", f"Delete record from {table}?"):
            try:
                query = f"DELETE FROM {table} WHERE id = %s"
                self.db.execute_query(query, (record_data[0],))
                self.crud_tree.delete(selected[0])
                messagebox.showinfo("Success", "Record deleted!")
            except Exception as e:
                messagebox.showerror("Error", f"Delete failed: {e}")