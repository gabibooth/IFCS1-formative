#stores the different question themes 

#imports
from scoring import check_correct

#define the question sets for each theme as a 2d array
history_questions = [["1. In what year did the First World War begin? ","1914"],["2. Who was the first Tudor monarch? ","henry vii"], ["3. Which ancient civilisation built Machu Picchu? ", "incas"],["4. What was the name of the ship that sank on its maiden voyage in 1912? ", "titanic"], ["5. Who was the British Prime Minister for most of the Second World War? ","winston churchill"]]
geography_questions = [["1. What is the largest country in the world by land area? ","russia"],["2. Which river flows through Egypt and is traditionally considered the longest river in the world? ","nile"], ["3. What is the capital of Australia? ", "canberra"],["4. Which continent contains the most countries? ", "africa"], ["5. What is the name of the world's largest desert? ","antarctica"]]
literature_and_arts_questions = [["1. Who wrote Pride and Prejudice? ","jane austen"],["2. Which artist painted The Starry Night? ","van gogh"], ["3. What is the name of the fictional detective created by Arthur Conan Doyle? ", "sherlock holmes"],["4. Which Shakespeare play features the characters Rosencrantz and Guildenstern? ", "hamlet"], ["5. Which artistic movement is Salvador Dali most famously associated with? ","surrealism"]]
sports_questions = [["1. What country hosted the 2016 Summer Olympic Games? ","brazil"],["2. What surface is traditionally used for the Wimbledon tennis championships? ","grass"], ["3. What is the length of one lap of a standard athletics track? ", "400 metres"],["4. What is the name of the annual golf tournament between the US and Europe? ", "ryder cup"], ["5. How many players a side are there in a football game? ","11"]]
science_and_nature_questions = [["1. What is the chemical symbol for potassium? ","k"],["2. Which planet in our solar system has the most moons? ","saturn"], ["3. What is the name of the process by which plants convert sunlight into chemical energy? ", "photosynthesis"],["4. What is the largest organ in the human body? ", "skin"], ["5. What is the hardest naturally occurring substance on Earth? ","diamond"]]

def ask_questions(questions):
    correct = 0
    for question in range(len(questions)): 
        #converts user answer to lowercase and strips surrounding spaces to standardise answers
        user_answer = input("\n" + questions[question][0]).lower().strip()
        correct += check_correct(user_answer, questions[question][1])
    return correct 
