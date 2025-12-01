from src.utils import greet, calculate_sum


def main():
    print("Welcome to your Python project!")
    print("-" * 30)
    
    name = greet("Developer")
    print(name)
    
    result = calculate_sum([1, 2, 3, 4, 5])
    print(f"Sum of [1, 2, 3, 4, 5] = {result}")
    
    print("-" * 30)
    print("Your Python environment is ready!")


if __name__ == "__main__":
    main()
