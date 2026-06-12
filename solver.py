import re
import math


# ---------------- SIMULTANEOUS EQUATIONS ----------------
def solve_simultaneous_equations(text):

    try:
        text = text.lower()

        if "," not in text:
            return None

        eq1, eq2 = text.split(",")

        def parse(eq):

            eq = eq.replace(" ", "")
            left, right = eq.split("=")
            c = float(right)

            a = 0
            b = 0

            if "x" in left:
                if left.startswith("x"):
                    a = 1
                elif left.startswith("-x"):
                    a = -1
                else:
                    a = float(left.split("x")[0])

            if "y" in left:
                y_part = left.split("x")[-1]
                y_part = y_part.replace("+", "")

                if y_part in ["y", "+y"]:
                    b = 1
                elif y_part == "-y":
                    b = -1
                else:
                    b = float(y_part.replace("y", ""))

            return a, b, c

        a1, b1, c1 = parse(eq1)
        a2, b2, c2 = parse(eq2)

        det = a1*b2 - a2*b1

        if det == 0:
            return "No unique solution"

        x = (c1*b2 - c2*b1) / det
        y = (a1*c2 - a2*c1) / det

        return f"""
📌 SIMULTANEOUS EQUATIONS

{a1}x + {b1}y = {c1}
{a2}x + {b2}y = {c2}

x = {x}
y = {y}
"""

    except:
        return None


# ---------------- WORD PROBLEMS ----------------
def solve_word_problem(q, numbers):

    q = q.lower()

    if ("sum" in q or "difference" in q) and len(numbers) >= 2:

        total = float(numbers[0])
        diff = float(numbers[1])

        x = (total + diff) / 2
        y = total - x

        return f"""
📌 WORD PROBLEM

x + y = {total}
x - y = {diff}

x = {x}
y = {y}
"""

    if "father" in q or "age" in q:

        if len(numbers) >= 1:
            total = float(numbers[0])

            son = total / 4
            father = total - son

            return f"""
📌 AGE PROBLEM

Son = x
Father = 3x

x = {son}
Father = {father}
"""

    if "increased by" in q and len(numbers) >= 2:

        result = float(numbers[0])
        added = float(numbers[1])

        return f"x = {result - added}"

    return None


# ---------------- MAIN SOLVER ----------------
def solve(question):

    question = question.lower()
    numbers = re.findall(r'-?\d+\.?\d*', question)

    # SIMULTANEOUS
    if "x" in question and "y" in question and "=" in question and "," in question:
        sim = solve_simultaneous_equations(question)
        if sim:
            return sim

    # WORD PROBLEMS
    wp = solve_word_problem(question, numbers)
    if wp:
        return wp

    # PHYSICS
    if "speed" in question and len(numbers) >= 2:
        return f"Speed = {float(numbers[0]) / float(numbers[1])}"

    if "force" in question and len(numbers) >= 2:
        return f"Force = {float(numbers[0]) * float(numbers[1])}"

    if "density" in question and len(numbers) >= 2:
        return f"Density = {float(numbers[0]) / float(numbers[1])}"

    if "work" in question and len(numbers) >= 2:
        return f"Work = {float(numbers[0]) * float(numbers[1])}"

    if "power" in question and len(numbers) >= 2:
        return f"Power = {float(numbers[0]) / float(numbers[1])}"

    # LINEAR
    if "=" in question and "x" in question and "x²" not in question:

        if "+" in question and len(numbers) >= 2:
            return f"x = {float(numbers[1]) - float(numbers[0])}"

        if len(numbers) >= 2:
            return f"x = {float(numbers[1]) / float(numbers[0])}"

    # QUADRATIC
    if "x²" in question or "^2" in question:

        try:
            nums = list(map(float, numbers))

            a, b, c = 1, 0, 0

            if len(nums) >= 3:
                a, b, c = nums[0], nums[1], nums[2]

            disc = (b**2) - (4*a*c)

            if disc < 0:
                return "No real solution"

            x1 = (-b + math.sqrt(disc)) / (2*a)
            x2 = (-b - math.sqrt(disc)) / (2*a)

            return f"x1 = {x1}, x2 = {x2}"

        except:
            return "Cannot solve quadratic."

    return "❌ Cannot solve this question."