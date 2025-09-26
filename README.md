
1. Code Optimizer 

Performs simple compiler optimizations:

Constant Folding → evaluates constant expressions at compile time.
Example: 2 * 8 → 16

Strength Reduction → replaces costly operations with cheaper ones.
Example: x * 1 → x, y + 0 → y

Dead Code Elimination → removes unused assignments.

Input:

x = 2 * 8
y = x * 1
z = y + 0


Optimized Output:

x = 16
z = x

2. Stack Machine Code Generator

Translates arithmetic expressions into stack-based assembly instructions.

Features:

Supports +, -, *, /

Uses a stack machine model (PUSH, ADD, SUB, MUL, DIV)

Input:

(a + b) * c


Generated Stack Code:

PUSH a
PUSH b
ADD
PUSH c
MUL


