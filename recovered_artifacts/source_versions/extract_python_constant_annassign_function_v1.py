# Historical code artifact
# Source: extracted_chats/PEIS Implementation Questions_69dc32c7-52b4-83e8-a9aa-04ba78538c79.md, lines 4290-5300
# Full replacement for _extract_python_constant() supplied before the full-file replacement.

def _extract_python_constant(source: str, constant_name: str) -> str | int | float | bool | None:
    if not source.strip():
        return None

    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None

    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == constant_name:
                    value_node = node.value
                    if isinstance(value_node, ast.Constant):
                        return value_node.value

        elif isinstance(node, ast.AnnAssign):
            target = node.target
            if isinstance(target, ast.Name) and target.id == constant_name:
                value_node = node.value
                if isinstance(value_node, ast.Constant):
                    return value_node.value

    return None
