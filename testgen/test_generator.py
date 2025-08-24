import argparse
import time
from testgen.file_util import save_test_file
from testgen.llm_client import generate_tests_with_llm
from testgen.java_parser_util import extract_class_info

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--class", dest="class_file", required=True)
    parser.add_argument("--model", dest="model", default="codellama:7b")
    args = parser.parse_args()

    # Read Java class source code
    with open(args.class_file, "r", encoding="utf-8") as f:
        java_code = f.read()

    # Extract class info (dict with class_name + methods)
    class_info = extract_class_info(args.class_file)

    # Generate tests with timing
    start_time = time.time()
    test_code = generate_tests_with_llm(java_code, class_info, model=args.model)
    elapsed = time.time() - start_time
    print(f"⏱ LLM call with model={args.model} took {elapsed:.2f} seconds")

    # Save if generated
    if test_code:
        save_test_file(class_info["class_name"], test_code)
    else:
        print("⚠️ No test code generated")

if __name__ == "__main__":
    main()
