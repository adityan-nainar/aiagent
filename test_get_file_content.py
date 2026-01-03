from functions.get_file_content import get_file_content

if __name__ == "__main__":
    print("Result for current directory:")
    result = get_file_content("calculator", "main.py")
    print(f"  {result}")
    print("Result for current directory:")
    result = get_file_content("calculator", "pkg/calculator.py")
    print(f"  {result}")
    print("Result for current directory:")
    result = get_file_content("calculator", "/bin/cat")
    print(f"  {result}")
    print("Result for current directory:")
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(f"  {result}")

