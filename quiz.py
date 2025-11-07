import tkinter as tk
from tkinter import ttk, messagebox
import json
import random
import os

USER_FILE = "users.json"
SCORE_FILE = "scores.json"

# ========== FILE SETUP ==========
if not os.path.exists(USER_FILE):
    with open(USER_FILE, "w") as f:
        json.dump({}, f)
if not os.path.exists(SCORE_FILE):
    with open(SCORE_FILE, "w") as f:
        json.dump({}, f)


# ========== JSON HANDLING ==========
def load_json(filename):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except:
        return {}


def save_json(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)


# ========== QUIZ DATA (15 QUESTIONS) ==========
quiz_data = [
    {"question": "What is the capital of India?",
     "options": ["Mumbai", "Delhi", "Kolkata", "Chennai"], "answer": "Delhi"},
    {"question": "Who developed Python?",
     "options": ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Bjarne Stroustrup"], "answer": "Guido van Rossum"},
    {"question": "Which planet is known as the Red Planet?",
     "options": ["Earth", "Venus", "Mars", "Jupiter"], "answer": "Mars"},
    {"question": "Which company developed Windows?",
     "options": ["Apple", "Microsoft", "IBM", "Google"], "answer": "Microsoft"},
    {"question": "What does CPU stand for?",
     "options": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Central Processor Utility"], "answer": "Central Processing Unit"},
    {"question": "Who is known as the Father of Computers?",
     "options": ["Alan Turing", "Charles Babbage", "Bill Gates", "Steve Jobs"], "answer": "Charles Babbage"},
]

# ========== MAIN APP CLASS ==========
class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎓 Quiz Competition System")
        self.root.geometry("700x500")
        self.root.resizable(False, False)

        # Gradient background
        self.bg_frame = tk.Canvas(self.root, width=700, height=500)
        self.bg_frame.pack(fill="both", expand=True)
        self.bg_frame.create_rectangle(0, 0, 700, 500, fill="#1266AC", outline="")
        self.bg_frame.create_rectangle(0, 250, 700, 500, fill="#4c0d52", outline="")

        self.username = None
        self.score = 0
        self.current_q = 0
        self.questions = []
        self.option_buttons = []

        # Modern ttk style
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton",
                        font=("Arial", 12, "bold"),
                        background="#007bff",
                        foreground="white",
                        padding=6)
        style.map("TButton", background=[("active", "#0056b3")])

        self.login_screen()

    # ---------- CLEAR WINDOW ----------
    def clear(self):
        for widget in self.bg_frame.winfo_children():
            widget.destroy()

    # ---------- LOGIN SCREEN ----------
    def login_screen(self):
        self.clear()
        frame = tk.Frame(self.bg_frame, bg="white", bd=3, relief="ridge")
        frame.place(relx=0.5, rely=0.5, anchor="center", width=350, height=320)

        tk.Label(frame, text="🔐 LOGIN", font=("Arial Rounded MT Bold", 22), bg="white", fg="#007bff").pack(pady=15)
        tk.Label(frame, text="Username", bg="white").pack()
        self.user_entry = tk.Entry(frame, font=("Arial", 12))
        self.user_entry.pack(pady=5)
        tk.Label(frame, text="Password", bg="white").pack()
        self.pass_entry = tk.Entry(frame, show="*", font=("Arial", 12))
        self.pass_entry.pack(pady=5)

        ttk.Button(frame, text="Login", command=self.login).pack(pady=10)
        ttk.Button(frame, text="Signup", command=self.signup_screen).pack(pady=5)

    # ---------- SIGNUP SCREEN ----------
    def signup_screen(self):
        self.clear()
        frame = tk.Frame(self.bg_frame, bg="white", bd=3, relief="ridge")
        frame.place(relx=0.5, rely=0.5, anchor="center", width=350, height=330)

        tk.Label(frame, text="📝 SIGNUP", font=("Arial Rounded MT Bold", 22), bg="white", fg="#28a745").pack(pady=15)
        tk.Label(frame, text="Create Username", bg="white").pack()
        self.new_user_entry = tk.Entry(frame, font=("Arial", 12))
        self.new_user_entry.pack(pady=5)
        tk.Label(frame, text="Create Password", bg="white").pack()
        self.new_pass_entry = tk.Entry(frame, show="*", font=("Arial", 12))
        self.new_pass_entry.pack(pady=5)

        ttk.Button(frame, text="Register", command=self.signup).pack(pady=10)
        ttk.Button(frame, text="Back to Login", command=self.login_screen).pack()

    def signup(self):
        users = load_json(USER_FILE)
        username = self.new_user_entry.get().strip()
        password = self.new_pass_entry.get().strip()

        if username in users:
            messagebox.showwarning("Error", "Username already exists!")
        elif not username or not password:
            messagebox.showwarning("Error", "Please fill all fields!")
        else:
            users[username] = password
            save_json(USER_FILE, users)
            messagebox.showinfo("Success", "Signup successful! Please log in.")
            self.login_screen()

    def login(self):
        users = load_json(USER_FILE)
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()

        if username in users and users[username] == password:
            self.username = username
            self.main_menu()
        else:
            messagebox.showerror("Error", "Invalid username or password!")

    # ---------- MAIN MENU ----------
    def main_menu(self):
        self.clear()
        frame = tk.Frame(self.bg_frame, bg="white", bd=4, relief="ridge")
        frame.place(relx=0.5, rely=0.5, anchor="center", width=380, height=320)

        tk.Label(frame, text=f"🎉 Welcome, {self.username}!", font=("Arial Rounded MT Bold", 18), bg="white", fg="#007bff").pack(pady=15)
        ttk.Button(frame, text="Start Quiz 🎯", width=25, command=self.start_quiz).pack(pady=8)
        ttk.Button(frame, text="View Leaderboard 🏆", width=25, command=self.show_leaderboard).pack(pady=8)
        ttk.Button(frame, text="Logout 🚪", width=25, command=self.logout).pack(pady=8)

    # ---------- QUIZ ----------
    def start_quiz(self):
        self.score = 0
        self.current_q = 0
        self.questions = random.sample(quiz_data, len(quiz_data))
        self.show_question()

    def show_question(self):
        self.clear()
        frame = tk.Frame(self.bg_frame, bg="white", bd=4, relief="ridge")
        frame.place(relx=0.5, rely=0.5, anchor="center", width=550, height=380)

        if self.current_q < len(self.questions):
            q = self.questions[self.current_q]
            tk.Label(frame, text=f"Q{self.current_q + 1}. {q['question']}",
                     font=("Arial Rounded MT Bold", 14),
                     wraplength=500, bg="white", fg="#333").pack(pady=15)

            for opt in q["options"]:
                btn = ttk.Button(frame, text=opt, width=40,
                                 command=lambda o=opt: self.check_answer(o))
                btn.pack(pady=5)
                self.option_buttons.append(btn)
        else:
            self.finish_quiz()

    def check_answer(self, selected):
        correct = self.questions[self.current_q]["answer"]
        if selected == correct:
            self.score += 1
        self.current_q += 1
        self.show_question()

    # ---------- QUIZ END ----------
    def finish_quiz(self):
        scores = load_json(SCORE_FILE)
        scores[self.username] = max(scores.get(self.username, 0), self.score)
        save_json(SCORE_FILE, scores)
        messagebox.showinfo("Quiz Finished 🎯", f"You scored {self.score}/{len(self.questions)}!")
        self.main_menu()

    # ---------- LEADERBOARD ----------
    def show_leaderboard(self):
        self.clear()
        frame = tk.Frame(self.bg_frame, bg="white", bd=4, relief="ridge")
        frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=350)

        tk.Label(frame, text="🏆 Leaderboard", font=("Arial Rounded MT Bold", 20), bg="white", fg="#ff9800").pack(pady=15)

        scores = load_json(SCORE_FILE)
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)

        if not sorted_scores:
            tk.Label(frame, text="No scores yet!", bg="white", font=("Arial", 12)).pack()
        else:
            for i, (user, score) in enumerate(sorted_scores[:5], start=1):
                tk.Label(frame, text=f"{i}. {user} — {score} points",
                         bg="white", font=("Arial", 13)).pack(pady=3)

        ttk.Button(frame, text="Back", command=self.main_menu).pack(pady=10)

    # ---------- LOGOUT ----------
    def logout(self):
        self.username = None
        self.login_screen()


# ========== RUN APP ==========
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()

















# import tkinter as tk
# from tkinter import ttk, messagebox
# import json
# import random
# import os

# USER_FILE = "users.json"
# SCORE_FILE = "scores.json"

# # ========== FILE SETUP ==========
# if not os.path.exists(USER_FILE):
#     with open(USER_FILE, "w") as f:
#         json.dump({}, f)
# if not os.path.exists(SCORE_FILE):
#     with open(SCORE_FILE, "w") as f:
#         json.dump({}, f)


# # ========== JSON HANDLING ==========
# def load_json(filename):
#     try:
#         with open(filename, "r") as f:
#             data = json.load(f)
#             return data if isinstance(data, dict) else {}
#     except:
#         return {}


# def save_json(filename, data):
#     with open(filename, "w") as f:
#         json.dump(data, f, indent=4)


# # ========== QUIZ DATA ==========
# quiz_data = [
#     {"question": "What is the capital of India?",
#      "options": ["Mumbai", "Delhi", "Kolkata", "Chennai"], "answer": "Delhi"},
#     {"question": "Who developed Python?",
#      "options": ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Bjarne Stroustrup"], "answer": "Guido van Rossum"},
#     {"question": "Which planet is known as the Red Planet?",
#      "options": ["Earth", "Venus", "Mars", "Jupiter"], "answer": "Mars"},
#     {"question": "Which company developed Windows?",
#      "options": ["Apple", "Microsoft", "IBM", "Google"], "answer": "Microsoft"},
#     {"question": "What does CPU stand for?",
#      "options": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Central Processor Utility"], "answer": "Central Processing Unit"},
# ]


# # ========== MAIN APP CLASS ==========
# class QuizApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("🎓 Quiz Competition System")
#         self.root.geometry("700x500")
#         self.root.resizable(False, False)

#         # Gradient background
#         self.bg_frame = tk.Canvas(self.root, width=700, height=500)
#         self.bg_frame.pack(fill="both", expand=True)
#         self.bg_frame.create_rectangle(0, 0, 700, 500, fill="#6dd5ed", outline="")
#         self.bg_frame.create_rectangle(0, 250, 700, 500, fill="#2193b0", outline="")

#         self.username = None
#         self.score = 0
#         self.current_q = 0
#         self.questions = []
#         self.option_buttons = []

#         # Modern ttk style
#         style = ttk.Style()
#         style.theme_use("clam")
#         style.configure("TButton",
#                         font=("Arial", 12, "bold"),
#                         background="#007bff",
#                         foreground="white",
#                         padding=6)
#         style.map("TButton", background=[("active", "#0056b3")])

#         self.login_screen()

#     # ---------- CLEAR WINDOW ----------
#     def clear(self):
#         for widget in self.bg_frame.winfo_children():
#             widget.destroy()

#     # ---------- LOGIN SCREEN ----------
#     def login_screen(self):
#         self.clear()
#         frame = tk.Frame(self.bg_frame, bg="white", bd=3, relief="ridge")
#         frame.place(relx=0.5, rely=0.5, anchor="center", width=350, height=320)

#         tk.Label(frame, text="🔐 LOGIN", font=("Arial Rounded MT Bold", 22), bg="white", fg="#007bff").pack(pady=15)
#         tk.Label(frame, text="Username", bg="white").pack()
#         self.user_entry = tk.Entry(frame, font=("Arial", 12))
#         self.user_entry.pack(pady=5)
#         tk.Label(frame, text="Password", bg="white").pack()
#         self.pass_entry = tk.Entry(frame, show="*", font=("Arial", 12))
#         self.pass_entry.pack(pady=5)

#         ttk.Button(frame, text="Login", command=self.login).pack(pady=10)
#         ttk.Button(frame, text="Signup", command=self.signup_screen).pack(pady=5)

#     # ---------- SIGNUP SCREEN ----------
#     def signup_screen(self):
#         self.clear()
#         frame = tk.Frame(self.bg_frame, bg="white", bd=3, relief="ridge")
#         frame.place(relx=0.5, rely=0.5, anchor="center", width=350, height=330)

#         tk.Label(frame, text="📝 SIGNUP", font=("Arial Rounded MT Bold", 22), bg="white", fg="#28a745").pack(pady=15)
#         tk.Label(frame, text="Create Username", bg="white").pack()
#         self.new_user_entry = tk.Entry(frame, font=("Arial", 12))
#         self.new_user_entry.pack(pady=5)
#         tk.Label(frame, text="Create Password", bg="white").pack()
#         self.new_pass_entry = tk.Entry(frame, show="*", font=("Arial", 12))
#         self.new_pass_entry.pack(pady=5)

#         ttk.Button(frame, text="Register", command=self.signup).pack(pady=10)
#         ttk.Button(frame, text="Back to Login", command=self.login_screen).pack()

#     def signup(self):
#         users = load_json(USER_FILE)
#         username = self.new_user_entry.get().strip()
#         password = self.new_pass_entry.get().strip()

#         if username in users:
#             messagebox.showwarning("Error", "Username already exists!")
#         elif not username or not password:
#             messagebox.showwarning("Error", "Please fill all fields!")
#         else:
#             users[username] = password
#             save_json(USER_FILE, users)
#             messagebox.showinfo("Success", "Signup successful! Please log in.")
#             self.login_screen()

#     def login(self):
#         users = load_json(USER_FILE)
#         username = self.user_entry.get().strip()
#         password = self.pass_entry.get().strip()

#         if username in users and users[username] == password:
#             self.username = username
#             self.main_menu()
#         else:
#             messagebox.showerror("Error", "Invalid username or password!")

#     # ---------- MAIN MENU ----------
#     def main_menu(self):
#         self.clear()
#         frame = tk.Frame(self.bg_frame, bg="white", bd=4, relief="ridge")
#         frame.place(relx=0.5, rely=0.5, anchor="center", width=380, height=320)

#         tk.Label(frame, text=f"🎉 Welcome, {self.username}!", font=("Arial Rounded MT Bold", 18), bg="white", fg="#007bff").pack(pady=15)
#         ttk.Button(frame, text="Start Quiz 🎯", width=25, command=self.start_quiz).pack(pady=8)
#         ttk.Button(frame, text="View Leaderboard 🏆", width=25, command=self.show_leaderboard).pack(pady=8)
#         ttk.Button(frame, text="Logout 🚪", width=25, command=self.logout).pack(pady=8)

#     # ---------- QUIZ ----------
#     def start_quiz(self):
#         self.score = 0
#         self.current_q = 0
#         self.questions = random.sample(quiz_data, len(quiz_data))
#         self.show_question()

#     def show_question(self):
#         self.clear()
#         frame = tk.Frame(self.bg_frame, bg="white", bd=4, relief="ridge")
#         frame.place(relx=0.5, rely=0.5, anchor="center", width=550, height=380)

#         if self.current_q < len(self.questions):
#             q = self.questions[self.current_q]
#             tk.Label(frame, text=f"Q{self.current_q + 1}. {q['question']}",
#                      font=("Arial Rounded MT Bold", 14),
#                      wraplength=500, bg="white", fg="#333").pack(pady=15)

#             for opt in q["options"]:
#                 btn = ttk.Button(frame, text=opt, width=40,
#                                  command=lambda o=opt: self.check_answer(o))
#                 btn.pack(pady=5)
#                 self.option_buttons.append(btn)
#         else:
#             self.finish_quiz()

#     def check_answer(self, selected):
#         correct = self.questions[self.current_q]["answer"]
#         if selected == correct:
#             self.score += 1
#         self.current_q += 1
#         self.show_question()

#     # ---------- QUIZ END ----------
#     def finish_quiz(self):
#         scores = load_json(SCORE_FILE)
#         scores[self.username] = max(scores.get(self.username, 0), self.score)
#         save_json(SCORE_FILE, scores)
#         messagebox.showinfo("Quiz Finished 🎯", f"You scored {self.score}/{len(self.questions)}!")
#         self.main_menu()

#     # ---------- LEADERBOARD ----------
#     def show_leaderboard(self):
#         self.clear()
#         frame = tk.Frame(self.bg_frame, bg="white", bd=4, relief="ridge")
#         frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=350)

#         tk.Label(frame, text="🏆 Leaderboard", font=("Arial Rounded MT Bold", 20), bg="white", fg="#ff9800").pack(pady=15)

#         scores = load_json(SCORE_FILE)
#         sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)

#         if not sorted_scores:
#             tk.Label(frame, text="No scores yet!", bg="white", font=("Arial", 12)).pack()
#         else:
#             for i, (user, score) in enumerate(sorted_scores[:5], start=1):
#                 tk.Label(frame, text=f"{i}. {user} — {score} points",
#                          bg="white", font=("Arial", 13)).pack(pady=3)

#         ttk.Button(frame, text="Back", command=self.main_menu).pack(pady=10)

#     # ---------- LOGOUT ----------
#     def logout(self):
#         self.username = None
#         self.login_screen()


# # ========== RUN APP ==========
# if __name__ == "__main__":
#     root = tk.Tk()
#     app = QuizApp(root)
#     root.mainloop()







































# # import tkinter as tk
# # from tkinter import messagebox
# # import json
# # import random
# # import os

# # USER_FILE = "users.json"
# # SCORE_FILE = "scores.json"

# # # ---------- File Setup ----------
# # if not os.path.exists(USER_FILE):
# #     with open(USER_FILE, "w") as f:
# #         json.dump({}, f)
# # if not os.path.exists(SCORE_FILE):
# #     with open(SCORE_FILE, "w") as f:
# #         json.dump({}, f)

# # # ---------- Helper Functions ----------
# # def load_json(filename):
# #     try:
# #         with open(filename, "r") as f:
# #             data = json.load(f)
# #             return data if isinstance(data, dict) else {}
# #     except:
# #         return {}

# # def save_json(filename, data):
# #     with open(filename, "w") as f:
# #         json.dump(data, f, indent=4)

# # # ---------- Quiz Questions ----------
# # quiz_data = [
# #     {"question": "What is the capital of India?",
# #      "options": ["Mumbai", "Delhi", "Kolkata", "Chennai"], "answer": "Delhi"},
# #     {"question": "Who developed Python?",
# #      "options": ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Bjarne Stroustrup"], "answer": "Guido van Rossum"},
# #     {"question": "Which planet is known as the Red Planet?",
# #      "options": ["Earth", "Venus", "Mars", "Jupiter"], "answer": "Mars"},
# #     {"question": "Which company developed Windows?",
# #      "options": ["Apple", "Microsoft", "IBM", "Google"], "answer": "Microsoft"},
# #     {"question": "What does CPU stand for?",
# #      "options": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Central Processor Utility"], "answer": "Central Processing Unit"},
# # ]

# # # ---------- Tkinter App ----------
# # class QuizApp:
# #     def __init__(self, root):
# #         self.root = root
# #         self.root.title("🎓 Quiz Competition System")
# #         self.root.geometry("600x400")
# #         self.root.configure(bg="#f0f0f0")
# #         self.username = None
# #         self.score = 0
# #         self.current_q = 0
# #         self.questions = []
# #         self.option_vars = []

# #         self.login_screen()

# #     # ---------- LOGIN ----------
# #     def login_screen(self):
# #         self.clear()
# #         tk.Label(self.root, text="🔐 LOGIN", font=("Arial", 20, "bold"), bg="#f0f0f0").pack(pady=10)
# #         tk.Label(self.root, text="Username").pack()
# #         self.user_entry = tk.Entry(self.root)
# #         self.user_entry.pack(pady=5)
# #         tk.Label(self.root, text="Password").pack()
# #         self.pass_entry = tk.Entry(self.root, show="*")
# #         self.pass_entry.pack(pady=5)
# #         tk.Button(self.root, text="Login", bg="#007bff", fg="white", command=self.login).pack(pady=10)
# #         tk.Button(self.root, text="Signup", command=self.signup_screen).pack()

# #     def signup_screen(self):
# #         self.clear()
# #         tk.Label(self.root, text="📝 SIGNUP", font=("Arial", 20, "bold"), bg="#f0f0f0").pack(pady=10)
# #         tk.Label(self.root, text="Create Username").pack()
# #         self.new_user_entry = tk.Entry(self.root)
# #         self.new_user_entry.pack(pady=5)
# #         tk.Label(self.root, text="Create Password").pack()
# #         self.new_pass_entry = tk.Entry(self.root, show="*")
# #         self.new_pass_entry.pack(pady=5)
# #         tk.Button(self.root, text="Register", bg="#28a745", fg="white", command=self.signup).pack(pady=10)
# #         tk.Button(self.root, text="Back to Login", command=self.login_screen).pack()

# #     def signup(self):
# #         users = load_json(USER_FILE)
# #         username = self.new_user_entry.get().strip()
# #         password = self.new_pass_entry.get().strip()

# #         if username in users:
# #             messagebox.showwarning("Error", "Username already exists!")
# #         elif not username or not password:
# #             messagebox.showwarning("Error", "Please fill all fields!")
# #         else:
# #             users[username] = password
# #             save_json(USER_FILE, users)
# #             messagebox.showinfo("Success", "Signup successful! Please log in.")
# #             self.login_screen()

# #     def login(self):
# #         users = load_json(USER_FILE)
# #         username = self.user_entry.get().strip()
# #         password = self.pass_entry.get().strip()

# #         if username in users and users[username] == password:
# #             self.username = username
# #             self.main_menu()
# #         else:
# #             messagebox.showerror("Error", "Invalid username or password!")

# #     # ---------- MAIN MENU ----------
# #     def main_menu(self):
# #         self.clear()
# #         tk.Label(self.root, text=f"🎉 Welcome, {self.username}!", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=20)
# #         tk.Button(self.root, text="Start Quiz", width=20, bg="#007bff", fg="white", command=self.start_quiz).pack(pady=10)
# #         tk.Button(self.root, text="View Leaderboard", width=20, bg="#ffc107", command=self.show_leaderboard).pack(pady=10)
# #         tk.Button(self.root, text="Logout", width=20, bg="#dc3545", fg="white", command=self.logout).pack(pady=10)

# #     # ---------- QUIZ ----------
# #     def start_quiz(self):
# #         self.score = 0
# #         self.current_q = 0
# #         self.questions = random.sample(quiz_data, len(quiz_data))
# #         self.show_question()

# #     def show_question(self):
# #         self.clear()
# #         if self.current_q < len(self.questions):
# #             q = self.questions[self.current_q]
# #             tk.Label(self.root, text=f"Q{self.current_q + 1}. {q['question']}", font=("Arial", 14, "bold"), wraplength=500, bg="#f0f0f0").pack(pady=10)

# #             self.option_vars = []
# #             for opt in q['options']:
# #                 var = tk.Button(self.root, text=opt, width=40, command=lambda o=opt: self.check_answer(o))
# #                 var.pack(pady=5)
# #                 self.option_vars.append(var)
# #         else:
# #             self.finish_quiz()

# #     def check_answer(self, selected):
# #         correct = self.questions[self.current_q]['answer']
# #         if selected == correct:
# #             self.score += 1
# #         self.current_q += 1
# #         self.show_question()

# #     def finish_quiz(self):
# #         scores = load_json(SCORE_FILE)
# #         scores[self.username] = max(scores.get(self.username, 0), self.score)
# #         save_json(SCORE_FILE, scores)

# #         messagebox.showinfo("Quiz Finished", f"You scored {self.score}/{len(self.questions)}!")
# #         self.main_menu()

# #     # ---------- LEADERBOARD ----------
# #     def show_leaderboard(self):
# #         self.clear()
# #         tk.Label(self.root, text="🏆 Leaderboard", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=10)

# #         scores = load_json(SCORE_FILE)
# #         sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)

# #         if not sorted_scores:
# #             tk.Label(self.root, text="No scores yet!", bg="#f0f0f0").pack()
# #         else:
# #             for i, (user, score) in enumerate(sorted_scores[:5], start=1):
# #                 tk.Label(self.root, text=f"{i}. {user} — {score} points", bg="#f0f0f0", font=("Arial", 12)).pack()

# #         tk.Button(self.root, text="Back", bg="#6c757d", fg="white", command=self.main_menu).pack(pady=10)

# #     # ---------- LOGOUT ----------
# #     def logout(self):
# #         self.username = None
# #         self.login_screen()

# #     # ---------- Utility ----------
# #     def clear(self):
# #         for widget in self.root.winfo_children():
# #             widget.destroy()

# # # ---------- Run App ----------
# # if __name__ == "__main__":
# #     root = tk.Tk()
# #     app = QuizApp(root)
# #     root.mainloop()





















# # # import json
# # # import random
# # # import time
# # # import os

# # # USER_FILE = "users.json"
# # # SCORE_FILE = "scores.json"

# # # # Create files if not exist
# # # if not os.path.exists(USER_FILE):
# # #     with open(USER_FILE, "w") as f:
# # #         json.dump({}, f)
# # # if not os.path.exists(SCORE_FILE):
# # #     with open(SCORE_FILE, "w") as f:
# # #         json.dump({}, f)

# # # quiz_data = [
# # #     {
# # #         "question": "What is the capital of India?",
# # #         "options": ["Mumbai", "Delhi", "Kolkata", "Chennai"],
# # #         "answer": "Delhi"
# # #     },
# # #     {
# # #         "question": "Who developed Python?",
# # #         "options": ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Bjarne Stroustrup"],
# # #         "answer": "Guido van Rossum"
# # #     },
# # #     {
# # #         "question": "What does CPU stand for?",
# # #         "options": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Central Processor Utility"],
# # #         "answer": "Central Processing Unit"
# # #     },
# # #     {
# # #         "question": "Which language is used for web apps?",
# # #         "options": ["Python", "JavaScript", "C++", "Java"],
# # #         "answer": "JavaScript"
# # #     },
# # #     {
# # #         "question": "Which company developed Windows?",
# # #         "options": ["Apple", "Microsoft", "IBM", "Google"],
# # #         "answer": "Microsoft"
# # #     },
# # #     {
# # #         "question": "Which planet is known as the Red Planet?",
# # #         "options": ["Earth", "Venus", "Mars", "Jupiter"],
# # #         "answer": "Mars"
# # #     },
# # #     {
# # #         "question": "Who is known as the Father of Computers?",
# # #         "options": ["Alan Turing", "Charles Babbage", "Bill Gates", "Steve Jobs"],
# # #         "answer": "Charles Babbage"
# # #     },
# # #     {
# # #         "question": "Which of the following is not a programming language?",
# # #         "options": ["Python", "HTML", "C++", "Java"],
# # #         "answer": "HTML"
# # #     },
# # #     {
# # #         "question": "What is the national animal of India?",
# # #         "options": ["Peacock", "Tiger", "Elephant", "Lion"],
# # #         "answer": "Tiger"
# # #     },
# # #     {
# # #         "question": "Which is the smallest continent in the world?",
# # #         "options": ["Europe", "Australia", "Antarctica", "South America"],
# # #         "answer": "Australia"
# # #     },
# # #     {
# # #         "question": "Who wrote the national anthem of India?",
# # #         "options": ["Bankim Chandra Chatterjee", "Rabindranath Tagore", "Mahatma Gandhi", "Jawaharlal Nehru"],
# # #         "answer": "Rabindranath Tagore"
# # #     },
# # #     {
# # #         "question": "Which device is used to measure temperature?",
# # #         "options": ["Barometer", "Thermometer", "Hygrometer", "Anemometer"],
# # #         "answer": "Thermometer"
# # #     },
# # #     {
# # #         "question": "Which country is known as the Land of Rising Sun?",
# # #         "options": ["China", "Japan", "Thailand", "Indonesia"],
# # #         "answer": "Japan"
# # #     },
# # #     {
# # #         "question": "Which data structure uses FIFO (First In First Out)?",
# # #         "options": ["Stack", "Queue", "Tree", "Graph"],
# # #         "answer": "Queue"
# # #     },
# # #     {
# # #         "question": "In Python, which keyword is used to define a function?",
# # #         "options": ["func", "define", "def", "function"],
# # #         "answer": "def"
# # #     },
# # #     {
# # #         "question": "Which is the largest ocean on Earth?",
# # #         "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
# # #         "answer": "Pacific Ocean"
# # #     },
# # #     {
# # #         "question": "Who discovered gravity?",
# # #         "options": ["Albert Einstein", "Isaac Newton", "Galileo Galilei", "Nikola Tesla"],
# # #         "answer": "Isaac Newton"
# # #     },
# # #     {
# # #         "question": "Which sport is known as the 'Gentleman's Game'?",
# # #         "options": ["Football", "Cricket", "Tennis", "Golf"],
# # #         "answer": "Cricket"
# # #     },
# # #     {
# # #         "question": "What is the output of 3 + 2 * 2 in Python?",
# # #         "options": ["10", "7", "8", "9"],
# # #         "answer": "7"
# # #     },
# # #     {
# # #         "question": "Which company developed Android OS?",
# # #         "options": ["Apple", "Microsoft", "Google", "Samsung"],
# # #         "answer": "Google"
# # #     }
# # # ]

# # # def load_json(filename):
# # #     """Load data safely from JSON, always return a dictionary."""
# # #     try:
# # #         with open(filename, "r") as f:
# # #             data = json.load(f)
# # #             if isinstance(data, dict):
# # #                 return data
# # #             else:
# # #                 return {}
# # #     except (json.JSONDecodeError, FileNotFoundError):
# # #         return {}

# # # def save_json(filename, data):
# # #     """Save data to JSON file."""
# # #     with open(filename, "w") as f:
# # #         json.dump(data, f, indent=4)

# # # def signup():
# # #     print("\n📝 SIGNUP")
# # #     users = load_json(USER_FILE)
# # #     username = input("Enter a new username: ").strip()

# # #     if username in users:
# # #         print("⚠️ Username already exists. Try logging in!")
# # #         return

# # #     password = input("Create a password: ").strip()
# # #     users[username] = password
# # #     save_json(USER_FILE, users)
# # #     print("✅ Signup successful! You can now log in.\n")

# # # def login():
# # #     print("\n🔐 LOGIN")
# # #     users = load_json(USER_FILE)
# # #     username = input("Enter username: ").strip()
# # #     password = input("Enter password: ").strip()

# # #     if username in users and users[username] == password:
# # #         print(f"🎉 Welcome, {username}!\n")
# # #         return username
# # #     else:
# # #         print("❌ Invalid credentials. Try again.\n")
# # #         return None

# # # def start_quiz(username):
# # #     print("🎯 Quiz Starting... Get ready!\n")
# # #     time.sleep(1)

# # #     score = 0
# # #     questions = quiz_data.copy()
# # #     random.shuffle(questions)

# # #     for i, q in enumerate(questions, start=1):
# # #         print(f"\nQ{i}. {q['question']}")
# # #         for j, opt in enumerate(q['options'], start=1):
# # #             print(f"{j}. {opt}")

# # #         while True:
# # #             try:
# # #                 ans = int(input("👉 Enter your answer (1-4): "))
# # #                 if 1 <= ans <= 4:
# # #                     break
# # #                 else:
# # #                     print("⚠️ Please choose a number between 1 and 4.")
# # #             except ValueError:
# # #                 print("⚠️ Invalid input! Enter a number between 1 and 4.")

# # #         if q['options'][ans - 1] == q['answer']:
# # #             print("✅ Correct!\n")
# # #             score += 1
# # #         else:
# # #             print(f"❌ Wrong! Correct answer: {q['answer']}\n")

# # #         time.sleep(0.7)

# # #     # Update leaderboard
# # #     scores = load_json(SCORE_FILE)
# # #     scores[username] = max(scores.get(username, 0), score)
# # #     save_json(SCORE_FILE, scores)

# # #     print(f"\n🏁 Quiz Over! {username}, your final score is {score}/{len(questions)}.\n")

# # # def show_leaderboard():
# # #     scores = load_json(SCORE_FILE)
# # #     sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)

# # #     print("\n🏆 Leaderboard (Top Players)")
# # #     print("-" * 35)
# # #     if not sorted_scores:
# # #         print("No scores yet. Play a quiz to be the first!")
# # #     else:
# # #         for i, (user, score) in enumerate(sorted_scores[:5], start=1):
# # #             print(f"{i}. {user} — {score} points")
# # #     print("-" * 35, "\n")

# # # def main():
# # #     while True:
# # #         print("===== 🎓 QUIZ COMPETITION SYSTEM =====")
# # #         print("1. Signup")
# # #         print("2. Login")
# # #         print("3. Exit")

# # #         choice = input("Choose an option (1-3): ").strip()

# # #         if choice == "1":
# # #             signup()
# # #         elif choice == "2":
# # #             username = login()
# # #             if username:
# # #                 while True:
# # #                     print("\n🎮 Main Menu:")
# # #                     print("1. Start Quiz")
# # #                     print("2. View Leaderboard")
# # #                     print("3. Logout")

# # #                     sub_choice = input("Choose an option (1-3): ").strip()

# # #                     if sub_choice == "1":
# # #                         start_quiz(username)
# # #                     elif sub_choice == "2":
# # #                         show_leaderboard()
# # #                     elif sub_choice == "3":
# # #                         print("👋 Logged out successfully.\n")
# # #                         break
# # #                     else:
# # #                         print("⚠️ Invalid option!\n")
# # #         elif choice == "3":
# # #             print("🚪 Exiting... Goodbye!")
# # #             break
# # #         else:
# # #             print("⚠️ Invalid choice! Try again.\n")

# # # if __name__ == "__main__":
# # #     main()
