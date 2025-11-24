
QUANTITY_PROMPT = """Out of these 8 habits, how many did you complete today?
         Habits                                       Points
    1. Wake up before 9 AM                              10
    2. Exercise for 20 minutes                          25
    3. Take a shower                                     5
    4. Pray/Reading Plan complete for today             10
    5. Follow work schedule                             10
    6. No splurge                                       20
    7. No sugary drinks or chips                         5
    8. Sleep before 1 AM                                15
Enter completed ones as comma separated values between 1 and 8: 
eg.) 1,2,3,4,5,6,7,8
"""

habit_chart = {
    "1": ["Wake up early", 15],
    "2": ["Exercise", 30], 
    "3": ["Shower", 5],
    "4": ["Pray/Read", 10],
    "5": ["Work Schedule", 10],
    "6": ["No Splurge", 10],
    "7": ["No Sugar/Chips", 5],
    "8": ["Sleep Early", 15]
}

def getScore(habits_done):
    score = 0
    for habit in habits_done:
        if habit in habit_chart:
            score += habit_chart[habit][1]
    return score

# # Test this function:
# sample_habits = ["1", "2", "3", "5", "7"]
# print(getScore(sample_habits))