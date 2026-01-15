# L-System Fractal Architect

An interactive Python project that visualizes **Lindenmayer Systems (L-systems)**
using **Tkinter** and **Turtle Graphics**.

The application expands an initial axiom using parallel rewriting rules and renders
the resulting fractal geometry in real time.



## Implemented Features

- **L-System Expansion Engine**
  - Parallel rewriting of symbols using production rules.
  - Supports N iterations.

- **Hybrid GUI**
  - Tkinter-based control panel for user inputs.
  - Turtle graphics rendered inside a Tkinter `Canvas` using `turtle.RawTurtle`.

- **Command Parsing**
  - `F` → Move forward  
  - `+` → Rotate right  
  - `-` → Rotate left  
  - `[` → Save turtle state  
  - `]` → Restore turtle state  

- **Branching Structures**
  - Stack-based push/pop logic for tree-like fractals.

- **Color Gradient Rendering**
  - Dynamic pen color changes during drawing for visual depth.

- **Performance Optimization**
  - Uses `turtle.tracer(0, 0)` and `turtle.update()` to efficiently render large strings.



##  Example

**Koch Snowflake**
- Axiom: `F`
- Rule: `F → F+F--F+F`
- Angle: `60°`
- Iterations: `3+`



##  Tech Stack

- Python
- Tkinter
- Turtle Graphics

(No external libraries used)


##  Future Improvements

- Preset L-system templates (plants, trees, dragon curve)
- Zoom / pan controls
- Export fractals as images
- Animated growth visualization


