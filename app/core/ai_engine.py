import ast


def infer_return_type(node):
    for child in ast.walk(node):
        if isinstance(child, ast.Return) and child.value:

            if isinstance(child.value, ast.Constant):
                return type(child.value.value).__name__

            if isinstance(child.value, ast.BinOp):
                return "number"

            if isinstance(child.value, ast.Call):
                return "object"

    return "Any"


def infer_arg_types(node):
    types = {}
    for arg in node.args.args:
        types[arg.arg] = "Any"
    return types


def infer_function_purpose(func_name: str):
    name = func_name.lower()

    keywords = {
        "get": "Retrieve a value",
        "set": "Set or update a value",
        "add": "Add values",
        "sum": "Calculate sum",
        "mul": "Multiply values",
        "div": "Divide values",
        "calc": "Perform calculation",
        "fetch": "Fetch data",
        "load": "Load data",
        "save": "Save data",
        "delete": "Delete data",
        "create": "Create object",
        "build": "Build object",
        "convert": "Convert value",
        "validate": "Validate input",
        "check": "Check condition",
        "hello": "Return greeting message",
        "greet": "Return greeting message"
    }

    for key in keywords:
        if key in name:
            return keywords[key]

    return f"{func_name} function."


def analyze_function(node: ast.FunctionDef):
    return {
        "name": node.name,
        "args": infer_arg_types(node),
        "returns": infer_return_type(node),
        "docstring": ast.get_docstring(node),
        "purpose": infer_function_purpose(node.name)
    }
