def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to your Python app."

def main():
    user_name = input("Enter your name: ").strip() or "Friend"
    message = greet(user_name)
    print(message)

if __name__ == "__main__":
    main(sohel)
