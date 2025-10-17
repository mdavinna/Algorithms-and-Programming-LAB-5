import math


class Shape:
    """
    Base class for all shapes.
    Provides a common interface with area() method that subclasses will override.
    """
    
    def __init__(self, name):
        """
        Initialize a shape with a name.
        
        Args:
            name (str): Name of the shape
        """
        self.name = name
    
    def area(self):
        """
        Calculate the area of the shape.
        This is a base implementation that should be overridden by subclasses.
        
        Returns:
            float: Area of the shape
        """
        raise NotImplementedError("Subclasses must override the area() method")
    
    def display_info(self):
        """Display shape information including area."""
        print(f"Shape: {self.name}")
        print(f"Area: {self.area():.2f} square units")
    
    def __str__(self):
        """String representation of the shape."""
        return f"{self.name} with area {self.area():.2f}"


class Circle(Shape):
    """
    Circle class that inherits from Shape.
    Overrides the area() method to calculate circle area.
    """
    
    def __init__(self, radius):
        """
        Initialize a Circle with a radius.
        
        Args:
            radius (float): Radius of the circle
        """
        super().__init__("Circle")
        self.radius = radius
    
    def area(self):
        """
        Override area() method to calculate circle area.
        Formula: π * r²
        
        Returns:
            float: Area of the circle
        """
        return math.pi * (self.radius ** 2)
    
    def display_info(self):
        """Override to include circle-specific information."""
        super().display_info()
        print(f"Radius: {self.radius}")
        print(f"Diameter: {self.radius * 2}")
        print(f"Circumference: {2 * math.pi * self.radius:.2f}")


class Rectangle(Shape):
    """
    Rectangle class that inherits from Shape.
    Overrides the area() method to calculate rectangle area.
    """
    
    def __init__(self, width, height):
        """
        Initialize a Rectangle with width and height.
        
        Args:
            width (float): Width of the rectangle
            height (float): Height of the rectangle
        """
        super().__init__("Rectangle")
        self.width = width
        self.height = height
    
    def area(self):
        """
        Override area() method to calculate rectangle area.
        Formula: width * height
        
        Returns:
            float: Area of the rectangle
        """
        return self.width * self.height
    
    def perimeter(self):
        """
        Calculate the perimeter of the rectangle.
        
        Returns:
            float: Perimeter of the rectangle
        """
        return 2 * (self.width + self.height)
    
    def display_info(self):
        """Override to include rectangle-specific information."""
        super().display_info()
        print(f"Width: {self.width}")
        print(f"Height: {self.height}")
        print(f"Perimeter: {self.perimeter():.2f}")


class Triangle(Shape):
    """
    Triangle class that inherits from Shape.
    Demonstrates how easy it is to extend the shape hierarchy.
    """
    
    def __init__(self, base, height):
        """
        Initialize a Triangle with base and height.
        
        Args:
            base (float): Base of the triangle
            height (float): Height of the triangle
        """
        super().__init__("Triangle")
        self.base = base
        self.height = height
    
    def area(self):
        """
        Override area() method to calculate triangle area.
        Formula: (base * height) / 2
        
        Returns:
            float: Area of the triangle
        """
        return (self.base * self.height) / 2
    
    def display_info(self):
        """Override to include triangle-specific information."""
        super().display_info()
        print(f"Base: {self.base}")
        print(f"Height: {self.height}")


class Square(Rectangle):
    """
    Square class that inherits from Rectangle.
    Demonstrates multi-level inheritance and code reuse.
    A square is a special case of a rectangle where width = height.
    """
    
    def __init__(self, side):
        """
        Initialize a Square with equal sides.
        
        Args:
            side (float): Length of each side
        """
        super().__init__(side, side)  
        self.name = "Square"
        self.side = side
    
    def display_info(self):
        """Override to include square-specific information."""
        print(f"Shape: {self.name}")
        print(f"Area: {self.area():.2f} square units")
        print(f"Side length: {self.side}")
        print(f"Perimeter: {self.perimeter():.2f}")


def calculate_total_area(shapes):
    """
    Demonstrate polymorphism by calculating total area of different shapes.
    This function works with any Shape object, regardless of its specific type.
    
    Args:
        shapes (list): List of Shape objects
        
    Returns:
        float: Total area of all shapes
    """
    total = 0
    print("\n" + "="*50)
    print("CALCULATING TOTAL AREA (Polymorphism Demo)")
    print("="*50)
    
    for shape in shapes:
        area = shape.area()  
        print(f"{shape.name}: {area:.2f} square units")
        total += area
    
    print("-"*50)
    print(f"Total Area: {total:.2f} square units")
    print("="*50)
    
    return total

if __name__ == "__main__":
    print("=== SHAPE HIERARCHY DEMONSTRATION ===\n")
    
    circle1 = Circle(5)
    rectangle1 = Rectangle(4, 6)
    triangle1 = Triangle(8, 5)
    square1 = Square(4)

    print("--- CIRCLE ---")
    circle1.display_info()
    
    print("\n--- RECTANGLE ---")
    rectangle1.display_info()
    
    print("\n--- TRIANGLE ---")
    triangle1.display_info()
    
    print("\n--- SQUARE ---")
    square1.display_info()
    
    shapes = [circle1, rectangle1, triangle1, square1]

    total_area = calculate_total_area(shapes)

    print("\n--- ADDING MORE SHAPES ---")
    circle2 = Circle(3)
    rectangle2 = Rectangle(10, 2)
    
    shapes.extend([circle2, rectangle2])
    calculate_total_area(shapes)
    
    print("\n--- POLYMORPHIC ITERATION ---")
    print("Using a single loop to handle all shape types:\n")
    for i, shape in enumerate(shapes, 1):
        print(f"{i}. {shape}")
    
    print("\n--- DIFFERENT AREA CALCULATIONS ---")
    print(f"Circle uses: π × r² = π × {circle1.radius}² = {circle1.area():.2f}")
    print(f"Rectangle uses: width × height = {rectangle1.width} × {rectangle1.height} = {rectangle1.area():.2f}")
    print(f"Triangle uses: (base × height) / 2 = ({triangle1.base} × {triangle1.height}) / 2 = {triangle1.area():.2f}")
    print(f"Square uses: side² = {square1.side}² = {square1.area():.2f}")