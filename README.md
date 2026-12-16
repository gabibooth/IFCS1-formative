# IFCS1-formative
## Quiz

### Overview 
This application is a simple quiz built in Python that allows a user to choose a theme, answer questions and receive a score based on the number of questions theyanswer correctly. 

### How to use the app
1. Run the code 
2. Follow the on-screen instructions 
3. The quiz will display a score once each theme is completed showing how many of the 5 questions in the theme that the user answered correctly.
4. when you choose to end the quiz by entering 0, you will receive an overview of your performance. 

### Technical Documentation 
The application is written in Python and uses modules and functions to separate different parts of the program 
- Question themes are selected by the user, and hard-coded questions are then presented to the user based on the selected theme 
- Answers are checked by a function that compares the user's input to the expected answer
- Scores for individual themes are tracked in the ask_questions function by keeping a count of how many questions the user answers correctly
- The overall score is tracked in the check_correct function by keeping track of the total number of correct answers and the total number of questions answered 
- The main module controls the flow of the program and calls the appropriate functions at the appropriate times

### Limitations
The program requires the user's input to match the expected answer exactly, even though there may be more than one way to express the answer. For example, an expected answer may be 'winston churchill', and a user may input 'churchill', which would be correct but not recognised as correct by the program.