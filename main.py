# Typing Speed Tester 

import time # For measuring time taken to type
import random # For selecting random sentences

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Typing is a skill that improves with practice.",
    "Python is a versatile programming language.",
    "A journey of a thousand miles begins with a single step.",
    "This is the way for us to reference the object in our class.",
]

def measure_accuracy(user_input, test_sentence):
    user_words = user_input.split()
    test_words = test_sentence.split()
    correct_words = sum(1 for u, t in zip(user_words, test_words) if u == t)
    total_words = len(test_words)
    accuracy = (correct_words / total_words) * 100 if total_words > 0 else 0
    return accuracy

def typing_test():
    test_sentence = random.choice(sentences)
    print("Type the following sentence as fast as you can:")
    print(test_sentence)
    input("Press Enter when you are ready...")
    start_time = time.time() # measures the start time
    user_input = input("\nStart typing:\n")
    end_time = time.time() # measures the end time
    time_taken = end_time - start_time # calculates time taken
    word_count = len(test_sentence.split(" "))

    print("Results:")
    print(f"Time taken: {time_taken:.2f} seconds") # this prints the time taken in seconds with 2 decimal places
    print(f"Words typed: {word_count}")
    print(f"Words per minute: {word_count / (time_taken / 60):.2f} words per minute")
    accuracy = measure_accuracy(user_input, test_sentence)
    print(f"Accuracy: {accuracy:.2f}%")


typing_test()
