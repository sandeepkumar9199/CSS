# import random
# import time

# class KBCGame:
#     def __init__(self):
#         self.questions = [
#             {
#                 "question": "What is the capital of France?",
#                 "options": ["A) London", "B) Berlin", "C) Paris", "D) Madrid"],
#                 "answer": "C",
#                 "prize": 1000
#             },
#             {
#                 "question": "Who wrote 'Hamlet'?",
#                 "options": ["A) Charles Dickens", "B) William Shakespeare", "C) Mark Twain", "D) Leo Tolstoy"],
#                 "answer": "B",
#                 "prize": 2000
#             },
#             # Add more questions as needed
#         ]
#         self.current_prize = 0
#         self.lifelines = {
#             "50:50": True,
#             "audience_poll": True,
#         }
    
#     def ask_question(self, question):
#         print(question["question"])
#         for option in question["options"]:
#             print(option)
    
#     def use_50_50(self, question):
#         correct_answer = question["answer"]
#         options = question["options"]
#         wrong_answers = [opt[0] for opt in options if opt[0] != correct_answer]
#         random.shuffle(wrong_answers)
#         options_to_remove = wrong_answers[:2]
#         new_options = [opt for opt in options if opt[0] not in options_to_remove]
#         return new_options
    
#     def audience_poll(self, question):
#         options = question["options"]
#         poll_results = {opt[0]: random.randint(0, 100) for opt in options}
#         poll_results[question["answer"]] += random.randint(10, 30)  # Increase chance for correct answer
#         sorted_poll = sorted(poll_results.items(), key=lambda x: x[1], reverse=True)
#         return sorted_poll
    
#     def play(self):
#         print("Welcome to Kaun Banega Crorepati!")
#         for question in self.questions:
#             self.ask_question(question)
#             lifeline_used = False
            
#             while True:
#                 answer = input("Your answer (or type '50:50' or 'poll' for lifelines): ").strip().upper()
                
#                 if answer == "50:50" and self.lifelines["50:50"]:
#                     self.lifelines["50:50"] = False
#                     new_options = self.use_50_50(question)
#                     for option in new_options:
#                         print(option)
#                     continue
#                 elif answer == "POLL" and self.lifelines["audience_poll"]:
#                     self.lifelines["audience_poll"] = False
#                     poll = self.audience_poll(question)
#                     for opt, percent in poll:
#                         print(f"{opt}) {percent}%")
#                     continue
#                 elif answer == question["answer"]:
#                     self.current_prize += question["prize"]
#                     print(f"Correct! You've won {self.current_prize} so far.")
#                     break
#                 else:
#                     print("Incorrect answer. Game over.")
#                     print(f"You've won {self.current_prize}.")
#                     return
#         print(f"Congratulations! You've won {self.current_prize}!")

# if __name__ == "__main__":
#     game = KBCGame()
#     game.play()

# Sample Questions (You can add more!)
# questions = [
#     {
#         "question": "What is the capital of India?",
#         "options": ["Delhi", "Mumbai", "Kolkata", "Chennai"],
#         "answer": "Delhi"
#     },
#     {
#         "question": "Which planet is known as the Red Planet?",
#         "options": ["Earth", "Mars", "Venus", "Jupiter"],
#         "answer": "Mars"
#     },
#     # Add more questions here...
# ]

# # Initialize the user's score
# score = 0

# # Function to display a question and get the user's answer
# def ask_question(question_data):
#     print(question_data["question"])
#     for i, option in enumerate(question_data["options"], start=1):
#         print(f"{i}. {option}")
#     user_choice = int(input("Enter your choice (1/2/3/4): "))
#     if user_choice == question_data["options"].index(question_data["answer"]) + 1:
#         print("Correct! 🎉")
#         return True
#     else:
#         print(f"Oops! The correct answer was {question_data['answer']}.")
#         return False

# # Main game loop
# for q in questions:
#     if ask_question(q):
#         score += 1

# # Display the final score
# print(f"\nYour total score: {score} out of {len(questions)}")

# x= 5+3%2
# print(x)

# x=10//4
# print(x)

# x=3*'ab'
# print(3*'ab')

print(bool(0))

x =10
x+=5
print(x)