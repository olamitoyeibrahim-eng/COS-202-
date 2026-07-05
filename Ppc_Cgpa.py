"""
COS202 Assignment - Personal Pocket CGPA Calculator (PPC)
An interactive GUI tool that lets a student add courses (with credit
units and scores), converts scores to grade points using Python's
selection control statements (if / elif / else), and computes a running
CGPA - all from your "pocket" instead of needing to visit AVERS.

Grading scale used (5-point system):
    70 - 100  -> A (5 points)
    60 - 69   -> B (4 points)
    50 - 59   -> C (3 points)
    45 - 49   -> D (2 points)
    40 - 44   -> E (1 point)
    0  - 39   -> F (0 points)
"""

import tkinter as tk
from tkinter import messagebox


# ---------------------------------------------------------------------
# Selection-control-statement logic: score -> (grade letter, grade point)
# ---------------------------------------------------------------------
def score_to_grade(score):
    if score >= 70:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    else:
        return "F", 0


# ---------------------------------------------------------------------
# Main application
# ---------------------------------------------------------------------
class PPC:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Pocket CGPA Calculator (PPC)")
        self.root.configure(bg="#0f2027")
        self.root.resizable(False, False)

        self.courses = []          # list of (name, unit, score, grade, point)
        self.total_units = 0
        self.total_grade_points = 0

        self._build_input_form()
        self._build_course_list()
        self._build_summary()

    # -------------------------------------------------------------
    def _build_input_form(self):
        frame = tk.Frame(self.root, bg="#0f2027", padx=15, pady=15)
        frame.pack(fill="x")

        tk.Label(frame, text="Course Code", bg="#0f2027", fg="white",
                  font=("Consolas", 11)).grid(row=0, column=0, sticky="w")
        tk.Label(frame, text="Credit Unit", bg="#0f2027", fg="white",
                  font=("Consolas", 11)).grid(row=0, column=1, sticky="w")
        tk.Label(frame, text="Score (0-100)", bg="#0f2027", fg="white",
                  font=("Consolas", 11)).grid(row=0, column=2, sticky="w")

        self.course_entry = tk.Entry(frame, width=12, font=("Consolas", 11))
        self.unit_entry = tk.Entry(frame, width=8, font=("Consolas", 11))
        self.score_entry = tk.Entry(frame, width=10, font=("Consolas", 11))

        self.course_entry.grid(row=1, column=0, padx=5, pady=5)
        self.unit_entry.grid(row=1, column=1, padx=5, pady=5)
        self.score_entry.grid(row=1, column=2, padx=5, pady=5)

        add_btn = tk.Button(frame, text="Add Course", bg="#2ecc71", fg="white",
                             font=("Consolas", 10, "bold"),
                             command=self.add_course)
        add_btn.grid(row=1, column=3, padx=8)

    # -------------------------------------------------------------
    def _build_course_list(self):
        frame = tk.Frame(self.root, bg="#0f2027", padx=15)
        frame.pack(fill="both")

        self.listbox = tk.Listbox(frame, width=55, height=10,
                                   font=("Consolas", 10),
                                   bg="#203a43", fg="#e0f7fa")
        self.listbox.pack(pady=5)

    # -------------------------------------------------------------
    def _build_summary(self):
        frame = tk.Frame(self.root, bg="#0f2027", padx=15, pady=10)
        frame.pack(fill="x")

        self.cgpa_label = tk.Label(frame, text="CGPA: 0.00",
                                    font=("Consolas", 16, "bold"),
                                    bg="#0f2027", fg="#00ffcc")
        self.cgpa_label.pack(side="left")

        reset_btn = tk.Button(frame, text="Reset", bg="#e74c3c", fg="white",
                               font=("Consolas", 10, "bold"),
                               command=self.reset)
        reset_btn.pack(side="right", padx=5)

        off_btn = tk.Button(frame, text="OFF", bg="#7f8c8d", fg="white",
                             font=("Consolas", 10, "bold"),
                             command=self.root.destroy)
        off_btn.pack(side="right", padx=5)

    # -------------------------------------------------------------
    def add_course(self):
        name = self.course_entry.get().strip()
        unit_text = self.unit_entry.get().strip()
        score_text = self.score_entry.get().strip()

        # Validation using selection control statements
        if not name or not unit_text or not score_text:
            messagebox.showerror("Missing Data", "Please fill in all fields.")
            return

        try:
            unit = int(unit_text)
            score = float(score_text)
        except ValueError:
            messagebox.showerror("Invalid Input",
                                  "Credit unit must be a whole number and "
                                  "score must be a number.")
            return

        if unit <= 0:
            messagebox.showerror("Invalid Unit", "Credit unit must be positive.")
            return
        elif score < 0 or score > 100:
            messagebox.showerror("Invalid Score", "Score must be between 0 and 100.")
            return

        grade, point = score_to_grade(score)
        quality_points = point * unit

        self.courses.append((name, unit, score, grade, point))
        self.total_units += unit
        self.total_grade_points += quality_points

        self.listbox.insert(
            tk.END,
            f"{name:<10} Unit:{unit:<3} Score:{score:<6.1f} "
            f"Grade:{grade}  QP:{quality_points}"
        )

        self.update_cgpa()

        # Clear entries for next input
        self.course_entry.delete(0, tk.END)
        self.unit_entry.delete(0, tk.END)
        self.score_entry.delete(0, tk.END)

    # -------------------------------------------------------------
    def update_cgpa(self):
        if self.total_units == 0:
            cgpa = 0.0
        else:
            cgpa = self.total_grade_points / self.total_units

        # Classification using selection control statements
        if cgpa >= 4.50:
            remark = "First Class"
        elif cgpa >= 3.50:
            remark = "Second Class Upper"
        elif cgpa >= 2.40:
            remark = "Second Class Lower"
        elif cgpa >= 1.50:
            remark = "Third Class"
        else:
            remark = "Below Threshold"

        self.cgpa_label.config(text=f"CGPA: {cgpa:.2f}  ({remark})")

    # -------------------------------------------------------------
    def reset(self):
        self.courses.clear()
        self.total_units = 0
        self.total_grade_points = 0
        self.listbox.delete(0, tk.END)
        self.cgpa_label.config(text="CGPA: 0.00")


# ---------------------------------------------------------------------
# Run the program
# ---------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = PPC(root)
    root.mainloop()
      
