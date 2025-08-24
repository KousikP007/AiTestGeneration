import re

def extract_class_info(java_file_path: str):
    """
    Extracts the class name and its methods from a Java source file.

    Args:
        java_file_path (str): Path to the .java file.

    Returns:
        dict: {
            "class_name": str,
            "methods": [str]   # just method names like ['add', 'subtract']
        }
    """
    with open(java_file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Find class name (e.g., "public class Calculator")
    class_match = re.search(r"class\s+([A-Za-z_][A-Za-z0-9_]*)", content)
    class_name = class_match.group(1) if class_match else "UnknownClass"

    # Regex to capture method names only
    # Example: "public int add(int a, int b) {" -> "add"
    methods = re.findall(
        r"(?:public|protected|private)\s+[\w\<\>\[\]]+\s+([a-zA-Z_]\w*)\s*\(",
        content
    )

    return {
        "class_name": class_name,
        "methods": methods
    }
