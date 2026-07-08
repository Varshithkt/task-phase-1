import tkinter as tk
from tkinter import messagebox


class TCUSimulator:

    def __init__(self, root):

        self.root = root
        self.root.title("Sai Varshith")
        self.root.geometry("610x600")

        self.current_gear = "P"
        self.speed = 0

        self.allowed = {
            "P": ["R"],
            "R": ["P", "N"],
            "N": ["R", "D"], #state transition 
            "D": ["N"]
        }

        title = tk.Label(
            root,
            text="TRANSMISSION CONTROL UNIT",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=10) #vertical padding(horizontal padding is padx)

        # Current Gear
        self.gear_label = tk.Label(
            root,
            text=f"Current Gear : {self.current_gear}",
            font=("Arial", 18)
        )
        self.gear_label.pack() #pack:-This is the geometry manager. It tells Tkinter to actually display the widget in the window. 

        # Main Frame
        main_frame = tk.Frame(root)
        main_frame.pack(pady=10) #this for main part padding

        # Gear box outter box settings
        self.canvas = tk.Canvas(
            main_frame,#sub part of main frame
            width=200,
            height=350,
            bg="white"
        )
        self.canvas.grid(row=0, column=0, padx=10)#gap betwwen the gear box and the right panel

        self.positions = {
            "P": 50,  #y values for the gear positions in the canvas
            "R": 120,
            "N": 190,
            "D": 260
        }

        self.draw_selector() #canvas doesn’t update itself automatically, so we need to call this method to draw the initial state of the gear selector.

        # Right Panel
        right_panel = tk.Frame(main_frame)
        right_panel.grid(row=0, column=1)

        tk.Label(
            right_panel,
            text="Enter Speed (km/h)",
            font=("Arial", 14)
        ).pack()

        self.speed_entry = tk.Entry(
            right_panel,
            font=("Arial", 14),
            width=10
        )
        self.speed_entry.pack(pady=5)

        # Bind Enter key to set speed
        self.speed_entry.bind("<Return>", lambda event: self.set_speed()) #"<Return>" => entey key 

        tk.Button(
            right_panel,
            text="Set Speed",
            font=("Arial", 14),
            width=15,
            command=self.set_speed
        ).pack(pady=10)

        tk.Label(
            right_panel,
            text="Shift History",
            font=("Arial", 14, "bold")
        ).pack()

        self.history = tk.Listbox(
            right_panel,
            width=25,
            height=10
        )
        self.history.pack() # this function help to display the listbox in the right panel

        # Speed Label
        self.speed_label = tk.Label(
            root,
            text=f"Speed : {self.speed} km/h",
    
            font=("Arial", 14)
        )
        self.speed_label.pack()

        self.status_label = tk.Label(
            root,
            text="Vehicle Parked",
            fg="blue",
            font=("Arial", 14)
        )
        self.status_label.pack(pady=15)

    def draw_selector(self):

        self.canvas.delete("all")

        self.canvas.create_line(
            100,
            50, #from x(100,50) to x(100,260) draw a line for the gear selector
            100,
            260,
            width=5
        )

        colors = {
            "P": "red",
            "R": "orange",
            "N": "gold",
            "D": "green"
        }

        for gear, y in self.positions.items():

            self.canvas.create_oval( #for circles in the gear box 
                75,
                y - 20,
                125, #y vales are entered fro above function 
                y + 20,
                fill=colors[gear]
            )

            self.canvas.create_text(
                100,
                y,#the y values are mentiod above .
                text=gear,
                font=("Arial", 14, "bold")
            )

        knob_y = self.positions[self.current_gear]

        self.knob = self.canvas.create_rectangle(
            140,
            knob_y - 15,
            170,
            knob_y + 15,
            fill="blue"
        )

        self.canvas.tag_bind(
            self.knob,
            "<Button-1>",
            lambda e: None
        )

        self.canvas.bind(
            "<Button-1>",
            self.select_gear
        )

    def select_gear(self, event):

        selected = None

        for gear, y in self.positions.items():

            if y - 20 <= event.y <= y + 20:
                selected = gear
                break

        if selected is None:
            return

        if selected == self.current_gear:
            return

        if selected == "P" and self.speed > 5:
            messagebox.showerror(
                "Error",
                "Cannot shift to P above 5 km/h"
            )
            return

        if selected not in self.allowed[self.current_gear]:
            messagebox.showerror(
                "Error",
                f"Invalid Shift {self.current_gear} → {selected}"
            )
            return

        old = self.current_gear
        self.current_gear = selected

        self.gear_label.config(
            text=f"Current Gear : {self.current_gear}"
        )

        self.history.insert(
            tk.END,
            f"{old} → {selected}"
        )

        self.draw_selector()

        self.update_status()

    def set_speed(self):

        try:
            entered_speed = int(self.speed_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")
            return

        # Allow speed entry in ALL gears (including P and N) for practice
        self.speed = max(0, entered_speed)

        self.speed_label.config(
            text=f"Speed : {self.speed} km/h"
        )

        self.update_status()

    def update_status(self):

        if self.current_gear == "P":
            status = "Vehicle Parked"

        elif self.current_gear == "R":
            status = "Reversing"

        elif self.current_gear == "N":
            status = "Neutral"

        else:
            status = "Moving Forward"

        self.status_label.config(text=status)


root = tk.Tk()
app = TCUSimulator(root) #Creates your simulator inside the window
root.mainloop()
