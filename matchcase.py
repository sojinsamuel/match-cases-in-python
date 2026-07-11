point = (1, 2)

# match an iterable based on number of items it contains
match point:
    case (x,):
        print(f"Is 1 dimensional where {x = }")
    case (x, y):
        print(f"Is 2 dimensional where {x = } {y = }")
    case (x, y, z):
        print(f"Is 3 dimensional where {x = } {y = } {z = }")


command = ["move", "up", 20]
command = ["turn", "down"]
command = ["go", "up"]
# Match an iterable based on its actual values
match command:
    case ["move", "up" | "down" | "left" | "right" as direction, distance]:
        print(f"moving {distance}m {direction}")
    case ["turn" | "go", direction]:
        print(f"Turn {direction}")

config = {"type": "Rectangle", "width": 3, "height": 4}
# Match dictionary based on the key it contains
match config:
    case {"type": shape}:
        print(f"my shape is {shape}")
    case {"error": error_msg}:
        print(f"My production error: {error_msg = }")

# Match dictionary based on specific keys and specific values
match config:
    case {"type": "Circle", "radius": r}:
        print("circle has a radius of ", r)
    case {"type": "Rectangle", "width": w, "height": h}:
        print(f"Rectangle {w}x{h}")

container = [2001, "123"]
# Match an object based on its type
match container:
    case int():
        print(f"Integer {container = }")
    case str():
        print(f"String {container = } with {len(container)} characters")
    case list():
        print(
            f"List with values {', '.join(map(str, container))} and with a length of {len(container)}"
        )
    case _:
        print("Unsupported type")

from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int


def find_position(instance):
    match instance:
        case Point(x=0, y=0):
            return "Point at the Origin"
        case Point(x=0, y=y_value):
            return f"On Y Axis at {y_value}"
        case Point(x=x_value, y=0):
            return f"On X Axis at {x_value}"
        case Point(x=x_value, y=y_value):
            return f"Point at ({x = }, {y = })"


p = Point(1, 0)
print(find_position(p))

# Match case pattern matching is used for pretty advanced usecases, the above an be replaced with if..elif, conditional expression etc.

# A complex match case example with ast module:
import ast


def find_sorted_assignments(python_code):
    for node in ast.parse(python_code).body:
        match node:
            case ast.Assign(
                targets=[target],
                value=ast.Call(
                    func=ast.Name(id="sorted"),
                    args=[iterable],
                ),
            ):
                target = ast.unparse(target)
                iterable = ast.unparse(iterable)
                print(f"Found: {target} assigned to sorted({iterable}, ...)")
