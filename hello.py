from greeting import get_greeting

def say_hello(daytime, first_name ):
    name = input("Enter your first name: ")
    
    greeting = get_greeting(daytime)    

    print(f"{greeting}, {first_name}!")