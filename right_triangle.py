# Assignment 03: Check whether a triangle is right-angled using a function

def is_right_angled(a, b, c):
    """Return True if the three sides form a valid right-angled triangle."""
    sides = sorted([a, b, c])

    # A triangle must have positive sides and satisfy the triangle inequality.
    if sides[0] <= 0 or sides[0] + sides[1] <= sides[2]:
        return False

    # Pythagoras theorem: (smallest side)^2 + (middle side)^2 = (largest side)^2
    return sides[0] ** 2 + sides[1] ** 2 == sides[2] ** 2


def main():
    try:
        side1 = float(input("Enter the first side: "))
        side2 = float(input("Enter the second side: "))
        side3 = float(input("Enter the third side: "))

        if is_right_angled(side1, side2, side3):
            print("The triangle is a right-angled triangle.")
        else:
            print("The triangle is not a right-angled triangle.")
    except ValueError:
        print("Please enter valid numeric values.")


if __name__ == "__main__":
    main()
