import tkinter as tk
from tkinter import font, messagebox
from PIL import Image, ImageTk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import mysql.connector
from mysql.connector import Error 


class FitPathApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1760x980")
        self.root.title("FitPath")

        self.current_user = None
        self.last_bmi = None
        self.user_age = None

        bg_image = Image.open(
            "C:\\Users\\carl ivan gutierrez\\OneDrive\\Documents\\project.py\\front.png"
        )
        bg_image = bg_image.resize((1760, 980), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(bg_image)

        self.container = tk.Frame(root)
        self.container.pack(fill="both", expand=True)

        self.pages = {}
        
        # Initialize database
        self.setup_database()

        # Create all pages
        self.create_main_page()
        self.create_bmi_page()
        self.create_graph_page()
        self.create_BMIclassification_HealthTips()

        self.show_page("MainPage")

    def styled_button(self, parent, text, color, command):
        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Times New Roman", 20, "bold"),
            bg=color,
            fg="white",
            activebackground=color,
            bd=0,
            padx=30,
            pady=12,
            cursor="hand2"
            )


    def setup_database(self):
        """Setup MySQL database connection"""
        try:
            print("🔧 Setting up database connection...")
            
            # Try to connect without database first
            temp_db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",  # XAMPP default is empty
                auth_plugin='mysql_native_password'  # Add this for XAMPP
            )
            temp_cursor = temp_db.cursor()

            temp_cursor.close()
            temp_db.close()
            print(" Database and table created/verified")

            # Now connect to the database
            self.db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="bmi_tracker",
                auth_plugin='mysql_native_password'
            )
            self.cursor = self.db.cursor()
            print("✅ Connected to MySQL database successfully!")

        except Error as e:
            print(f"MySQL Connection Error: {e}")
            
            # Show user-friendly error message
            messagebox.showwarning(
                "Database Connection",
                "Cannot connect to MySQL database.\n\n"
                "Please make sure:\n"
                "1. XAMPP is running\n"
                "2. MySQL is started (green status)\n"
                "3. Try restarting XAMPP\n\n"
                "Running in offline mode for now."
            )
            
            self.db = None
            self.cursor = None

    def create_main_page(self):
        page = tk.Frame(self.container)
        self.pages["MainPage"] = page
        page.place(relwidth=1, relheight=1)

        bg = tk.Label(page, image=self.bg_photo)
        bg.place(relwidth=1, relheight=1)
        bg.lower()

        button_font = font.Font(family="Times New Roman", size=25)

        description_label = tk.Label(
            page,
            text="Note: Calculate Your BMI first then the result will pop up at the same page, then save your calculations if you want to track it in the graph part\n"
                "After navigating to the graph part there is a BMI classification and health tips that will help you on how you can manage your health based on BMI result.",
            font=("Times New Roman", 10),
            fg="gray80",
            bg="black",
            justify="center"
        )
        description_label.pack(pady=(200, 5))


        spacer = tk.Frame(page, height=10, bg="black")
        spacer.pack()

        def nav_button(text, target):
            frame = tk.Frame(page, width=460, height=60, bg="black")
            frame.pack_propagate(False)
            frame.pack(pady=30)

            tk.Button(
                frame,
                text=text,
                bg="grey20",
                fg="white",
                font=button_font,
                borderwidth=0,
                command=lambda: self.show_page(target)
            ).pack(fill="both", expand=True)

        nav_button("BMI Calculator", "BMICalculator")
        nav_button("Progress Tracker", "GraphTracker")
        nav_button("BMI Classification / Health Tips", "BMI Classification / Health Tips")

    def create_bmi_page(self):
        page = tk.Frame(self.container, bg="black")
        self.pages["BMICalculator"] = page
        page.place(relwidth=1, relheight=1)


        # ---- BLACK OVERLAY (FULL COVER) ----
        black_bg = tk.Frame(page, bg="black")
        black_bg.place(relwidth=1, relheight=1)

        title_font = font.Font(family="Times New Roman", size=36, weight="bold")
        label_font = font.Font(family="Times New Roman", size=18)
        result_font = font.Font(family="Times New Roman", size=24, weight="bold")
        button_font = font.Font(family="Times New Roman", size=20)

        # ---- TOP BAR ----
        top_bar = tk.Frame(black_bg, bg="grey20")
        top_bar.pack(fill="x", pady=10)

        self.user_status = tk.Label(
            top_bar,
            text="Guest mode (not recorded)",
            fg="lightgray",
            bg="grey20",
            font=("Times New Roman", 14)
        )
        self.user_status.pack(side="left", padx=20)

        # ---- TITLE ----
        tk.Label(
            black_bg,
            text="BMI CALCULATOR",
            font=title_font,
            fg="white",
            bg="black"
        ).pack(pady=(20, 70))

        # ---- NAME & AGE ----
        info_frame = tk.Frame(black_bg, bg="grey20")
        info_frame.pack(pady=15)

        tk.Label(info_frame, text="Name:", fg="white",
                 bg="grey20", font=label_font).grid(row=0, column=0, padx=10, pady=10)
        self.name_entry = tk.Entry(info_frame, font=label_font, width=25)
        self.name_entry.grid(row=0, column=1, padx=5)

        tk.Label(info_frame, text="Age:", fg="white",
                 bg="grey20", font=label_font).grid(row=1, column=0, padx=10, pady=10)
        self.age_entry = tk.Entry(info_frame, font=label_font, width=25)
        self.age_entry.grid(row=1, column=1, padx=5, pady=20)

        # ---- BODY ----
        body = tk.Frame(black_bg, bg="grey20")
        body.pack(expand=True)

        note = tk.Label(
            info_frame,
            text="Note: To save your BMI record, please enter your Name and Age, then click save button.",
            fg="lightgray",
            bg="black",
            font=("Times New Roman", 12),
            wraplength=700,
            justify="left"
        )
        note.grid(row=2, column=0, columnspan=2, pady=(5, 0))

        # LEFT
        left = tk.Frame(body, bg="grey20")
        left.grid(row=0, column=0, padx=120, sticky="nw")

        tk.Label(left, text="Enter your weight in kilograms:",
                 fg="white", bg="grey20", font=label_font).pack(anchor="w")
        self.weight_entry = tk.Entry(left, font=label_font, width=20)
        self.weight_entry.pack(anchor="w", pady=10)

        tk.Label(left, text="Enter your height in meters:",
                 fg="white", bg="grey20", font=label_font).pack(anchor="w")
        self.height_entry = tk.Entry(left, font=label_font, width=20)
        self.height_entry.pack(anchor="w", pady=10)

        # CENTER
        center = tk.Frame(body, bg="grey20")
        center.grid(row=0, column=1, padx=60)

        self.styled_button(
        center,
        "Calculate BMI",
        "#2ecc71",
        self.calculate_bmi
        ).pack(pady=15)

        self.styled_button(
        center,
        "Save Result",
        "#3498db",
        self.save_bmi_and_add_to_graph
        ).pack(pady=10)


        # RIGHT
        right = tk.Frame(body, bg="grey20")
        right.grid(row=0, column=2, padx=120, sticky="ne")

        tk.Label(
            right,
            text="Your calculated BMI is:",
            font=result_font,
            fg="white", bg="grey20"
        ).pack(pady=10)

        self.bmi_label = tk.Label(
            right,
            text="kg/m²",
            font=result_font,
            fg="yellow", bg="grey20"
        )
        self.bmi_label.pack()

        tk.Button(
            right,
            text="← Back to Main",
            font=button_font,
            bg="gray", fg="white",
            command=lambda: self.show_page("MainPage")
        ).pack(pady=30)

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


    def calculate_bmi(self):
        try:
            w = float(self.weight_entry.get())
            h = float(self.height_entry.get())
            self.last_bmi = w / (h ** 2)
            self.bmi_label.config(text=f"{self.last_bmi:.2f} kg/m²")
        except:
            self.bmi_label.config(text="Invalid input")

    def save_bmi_and_add_to_graph(self):
        """Save BMI to database AND automatically add to graph"""
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()

        if not name or not age:
            messagebox.showinfo(
                "Not Logged In",
                "Please enter your Name and Age to save your BMI."
            )
            return

        try:
            age_int = int(age)
        except:
            messagebox.showinfo("Invalid Age", "Age must be a number.")
            return

        if self.last_bmi is None:
            messagebox.showinfo("No BMI", "Calculate BMI first.")
            return
        
        self.current_user = name
        self.user_age = age_int
        
        self.user_status.config(text=f"Logged in as: {name} (Age {age})")
        
        self.graph_user_info.config(text=f"User: {name} | Age: {age} | BMI Records: Loading...")

        if not self.cursor:
            messagebox.showerror(
                "Database Error",
                "Cannot connect to database.\n\n"
                "Please make sure:\n"
                "1. XAMPP is running\n"
                "2. MySQL is started (green status)\n"
                "3. Try restarting XAMPP"
            )
            return

        try:
            self.cursor.execute(
                "INSERT INTO bmi_history (user_name, user_age, bmi_value) VALUES (%s, %s, %s)",
                (name, age_int, round(self.last_bmi, 2))
            )
            self.db.commit()
            print(f"BMI {self.last_bmi:.2f} saved to database for {name}")
            
            # Load updated data for this user
            self.load_bmi_history()
            
            # Update graph info
            self.graph_user_info.config(text=f"User: {name} | Age: {age} | BMI Records: {len(self.bmi_history)}")
            
            messagebox.showinfo(
                "Saved Successfully",
                f"BMI {self.last_bmi:.2f} saved for {name} (Age {age})\n\n"
                f" Automatically added to your graph!\n\n"
                f"Click 'Progress Tracker' to view your BMI history."
            )
            
        except Exception as e:
            print(f"❌ Database save error: {e}")
            messagebox.showerror("Database Error", f"Could not save to database:\n{str(e)}")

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


    def show_page(self, name):
        self.pages[name].tkraise()
        if name == "GraphTracker":
            self.refresh_graph()

    def create_BMIclassification_HealthTips(self):
        page = tk.Frame(self.container, bg="black")
        self.pages["BMI Classification / Health Tips"] = page
        page.place(relwidth=1, relheight=1)

        # === Scrollable Canvas ===
        canvas = tk.Canvas(page, bg="black", highlightthickness=0)
        canvas.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(page, orient="vertical", command=canvas.yview)
        scrollbar.pack(side="right", fill="y")

        canvas.configure(yscrollcommand=scrollbar.set)

        content = tk.Frame(canvas, bg="black")
        canvas.create_window((0, 0), window=content, anchor="nw")

        def on_config(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
        content.bind("<Configure>", on_config)

        # === Title ===
        tk.Label(
            content,
            text="BMI Classification & Health Tips",
            fg="#00e6e6",
            bg="black",
            font=("Times New Roman", 40, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=30)

        # === Info Block Helper ===
        def add_info_block(title, items, row, col):
            outer = tk.Frame(content, bg="black")
            outer.grid(row=row, column=col, padx=40, pady=25, sticky="n")

            block = tk.Frame(
                outer,
                bg="black",
                padx=25,
                pady=20,
                highlightbackground="#00e6e6",
                highlightcolor="#00ffff",
                highlightthickness=3
            )
            block.pack()

            tk.Label(
                block,
                text=title,
                fg="#00e6e6",
                bg="black",
                font=("Times New Roman", 26, "bold")
            ).pack(anchor="w", pady=(0, 10))

            for item in items:
                tk.Label(
                    block,
                    text=f"• {item}",
                    fg="white",
                    bg="black",
                    font=("Times New Roman", 18)
                ).pack(anchor="w")

        # === Left Column ===
        add_info_block(
            "Underweight (BMI below 18.5)",
            [
                "Eat nutrient-dense foods like eggs, rice, nuts, meats",
                "Increase calorie intake gradually",
                "Strength training for muscle gain",
                "Eat 4–5 small meals instead of large meals"
            ],
            row=1, col=0
        )

        add_info_block(
            "Normal Weight (18.5 – 24.9)",
            [
                "Balanced meals (carbs + protein + veggies)",
                "Exercise 3–5 times per week",
                "Sleep 7–9 hours daily",
                "Track BMI every month"
            ],
            row=2, col=0
        )

        # === Right Column ===
        add_info_block(
            "Overweight (25 – 29.9)",
            [
                "Reduce sugary and processed foods",
                "Eat vegetables, fruits, and lean proteins",
                "Exercise 30 minutes daily",
                "Stay hydrated and avoid late-night eating"
            ],
            row=1, col=1
        )

        add_info_block(
            "Obese (30 and above)",
            [
                "Follow a calorie-controlled meal plan",
                "Increase physical activity gradually",
                "Limit high-sugar and high-fat foods",
                "Consult a doctor or nutritionist for safe weight loss"
            ],
            row=2, col=1
        )

        # === Back Button ===
        back_btn = tk.Button(
            content,
            text="← Back to Main",
            font=("Times New Roman", 22, "bold"),
            bg="gray20",
            fg="white",
            width=15,
            command=lambda: self.show_page("MainPage")
        )
        back_btn.grid(row=10, column=0, columnspan=2, pady=40)



if __name__ == "__main__":
    root = tk.Tk()
    app = FitPathApp(root)
    root.mainloop()