
import turtle

# Set up the drawing screen
turtle.setup(800, 700)
turtle.speed(5)
turtle.bgcolor("white")


# Move without drawing
def my_goto(x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()


# Draw a filled circle
def draw_circle(x, y, radius, color):
    my_goto(x, y - radius)
    turtle.fillcolor(color)
    turtle.begin_fill()
    turtle.circle(radius)
    turtle.end_fill()


# Draw Doraemon's head
def head():
    draw_circle(0, 100, 160, "blue")


# Draw Doraemon's face
def face():
    draw_circle(0, 80, 125, "white")


# Draw the eyes
def eyes():
    draw_circle(-40, 190, 25, "white")
    draw_circle(40, 190, 25, "white")

    draw_circle(-32, 190, 9, "black")
    draw_circle(32, 190, 9, "black")


# Draw the nose
def nose():
    draw_circle(0, 145, 15, "red")

    my_goto(0, 130)
    turtle.setheading(270)
    turtle.forward(35)


# Draw the mouth
def mouth():
    my_goto(-55, 95)
    turtle.setheading(-60)
    turtle.pensize(3)
    turtle.circle(65, 120)


# Draw the whiskers
def beard():
    turtle.pensize(2)

    # Left whiskers
    my_goto(-65, 115)
    turtle.goto(-130, 130)

    my_goto(-65, 95)
    turtle.goto(-140, 95)

    my_goto(-65, 75)
    turtle.goto(-130, 60)

    # Right whiskers
    my_goto(65, 115)
    turtle.goto(130, 130)

    my_goto(65, 95)
    turtle.goto(140, 95)

    my_goto(65, 75)
    turtle.goto(130, 60)


# Draw the collar
def collar():
    my_goto(-120, -45)
    turtle.pensize(12)
    turtle.pencolor("red")
    turtle.goto(120, -45)

    draw_circle(0, -65, 20, "yellow")


# Draw the complete Doraemon
def Doraemon():
    head()
    face()
    eyes()
    nose()
    mouth()
    beard()
    collar()


# Run the program
Doraemon()

turtle.hideturtle()
turtle.done()
