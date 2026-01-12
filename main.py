import tkinter as tk
from PIL import Image, ImageTk
from tkinter import font
from database import setup_database
from BMI_calculator import create_bmi_page, calculate_bmi, save_bmi_and_add_to_graph
from Progress_tracker import (
    create_graph_page,
    load_bmi_history,
    draw_bmi_graph,
    clear_graph,
    refresh_graph,
    graph_login_user
)
from Classification_healthTips import create_BMIclassification_HealthTips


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

        # DATABASE (same logic)
        self.setup_database()

        # CREATE ALL PAGES
        self.create_main_page()          # FRONT PAGE
        create_bmi_page(self)
        create_graph_page(self)
        create_BMIclassification_HealthTips(self)

        
        self.show_page("MainPage")

    
    setup_database = setup_database
    calculate_bmi = calculate_bmi
    save_bmi_and_add_to_graph = save_bmi_and_add_to_graph

    load_bmi_history = load_bmi_history
    draw_bmi_graph = draw_bmi_graph
    clear_graph = clear_graph
    refresh_graph = refresh_graph
    graph_login_user = graph_login_user

    # ===== FRONT PAGE UI (PASTE YOUR ORIGINAL CODE HERE) =====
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


    def show_page(self, name):
        self.pages[name].tkraise()
    # Graph will refresh ONLY when user presses Refresh button


if __name__ == "__main__":
    root = tk.Tk()
    app = FitPathApp(root)
    root.mainloop()
