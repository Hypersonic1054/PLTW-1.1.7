#   a117_traversing_turtles.py
import turtle as trtl

# create an empty list of turtles
my_turtles = []

# use interesting shapes and colors
turtle_shapes = ["arrow", "turtle", "circle", "square", "triangle", "classic"]
turtle_colors = ["red", "blue", "green", "orange", "purple", "gold"]

for s in turtle_shapes:
  t = trtl.Turtle(shape=s)
  new_color = turtle_colors.pop()
  t.color(new_color)
  my_turtles.append(t)
  t.penup()

#  
startx = 0
starty = 0
current_direction = 90

#
for t in my_turtles:
  t.setheading(current_direction)
  t.goto(startx, starty)
  t.pendown()
  t.right(45)     
  t.forward(50)

#	
  startx = t.xcor()
  starty = t.ycor()
  current_direction = t.heading()

wn = trtl.Screen()
wn.mainloop()
