#def greet(name):
#    return f"Hello, {name}!"


#if __name__ == "__main__":
#    user = "World"
#    print(greet(user))
# Python 3 script to greet a user including the current time

from datetime import datetime
def example_function():
    print("Combined code from main and feature/add-time branch")
# Function to greet a user with their name and current time
def greet(name):
    # Get the current date and time
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Return greeting message including the current time

    return f"Yippee-Ki-Yay, {name}! Current time is {current_time}."

    return f"How you doin', {name}! Current time is {current_time}."


if __name__ == "__main__":
    user = "World"
    # Print the greeting with time
    print(greet(user))
