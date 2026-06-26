import random
import tkinter as tk
from tkinter import messagebox


class Question:
    def __init__(self, prompt, options, answer, explanation):
        self.prompt = prompt
        self.options = options
        self.answer = answer
        self.explanation = explanation

    def shuffled_options(self):
        choices = self.options[:]
        random.shuffle(choices)
        return choices


class Level:
    def __init__(self, name, description, time_limit, questions):
        self.name = name
        self.description = description
        self.time_limit = time_limit
        self.questions = questions


class QuizGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Concepts Quiz")
        self.root.minsize(760, 560)
        self.root.configure(bg="#101820")

        self.levels = build_levels()
        self.current_level_index = 0
        self.current_question_index = 0
        self.score = 0
        self.total_answered = 0
        self.seconds_left = 0
        self.timer_id = None
        self.selected_answer = tk.StringVar()
        self.current_options = []

        self.colors = {
            "bg": "#101820",
            "panel": "#f7f9fb",
            "text": "#17202a",
            "muted": "#65717e",
            "accent": "#0f766e",
            "accent_dark": "#115e59",
            "warning": "#c2410c",
            "good": "#15803d",
            "bad": "#b91c1c",
            "button": "#e8eef3",
            "button_hover": "#dce7ee",
        }

        self.build_layout()
        self.show_start_screen()

    def build_layout(self):
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        self.container = tk.Frame(self.root, bg=self.colors["bg"], padx=28, pady=28)
        self.container.grid(row=0, column=0, sticky="nsew")
        self.container.columnconfigure(0, weight=1)
        self.container.rowconfigure(1, weight=1)

        self.header = tk.Frame(self.container, bg=self.colors["bg"])
        self.header.grid(row=0, column=0, sticky="ew", pady=(0, 18))
        self.header.columnconfigure(0, weight=1)

        self.title_label = tk.Label(
            self.header,
            text="Python Concepts Quiz",
            bg=self.colors["bg"],
            fg="white",
            font=("Segoe UI", 24, "bold"),
            anchor="w",
        )
        self.title_label.grid(row=0, column=0, sticky="ew")

        self.status_label = tk.Label(
            self.header,
            text="",
            bg=self.colors["bg"],
            fg="#d9e8ee",
            font=("Segoe UI", 11),
            anchor="w",
        )
        self.status_label.grid(row=1, column=0, sticky="ew", pady=(6, 0))

        self.card = tk.Frame(self.container, bg=self.colors["panel"], padx=28, pady=26)
        self.card.grid(row=1, column=0, sticky="nsew")
        self.card.columnconfigure(0, weight=1)
        self.card.rowconfigure(2, weight=1)

    def clear_card(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        for widget in self.card.winfo_children():
            widget.destroy()

    def show_start_screen(self):
        self.clear_card()
        self.status_label.config(text="Test your knowledge of objects, functions, and conditions.")

        intro = (
            "Answer timed multiple-choice questions across three levels. "
            "Each correct answer earns 10 points. Faster levels give you less time."
        )

        tk.Label(
            self.card,
            text="Ready to play?",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 26, "bold"),
            anchor="w",
        ).grid(row=0, column=0, sticky="ew")

        tk.Label(
            self.card,
            text=intro,
            bg=self.colors["panel"],
            fg=self.colors["muted"],
            font=("Segoe UI", 13),
            justify="left",
            wraplength=720,
            anchor="w",
        ).grid(row=1, column=0, sticky="ew", pady=(12, 26))

        level_text = "\n".join(
            f"{index + 1}. {level.name}: {level.description}"
            for index, level in enumerate(self.levels)
        )
        tk.Label(
            self.card,
            text=level_text,
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 12),
            justify="left",
            anchor="nw",
        ).grid(row=2, column=0, sticky="nsew")

        self.create_button(self.card, "Start Quiz", self.start_game).grid(
            row=3, column=0, sticky="ew", pady=(28, 0)
        )

    def start_game(self):
        self.current_level_index = 0
        self.current_question_index = 0
        self.score = 0
        self.total_answered = 0

        for level in self.levels:
            random.shuffle(level.questions)

        self.show_question()

    def show_question(self):
        self.clear_card()
        level = self.levels[self.current_level_index]
        question = level.questions[self.current_question_index]
        self.current_options = question.shuffled_options()
        self.selected_answer.set("")
        self.seconds_left = level.time_limit

        total_questions = sum(len(level.questions) for level in self.levels)
        progress = self.total_answered + 1
        self.status_label.config(
            text=(
                f"Level {self.current_level_index + 1}/{len(self.levels)}: {level.name}  |  "
                f"Question {progress}/{total_questions}  |  Score: {self.score}"
            )
        )

        top_row = tk.Frame(self.card, bg=self.colors["panel"])
        top_row.grid(row=0, column=0, sticky="ew")
        top_row.columnconfigure(0, weight=1)

        tk.Label(
            top_row,
            text=level.description,
            bg=self.colors["panel"],
            fg=self.colors["muted"],
            font=("Segoe UI", 11),
            anchor="w",
        ).grid(row=0, column=0, sticky="ew")

        self.timer_label = tk.Label(
            top_row,
            text="",
            bg=self.colors["panel"],
            fg=self.colors["accent"],
            font=("Segoe UI", 13, "bold"),
            anchor="e",
        )
        self.timer_label.grid(row=0, column=1, sticky="e")

        tk.Label(
            self.card,
            text=question.prompt,
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 18, "bold"),
            justify="left",
            wraplength=760,
            anchor="w",
        ).grid(row=1, column=0, sticky="ew", pady=(24, 18))

        options_frame = tk.Frame(self.card, bg=self.colors["panel"])
        options_frame.grid(row=2, column=0, sticky="nsew")
        options_frame.columnconfigure(0, weight=1)

        for index, option in enumerate(self.current_options):
            radio = tk.Radiobutton(
                options_frame,
                text=option,
                variable=self.selected_answer,
                value=option,
                bg=self.colors["button"],
                activebackground=self.colors["button_hover"],
                fg=self.colors["text"],
                selectcolor="#ffffff",
                font=("Segoe UI", 12),
                anchor="w",
                justify="left",
                wraplength=700,
                padx=16,
                pady=12,
                indicatoron=False,
                relief="flat",
            )
            radio.grid(row=index, column=0, sticky="ew", pady=6)

        actions = tk.Frame(self.card, bg=self.colors["panel"])
        actions.grid(row=3, column=0, sticky="ew", pady=(18, 0))
        actions.columnconfigure(0, weight=1)
        actions.columnconfigure(1, weight=1)

        self.create_button(actions, "Submit Answer", self.submit_answer).grid(
            row=0, column=0, sticky="ew", padx=(0, 8)
        )
        self.create_button(actions, "Quit", self.confirm_quit, secondary=True).grid(
            row=0, column=1, sticky="ew", padx=(8, 0)
        )

        self.update_timer()

    def submit_answer(self):
        answer = self.selected_answer.get()
        if not answer:
            messagebox.showinfo("Choose an answer", "Select one option before submitting.")
            return

        self.finish_question(answer)

    def finish_question(self, answer):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        level = self.levels[self.current_level_index]
        question = level.questions[self.current_question_index]
        is_correct = answer == question.answer

        if is_correct:
            self.score += 10

        self.total_answered += 1
        self.show_feedback(question, answer, is_correct)

    def show_feedback(self, question, answer, is_correct):
        self.clear_card()
        result_text = "Correct!" if is_correct else "Not quite"
        result_color = self.colors["good"] if is_correct else self.colors["bad"]
        correct_answer = f"Correct answer: {question.answer}"

        tk.Label(
            self.card,
            text=result_text,
            bg=self.colors["panel"],
            fg=result_color,
            font=("Segoe UI", 26, "bold"),
            anchor="w",
        ).grid(row=0, column=0, sticky="ew")

        tk.Label(
            self.card,
            text=f"Your answer: {answer}",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 12),
            justify="left",
            wraplength=760,
            anchor="w",
        ).grid(row=1, column=0, sticky="ew", pady=(20, 8))

        tk.Label(
            self.card,
            text=correct_answer,
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 12, "bold"),
            justify="left",
            wraplength=760,
            anchor="w",
        ).grid(row=2, column=0, sticky="ew", pady=(0, 14))

        tk.Label(
            self.card,
            text=question.explanation,
            bg=self.colors["panel"],
            fg=self.colors["muted"],
            font=("Segoe UI", 12),
            justify="left",
            wraplength=760,
            anchor="nw",
        ).grid(row=3, column=0, sticky="nsew")

        self.create_button(self.card, "Next", self.advance_question).grid(
            row=4, column=0, sticky="ew", pady=(28, 0)
        )

    def advance_question(self):
        level = self.levels[self.current_level_index]
        self.current_question_index += 1

        if self.current_question_index < len(level.questions):
            self.show_question()
            return

        self.current_level_index += 1
        self.current_question_index = 0

        if self.current_level_index < len(self.levels):
            self.show_level_screen()
            return

        self.show_results()

    def show_level_screen(self):
        self.clear_card()
        level = self.levels[self.current_level_index]
        self.status_label.config(text=f"Score: {self.score}  |  Next level: {level.name}")

        tk.Label(
            self.card,
            text=f"Level {self.current_level_index + 1}: {level.name}",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 26, "bold"),
            anchor="w",
        ).grid(row=0, column=0, sticky="ew")

        tk.Label(
            self.card,
            text=f"{level.description}\nTime per question: {level.time_limit} seconds",
            bg=self.colors["panel"],
            fg=self.colors["muted"],
            font=("Segoe UI", 13),
            justify="left",
            anchor="w",
        ).grid(row=1, column=0, sticky="ew", pady=(14, 24))

        self.create_button(self.card, "Continue", self.show_question).grid(
            row=2, column=0, sticky="ew"
        )

    def show_results(self):
        self.clear_card()
        total_questions = sum(len(level.questions) for level in self.levels)
        max_score = total_questions * 10
        percentage = round((self.score / max_score) * 100)

        if percentage >= 80:
            message = "Excellent work. Your Python foundations are strong."
        elif percentage >= 50:
            message = "Good effort. Review the explanations and try again."
        else:
            message = "Keep practicing. These concepts get easier with repetition."

        self.status_label.config(text="Quiz complete")

        tk.Label(
            self.card,
            text="Final Score",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 28, "bold"),
            anchor="w",
        ).grid(row=0, column=0, sticky="ew")

        tk.Label(
            self.card,
            text=f"{self.score} / {max_score} points ({percentage}%)",
            bg=self.colors["panel"],
            fg=self.colors["accent"],
            font=("Segoe UI", 22, "bold"),
            anchor="w",
        ).grid(row=1, column=0, sticky="ew", pady=(18, 10))

        tk.Label(
            self.card,
            text=message,
            bg=self.colors["panel"],
            fg=self.colors["muted"],
            font=("Segoe UI", 13),
            justify="left",
            wraplength=760,
            anchor="w",
        ).grid(row=2, column=0, sticky="ew")

        actions = tk.Frame(self.card, bg=self.colors["panel"])
        actions.grid(row=3, column=0, sticky="ew", pady=(30, 0))
        actions.columnconfigure(0, weight=1)
        actions.columnconfigure(1, weight=1)

        self.create_button(actions, "Play Again", self.start_game).grid(
            row=0, column=0, sticky="ew", padx=(0, 8)
        )
        self.create_button(actions, "Exit", self.root.destroy, secondary=True).grid(
            row=0, column=1, sticky="ew", padx=(8, 0)
        )

    def update_timer(self):
        self.timer_label.config(text=f"Time: {self.seconds_left}s")

        if self.seconds_left <= 5:
            self.timer_label.config(fg=self.colors["warning"])
        else:
            self.timer_label.config(fg=self.colors["accent"])

        if self.seconds_left == 0:
            self.finish_question("No answer - time ran out")
            return

        self.seconds_left -= 1
        self.timer_id = self.root.after(1000, self.update_timer)

    def confirm_quit(self):
        if messagebox.askyesno("Quit quiz", "Are you sure you want to quit this quiz?"):
            self.show_results()

    def create_button(self, parent, text, command, secondary=False):
        bg = self.colors["button"] if secondary else self.colors["accent"]
        fg = self.colors["text"] if secondary else "white"
        active_bg = self.colors["button_hover"] if secondary else self.colors["accent_dark"]

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=active_bg,
            activeforeground=fg,
            font=("Segoe UI", 12, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=12,
        )


def build_levels():
    return [
        Level(
            "Objects",
            "Understand classes, objects, attributes, and methods.",
            25,
            [
                Question(
                    "What is an object in Python?",
                    [
                        "A value created from a class with its own data and behavior",
                        "A reserved word that can only store numbers",
                        "A file that always ends in .object",
                        "A loop that repeats forever",
                    ],
                    "A value created from a class with its own data and behavior",
                    "Objects combine state, such as attributes, with behavior, such as methods.",
                ),
                Question(
                    "Which method is commonly used to initialize a new object?",
                    ["__init__", "__start__", "__object__", "__newfile__"],
                    "__init__",
                    "__init__ sets up an object's starting attributes when a class instance is created.",
                ),
                Question(
                    "In this code, what is name? self.name = 'Ada'",
                    ["An attribute", "A condition", "A module", "A loop counter"],
                    "An attribute",
                    "Attributes store data on an object. Here, name belongs to the current object.",
                ),
            ],
        ),
        Level(
            "Functions",
            "Practice parameters, return values, and reusable code blocks.",
            20,
            [
                Question(
                    "What does a function help you do?",
                    [
                        "Reuse a named block of code",
                        "Delete all variables automatically",
                        "Skip Python syntax rules",
                        "Turn every string into a number",
                    ],
                    "Reuse a named block of code",
                    "Functions package logic behind a name so the same behavior can be called many times.",
                ),
                Question(
                    "What keyword sends a value back from a function?",
                    ["return", "send", "break", "print"],
                    "return",
                    "return passes a result back to the code that called the function.",
                ),
                Question(
                    "What are parameters?",
                    [
                        "Named inputs a function can receive",
                        "Errors caused by indentation",
                        "Only numbers inside a list",
                        "Files imported into a program",
                    ],
                    "Named inputs a function can receive",
                    "Parameters let a function work with values supplied by the caller.",
                ),
            ],
        ),
        Level(
            "Conditions",
            "Use if, elif, else, and comparisons to control decisions.",
            15,
            [
                Question(
                    "Which statement runs only when its condition is true?",
                    ["if", "else", "import", "def"],
                    "if",
                    "An if block runs when the expression beside it evaluates to True.",
                ),
                Question(
                    "What does elif mean?",
                    [
                        "Else if: check another condition",
                        "End loop immediately",
                        "Create a hidden variable",
                        "Import a library conditionally",
                    ],
                    "Else if: check another condition",
                    "elif gives Python another condition to test after a previous if was false.",
                ),
                Question(
                    "Which comparison checks whether two values are equal?",
                    ["==", "=", "!=", ">="],
                    "==",
                    "A single equals sign assigns a value. Double equals compares values for equality.",
                ),
            ],
        ),
    ]


def main():
    root = tk.Tk()
    app = QuizGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
