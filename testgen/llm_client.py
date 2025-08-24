import subprocess

def generate_tests_with_llm(class_code: str, class_info: dict, model="codellama:7b"):
    """
    Use LLM to generate JUnit test code for the given Java class.
    """
    class_name = class_info["class_name"]
    methods = class_info["methods"]

    prompt = f"""
    You are an expert Java developer.
    Generate a complete JUnit 5 test class for the following Java class: {class_name}.

    - Write a test class named {class_name}Test.
    - Import org.junit.jupiter.api.Test and static org.junit.jupiter.api.Assertions.*.
    - Write separate @Test methods for each method in {class_name}: {methods}.
    - Each test should contain realistic example inputs and expected outputs.
    - Make sure the class compiles as valid Java code.
    - Do NOT include explanations, only the code.

    Java class source:
    {class_code}
    """

    try:
        result = subprocess.run(
            ["ollama", "run", model],
            input=prompt.encode("utf-8"),
            capture_output=True,
            check=True
        )
        return result.stdout.decode("utf-8").strip()
    except Exception as e:
        print(f"⚠️ LLM call failed: {e}")
        return ""
