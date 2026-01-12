import tkinter as tk
from tkinter import font, messagebox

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

        tk.Button(
             center, 
             text="Calculate BMI", 
             bg="green", 
             fg="white", 
             font=("Times New Roman", 20, "bold"),
          command=self.calculate_bmi).pack(pady=15)

        tk.Button(center, 
                  text="Save Result", 
                  bg="blue", 
                  fg="white", 
                  font=("Times New Roman", 20, "bold"),
          command=self.save_bmi_and_add_to_graph).pack(pady=10)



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


    # PASTE create_bmi_page EXACTLY

def calculate_bmi(self):
    
        try:
            w = float(self.weight_entry.get())
            h = float(self.height_entry.get())
            self.last_bmi = w / (h ** 2)
            self.bmi_label.config(text=f"{self.last_bmi:.2f} kg/m²")
        except:
            self.bmi_label.config(text="Invalid input")

    
            messagebox.showerror("Database Error", f"Could not save to database:\n{str(e)}")
    # PASTE calculate_bmi EXACTLY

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
            
            messagebox.showinfo(
                "Saved Successfully",
                f"BMI {self.last_bmi:.2f} saved for {name} (Age {age})\n\n"
                f" Automatically added to your graph!\n\n"
                f"Click 'Progress Tracker' to view your BMI history."
            )
            
        except Exception as e:
            print(f"❌ Database save error: {e}")
            messagebox.showerror("Database Error", f"Could not save to database:\n{str(e)}")

