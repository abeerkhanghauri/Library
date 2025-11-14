# 📚 My Python Library Program

This is a simple interactive **Library Program** written in Python.  
It allows users to choose whether to continue or exit the library, and then select a book to view its description.

---

## 🚀 Features

- User-friendly interactive menu  
- Option to continue or exit the library  
- List of books to choose from  
- Detailed descriptions of each book  
- Error handling for invalid inputs  

---

## 📘 Available Books

1. **Rich Dad Poor Dad** – A guide to financial literacy and money mindset  
2. **A Brief History of Time** – Stephen Hawking’s exploration of the universe  
3. **Atomic Habits** – A powerful system for building better habits  
4. **To Kill a Mockingbird** – A classic novel exploring justice and morality  

---

## 🧾 Program Code

```python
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
        print("Book 1: Rich Dad Poor Dad is a well-known personal finance book...")
    elif b == 2:
        print("Book 2: A Brief History of Time by Stephen Hawking explores...")
    elif b == 3:
        print("Book 3: Atomic Habits by James Clear is a guide to building good habits...")
    elif b == 4:
        print("Book 4: To Kill a Mockingbird by Harper Lee is a powerful novel...")
    else:
        print("Invalid book number!")

# Start the program
run()
