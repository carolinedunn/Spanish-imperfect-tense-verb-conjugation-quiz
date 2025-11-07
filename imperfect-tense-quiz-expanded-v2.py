import tkinter as tk
from tkinter import messagebox
import random

# --- Spanish Verb Data (Imperfect Tense) ---
# Format: (Infinitive, English Infinitive, Sentence Prompt with '___', Correct Conjugation, [Distractor 1, Distractor 2, Distractor 3], English Sentence Translation)
VERB_DATA = [
    ("hablar", "to speak", "Yo siempre ___ con mis abuelos los domingos.", "hablaba", ["hablé", "hablaré", "hablo"], "I always used to speak with my grandparents on Sundays."),
    ("comer", "to eat", "Tú ___ muchos dulces cuando eras niño.", "comías", ["comiste", "comerás", "comes"], "You used to eat a lot of candy when you were a child."),
    ("vivir", "to live", "Ella ___ en un pueblo pequeño de joven.", "vivía", ["vivió", "vivirá", "vive"], "She lived/used to live in a small town when she was young."),
    ("ser", "to be", "Nosotros ___ muy unidos en la escuela.", "éramos", ["fuimos", "somos", "seríamos"], "We were very close in school (description)."),
    ("ir", "to go", "Ellos ___ a la playa cada verano.", "iban", ["fueron", "van", "irán"], "They used to go to the beach every summer."),
    ("escribir", "to write", "Ustedes ___ cartas a mano de costumbre.", "escribían", ["escribieron", "escriben", "escribiría"], "You all customarily wrote letters by hand."),
    ("jugar", "to play", "Nosotros ___ con la pelota en el parque.", "jugábamos", ["jugamos", "jugaremos", "jugaban"], "We played/used to play with the ball in the park."),
    ("tener", "to have", "Yo ___ un perro grande de pequeño.", "tenía", ["tuve", "tengo", "tendré"], "I had a big dog when I was little (description/state)."),
    ("ver", "to see", "¿Tú ___ mucho la televisión de niño?", "veías", ["viste", "ves", "verías"], "Did you watch much television as a child?"),
    ("cantar", "to sing", "Las chicas ___ canciones de pop en el coche.", "cantaban", ["cantaron", "cantan", "cantarían"], "The girls sang/used to sing pop songs in the car."),
    ("beber", "to drink", "Mi padre ___ café todas las mañanas.", "bebía", ["bebió", "bebe", "beberá"], "My father drank/used to drink coffee every morning."),
    ("abrir", "to open", "Siempre ___ la puerta antes de tocar el timbre.", "abríamos", ["abrimos", "abriríamos", "abrieron"], "We always opened the door before ringing the doorbell."),
    
    ("conocer", "to know/meet", "Nosotros ___ al profesor de la universidad.", "conocíamos", ["conocimos", "conocemos", "conoceríamos"], "We knew the professor from the university (state of knowing)."),
    ("poner", "to put/set", "Mis hermanos siempre ___ la mesa antes de cenar.", "ponían", ["pusieron", "ponen", "pondrán"], "My siblings always set the table before dinner."),
    ("decir", "to say/tell", "Mi madre ___ que íbamos a visitarla.", "decía", ["dijo", "dirá", "dice"], "My mother was saying/used to say that we were going to visit her."),
    ("trabajar", "to work", "Yo ___ en esa tienda los fines de semana.", "trabajaba", ["trabajé", "trabajaré", "trabajo"], "I worked/used to work at that store on weekends."),
    ("pedir", "to ask for", "Ellos nunca ___ permiso para salir.", "pedían", ["pidieron", "piden", "pedirían"], "They never asked for permission to go out."),
    ("salir", "to go out/leave", "La familia ___ a pasear después de la cena.", "salía", ["salió", "saldrá", "sale"], "The family went out/used to go out for a walk after dinner."),
    ("saber", "to know (fact)", "Él no ___ dónde estaban las llaves.", "sabía", ["supo", "sabrá", "sabe"], "He didn't know where the keys were (state of mind)."),
    ("dar", "to give", "Mis tíos siempre me ___ dulces.", "daban", ["dieron", "dan", "darán"], "My aunt and uncle always gave me sweets."),
    ("volver", "to return", "Tú ___ a casa temprano todos los días.", "volvías", ["volviste", "volverás", "vuelves"], "You returned/used to return home early every day."),
    ("hacer", "to do/make", "Ustedes ___ mucho ruido en la clase.", "hacían", ["hicieron", "harán", "hacen"], "You all made/used to make a lot of noise in class."),
]

QUESTIONS_PER_ROUND = 5

class VerbQuizApp:
    def __init__(self, master):
        self.master = master
        master.title("Imperfect Tense Practice")
        master.geometry("650x550") # Slightly larger window to accommodate more text
        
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
        
        # 2. Question Prompt Label (will show the sentence)
        self.prompt_label = tk.Label(master, text="", font=('Arial', 18), wraplength=600, justify=tk.CENTER)
        self.prompt_label.grid(row=1, column=0, pady=10)

        # 3. Answer Buttons Frame (Hidden on start, shown during quiz)
        self.button_frame = tk.Frame(master)
        self.button_frame.grid(row=2, column=0, pady=10, padx=10) 
        
        self.answer_buttons = []
        for i in range(4):
            btn = tk.Button(
                self.button_frame, 
                text=f"Option {i+1}", 
                command=lambda i=i: self.check_answer(self.answer_buttons[i].cget('text')),
                font=('Arial', 16),
                width=18, 
                height=2,
                bg='#f0f0f0',
                activebackground='#d0d0d0'
            )
            self.answer_buttons.append(btn)
            btn.grid(row=i // 2, column=i % 2, padx=10, pady=5)
            
        # 4. Control Buttons Frame
        self.control_frame = tk.Frame(master)
        self.control_frame.grid(row=3, column=0, pady=20)
        
        # Control Buttons (Start and Quit) - Same standardized size
        standard_width = 18
        standard_font = ('Arial', 16, 'bold')

        self.start_button = tk.Button(
            self.control_frame, 
            text="Start Quiz", 
            command=self.start_quiz, 
            font=standard_font, 
            bg='#28a745', 
            fg='white', 
            activebackground='#1e7e34', 
            width=standard_width
        )
        self.start_button.pack(side=tk.LEFT, padx=10)

        self.quit_button = tk.Button(
            self.control_frame, 
            text="Quit App", 
            command=master.quit, 
            font=standard_font, 
            bg='#dc3545', 
            fg='white', 
            activebackground='#c82333', 
            width=standard_width
        )
        self.quit_button.pack(side=tk.LEFT, padx=10)
        
        self.action_button = None # Used for 'Next Question' or 'Continue'
        self.reset_ui_for_start()

    def reset_ui_for_start(self):
        """Sets the UI state for the initial screen (hiding answer buttons)."""
        self.prompt_label.config(text="Spanish Imperfect Tense Quiz", font=('Arial', 24, 'bold'))
        self.status_label.config(text=f"Conjugate {QUESTIONS_PER_ROUND} verbs based on the sentence context.", font=('Arial', 14))
        self.start_button.config(text="Start Quiz", state=tk.NORMAL)
        
        # Hide the answer buttons frame 
        self.button_frame.grid_remove() 
        
        # Ensure control buttons are packed correctly
        self.start_button.pack(side=tk.LEFT, padx=10)
        self.quit_button.pack(side=tk.LEFT, padx=10)

        if self.action_button:
            self.action_button.destroy()


    def start_quiz(self):
        """Initializes game state and starts the first question."""
        self.current_score = 0
        self.question_count = 0
        
        # Select and shuffle unique questions for the round
        self.questions_list = random.sample(VERB_DATA, min(QUESTIONS_PER_ROUND, len(VERB_DATA)))
        
        self.start_button.config(state=tk.DISABLED) # Disable start button during play
        self.button_frame.grid() # Show the answer buttons frame
        
        self.load_question()

    def load_question(self):
        """Loads a new question, updates the prompt, and sets button texts."""
        if self.question_count >= QUESTIONS_PER_ROUND:
            self.show_results()
            return

        self.question_count += 1
        
        # Get the next question's data (Infinitive, Sentence, Correct, Distractors)
        self.current_question_data = self.questions_list[self.question_count - 1]
        
        # Update labels
        self.status_label.config(text=f"Question {self.question_count} of {QUESTIONS_PER_ROUND} | Score: {self.current_score}", fg='#0056b3')
        
        # Extract sentence for display
        sentence = self.current_question_data[2]
        self.prompt_label.config(text=sentence, fg='black', font=('Arial', 18))

        # Create and shuffle choices
        correct_answer = self.current_question_data[3]
        distractors = self.current_question_data[4]
        choices = [correct_answer] + distractors
        random.shuffle(choices)
        
        # Update buttons
        for i, choice in enumerate(choices):
            self.answer_buttons[i].config(text=choice, state=tk.NORMAL, bg='#f0f0f0', fg='black')
        
        # Ensure Start/Quit buttons are hidden during the quiz
        self.start_button.pack_forget()
        self.quit_button.pack_forget()


    def check_answer(self, user_answer):
        """Checks the user's selected answer, shows feedback, and presents the Next/Continue button."""
        # Extract all elements from the data tuple
        infinitive, english_infinitive, sentence, correct_answer, distractors, english_sentence = self.current_question_data
        
        is_correct = (user_answer == correct_answer)
        
        # Disable all answer buttons and reset color
        for btn in self.answer_buttons:
            btn.config(state=tk.DISABLED, bg='#e9ecef', fg='#6c757d') 
            
        # Highlight the user's selected choice
        for btn in self.answer_buttons:
            if btn.cget('text') == user_answer:
                btn.config(bg='#ffc107', fg='black') 
            
        if is_correct:
            self.current_score += 1
            feedback_title = "¡Correcto!"
            color = '#28a745'
        else:
            feedback_title = "¡Incorrecto!"
            color = '#dc3545'
            
        # Update Status Label (Score update)
        self.status_label.config(
            text=f"Question {self.question_count} of {QUESTIONS_PER_ROUND} | Score: {self.current_score}", 
            fg=color
        )
        
        # Detailed Feedback Message Construction
        feedback_msg = (
            f"{feedback_title}\n\n"
            f"The correct Imperfect Tense form is: **{correct_answer}**.\n\n"
            f"**Verb:** {infinitive} ({english_infinitive})\n"
            f"**Translation:** \"{english_sentence}\""
        )
            
        # Update prompt with detailed feedback
        self.prompt_label.config(text=feedback_msg, font=('Arial', 16), fg=color)

        # Determine button action based on whether this is the last question
        if self.question_count < QUESTIONS_PER_ROUND:
            button_text = "Next Question >>"
            button_command = self.next_question
        else:
            # Change to "Continue" on the last question 
            button_text = "Continue" 
            button_command = self.next_question 
        
        # Create and display the action button
        self.action_button = tk.Button(
            self.control_frame, 
            text=button_text, 
            command=button_command, 
            font=('Arial', 16, 'bold'), 
            bg='#007bff', 
            fg='white', 
            activebackground='#0056b3',
            width=18
        )
        self.action_button.pack(padx=10)


    def next_question(self):
        """Destroys the action button and loads the next question or results."""
        if self.action_button:
            self.action_button.destroy()
        self.load_question()


    def show_results(self):
        """Displays the final score and prompts for continuation."""
        final_message = f"Round Complete!\nYour final score is: {self.current_score} out of {QUESTIONS_PER_ROUND}"
        
        self.status_label.config(text=final_message, font=('Arial', 18, 'bold'), fg='#0056b3')
        self.prompt_label.config(text="Do you want to continue practicing the Imperfect Tense?", font=('Arial', 16))
        
        # Hide answer buttons
        self.button_frame.grid_remove() 

        # Show control buttons (Play Again and Quit)
        self.start_button.config(text="Play Again", command=self.start_quiz, state=tk.NORMAL)
        self.start_button.pack(side=tk.LEFT, padx=10)
        self.quit_button.pack(side=tk.LEFT, padx=10)

# --- Main execution block ---
if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = VerbQuizApp(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
