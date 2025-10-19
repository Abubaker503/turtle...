import turtle

# Set up screen
turtle.Screen().bgcolor("green")

# Create turtle
board = turtle.Turtle()

# Draw triangle
for _ in range(3):
    board.forward(100)
    board.left(120)

# Move to a new location for the square
board.penup()
board.goto(150, 0)  # Move to the right
board.setheading(0)  # Face right
board.pendown()

# Draw square
for _ in range(4):
    board.forward(100)
    board.left(90)

# Finish
turtle.done()
