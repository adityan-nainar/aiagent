from functions.write_file import write_file

if __name__ == "__main__":
    print("Result for current directory:")
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f"  {result}")
    print("Result for current directory:")
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f"  {result}")
    print("Result for current directory:")
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f"  {result}")