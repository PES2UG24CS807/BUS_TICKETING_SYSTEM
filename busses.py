import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from datetime import datetime

# ---------- DB CONFIG ----------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Basu@1234",
    "database": "Bus_Ticketing_System"
}

# ---------- APP ----------
class BusTicketingApp:
    def __init__(self):
        # Connect to DB
        try:
            self.conn = mysql.connector.connect(**DB_CONFIG)
            self.cursor = self.conn.cursor(buffered=True)
            print("✅ Connected to Bus_Ticketing_System")
        except Exception as e:
            messagebox.showerror("DB Connection Error", f"Failed to connect to DB: {e}")
            raise

        # Tk root
        self.root = tk.Tk()
        self.root.title("🚌 Bus Ticketing System — Core Screens")
        self.root.geometry("1100x700")
        self.root.configure(bg="white")

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.current_user = None
        self.user_type = None

        # show login first
        self.show_login()
        self.root.mainloop()

    # ---------- LOGIN ----------
    def show_login(self):
        self.login_win = tk.Toplevel(self.root)
        self.login_win.title("Login")
        self.login_win.geometry("420x300")
        self.login_win.transient(self.root)
        self.login_win.grab_set()
        tk.Label(self.login_win, text="Bus Ticketing - Login", font=("Helvetica", 16, "bold")).pack(pady=16)
        frm = ttk.Frame(self.login_win)
        frm.pack(padx=20, pady=8)

        tk.Label(frm, text="Email:").grid(row=0, column=0, sticky="w", pady=8)
        self.email_entry = ttk.Entry(frm, width=34); self.email_entry.grid(row=0, column=1, pady=8)
        tk.Label(frm, text="Password:").grid(row=1, column=0, sticky="w", pady=8)
        self.password_entry = ttk.Entry(frm, width=34, show="*"); self.password_entry.grid(row=1, column=1, pady=8)

        btn_fr = ttk.Frame(self.login_win); btn_fr.pack(pady=12)
        ttk.Button(btn_fr, text="Login", command=self.authenticate_user).pack(side="left", padx=8)
        ttk.Button(btn_fr, text="Exit", command=self.root.quit).pack(side="left", padx=8)
        self.login_win.bind("<Return>", lambda e: self.authenticate_user())

    def authenticate_user(self):
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()
        if not email or not password:
            messagebox.showwarning("Input", "Enter both email and password")
            return
        try:
            self.cursor.execute("SELECT user_id, name, user_type FROM Users WHERE email=%s AND password=%s", (email, password))
            row = self.cursor.fetchone()
            if not row:
                messagebox.showerror("Login Failed", "Invalid email/password")
                return
            self.current_user = {"user_id": row[0], "name": row[1]}
            self.user_type = row[2]
            messagebox.showinfo("Welcome", f"Welcome {row[1]}!")
            self.login_win.destroy()
            self.build_main_ui()
        except Exception as e:
            messagebox.showerror("Error", f"Login failed: {e}")

    # ---------- MAIN UI ----------
    def build_main_ui(self):
        # clear root
        for w in self.root.winfo_children():
            w.destroy()

        header = ttk.Frame(self.root)
        header.pack(fill="x", padx=10, pady=6)
        ttk.Label(header, text=f"Signed in: {self.current_user['name']} ({self.user_type})", font=("Helvetica", 12, "bold")).pack(side="left")
        ttk.Button(header, text="Profile", command=self.open_profile).pack(side="right", padx=6)
        ttk.Button(header, text="Logout", command=self.logout).pack(side="right", padx=6)

        # Notebook
        self.nb = ttk.Notebook(self.root)
        self.nb.pack(expand=True, fill="both", padx=10, pady=10)

        # Tabs
        self.home_tab = ttk.Frame(self.nb); self.nb.add(self.home_tab, text="🏠 Home")
        self.live_tab = ttk.Frame(self.nb); self.nb.add(self.live_tab, text="📡 Live Bus Board")
        self.search_tab = ttk.Frame(self.nb); self.nb.add(self.search_tab, text="🔎 Search Buses")
        self.bookings_tab = ttk.Frame(self.nb); self.nb.add(self.bookings_tab, text="🎫 My Bookings")

        self.build_home(self.home_tab)
        self.build_live_board(self.live_tab)
        self.build_search(self.search_tab)
        self.build_bookings(self.bookings_tab)

    def logout(self):
        if messagebox.askyesno("Logout", "Logout now?"):
            self.current_user = None
            self.user_type = None
            for w in self.root.winfo_children():
                w.destroy()
            self.show_login()

    # ---------- HOME ----------
    def build_home(self, parent):
        parent.configure(bg="white")
        ttk.Label(parent, text="Welcome to Bus Ticketing System", font=("Helvetica", 20, "bold")).pack(pady=18)
        ttk.Label(parent, text="Quick actions:", font=("Helvetica", 14)).pack(pady=6)
        af = ttk.Frame(parent); af.pack(pady=12)
        ttk.Button(af, text="Open Live Bus Board", width=24, command=lambda: self.nb.select(self.live_tab)).grid(row=0, column=0, padx=8, pady=6)
        ttk.Button(af, text="Open Search Buses", width=24, command=lambda: self.nb.select(self.search_tab)).grid(row=0, column=1, padx=8, pady=6)
        ttk.Button(af, text="Open My Bookings", width=24, command=lambda: self.nb.select(self.bookings_tab)).grid(row=0, column=2, padx=8, pady=6)

        # quick stats
        stats = ttk.Frame(parent); stats.pack(pady=20)
        total_buses = self.safe_count("SELECT COUNT(*) FROM Bus")
        total_routes = self.safe_count("SELECT COUNT(*) FROM Route")
        my_bookings = self.safe_count("SELECT COUNT(*) FROM Bookings WHERE user_id=%s", (self.current_user['user_id'],))
        ttk.Label(stats, text=f"Total Buses: {total_buses}", font=("Helvetica", 12)).grid(row=0, column=0, padx=20)
        ttk.Label(stats, text=f"Total Routes: {total_routes}", font=("Helvetica", 12)).grid(row=0, column=1, padx=20)
        ttk.Label(stats, text=f"My Bookings: {my_bookings}", font=("Helvetica", 12)).grid(row=0, column=2, padx=20)

    def safe_count(self, sql, params=()):
        try:
            self.cursor.execute(sql, params)
            r = self.cursor.fetchone()
            return r[0] if r else 0
        except:
            return 0

    # ---------- LIVE BUS BOARD ----------
    def build_live_board(self, parent):
        ttk.Label(parent, text="Live Bus Board", font=("Helvetica", 16, "bold")).pack(pady=10)
        ttk.Button(parent, text="Refresh", command=self.load_live_board).pack(pady=6)
        self.live_tree = ttk.Treeview(parent, show="headings", height=18)
        self.live_tree.pack(fill="both", expand=True, padx=12, pady=12)
        cols = ["Schedule ID", "Bus ID", "Bus Name", "From", "To", "Departure", "Arrival", "Fare"]
        self.live_tree['columns'] = cols
        for c in cols:
            self.live_tree.heading(c, text=c); self.live_tree.column(c, width=130)
        self.load_live_board()

    def load_live_board(self):
        try:
            self.cursor.execute("""
                SELECT s.schedule_id, b.bus_id, b.bus_name, r.source, r.destination, s.departure_time, s.arrival_time, s.fare
                FROM Schedule s
                JOIN Bus b ON s.bus_id = b.bus_id
                JOIN Route r ON s.route_id = r.route_id
                ORDER BY s.departure_time ASC
            """)
            rows = self.cursor.fetchall()
            self.live_tree.delete(*self.live_tree.get_children())
            for r in rows:
                self.live_tree.insert("", "end", values=r)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load live board: {e}")

    # ---------- SEARCH BUSES ----------
    def build_search(self, parent):
        ttk.Label(parent, text="Search Buses", font=("Helvetica", 16, "bold")).pack(pady=10)
        sf = ttk.Frame(parent); sf.pack(pady=6, fill="x", padx=12)
        ttk.Label(sf, text="From:").grid(row=0, column=0, padx=6, pady=6)
        self.src_entry = ttk.Entry(sf, width=24); self.src_entry.grid(row=0, column=1, padx=6, pady=6)
        ttk.Label(sf, text="To:").grid(row=0, column=2, padx=6, pady=6)
        self.dst_entry = ttk.Entry(sf, width=24); self.dst_entry.grid(row=0, column=3, padx=6, pady=6)
        ttk.Button(sf, text="Search", command=self.search_buses).grid(row=0, column=4, padx=8)
        ttk.Button(sf, text="Show All", command=self.load_all_buses).grid(row=0, column=5, padx=8)
        ttk.Button(sf, text="Book Selected", command=self.book_selected_bus).grid(row=0, column=6, padx=8)

        self.search_tree = ttk.Treeview(parent, show="headings", height=16)
        self.search_tree.pack(fill="both", expand=True, padx=12, pady=12)
        cols = ["Bus ID", "Bus Name", "Type", "Seats", "From", "To", "Departure", "Arrival", "Fare"]
        self.search_tree['columns'] = cols
        for c in cols:
            self.search_tree.heading(c, text=c); self.search_tree.column(c, width=120)
        self.load_all_buses()

    def load_all_buses(self):
        try:
            self.cursor.execute("""
                SELECT b.bus_id, b.bus_name, b.bus_type, b.total_seats,
                       r.source, r.destination, s.departure_time, s.arrival_time, s.fare
                FROM Bus b
                JOIN Schedule s ON b.bus_id = s.bus_id
                JOIN Route r ON s.route_id = r.route_id
            """)
            rows = self.cursor.fetchall()
            self.search_tree.delete(*self.search_tree.get_children())
            for r in rows:
                self.search_tree.insert("", "end", values=r)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load buses: {e}")

    def search_buses(self):
        src = self.src_entry.get().strip()
        dst = self.dst_entry.get().strip()
        try:
            q = """
                SELECT b.bus_id, b.bus_name, b.bus_type, b.total_seats,
                       r.source, r.destination, s.departure_time, s.arrival_time, s.fare
                FROM Bus b
                JOIN Schedule s ON b.bus_id = s.bus_id
                JOIN Route r ON s.route_id = r.route_id
                WHERE r.source LIKE %s AND r.destination LIKE %s
            """
            self.cursor.execute(q, (f"%{src}%", f"%{dst}%"))
            rows = self.cursor.fetchall()
            self.search_tree.delete(*self.search_tree.get_children())
            for r in rows:
                self.search_tree.insert("", "end", values=r)
        except Exception as e:
            messagebox.showerror("Search Error", f"{e}")

    def book_selected_bus(self):
        sel = self.search_tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Select a bus to book")
            return
        vals = self.search_tree.item(sel[0])['values']
        # vals -> bus_id, bus_name, bus_type, total_seats, source, dest, departure, arrival, fare
        self.open_booking_dialog(vals)

    def open_booking_dialog(self, bus_vals):
        win = tk.Toplevel(self.root)
        win.title("Book Ticket")
        win.geometry("420x360")
        ttk.Label(win, text=f"Book: {bus_vals[1]}", font=("Helvetica", 14, "bold")).pack(pady=10)
        frm = ttk.Frame(win); frm.pack(padx=12, pady=6, fill="x")
        ttk.Label(frm, text="Route:").grid(row=0, column=0, sticky="w", pady=6)
        ttk.Label(frm, text=f"{bus_vals[4]} to {bus_vals[5]}").grid(row=0, column=1, sticky="w", pady=6)
        ttk.Label(frm, text="Departure:").grid(row=1, column=0, sticky="w", pady=6)
        ttk.Label(frm, text=bus_vals[6]).grid(row=1, column=1, sticky="w", pady=6)
        ttk.Label(frm, text="Fare:").grid(row=2, column=0, sticky="w", pady=6)
        ttk.Label(frm, text=f"₹{bus_vals[8]}").grid(row=2, column=1, sticky="w", pady=6)
        ttk.Label(frm, text="Seat #:").grid(row=3, column=0, sticky="w", pady=6)
        seat_ent = ttk.Entry(frm); seat_ent.grid(row=3, column=1, sticky="w", pady=6); seat_ent.insert(0, "1")

        def confirm():
            seat = seat_ent.get().strip()
            if not seat.isdigit():
                messagebox.showerror("Input", "Seat must be a number")
                return
            try:
                self.create_bookings_table()
                schedule_id = self.get_schedule_id(bus_vals[0], bus_vals[6])
                booking_id = self.get_next_id("Bookings", "booking_id")
                data = (booking_id, self.current_user['user_id'], bus_vals[0], schedule_id or 0, int(seat), datetime.now().strftime("%Y-%m-%d %H:%M:%S"), bus_vals[8], "Confirmed")
                self.cursor.execute("""
                    INSERT INTO Bookings (booking_id, user_id, bus_id, schedule_id, seat_number, booking_date, total_fare, status)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
                """, data)
                self.conn.commit()
                messagebox.showinfo("Booked", f"Booking ID {booking_id}\nSeat {seat}\nFare ₹{bus_vals[8]}")
                win.destroy()
                self.load_my_bookings()
            except Exception as e:
                messagebox.showerror("Booking Error", f"{e}")

        ttk.Button(win, text="Confirm Booking", command=confirm).pack(pady=12)

    def get_schedule_id(self, bus_id, departure_time):
        try:
            self.cursor.execute("SELECT schedule_id FROM Schedule WHERE bus_id=%s AND departure_time=%s", (bus_id, departure_time))
            r = self.cursor.fetchone()
            return r[0] if r else None
        except:
            return None

    def create_bookings_table(self):
        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS Bookings (
                    booking_id INT PRIMARY KEY,
                    user_id INT,
                    bus_id INT,
                    schedule_id INT,
                    seat_number INT,
                    booking_date DATETIME,
                    total_fare DECIMAL(10,2),
                    status VARCHAR(30)
                )
            """)
            self.conn.commit()
        except Exception as e:
            print("Could not create Bookings table:", e)

    def get_next_id(self, table, id_col):
        try:
            self.cursor.execute(f"SELECT MAX({id_col}) FROM {table}")
            m = self.cursor.fetchone()[0]
            return (m or 0) + 1
        except:
            return 1

    # ---------- MY BOOKINGS ----------
    def build_bookings(self, parent):
        ttk.Label(parent, text="My Bookings", font=("Helvetica", 16, "bold")).pack(pady=10)
        ttk.Button(parent, text="Refresh", command=self.load_my_bookings).pack(pady=6)
        self.my_tree = ttk.Treeview(parent, show="headings", height=18)
        self.my_tree.pack(fill="both", expand=True, padx=12, pady=12)
        cols = ["Booking ID", "Bus ID", "Bus Name", "From", "To", "Departure", "Arrival", "Seat", "Booking Date", "Fare", "Status"]
        self.my_tree['columns'] = cols
        for c in cols:
            self.my_tree.heading(c, text=c); self.my_tree.column(c, width=110)
        self.load_my_bookings()
        self.my_tree.bind("<Double-1>", self.show_booking_details)

    def load_my_bookings(self):
        try:
            q = """
                SELECT b.booking_id, b.bus_id, bs.bus_name, r.source, r.destination,
                       s.departure_time, s.arrival_time, b.seat_number, b.booking_date, b.total_fare, b.status
                FROM Bookings b
                LEFT JOIN Bus bs ON b.bus_id = bs.bus_id
                LEFT JOIN Schedule s ON b.schedule_id = s.schedule_id
                LEFT JOIN Route r ON s.route_id = r.route_id
                WHERE b.user_id = %s
                ORDER BY b.booking_date DESC
            """
            self.cursor.execute(q, (self.current_user['user_id'],))
            rows = self.cursor.fetchall()
            self.my_tree.delete(*self.my_tree.get_children())
            for r in rows:
                self.my_tree.insert("", "end", values=r)
        except Exception as e:
            self.my_tree.delete(*self.my_tree.get_children())

    def show_booking_details(self, event):
        sel = self.my_tree.selection()
        if not sel: return
        v = self.my_tree.item(sel[0])['values']
        w = tk.Toplevel(self.root); w.title("Ticket"); w.geometry("460x440")
        ttk.Label(w, text="BUS TICKET", font=("Helvetica", 16, "bold")).pack(pady=8)
        frm = ttk.Frame(w); frm.pack(padx=12, pady=6, fill="x")
        labels = [
            ("Booking ID", v[0]), ("Passenger", self.current_user['name']), ("Bus", f"{v[2]} (ID:{v[1]})"),
            ("Route", f"{v[3]} → {v[4]}"), ("Departure", v[5]), ("Arrival", v[6]),
            ("Seat", v[7]), ("Booked On", v[8]), ("Fare", f"₹{v[9]}"), ("Status", v[10])
        ]
        for i, (lab, val) in enumerate(labels):
            ttk.Label(frm, text=f"{lab}: ", font=("Helvetica", 10, "bold")).grid(row=i, column=0, sticky="w", pady=6, padx=6)
            ttk.Label(frm, text=str(val)).grid(row=i, column=1, sticky="w", pady=6, padx=6)
        ttk.Button(w, text="Close", command=w.destroy).pack(pady=10)

    # ---------- PROFILE ----------
    def open_profile(self):
        w = tk.Toplevel(self.root)
        w.title("Profile")
        w.geometry("460x380")
        w.transient(self.root); w.grab_set()
        ttk.Label(w, text="Your Profile", font=("Helvetica", 14, "bold")).pack(pady=10)
        frm = ttk.Frame(w); frm.pack(padx=12, pady=6, fill="x")
        try:
            self.cursor.execute("SELECT user_id, name, email, phone, user_type FROM Users WHERE user_id=%s", (self.current_user['user_id'],))
            row = self.cursor.fetchone()
        except Exception:
            row = None

        fields = [("User ID", "user_id"), ("Name", "name"), ("Email", "email"), ("Phone", "phone"), ("User Type", "user_type")]
        entries = {}
        for i, (label, key) in enumerate(fields):
            ttk.Label(frm, text=label+":").grid(row=i, column=0, sticky="w", pady=6)
            ent = ttk.Entry(frm, width=36); ent.grid(row=i, column=1, pady=6)
            entries[key] = ent
            if row:
                ent.insert(0, row[i])
        entries["user_id"].config(state="readonly"); entries["user_type"].config(state="readonly")

        def save():
            name = entries["name"].get().strip(); email = entries["email"].get().strip(); phone = entries["phone"].get().strip()
            try:
                self.cursor.execute("UPDATE Users SET name=%s, email=%s, phone=%s WHERE user_id=%s", (name, email, phone, self.current_user['user_id']))
                self.conn.commit()
                messagebox.showinfo("Saved", "Profile updated")
                self.current_user['name'] = name
                w.destroy()
                self.build_main_ui()
            except Exception as e:
                messagebox.showerror("Error", f"Could not save profile: {e}")

        ttk.Button(w, text="Save Changes", command=save).pack(pady=12)

# ---------- RUN ----------
if __name__ == "__main__":
    BusTicketingApp()
