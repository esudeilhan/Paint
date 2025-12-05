import turtle
def kirmizi():
    kalem.color("red")
def basla(x,y):
    kalem.goto(x,y)
    kalem.down()
ekran=turtle.Screen()
kalem=turtle.Turtle()
kalem.shape("circle")
ekran.listen()
ekran.onclick(basla)
kalem.ondrag(basla)
kalem.speed(8)
kalem.pensize(10)
ekran.onkeypress(kirmizi,"k")






turtle.done()