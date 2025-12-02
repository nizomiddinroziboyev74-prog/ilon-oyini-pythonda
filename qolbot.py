from turtle import Turtle, Screen
import time
from snake import Snake
from food  import Food
from scoreboard import Scoreboad
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Ilon oyini")
screen.tracer(0)

snake = Snake()
food = Food()
score = Scoreboad()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.right, "Right")
# agar chapga harakat qo'shmoqchi bo'lsangiz:
screen.onkey(snake.left, "Left")

# agar segmentlarni Snake klassi ichida boshqarayotgan bo'lsangiz,
# quyidagi qo'shimcha segmentlar shunchaki misol bo'lib qoladi.
# segment_1 = Turtle("square")
# segment_1.color("white")

# segment_2 = Turtle("square")
# segment_2.color("white")
# segment_2.goto(-20, 0)

# segment_3 = Turtle("square")
# segment_3.color("white")
# segment_3.goto(-40, 0)

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.2)
    snake.move()
    
     
    if snake.segments[0].distance(food)<15:
        food.refresh()
        snake.extent()
        score.increase_score()


    if snake.segments[0].xcor() > 280 or snake.segments[0].xcor() < -280 or \
        snake.segments[0].ycor() > 280 or snake.segments[0].ycor() < -280:
        
        game_is_on = False
        score.game_over()

    for segment in snake.segments:
        if segment == snake.segments[0]:
            pass
        elif snake.segments[0].distance(segment) < 10:
            game_is_on = False
            Scoreboad.game_over()

screen.exitonclick() 