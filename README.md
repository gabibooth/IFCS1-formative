# IFCS1-formative
## Quiz

### Overview 
This application is a simple quiz built in python that allows a user to choose a theme, answer questions and give them a score that reflects the answers they got correct 

### How to use the app
1. run the code 
2. follow the on-screen instructions 
3. the quiz will give scores after every 5 questions to let you know how you're doing 
4. when you choose to end the quiz (entering 0) you will get an overview of your performance 

### Technical Doccumentation 
The application is written in Python and uses modules and functions to separate different parts of the program 
- question themes are selected by the user and then hard-coded questions are given to the user based on the selected theme 
- answers are checked by a function that compares the user input to the expected answer
- scores are tracked for individual questions in the ask_questions function by keeping a count of how many answers the user has entered correctly 
- overall score is tracked in the check_answer function by keeping track of the total number of correct answers and the total number of questions answered 
- the main module controls the sequence of the code and calls the appropriate functions at the appropriate times
