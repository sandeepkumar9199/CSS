import random
import time

class KBCGame:
    def __init__(self):
        self.questions = [
            {
                "question": "What is the capital of France?",
                "options": ["A) London", "B) Berlin", "C) Paris", "D) Madrid"],
                "answer": "C",
                "prize": 1000
            },
            {
                "question": "Who wrote 'Hamlet'?",
                "options": ["A) Charles Dickens", "B) William Shakespeare", "C) Mark Twain", "D) Leo Tolstoy"],
                "answer": "B",
                "prize": 2000
            },
            {
                "question": "What is the smallest planet in our solar system?",
                "options": ["A) Earth", "B) Mars", "C) Mercury", "D) Venus"],
                "answer": "C",
                "prize": 3000
            },
            {
                "question": "What is the boiling point of water?",
                "options": ["A) 90°C", "B) 100°C", "C) 110°C", "D) 120°C"],
                "answer": "B",
                "prize": 5000
            },
            {
                "question": "Who painted the Mona Lisa?",
                "options": ["A) Vincent Van Gogh", "B) Pablo Picasso", "C) Leonardo da Vinci", "D) Claude Monet"],
                "answer": "C",
                "prize": 10000
            },
            {
                "question": "Which planet is known as the Red Planet?",
                "options": ["A) Earth", "B) Mars", "C) Jupiter", "D) Saturn"],
                "answer": "B",
                "prize": 20000
            },
            {
                "question": "What is the chemical symbol for gold?",
                "options": ["A) Au", "B) Ag", "C) Pb", "D) Fe"],
                "answer": "A",
                "prize": 40000
            },
            {
                "question": "Who is known as the father of computers?",
                "options": ["A) Charles Babbage", "B) Alan Turing", "C) John von Neumann", "D) Thomas Edison"],
                "answer": "A",
                "prize": 80000
            },
            {
                "question": "What is the capital of Japan?",
                "options": ["A) Beijing", "B) Seoul", "C) Tokyo", "D) Bangkok"],
                "answer": "C",
                "prize": 160000
            },
            {
                "question": "What is the largest ocean on Earth?",
                "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
                "answer": "D",
                "prize": 320000
            }
        ]
        self.current_prize = 0
        self.lifelines = {
            "50:50": True,
            "audience_poll": True,
            "phone_a_friend": True,
            "flip_the_question": True
        }
        self.flipped_question = None

    def ask_question(self, question):
        print("\n" + question["question"])
        for option in question["options"]:
            print(option)
    
    def use_50_50(self, question):
        correct_answer = question["answer"]
        options = question["options"]
        wrong_answers = [opt[0] for opt in options if opt[0] != correct_answer]
        random.shuffle(wrong_answers)
        options_to_remove = wrong_answers[:2]
        new_options = [opt for opt in options if opt[0] not in options_to_remove]
        return new_options
    
    def audience_poll(self, question):
        options = question["options"]
        poll_results = {opt[0]: random.randint(0, 100) for opt in options}
        poll_results[question["answer"]] += random.randint(10, 30)  # Increase chance for correct answer
        sorted_poll = sorted(poll_results.items(), key=lambda x: x[1], reverse=True)
        return sorted_poll
    
    def phone_a_friend(self, question):
        options = question["options"]
        friend_answer = random.choice(options)
        return friend_answer
    
    def flip_question(self):
        new_question = random.choice([q for q in self.questions if q != self.flipped_question])
        self.flipped_question = new_question
        return new_question

    def play(self):
        print("Welcome to Kaun Banega Crorepati!\n")
        for question in self.questions:
            self.ask_question(question)
            self.flipped_question = question
            lifeline_used = False
            
            while True:
                answer = input("Your answer (or type '50:50', 'poll', 'phone', 'flip' for lifelines): ").strip().upper()
                
                if answer == "50:50" and self.lifelines["50:50"]:
                    self.lifelines["50:50"] = False
                    new_options = self.use_50_50(question)
                    for option in new_options:
                        print(option)
                    continue
                elif answer == "POLL" and self.lifelines["audience_poll"]:
                    self.lifelines["audience_poll"] = False
                    poll = self.audience_poll(question)
                    for opt, percent in poll:
                        print(f"{opt}) {percent}%")
                    continue
                elif answer == "PHONE" and self.lifelines["phone_a_friend"]:
                    self.lifelines["phone_a_friend"] = False
                    friend_answer = self.phone_a_friend(question)
                    print(f"Your friend thinks the answer is: {friend_answer}")
                    continue
                elif answer == "FLIP" and self.lifelines["flip_the_question"]:
                    self.lifelines["flip_the_question"] = False
                    new_question = self.flip_question()
                    print("Question flipped! Here's your new question:")
                    self.ask_question(new_question)
                    question = new_question
                    continue
                elif answer == question["answer"]:
                    self.current_prize += question["prize"]
                    print(f"Correct! You've won {self.current_prize} so far.")
                    break
                else:
                    print("Incorrect answer. Game over.")
                    print(f"You've won {self.current_prize}.")
                    return
        print(f"Congratulations! You've won {self.current_prize}!")

if __name__ == "__main__":
    game = KBCGame()
    game.play()
