import ast
import astor

class Optimizer(ast.NodeTransformer):
    def visit_BinOp(self, node):
        self.generic_visit(node)

        # Constant folding
        if isinstance(node.left, ast.Constant) and isinstance(node.right, ast.Constant):
            return ast.Constant(eval(compile(ast.Expression(node), '', 'eval')))

        # Strength reduction (x*1 -> x, x+0 -> x)
        if isinstance(node.op, ast.Mult):
            if isinstance(node.left, ast.Constant) and node.left.value == 1:
                return node.right
            if isinstance(node.right, ast.Constant) and node.right.value == 1:
                return node.left
        if isinstance(node.op, ast.Add):
            if isinstance(node.left, ast.Constant) and node.left.value == 0:
                return node.right
            if isinstance(node.right, ast.Constant) and node.right.value == 0:
                return node.left
        return node

    def eliminate_dead_code(self, tree):
        assigned = set()
        used = set()

        # Collect assigned and used variables
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        assigned.add(target.id)
            elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
                used.add(node.id)

        # Remove assignments to unused variables
        new_body = []
        for node in tree.body:
            if isinstance(node, ast.Assign):
                target = node.targets[0]
                if isinstance(target, ast.Name) and target.id not in used:
                    continue
            new_body.append(node)
        tree.body = new_body
        return tree

def optimize_code(code):
    tree = ast.parse(code)
    optimizer = Optimizer()
    tree = optimizer.visit(tree)
    ast.fix_missing_locations(tree)
    tree = optimizer.eliminate_dead_code(tree)
    return astor.to_source(tree)

# Example usage
code = """
x = 2 * 8
y = x * 1
z = y + 0
"""
optimized = optimize_code(code)
print(optimized)
