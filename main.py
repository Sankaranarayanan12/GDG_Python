import tkinter as tk
import turtle

def rgb_to_hex(r, g, b):
    return "#{:02x}{:02x}{:02x}".format(r, g, b)
# ---------------- L-SYSTEM LOGIC ----------------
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

def parse_rules(rule_text):
    rules = {}
    lines = rule_text.strip().splitlines()
    for line in lines:
        if ":" in line:
            symbol, replacement = line.split(":", 1)
            rules[symbol.strip()] = replacement.strip()
    return rules

# ---------------- TKINTER SETUP ----------------
root = tk.Tk()
root.title("L-System Fractal Architect")

canvas = tk.Canvas(root, width=800, height=600, bg="white")
canvas.pack(side=tk.LEFT)

control_frame = tk.Frame(root)
control_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

tk.Label(control_frame, text="Axiom:").pack()
axiom_entry = tk.Entry(control_frame)
axiom_entry.pack()
axiom_entry.insert(0, "F")

tk.Label(control_frame, text="Rules (Symbol:Replacement per line):").pack()
rules_entry = tk.Text(control_frame, height=5, width=30)
rules_entry.pack()
rules_entry.insert("1.0", "F:F+F--F+F")

tk.Label(control_frame, text="Angle:").pack()
angle_entry = tk.Entry(control_frame)
angle_entry.pack()
angle_entry.insert(0, "60")

tk.Label(control_frame, text="Iterations:").pack()
iterations_entry = tk.Entry(control_frame)
iterations_entry.pack()
iterations_entry.insert(0, "3")

# ---------------- TURTLE SETUP ----------------
t = turtle.RawTurtle(canvas)
t.speed(0)
t.hideturtle()
turtle.tracer(0, 0)

# ---------------- DRAW FUNCTION ----------------
def draw_lsystem(instructions, angle, step):
    t.clear()
    t.penup()
    t.goto(0, -250)
    t.setheading(90)
    t.pendown()

    stack = []

    for i, cmd in enumerate(instructions):
        # SAFE COLOR GRADIENT (HEX ONLY)
        r = (i * 5) % 256
        g = (i * 3) % 256
        b = (i * 7) % 256
        t.pencolor(rgb_to_hex(r, g, b))

        if cmd == "F":
            t.forward(step)
        elif cmd == "+":
            t.right(angle)
        elif cmd == "-":
            t.left(angle)
        elif cmd == "[":
            stack.append((t.position(), t.heading()))
        elif cmd == "]":
            pos, heading = stack.pop()
            t.penup()
            t.goto(pos)
            t.setheading(heading)
            t.pendown()

    turtle.update()

# ---------------- GENERATE BUTTON ----------------
def generate():
    axiom = axiom_entry.get()
    rules_text = rules_entry.get("1.0", tk.END)
    rules = parse_rules(rules_text)
    angle = float(angle_entry.get())
    iterations = int(iterations_entry.get())

    instructions = expand_lsystem(axiom, rules, iterations)

    step = 300 / (2 ** iterations)  # dynamic scaling
    draw_lsystem(instructions, angle, step)

tk.Button(control_frame, text="Generate", command=generate).pack(pady=10)

root.mainloop()
