import tkinter as tk
from tkinter import messagebox
import random

# --- Spanish Verb Data (Imperfect Tense) ---
# Format: (Infinitive, Subject, Correct Conjugation, [Distractor 1, Distractor 2, Distractor 3])
# Distractors are intentionally chosen to be other tenses or incorrect forms.
VERB_DATA = [
    ("hablar (to speak)", "Yo", "hablaba", ["hablé", "hablaré", "hablo"]),
    ("comer (to eat)", "Tú", "comías", ["comiste", "comerás", "comes"]),
    ("vivir (to live)", "Él/Ella/Ud.", "vivía", ["vivió", "vivirá", "vive"]),
    ("ser (to be - irregular)", "Nosotros", "éramos", ["fuimos", "somos", "seríamos"]),
    ("ir (to go - irregular)", "Ellos/Uds.", "iban", ["fueron", "van", "irán"]),
    ("escribir (to write)", "Ustedes", "escribían", ["escribieron", "escriben", "escribiría"]),
    ("jugar (to play)", "Nosotros", "jugábamos", ["jugamos", "jugaremos", "jugaban"]),
    ("tener (to have)", "Yo", "tenía", ["tuve", "tengo", "tendré"]),
    ("ver (to see - irregular)", "Tú", "veías", ["viste", "ves", "verías"]),
    ("cantar (to sing)", "Ellos/Uds.", "cantaban", ["cantaron", "cantan", "cantarían"]),
    ("beber (to drink)", "Ella", "bebía", ["bebió", "bebe", "beberá"]),
    ("abrir (to open)", "Nosotros", "abríamos", ["abrimos", "abriríamos", "abrieron"]),
]

QUESTIONS_PER_ROUND = 5

class VerbQuizApp:
    def __init__(self, master):
        self.master = master
        master.title("Imperfect Tense Practice")
        master.geometry("600x450")
        
        # Configure grid to be responsive
        master.grid_rowconfigure(0, weight=1)
        master.grid_rowconfigure(5, weight=1)
        master.grid_columnconfigure(0, weight=1)
        
        # Initialize Game State
        self.current_score = 0
        self.question_count = 0
        self.questions_list = []
        self.current_question_data = None
        
        # --- UI Elements ---
        
        # 1. Score and Status Label
        self.status_label = tk.Label(master, text="Welcome! Ready to practice?", font=('Arial', 14, 'bold'), fg='#0056b3')
        self.status_label.grid(row=0, column=0, pady=(20, 10), sticky="s")
        
        # 2. Question Prompt Label
        self.prompt_label = tk.Label(master, text="", font=('Arial', 18), wraplength=550)
        self.prompt_label.grid(row=1, column=0, pady=10)

        # 3. Answer Buttons Frame
        self.button_frame = tk.Frame(master)
        self.button_frame.grid(row=2, column=0, pady=10, padx=10)
        
        self.answer_buttons = []
        for i in range(4):
            btn = tk.Button(
                self.button_frame, 
                text=f"Option {i+1}", 
                command=lambda i=i: self.check_answer(self.answer_buttons[i].cget('text')),
                font=('Arial', 16),
                width=15, 
                height=2,
                bg='#f0f0f0',
                activebackground='#d0d0d0'
            )
            self.answer_buttons.append(btn)
            btn.grid(row=i // 2, column=i % 2, padx=10, pady=5)
            
        # 4. Control Buttons Frame
        self.control_frame = tk.Frame(master)
        self.control_frame.grid(row=3, column=0, pady=20)
        
        self.start_button = tk.Button(
            self.control_frame, 
            text="Start Quiz", 
            command=self.start_quiz, 
            font=('Arial', 16, 'bold'), 
            bg='#28a745', 
            fg='white', 
            activebackground='#1e7e34', 
            width=15
        )
        self.start_button.pack(side=tk.LEFT, padx=10)

        self.quit_button = tk.Button(
            self.control_frame, 
            text="Quit App", 
            command=master.quit, 
            font=('Arial', 14), 
            bg='#dc3545', 
            fg='white', 
            activebackground='#c82333', 
            width=15
        )
        self.quit_button.pack(side=tk.LEFT, padx=10)
        
        self.reset_ui_for_start()

    def reset_ui_for_start(self):
        """Sets the UI state for the initial screen."""
        self.prompt_label.config(text="Spanish Imperfect Tense Quiz", font=('Arial', 24, 'bold'))
        self.status_label.config(text=f"Conjugate {QUESTIONS_PER_ROUND} verbs.\nFocus: Imperfect Tense (Past Actions/Descriptions)", font=('Arial', 14))
        self.start_button.config(text="Start Quiz", state=tk.NORMAL)
        for btn in self.answer_buttons:
            btn.config(text="", state=tk.DISABLED)

    def start_quiz(self):
        """Initializes game state and starts the first question."""
        self.current_score = 0
        self.question_count = 0
        # Select and shuffle unique questions for the round
        self.questions_list = random.sample(VERB_DATA, min(QUESTIONS_PER_ROUND, len(VERB_DATA)))
        self.start_button.config(state=tk.DISABLED) # Disable start button during play
        self.load_question()

    def load_question(self):
        """Loads a new question, updates the prompt, and sets button texts."""
        if self.question_count >= QUESTIONS_PER_ROUND:
            self.show_results()
            return

        self.question_count += 1
        
        # Get the next question's data
        self.current_question_data = self.questions_list[self.question_count - 1]
        infinitive, subject, correct_answer, distractors = self.current_question_data
        
        # Update labels
        self.status_label.config(text=f"Question {self.question_count} of {QUESTIONS_PER_ROUND} | Score: {self.current_score}", fg='#0056b3')
        self.prompt_label.config(text=f"Conjugate the verb '{infinitive}' for the subject '{subject}'")

        # Create and shuffle choices
        choices = [correct_answer] + distractors
        random.shuffle(choices)
        
        # Update buttons
        for i, choice in enumerate(choices):
            self.answer_buttons[i].config(text=choice, state=tk.NORMAL, bg='#f0f0f0', fg='black')

    def check_answer(self, user_answer):
        """Checks the user's selected answer against the correct one."""
        infinitive, subject, correct_answer, distractors = self.current_question_data
        
        is_correct = (user_answer == correct_answer)
        
        if is_correct:
            self.current_score += 1
            feedback_msg = "¡Correcto!"
            color = '#28a745'
        else:
            feedback_msg = f"Incorrecto. The answer for {infinitive} ({subject}) is: {correct_answer}"
            color = '#dc3545'
            
        # Give visual feedback on the button pressed
        for btn in self.answer_buttons:
            if btn.cget('text') == user_answer:
                btn.config(bg=color, fg='white')
            btn.config(state=tk.DISABLED)
            
        # Temporarily show feedback before moving to the next question
        self.prompt_label.config(text=feedback_msg, font=('Arial', 16, 'bold'))
        self.master.after(1500, self.load_question) # Wait 1.5 seconds then load the next question

    def show_results(self):
        """Displays the final score and prompts for continuation."""
        final_message = f"Round Complete!\nYour final score is: {self.current_score} out of {QUESTIONS_PER_ROUND}"
        
        self.status_label.config(text=final_message, font=('Arial', 18, 'bold'), fg='#0056b3')
        self.prompt_label.config(text="Do you want to continue practicing?", font=('Arial', 16))
        
        # Hide answer buttons
        for btn in self.answer_buttons:
            btn.config(text="", state=tk.DISABLED)

        # Show control buttons (Play Again and Quit)
        self.start_button.config(text="Play Again", command=self.start_quiz, state=tk.NORMAL)
        self.start_button.pack(side=tk.LEFT, padx=10) # Ensure it's visible in control_frame

# --- Main execution block ---
if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = VerbQuizApp(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
