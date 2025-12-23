import turtle
def apply_rules(ch, rules):
    return rules.get(ch, ch)  

def process_string(old_str, rules):
    parts = []
    for ch in old_str:
        parts.append(rules.get(ch, ch))
    return ''.join(parts)


def generate_l_system(axiom, rules, iterations):
    result = axiom
    for _ in range(iterations):
        result = process_string(result, rules)
    return result

def draw_l_system(instructions, angle, length):
    stack = []
    for command in instructions:
        if command in ["F"]:
            turtle.forward(length)
        elif command == "+":
            turtle.right(angle)
        elif command == "-":
            turtle.left(angle)
        elif command == "[":
            stack.append((turtle.position(), turtle.heading()))
        elif command == "]":
            pos, head = stack.pop()
            turtle.penup()
            turtle.goto(pos)
            turtle.setheading(head)
            turtle.pendown()

exemplo = "floco"

if exemplo == "arvore":
    axiom = "F"
    rules = {"F": "F[+F]F[-F]F"}
    iterations = 4
    angle = 25
    length = 5
    start_angle = 90

elif exemplo == "floco":
    axiom = "F--F--F"
    rules = {"F": "F+F--F+F"}
    iterations = 4
    angle = 60
    length = 5
    start_angle = 0

elif exemplo == "folhas":
    axiom = "F"
    rules = {
        "F": "FF+[+F-F-F]-[-F+F+F]"
    }
    iterations = 4
    angle = 22
    length = 5
    start_angle = 90

elif exemplo == "rios":
    axiom = "F"
    rules = {
        "F": "F[+F]F[-F]F"
    }
    iterations = 5
    angle = 20
    length = 4
    start_angle = 90

instructions = generate_l_system(axiom, rules, iterations)

turtle.speed(0)
turtle.left(start_angle)
turtle.penup()
turtle.goto(-200, -200)
turtle.pendown()

draw_l_system(instructions, angle, length)
turtle.done()
