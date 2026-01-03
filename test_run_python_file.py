from functions.run_python_file import run_python_file

if __name__ == "__main__":
    print("Result for current directory:")
    result = run_python_file("calculator", "main.py")
    print(f"  {result}")

    print("Result for current directory:")
    result = run_python_file("calculator", "main.py", "3+5")
    print(f"  {result}")

    print("Result for current directory:")
    result = run_python_file("calculator", "tests.py")
    print(f"  {result}")
    
    print("Result for current directory:")
    result = run_python_file("calculator", "../main.py")
    print(f"  {result}")

    print("Result for current directory:")
    result = run_python_file("calculator", "nonexistent.py")
    print(f"  {result}")

    print("Result for current directory:")
    result = run_python_file("calculator", "lorem.txt")
    print(f"  {result}")
