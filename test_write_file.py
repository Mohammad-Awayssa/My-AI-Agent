from functions.write_file import write_file

def run_tests():
    print("=== Test 1: overwrite existing file ===")
    result1 = write_file(
        "calculator",
        "lorem.txt",
        "wait, this isn't lorem ipsum"
    )
    print(result1)

    print("\n=== Test 2: create nested file ===")
    result2 = write_file(
        "calculator",
        "pkg/morelorem.txt",
        "lorem ipsum dolor sit amet"
    )
    print(result2)

    print("\n=== Test 3: outside working directory (should fail) ===")
    result3 = write_file(
        "calculator",
        "/tmp/temp.txt",
        "this should not be allowed"
    )
    print(result3)


if __name__ == "__main__":
    run_tests()