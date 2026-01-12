import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def create_graph_page(self):

    """GRAPH PAGE FOR TRACKING BMI HISTORY"""
    page = tk.Frame(self.container, bg="black")
    self.pages["GraphTracker"] = page
    page.place(relwidth=1, relheight=1)

        # Background
    bg = tk.Label(page, image=self.bg_photo)
    bg.place(relwidth=1, relheight=1)
    bg.lower()

        # Black overlay
    graph_container = tk.Frame(page, bg="black")
    graph_container.place(relwidth=1, relheight=1)

        # Title
    title = tk.Label(graph_container, text="BMI GRAPH TRACKER",
                         font=("Arial Black", 30), fg="white", bg="black")
    title.pack(pady=10)

        # User info display
    self.graph_user_info = tk.Label(
            graph_container,
            text="No user logged in",
            font=("Arial", 16),
            fg="lightgray",
            bg="black"
        )
    self.graph_user_info.pack(pady=5)

        # --- LOGIN SECTION (GRAPH PAGE ONLY) ---
    login_frame = tk.Frame(graph_container, bg="black")
    login_frame.pack(pady=10)

    tk.Label(login_frame, text="Name:",
                fg="white", bg="black", font=("Arial", 14)).grid(row=0, column=0, padx=5)
    self.graph_name_entry = tk.Entry(login_frame, font=("Arial", 14), width=30)
    self.graph_name_entry.grid(row=0, column=1, padx=5)

    tk.Label(login_frame, text="Age:",
                fg="white", bg="black", font=("Arial", 14)).grid(row=0, column=2, padx=5)
    self.graph_age_entry = tk.Entry(login_frame, font=("Arial", 14), width=6)
    self.graph_age_entry.grid(row=0, column=3, padx=5)

    tk.Button(
            login_frame,
            text="Login",
            font=("Arial", 13, "bold"),
            bg="#3498db",
            fg="white",
            command=self.graph_login_user
        ).grid(row=0, column=4, padx=10)


        # Input section
    input_frame = tk.Frame(graph_container, bg="black")
    input_frame.pack(pady=10)

        # BMI Display
    display_frame = tk.Frame(graph_container, bg="black")
    display_frame.pack(pady=15)

        # MAIN CONTAINER USING GRID for better control
    main_content = tk.Frame(graph_container, bg="black")
    main_content.pack(fill="both", expand=True, padx=50, pady=10)
        
        # Configure grid weights
    main_content.grid_rowconfigure(0, weight=3)  
    main_content.grid_rowconfigure(1, weight=1)  
    main_content.grid_columnconfigure(0, weight=1)
        
        # Graph frame 
    graph_frame = tk.Frame(main_content, bg="black", relief=tk.RAISED, bd=2)
    graph_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
    self.fig = plt.Figure(figsize=(11, 3), dpi=100)
    self.ax = self.fig.add_subplot(111)
    self.fig.subplots_adjust(bottom=0.35)

        
    self.canvas = FigureCanvasTkAgg(self.fig, master=graph_frame)
    self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=5)

        # Buttons frame 
    button_frame = tk.Frame(main_content, bg="black")
    button_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=(20, 10))
        
        # Center the buttons
    button_inner_frame = tk.Frame(button_frame, bg="black")
    button_inner_frame.pack(expand=True)
        

    self.graph_clear_btn = tk.Button(button_inner_frame, text="Clear Graph",
            command=self.clear_graph,
            font=("Arial", 15, "bold"),
            bg="#e74c3c", fg="white", width=12, height=2)
    self.graph_clear_btn.grid(row=0, column=1, padx=10, pady=10)

    self.graph_refresh_btn = tk.Button(button_inner_frame, text="Refresh",
            command=self.refresh_graph,
            font=("Arial", 15, "bold"),
            bg="#8dc833", fg="white", width=12, height=2)
    self.graph_refresh_btn.grid(row=0, column=2, padx=10, pady=10)

        #back button
    tk.Button(button_inner_frame, text="← Back to Main",
                  command=lambda: self.show_page("MainPage"),
                  font=("Arial", 15, "bold"),
                  bg="gray", fg="white", width=12, height=2).grid(row=0, column=3, padx=10, pady=10)

    self.bmi_history = []
    self.load_bmi_history()
    self.draw_bmi_graph()

def load_bmi_history(self):
    if not self.current_user:
            self.bmi_history = []
            return


    try:
        self.cursor.execute(
                """
                SELECT bmi_value, date_recorded
                FROM bmi_history
                WHERE user_name = %s
                ORDER BY date_recorded ASC
                """,
                (self.current_user,)
            )

        rows = self.cursor.fetchall()

            # store BMI + timestamp
        self.bmi_history = [
                (float(bmi), dt.strftime("%b %d, %Y %I:%M %p"))
                for bmi, dt in rows
            ]

    except Exception as e:
            print("Load error:", e)
            self.bmi_history = []


def draw_bmi_graph(self):
        self.ax.clear()

        if not self.bmi_history:
            self.ax.text(
                0.5, 0.5,
                "No BMI records yet",
                fontsize=18,
                ha="center",
                va="center",
                color="gray"
            )
            self.ax.set_xticks([])
            self.ax.set_yticks([])
            self.canvas.draw()
            return

        bmi_values = [item[0] for item in self.bmi_history]
        timestamps = [item[1] for item in self.bmi_history]

        bars = self.ax.bar(range(len(bmi_values)), bmi_values)

        self.ax.set_xticks(range(len(timestamps)))
        self.ax.set_xticklabels(timestamps, rotation=45, ha="right", fontsize=9)

        self.ax.set_ylabel("BMI Value")

        for bar, bmi in zip(bars, bmi_values):
            self.ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height()/2,
                f"{bmi:.1f}",
                ha="center",
                va="center",
                color="white",
                fontsize=12,
                fontweight="bold"
            )

        self.canvas.draw()

    # PASTE EXACT

def clear_graph(self):
        """Clear graph data for current user"""
        if not self.current_user:
            messagebox.showinfo("No User", "No user logged in to clear data.")
            return
            
        if messagebox.askyesno("Confirm Clear", 
                              f"Are you sure you want to clear ALL BMI data for {self.current_user}?"):
            self.bmi_history.clear()

            if self.cursor and self.current_user:
                try:
                    self.cursor.execute(
                        "DELETE FROM bmi_history WHERE user_name = %s",
                        (self.current_user,)
                    )
                    self.db.commit()
                    print(f" All BMI data cleared for {self.current_user}")
                except Exception as e:
                    print(f" Database clear error: {e}")

            self.draw_bmi_graph()
            self.graph_user_info.config(text=f"User: {self.current_user} | Age: {self.user_age} | BMI Records: 0")


def refresh_graph(self):
        """Reload from database and redraw graph"""
        self.load_bmi_history()
        self.draw_bmi_graph()
        
        if self.current_user:
            self.graph_user_info.config(
                text=f"User: {self.current_user} | Age: {self.user_age} | BMI Records: {len(self.bmi_history)}"
            )
        else:
            self.graph_user_info.config(text="No user logged in")
            
        print(" Graph refreshed from database")

def graph_login_user(self):
        """Login user from Graph page only"""
        name = self.graph_name_entry.get().strip()
        age = self.graph_age_entry.get().strip()

        if not name or not age:
            messagebox.showinfo("Login Error", "Please enter Name and Age.")
            return

        try:
            age = int(age)
        except:
            messagebox.showinfo("Invalid Age", "Age must be a number.")
            return

        self.current_user = name
        self.user_age = age

        self.graph_user_info.config(
            text=f"User: {name} | Age: {age} | BMI Records: Loading..."
        )

        self.load_bmi_history()
        self.draw_bmi_graph()

        self.graph_user_info.config(
            text=f"User: {name} | Age: {age} | BMI Records: {len(self.bmi_history)}"
        )

        messagebox.showinfo("Login Successful", f"Welcome back, {name}!")
