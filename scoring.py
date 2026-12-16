#functions for tracking score 
score = 0
num_questions  = 0

#checks if the answer is correct and updates the score accordingly 
def check_correct(user_answer, expected_answer):
    global score; global num_questions 
    add_to_score = 0 
    num_questions += 1 
    if user_answer == expected_answer:
        add_to_score += 1 
    score += add_to_score 
    return add_to_score #allows the score for each section to be tracked 

def percentage_correct(): 
    global score; global num_questions 
    try:
        percentage = str((score/num_questions) * 100) + "%" #creates a string so that the format the user sees is understandable 
    except ZeroDivisionError: #if no questions are answered
        percentage = "0%"
    return percentage

def overview():
    global score; global num_questions 
    print(f"You answered {num_questions} questions and got {score} correct giving you an overall score of {percentage_correct()}!" )
