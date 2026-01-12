import tkinter as tk
from tkinter import ttk

def create_BMIclassification_HealthTips(self):
        page = tk.Frame(self.container, bg="black")
        self.pages["BMI Classification / Health Tips"] = page
        page.place(relwidth=1, relheight=1)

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

        #  Title 
        tk.Label(
            content,
            text="BMI Classification & Health Tips",
            fg="#00e6e6",
            bg="black",
            font=("Times New Roman", 40, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=30)

        #  Info Block Helper 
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

        #  Left Column 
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

        # Right Column 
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

        # Back Button 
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
