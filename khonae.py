import turtle

pen = turtle.Turtle()


pen.penup()
pen.goto(-50, -50)
pen.pendown()
pen.color("orange")
pen.begin_fill()
for _ in range(4):
    pen.forward(100)
    pen.left(90)
pen.end_fill()


pen.penup()
pen.goto(-50, 50)
pen.pendown()
pen.color("brown")
pen.begin_fill()
pen.goto(0, 100)
pen.goto(50, 50)
pen.goto(-50, 50)
pen.end_fill()


pen.penup()
pen.goto(-15, -50)
pen.pendown()
pen.color("blue")
pen.begin_fill()
for _ in range(2):
    pen.forward(30)
    pen.left(90)
    pen.forward(50)
    pen.left(90)
pen.end_fill()


pen.penup()
pen.goto(20, 0)
pen.pendown()
pen.color("lightblue")
pen.begin_fill()
for _ in range(4):
    pen.forward(20)
    pen.left(90)
pen.end_fill()

pen.hideturtle()
turtle.done()
