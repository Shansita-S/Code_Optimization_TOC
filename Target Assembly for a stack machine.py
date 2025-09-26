import ast

class StackCodeGenerator(ast.NodeVisitor):
    def __init__(self):
        self.instructions = []

    def visit_BinOp(self, node):
        # Visit left operand
        self.visit(node.left)
        # Visit right operand
        self.visit(node.right)

        # Emit operation
        if isinstance(node.op, ast.Add):
            self.instructions.append("ADD")
        elif isinstance(node.op, ast.Sub):
            self.instructions.append("SUB")
        elif isinstance(node.op, ast.Mult):
            self.instructions.append("MUL")
        elif isinstance(node.op, ast.Div):
            self.instructions.append("DIV")
        else:
            raise NotImplementedError(f"Operation {type(node.op)} not supported")

    def visit_Name(self, node):
        self.instructions.append(f"PUSH {node.id}")

    def visit_Constant(self, node):
        self.instructions.append(f"PUSH {node.value}")

def generate_stack_code(expr):
    tree = ast.parse(expr, mode='eval')
    generator = StackCodeGenerator()
    generator.visit(tree.body)
    return "\n".join(generator.instructions)

# Example usage
expr = "(a+b)*c"
print(generate_stack_code(expr))
