import turtle
import time
import os

wn = turtle.Screen()
wn.title("Pong Game by SJ")
wn.bgcolor("black")
wn.setup(width=800, height=600)
wn.tracer(0)

# Paddle 1

paddle_a = turtle.Turtle()
paddle_a.speed(0)
paddle_a.shape("square")
paddle_a.shapesize(stretch_wid=5, stretch_len=1)
paddle_a.color("white")
paddle_a.penup()
paddle_a.goto(-350, 0)
paddle_a_score = 0

# Paddle 2

paddle_b = turtle.Turtle()
paddle_b.speed(0)
paddle_b.shape("square")
paddle_b.shapesize(stretch_wid=5, stretch_len=1)
paddle_b.color("white")
paddle_b.penup()
paddle_b.goto(350, 0)
paddle_b_score = 0

# Ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.shapesize(stretch_len=0.8, stretch_wid=0.8)
ball.color("yellow")
ball.penup()
ball.goto(0, 0)
ball.dx = 1
ball.dy = 1

# Pen
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write(f"Player A : {paddle_a_score}   Player B : {paddle_b_score}", align="center", font=("Consolas", 24, "normal"))
# Functions


def paddle_a_up():
    y = paddle_a.ycor()
    y += 25
    paddle_a.sety(y)


def paddle_a_down():
    y = paddle_a.ycor()
    y -= 25
    paddle_a.sety(y)


def paddle_b_up():
    y = paddle_b.ycor()
    y += 25
    paddle_b.sety(y)


def paddle_b_down():
    y = paddle_b.ycor()
    y -= 25
    paddle_b.sety(y)


# Keyboard Inputs

wn.listen()

wn.onkeypress(paddle_a_up, "w")
wn.onkeypress(paddle_a_down, "s")


wn.onkeypress(paddle_b_up, "Up")
wn.onkeypress(paddle_b_down, "Down")

# Main gameloop

while True:
    pen.clear()
    pen.write(f"Player A : {paddle_a_score}   Player B : {paddle_b_score}", align="center", font=("Consolas", 24, "normal"))
    
    wn.update()

    # Move the ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Border checking
     
    if ball.ycor() >= 290:
        ball.sety(290)
        ball.dy *= -1
        # ball.sety(ball.ycor() + ball.dy)
        

    if ball.xcor() > 390:
        ball.setx(390)
        ball.goto(0,50)
        ball.dx *= -1
        ball.setx(ball.xcor() + ball.dx)
     
    if ball.ycor() <= -290:
        ball.dy *= -1
        ball.sety(ball.ycor() + ball.dy)

    if ball.xcor() < -390:
        ball.goto(0,50)
        ball.dx *= -1
        ball.setx(ball.xcor() + ball.dx)
     
    if (ball.xcor() > 340 and ball.xcor() < 350) and (ball.ycor() < paddle_b.ycor() + 40 and ball.ycor() > paddle_b.ycor() - 40):
        ball.setx(340)
        ball.dx *= -1
        paddle_b_score += 1
        
        
    if (ball.xcor() < -340 and ball.xcor() > -350) and (ball.ycor() < paddle_a.ycor() + 40 and ball.ycor() > paddle_a.ycor() - 40):
        ball.setx(-340)
        ball.dx *= -1
        paddle_a_score += 1
        