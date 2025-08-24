import os
import re

SRC_DIR = "src/main/java"
TEST_DIR = "src/test/java"

PACKAGE_REGEX = re.compile(r'package\s+([\w\.]+);')
CLASS_REGEX = re.compile(r'public\s+class\s+(\w+)')
METHOD_REGEX = re.compile(r'public\s+([\w<>]+)\s+(\w+)\((.*?)\)')
FIELD_REGEX = re.compile(r'private\s+([\w\.<>]+)\s+(\w+);')

def to_test_classname(classname):
    return classname + "Test"

def generate_test_code(package, classname, fields, methods):
    test_classname = to_test_classname(classname)

    # Imports
    code = f"""package {package};

import org.junit.Before;
import org.junit.Test;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.MockitoAnnotations;

import static org.junit.Assert.*;
import static org.mockito.Mockito.*;

"""
    # Class start
    code += f"public class {test_classname} {{\n\n"

    # Mocks for dependencies
    for ftype, fname in fields:
        code += f"    @Mock\n    private {ftype} {fname};\n"

    # InjectMocks
    code += f"\n    @InjectMocks\n    private {classname} {classname[0].lower() + classname[1:]};\n"

    # Setup
    code += """
    @Before
    public void setup() {
        MockitoAnnotations.openMocks(this);
    }
"""

    # Test methods
    for rtype, mname, params in methods:
        pname = mname.capitalize()
        code += f"""
    @Test
    public void test{pname}() throws Exception {{
        // TODO: refine inputs/outputs based on logic
        """
        if fields:
            code += f"        // Mocking dependencies\n"
            for ftype, fname in fields:
                code += f"        when({fname}.toString()).thenReturn(\"mocked\");\n"
        if rtype != "void":
            code += f"        {rtype} result = {classname[0].lower() + classname[1:]}.{mname}({', '.join(['null' for _ in params.split(',') if params])});\n"
            code += "        assertNotNull(result);\n"
        else:
            code += f"        {classname[0].lower() + classname[1:]}.{mname}({', '.join(['null' for _ in params.split(',') if params])});\n"
        code += "    }\n"

    code += "}\n"
    return code

def process_java_file(filepath):
    with open(filepath, "r") as f:
        content = f.read()

    package_match = PACKAGE_REGEX.search(content)
    class_match = CLASS_REGEX.search(content)
    if not package_match or not class_match:
        return

    package = package_match.group(1)
    classname = class_match.group(1)
    methods = METHOD_REGEX.findall(content)
    fields = FIELD_REGEX.findall(content)

    test_code = generate_test_code(package, classname, fields, methods)

    test_dir_path = os.path.join(TEST_DIR, package.replace(".", "/"))
    os.makedirs(test_dir_path, exist_ok=True)

    test_file = os.path.join(test_dir_path, to_test_classname(classname) + ".java")
    with open(test_file, "w") as f:
        f.write(test_code)
    print(f"✅ Generated test: {test_file}")

def main():
    for root, _, files in os.walk(SRC_DIR):
        for file in files:
            if file.endswith(".java"):
                process_java_file(os.path.join(root, file))

if __name__ == "__main__":
    main()