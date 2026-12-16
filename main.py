#main body

#import functions
from questions import ask_questions, history_questions, geography_questions, literature_and_arts_questions, sports_questions, science_and_nature_questions 
from scoring import overview 
from time import sleep 

#constants 
NUM_THEMES = 5
THEMES_DICT = {
    1: "History", 2: "Geography", 3: "Literature and Arts", 4: "Sports", 5: "Science and Nature"
}

#set up variables
themes_asked = []
stop = False 


#welcome
print("Welcome to the quiz!\n")
sleep(1)

#get theme and ask corresponding questions 
#continues until either the user chooses to stop or all 5 themes have been completed
while not stop and len(themes_asked) < NUM_THEMES: 
    try:
        theme_num = int(input ("Please select a theme for your questions (1-5 or 0 to end the quiz) \n1. History \n2. Geography \n3. Literature and Arts \n4. Sports \n5. Science and Nature \np.s each theme can only be chosen once, good luck!"))
        if theme_num == 0:
            stop = True 

        elif theme_num  < 0 or theme_num > 5: 
            print ("\nPlease enter a number between 0 and 5.")
            sleep(1)

        else:
            theme = THEMES_DICT.get(theme_num) 
            #prevents theme being chosen more than once
            if theme not in themes_asked: 
                themes_asked.append(theme)
                if theme == "History":
                    correct = ask_questions(history_questions)
                elif theme == "Geography":
                    correct = ask_questions(geography_questions)
                elif theme == "Literature and Arts":
                    correct = ask_questions(literature_and_arts_questions) 
                elif theme == "Sports":
                    correct = ask_questions(sports_questions)
                else:
                    correct = ask_questions(science_and_nature_questions)

                print(f"\nYou got {correct} out of 5 in the {theme} questions\n") 
                sleep(2) #gives the user time to read their score 
            else:
                print("\nPlease select a theme you haven't completed yet.")
                sleep(1)
            
    
    except ValueError: 
        print ("\nPlease make sure you enter an integer")
        sleep(1)

#ending message containing their score 
print ("\nThanks for playing the quiz!")
overview()