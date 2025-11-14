'''# Step 1: Print welcome message
def welcome():
    print("📚 Welcome to the Library Management System 📚")
    print("---------------------------------------------")

# Step 2: Function to ask user if they want to continue or exit
def continue_or_exit():
    choice = input("Do you want to continue? (yes/no): ").lower()
    if choice == "no":
        print("Thank you for visiting the library! 😊")
        exit()
    return True

# Step 3: Function to show library index and book details
def show_library():
    print("\nAvailable Books in Library:")
    print("1. Atomic Habits - James Clear")
    print("2. The Alchemist - Paulo Coelho")
    print("3. Python Crash Course - Eric Matthes")
    print("4. Rich Dad Poor Dad - Robert Kiyosaki")
    print("5. The Power of Habit - Charles Duhigg")

# Step 4: Function to get user book selection
def book_selection():
    choice = int(input("\nEnter the book number you want to read: "))
    if choice == 1:
        print("You selected: Atomic Habits - A guide to building good habits.")
    elif choice == 2:
        print("You selected: The Alchemist - A story about dreams and destiny.")
    elif choice == 3:
        print("You selected: Python Crash Course - Learn Python programming fast!")
    elif choice == 4:
        print("You selected: Rich Dad Poor Dad - Learn about financial education.")
    elif choice == 5:
        print("You selected: The Power of Habit - Understand how habits work.")
    else:
        print("Invalid choice, please try again.")

# Step 5: Main program flow
def main():
    welcome()
    while True:
        continue_or_exit()
        show_library()
        book_selection()
        again = input("\nDo you want to choose another book? (yes/no): ").lower()
        if again == "no":
            print("Goodbye! 👋")
            break

# Run the program
main()

print("WELCOME TO MY LIBRABRY")
def run():
    print("Press Yes To Continue")
    print("Press No To Exit")
    
a=(input("Press Yes/No For Continue & Exit"))
if a=="Yes":
    pass
elif a=="No":
    print("THANKS FOR VISIT")
def book():
    print(" Press 1 For Book 1:-Rich Dad Poor Dad")
    print(" Press 2 For Book 2:-The Brief History Of Time")
    print(" Press 3 For Book 3:-Atomic Habit")
    print(" Press 4 For Book 4:-Strange Things")

    b=int(input("Enter Book Number To Continue"))
    
    if b==1:
       print("Book1:--About Rich And Poor")
       run()
    elif b==2:
        print("Book2:--Life Of Stephen Hawking And About Universe")
        run()
    elif b==3:
        print("Book3:--About Habits")
        run()
    elif b==4:
        print("Book4:--About Strange Things")
        run()


book()'''

print("WELCOME TO MY LIBRARY")

def run():
    while True:
        print("\nPress Yes To Continue")
        print("Press No To Exit")
        a = input("Enter choice (Yes/No): ").strip().capitalize()
        
        if a == "Yes":
            book()
        elif a == "No":
            print("THANKS FOR VISITING!")
            break
        else:
            print("Invalid choice! Please type Yes or No.")

def book():
    print("\nAvailable Books:")
    print(" 1 - Rich Dad Poor Dad")
    print(" 2 - The Brief History Of Time")
    print(" 3 - Atomic Habits")
    print(" 4 - To Kill a Mockingbird")

    try:
        b = int(input("Enter Book Number To Continue: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    if b == 1:
        print("Book 1: Rich Dad Poor Dad is a well-known personal finance book by Robert T. Kiyosaki that compares the money mindsets of two father figures—the “rich dad” and the “poor dad.” The poor dad represents traditional beliefs about job security, formal education, and working for a paycheck, while the rich dad teaches financial independence through investing, business ownership, and understanding how money works. The book emphasizes building assets that generate passive income, rather than relying on a high salary. It challenges conventional thinking about wealth, encourages financial literacy, and highlights the importance of cash-flow management. Over the years, it has inspired millions of readers to rethink their relationship with money and pursue smarter financial habits.")
    elif b == 2:
        print("Book 2: A Brief History of Time by Stephen Hawking explores fundamental questions about the universe in a clear and accessible way. It discusses the origins of the cosmos, from the Big Bang to the present. Hawking explains complex ideas like black holes, space-time, and the nature of gravity. The book introduces readers to quantum mechanics and relativity. It examines the possibility of a unified theory that explains all physical forces. Hawking also reflects on the nature of time and whether it has a beginning or an end. He describes how scientific discoveries have shaped our understanding of reality. The book highlights humanity’s quest to understand the universe. It blends scientific insight with philosophical questions. Overall, it brings the mysteries of the cosmos closer to everyday readers.")
    elif b == 3:
        print("Book 3: Atomic Habits by James Clear is a guide to building good habits and breaking bad ones through small, consistent changes. The book emphasizes that tiny improvements, repeated over time, lead to remarkable results. Clear explains the power of focusing on systems rather than goals. He introduces the concept of identity-based habits—changing who you believe you are to change what you do. The book outlines the Four Laws of Behavior Change: make it obvious, make it attractive, make it easy, and make it satisfying. Clear shows how environment strongly influences behavior. He provides practical strategies for overcoming procrastination and staying consistent. The book highlights the role of tracking habits and celebrating small wins. It also explores how compound growth applies to personal development. Overall, Atomic Habits offers a practical roadmap to lifelong improvement through simple, sustainable changes.")
    elif b == 4:
        print("Book 4: To Kill a Mockingbird by Harper Lee is",
              "a powerful novel set in the racially divided American South of the 1930s.",
             "The story is told through the eyes of Scout Finch, a young girl who observes the world with innocence and curiosity.",
            "Her father, Atticus Finch, is a principled lawyer who defends a Black man, Tom Robinson, falsely accused of a serious crime.",
              "The trial exposes deep prejudice within the community and teaches Scout and her brother Jem difficult truths about justice and humanity.",
              "Alongside the main plot, the mysterious character Boo Radley adds themes of empathy and understanding.",
              "The novel beautifully blends childhood experiences with serious social issues. It highlights the importance of moral courage",
              "and standing up for what is right. Through memorable characters and emotional depth, the book encourages readers to look beyond",
              "stereotypes. Overall, it is a timeless story about compassion, fairness, and the loss of innocence.")
    else:
        print("Invalid book number!")

# Start the program
run()
                
                








































    
