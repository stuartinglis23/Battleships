import turtle as t

def drawOutline():
    move_turtle(-150, 0)
    drawSquare(300)
    t.right(90)
    drawSquare(300)

def drawSquare(distance):
    t.pendown()
    for i in range(4):
        t.forward(distance)
        t.left(90)
    t.penup()

def addGridlines():
    t.penup()
    t.color("grey")
    addHorizontalLines()
    addVerticalLines()

def addHorizontalLines():
    move_turtle(-150, -270)
    for i in range(19):
        if i != 9:
            t.pendown()
            t.forward(300)
            t.penup()
        move_turtle(-150, t.ycor()+30)

def addVerticalLines():
    move_turtle(-120, -299)
    t.left(90)
    for i in range(9):
        t.forward(298)
        move_turtle(t.xcor(), t.ycor()+2)
        t.forward(298)
        move_turtle(t.xcor()+30, -300)

def fillGrid():
    t.left(90)
    t.color("aqua")
    move_turtle(-149, -299)
    t.begin_fill()
    drawSquare(298)
    t.end_fill()
    move_turtle(-149, 1)
    t.begin_fill()
    drawSquare(298)
    t.end_fill()

def annotate_grid():
    move_turtle(-160, 7)
    t.color("black")
    t.write("1")

#Helper
def move_turtle(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()




t.speed(100000000)
drawOutline()
fillGrid()
addGridlines()
annotate_grid()
t.done()

