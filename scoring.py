#functions to do with keeping track of score 
score = 0
num_questions  = 0

#checks if answer is correct and then updates score accordingly 
def check_correct(user_answer, expected_answer):
    global score; global num_questions 
    add_to_score = 0 
    num_questions += 1 
    if user_answer == expected_answer:
        add_to_score += 1 
    score += add_to_score #updates overall score 
    return add_to_score #allows the score for each section to be tracked 

#uses the overall score and overall questions asked to work out an overall percentage
def percentage_correct(): 
    global score; global num_questions 
    try:
        percentage = str((score/num_questions) * 100) + "%" #creates a string so that the format the user sees is understandable 
    except ZeroDivisionError:
        percentage = "0%"
    return percentage

#create a sentence to display at the end to summarise the user's performance in the quiz
def overview():
    global score; global num_questions 
    print(f"You answered {num_questions} questions and got {score} correct giving you an overall score of {percentage_correct()}!" )
