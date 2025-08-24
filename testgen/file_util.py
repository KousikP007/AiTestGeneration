import os

def save_test_file(class_name: str, test_code: str, output_dir: str = "generated_tests"):
    """
    Saves the generated test code into a file under output_dir.

    Args:
        class_name (str): Name of the class under test (e.g., 'Calculator').
        test_code (str): The generated test code string.
        output_dir (str): Directory where test files should be saved (default: 'generated_tests').
    """
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Build test filename (e.g., CalculatorTest.java)
    file_name = f"{class_name}Test.java"
    file_path = os.path.join(output_dir, file_name)

    # Write test code to file
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(test_code)

    print(f"✅ Test file saved: {file_path}")
