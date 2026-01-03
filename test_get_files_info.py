from functions.get_files_info import get_files_info


if __name__ == "__main__":
    print("Result for current directory:")
    result = get_files_info("calculator", ".")
    print(f"  {result}")
    print("Result for current directory:")
    result = get_files_info("calculator", "pkg")
    print(f"  {result}")
    print("Result for current directory:")
    result = get_files_info("calculator", "/bin")
    print(f"  {result}")
    print("Result for current directory:")
    result = get_files_info("calculator", "../")
    print(f"  {result}")