print("Hello, Git world!") 

print("Task SHOP-1 is complete")

def greet(name):
    """Повертає привітання."""
    return f"Hello, {name} from BUGFIX branch!"

if __name__ == "__main__":
    user = input("Enter your name: ")
    print(greet(user))