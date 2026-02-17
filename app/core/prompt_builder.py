def build_prompt(func_data, code):

    args_list = func_data["args"]

    args_formatted = "\n".join(
        f"- {name}: inferred type = {typ}"
        for name, typ in args_list.items()
    ) or "None"

    return f"""You are a senior Python engineer who writes production-level documentation.

TASK:
Generate a precise Google-style docstring for the function.

FUNCTION NAME:
{func_data["name"]}

ARGUMENTS:
{args_formatted}

RETURN TYPE:
{func_data["returns"]}

SOURCE CODE:
{code}

STRICT RULES:
- Be accurate and specific
- Infer argument purpose from logic
- Infer realistic types
- NEVER use placeholders like:
  "Description"
  "Any"
  "value"
  "object"
- If type is obvious → specify it
- If return type obvious → specify it
- Do NOT repeat function name in summary
- Summary must explain WHAT function does

STYLE:
Professional developer documentation.

OUTPUT FORMAT EXACTLY:

\"\"\"
Short summary.

Args:
    arg (type): explanation.

Returns:
    type: explanation.
\"\"\"
"""
