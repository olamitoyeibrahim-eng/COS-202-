# COS-202-
"""
COS202 Assignment - Mathematical Calculator (MC)
A simple interactive GUI calculator built with Python's Tkinter library.

Supported operations:
    +   Addition
    -   Subtraction
    *   Multiplication
    /   Division
    \\   (Integer / Floor Division - shown as '\\' per assignment spec)
    ^   Power / Exponent
    %   Modulus (remainder)
    C   Clear the screen
    OFF Exit the program
"""

import tkinter as tk

# ---------------------------------------------------------------------
# Core calculator logic
# ---------------------------------------------------------------------
class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Mathematical Calculator (MC)")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2f")

        self.expression = ""
        self.input_text = tk.StringVar()

        self._build_display()
        self._build_buttons()

    # -------------------------------------------------------------
    def _build_display(self):
        display_frame = tk.Frame(self.root, bg="#1e1e2f")
        display_frame.pack(pady=(15, 5))

        self.display = tk.Entry(
            display_frame,
            textvariable=self.input_text,
            font=("Consolas", 24),
            bd=0,
            width=15,
            justify="right",
            bg="#2b2b3d",
            fg="#00ffcc",
            insertbackground="#00ffcc",
            relief="flat",
        )
        self.display.pack(ipady=15, padx=10)

    # -------------------------------------------------------------
    def _build_buttons(self):
        btn_frame = tk.Frame(self.root, bg="#1e1e2f")
        btn_frame.pack(padx=10, pady=10)

        # (label, row, col, colspan, color)
        buttons = [
            ("C", 0, 0, 1, "#e74c3c"), ("OFF", 0, 1, 1, "#e74c3c"),
            ("%", 0, 2, 1, "#9b59b6"), ("/", 0, 3, 1, "#9b59b6"),

            ("7", 1, 0, 1, "#3c3c50"), ("8", 1, 1, 1, "#3c3c50"),
            ("9", 1, 2, 1, "#3c3c50"), ("*", 1, 3, 1, "#9b59b6"),

            ("4", 2, 0, 1, "#3c3c50"), ("5", 2, 1, 1, "#3c3c50"),
            ("6", 2, 2, 1, "#3c3c50"), ("-", 2, 3, 1, "#9b59b6"),

            ("1", 3, 0, 1, "#3c3c50"), ("2", 3, 1, 1, "#3c3c50"),
            ("3", 3, 2, 1, "#3c3c50"), ("+", 3, 3, 1, "#9b59b6"),

            ("0", 4, 0, 2, "#3c3c50"), (".", 4, 2, 1, "#3c3c50"),
            ("^", 4, 3, 1, "#9b59b6"),

            ("\\", 5, 0, 2, "#3c3c50"), ("=", 5, 2, 2, "#27ae60"),
        ]

        for (label, row, col, colspan, color) in buttons:
            b = tk.Button(
                btn_frame,
                text=label,
                font=("Consolas", 16, "bold"),
                width=5 if colspan == 1 else 11,
                height=2,
                bd=0,
                bg=color,
                fg="white",
                activebackground="#555577",
                command=lambda l=label: self.on_button_click(l),
            )
            b.grid(row=row, column=col, columnspan=colspan, padx=4, pady=4)

    # -------------------------------------------------------------
    def on_button_click(self, char):
        if char == "C":
            self.expression = ""
            self.input_text.set("")
        elif char == "OFF":
            self.root.destroy()
        elif char == "=":
            self.calculate()
        else:
            # Translate calculator symbols to Python operators
            symbol_map = {"^": "**", "\\": "//", "%": "%"}
            self.expression += symbol_map.get(char, char)
            self.input_text.set(self.input_text.get() + char)

    # -------------------------------------------------------------
    def calculate(self):
        try:
            result = eval(self.expression)
            self.input_text.set(str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            self.input_text.set("Error: Div by 0")
            self.expression = ""
        except Exception:
            self.input_text.set("Error")
            self.expression = ""


# ---------------------------------------------------------------------
# Run the program
# ---------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
