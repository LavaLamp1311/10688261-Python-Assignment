import time
import random as r

correctAnswer = 0
integerList = []
score = 0

def random_list(quantity, minimum, maximum):
    for i in range(quantity):
        number = r.randint(minimum, maximum)
        integerList.append(number)

def ask_question():
    X = sum(integerList) / len(integerList)
    Y = r.randint(1, len(integerList))
    Z = r.randint(1, len(integerList))
    questionList = ["What is the sum of the numbers in this list?", "What is the difference between the minimum and maximum numbers in this list?",
                    "How many numbers in this list are higher than " + X + "?", "What is the product of the numbers in positions " +  Y  + "and " + Z + "in this list?"]
    questionID = r.randint(1,4)
    if questionID = 1:
        correctAnswer = sum(integerList)
    if questionID = 2:
        correctAnswer = max(integerList) - min(integerList)
    if questionID = 3:
        for number in integerList:
            if number > X:
                correctAnswer += 1
    if questionID = 4:
        correctAnswer = X * Y
    return questionList[questionID]
    
