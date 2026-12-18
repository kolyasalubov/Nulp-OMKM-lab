"""
The Vector3D class demonstrates operator overloading in Python:
    -   subtraction of two vectors
    *   cross product of two vectors, or multiplication of a vector by a number
    *=  in-place multiplication of a vector by a number
    -v  unary minus, returns the opposite vector
"""

class Vector3D:
    """A vector in 3D space defined by its x, y and z coordinates."""

    def __init__(self, x=0.0, y=0.0, z=0.0):
        """Create a vector from its three coordinates (zero vector by default)."""
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        """Return an unambiguous representation of the vector."""
        return f"Vector3D({self.x}, {self.y}, {self.z})"

    def __str__(self):
        """Return a human-readable representation of the vector."""
        return f"({self.x}, {self.y}, {self.z})"

    def __eq__(self, other):
        """Return True if both vectors have the same coordinates."""
        if not isinstance(other, Vector3D):
            return NotImplemented
        return (self.x, self.y, self.z) == (other.x, other.y, other.z)

    def __sub__(self, other):
        """Operator '-': subtract another vector coordinate by coordinate."""
        if not isinstance(other, Vector3D):
            return NotImplemented
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other):
        """Operator '*'.

        - Vector3D * Vector3D -> cross product (a new vector).
        - Vector3D * number   -> every coordinate multiplied by the number.
        """
        if isinstance(other, Vector3D):
            return self._cross_product(other)
        if isinstance(other, (int, float)):
            return Vector3D(self.x * other, self.y * other, self.z * other)
        return NotImplemented

    def __rmul__(self, other):
        """Support 'number * vector' (the vector on the right side)."""
        if isinstance(other, (int, float)):
            return self * other
        return NotImplemented

    def __imul__(self, factor):
        """Operator '*=': multiply this vector by a number in place."""
        if not isinstance(factor, (int, float)):
            return NotImplemented
        self.x *= factor
        self.y *= factor
        self.z *= factor
        return self

    def __neg__(self):
        """Unary minus: return the vector with opposite direction."""
        return Vector3D(-self.x, -self.y, -self.z)

    def _cross_product(self, other):
        """Compute the cross product of this vector and another one."""
        return Vector3D(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x,
        )


def main():
    """Demonstrate every overloaded operator of Vector3D."""
    first_vector = Vector3D(1, 2, 3)
    second_vector = Vector3D(4, 5, 6)

    print("first_vector  =", first_vector)
    print("second_vector =", second_vector)

    print("Subtraction (-):", first_vector - second_vector)
    print("Cross product (*):", first_vector * second_vector)
    print("Vector * number:", first_vector * 3)
    print("Number * vector:", 3 * first_vector)
    print("Opposite vector (unary -):", -first_vector)

    scaled_vector = Vector3D(1, 2, 3)
    scaled_vector *= 10
    print("In-place multiplication (*=):", scaled_vector)


if __name__ == "__main__":
    main()