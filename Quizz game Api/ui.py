
from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizInterface:
    def __init__(self , quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizler")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)

        self.canvas = Canvas(
            width=400,
            height=350,
            bg="white",
            highlightthickness=0
        )
        self.title_text = self.canvas.create_text(

            200 , 170, 
            width = 375 , 
            text= "Title" , 
            fill = "black" , 
            font=("Arial", 12 , "italic" ,)
        )
        self.canvas.grid(column=0, row=1, columnspan=3)

        self.score_label = Label(text="Score: 0", bg=THEME_COLOR, fg="white")
        self.score_label.grid(column=2, row=0)

        self.true_img = PhotoImage(
            file="K:/Every Day work/Quizz game Api/images/true.png"
        )


        self.true_image = Button(
            self.window,
            image=self.true_img,
            borderwidth=4,
            highlightthickness=0,
            bg=THEME_COLOR,
            activebackground=THEME_COLOR, 
            command= self.true_pressed,
        )
        self.true_image.grid(column=0, row=3)
        
        
        self.false_img = PhotoImage(
            file="K:/Every Day work/Quizz game Api/images/false.png"
        )
        
        self.false_image = Button(
            self.window,
            image=self.false_img,
            borderwidth=4,
            highlightthickness=0,
            bg=THEME_COLOR,
            activebackground=THEME_COLOR,
            command = self.false_pressed,
        )
        self.false_image.grid(column=2, row=3)
        self.get_next_question()

        self.window.mainloop()
    def get_next_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            
            self.score_label.config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.title_text , text = q_text)
        else:
            self.canvas.itemconfig(self.title_text, text="You have come to the end End of Questions")
            self.true_pressed.config(state="Disabled")
            self.false_pressed.config(state="Disabled")
    def true_pressed(self):
        self.give_feedback(self.quiz.check_answer("True"))

    def false_pressed(self):
        self.give_feedback(self.quiz.check_answer("True"))

    def give_feedback(self, isright):
        if isright:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000 , self.get_next_question)
            