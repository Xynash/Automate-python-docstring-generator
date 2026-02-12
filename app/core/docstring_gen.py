# app/core/docstring_gen.py
def generate_docstring(func_data):
    args = func_data["args"]
    purpose = func_data["purpose"]
    returns = func_data["returns"]

    indent = " " * 4
    lines = []

    # Summary
    lines.append(purpose)

    # Args
    if args:
        lines.append("")
        lines.append("Args:")
        for arg in args:
            lines.append(f"{indent}{arg} (Any): Description.")

    # Returns
    lines.append("")
    lines.append("Returns:")
    lines.append(f"{indent}{returns}: Description of return value.")

    return "\n".join(lines)
