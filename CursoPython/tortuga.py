import turtle

ventana = turtle.Screen()
ventana.bgcolor("Grey")

#Creamos el objeto "juan" y sus caracteristicas
juan = turtle.Turtle()
juan.color("white")
juan.pensize(4)
juan.speed(2)
juan.shape("turtle")

#Definimos acción de juan
juan.forward(100)
juan.right(90)
juan.forward(100)
juan.right(90)
juan.forward(100)
juan.right(90)
juan.forward(100)
juan.right(90)

#Creamos el objeto "   pablo" y sus caracteristicas
pablo = turtle.Turtle()
pablo.color("cyan")
pablo.pensize(4)
pablo.speed(10)
pablo.shape("turtle")

#Definimos acción de pablo
for lado in range(3):
    pablo.forward(100)
    pablo.left(120)


ventana.mainloop()

