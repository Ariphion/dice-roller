import os
import tkinter as tk

from PIL import Image, ImageTk

from dice_logic import get_dice_sum, get_dice_variant, get_frame_duration_ms, roll_die

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")
TOTAL_FRAMES = 12


class DiceRollerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Dice Roller")
        self.root.geometry("600x400")
        self.root.resizable(False, False)

        self.speed = tk.IntVar(value=1)

        # Load rotating frames
        self.rot1 = self._load_image("rotating (1).png")
        self.rot2 = self._load_image("rotating (2).png")
        self.rot3 = self._load_image("rotating (3).png")
        self.rot4 = self._load_image("rotating (4).png")
        self.frames1 = [self.rot1, self.rot2, self.rot3, self.rot4]
        self.frames2 = [self.rot3, self.rot2, self.rot1, self.rot4]

        # Keep references to currently displayed final images so GC doesn't clear them
        self.current_img1 = self.rot1
        self.current_img2 = self.rot3

        self._build_menu()
        self._build_ui()

        self.root.bind("<space>", self._on_space_roll)

    def _on_space_roll(self, _event: tk.Event) -> None:
        if str(self.roll_button["state"]) != tk.DISABLED:
            self.roll()

    def _load_image(self, filename: str) -> ImageTk.PhotoImage:
        path = os.path.join(ASSETS_DIR, filename)
        img = Image.open(path)
        return ImageTk.PhotoImage(img)

    def _build_menu(self) -> None:
        menubar = tk.Menu(self.root)
        speed_menu = tk.Menu(menubar, tearoff=0)
        speed_menu.add_radiobutton(label="1x Speed", variable=self.speed, value=1)
        speed_menu.add_radiobutton(label="2x Speed", variable=self.speed, value=2)
        speed_menu.add_radiobutton(label="4x Speed", variable=self.speed, value=4)
        menubar.add_cascade(label="Speed", menu=speed_menu)
        self.root.config(menu=menubar)

    def _build_ui(self) -> None:
        dice_frame = tk.Frame(self.root)
        dice_frame.pack(expand=True)

        self.dice_window1 = tk.Label(dice_frame, image=self.current_img1)
        self.dice_window1.pack(side=tk.LEFT, padx=30)

        self.dice_window2 = tk.Label(dice_frame, image=self.current_img2)
        self.dice_window2.pack(side=tk.LEFT, padx=30)

        self.total_label = tk.Label(
            self.root,
            text="Total: -",
            font=("Arial", 16, "bold"),
        )
        self.total_label.pack(pady=(0, 10))

        self.roll_button = tk.Button(
            self.root,
            text="Roll (Space)",
            font=("Arial", 14),
            width=12,
            command=self.roll,
        )
        self.roll_button.pack(pady=(0, 20))

    def roll(self) -> None:
        self.roll_button.config(state=tk.DISABLED)
        self.total_label.config(text="Total: ...")
        self._animate_roll(0)

    def _animate_roll(self, frame: int) -> None:
        if frame < TOTAL_FRAMES:
            self.dice_window1.config(image=self.frames1[frame % len(self.frames1)])
            self.dice_window2.config(image=self.frames2[frame % len(self.frames2)])
            delay = get_frame_duration_ms(self.speed.get())
            self.root.after(delay, self._animate_roll, frame + 1)
        else:
            val1 = roll_die()
            val2 = roll_die()
            dice1_file = get_dice_variant(val1)
            dice2_file = get_dice_variant(val2)
            self.current_img1 = self._load_image(dice1_file)
            self.current_img2 = self._load_image(dice2_file)
            self.dice_window1.config(image=self.current_img1)
            self.dice_window2.config(image=self.current_img2)
            self.total_label.config(text=f"Total: {get_dice_sum(val1, val2)}")
            self.root.after(500, lambda: self.roll_button.config(state=tk.NORMAL))


if __name__ == "__main__":
    root = tk.Tk()
    app = DiceRollerApp(root)
    root.mainloop()