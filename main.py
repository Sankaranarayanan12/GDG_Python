def expand_lsystem(axiom, rules, iterations):
    current = axiom

    for _ in range(iterations):
        next_string = []

        for symbol in current:
            if symbol in rules:
                next_string.append(rules[symbol])
            else:
                next_string.append(symbol)

        current = "".join(next_string)

    return current
if __name__ == "__main__":
    axiom = "F"
    rules = {
        "F": "F+F--F+F"
    }
    iterations = 2

    result = expand_lsystem(axiom, rules, iterations)
    print(result)

import tkinter as tk
import turtle

root = tk.Tk()
root.title("L-System Fractal Architect")

# Canvas for turtle
canvas = tk.Canvas(root, width=800, height=600, bg="white")
canvas.pack(side=tk.LEFT)

# Input dashboard frame
control_frame = tk.Frame(root)
control_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

# Axiom input
tk.Label(control_frame, text="Axiom:").pack()
axiom_entry = tk.Entry(control_frame)
axiom_entry.pack()
axiom_entry.insert(0, "F")  # default

# Rules input
tk.Label(control_frame, text="Rules (Symbol:Replacement per line):").pack()
rules_entry = tk.Text(control_frame, height=5, width=30)
rules_entry.pack()
rules_entry.insert("1.0", "F:F+F--F+F")  # default Koch snowflake

# Angle input
tk.Label(control_frame, text="Angle:").pack()
angle_entry = tk.Entry(control_frame)
angle_entry.pack()
angle_entry.insert(0, "60")  # default

# Iterations input
tk.Label(control_frame, text="Iterations:").pack()
iterations_entry = tk.Entry(control_frame)
iterations_entry.pack()
iterations_entry.insert(0, "3")  # default

# Create raw turtle
t = turtle.RawTurtle(canvas)
t.speed(0)
t.hideturtle()

# Disable animation for speed
turtle.tracer(0, 0)

def draw_lsystem(instructions, angle, step=10):
    t.clear()
    t.penup()
    t.goto(0, 0)
    t.setheading(90)  # start facing up
    t.pendown()

    for cmd in instructions:
        if cmd == "F":
            t.forward(step)
        elif cmd == "+":
            t.right(angle)
        elif cmd == "-":
            t.left(angle)

    turtle.update()
def parse_rules(rule_text):
    rules = {}
    lines = rule_text.strip().splitlines()

    for line in lines:
        if ":" in line:
            symbol, replacement = line.split(":", 1)
            rules[symbol.strip()] = replacement.strip()

    return rules

def generate():
    axiom = axiom_entry.get()
    rules_text = rules_entry.get("1.0", tk.END)
    rules = parse_rules(rules_text)
    angle = float(angle_entry.get())
    iterations = int(iterations_entry.get())

    instructions = expand_lsystem(axiom, rules, iterations)
    draw_lsystem(instructions, angle)

tk.Button(control_frame, text="Generate", command=generate).pack(pady=10)
root.mainloop()