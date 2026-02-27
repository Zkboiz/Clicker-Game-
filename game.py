#-----leaderboard variables-----

leaderboard_file_name = "a122_leaderboard.txt"
player_name = input("Please enter your name:")

#-----import statements-----

import turtle
import random as rand
import leaderboard as lb

#-----initialize turtle-----
wn = turtle.Screen()
wn.bgcolor("white")  # CHANGED: background color is now white

# The main target turtle
spot = turtle.Turtle()
spot.shape("circle")
spot_shape = "circle"
spot.shape(spot_shape)
spot_colors = ["pink", "blue", "green", "brown", "yellow", "orange"]
spot.color(spot_colors[0])

# The turtle that draws the border
box = turtle.Turtle()
box.penup()
box.goto(-400, 325)
box.pendown()

# The turtle that writes the score
score_writer = turtle.Turtle()
score_writer.ht()
score_writer.penup()
score_writer.color("black")  # CHANGED: text color to black so it shows on white bg
score_writer.goto(-365, 350)

# The turtle that writes the timer
counter = turtle.Turtle()
counter.ht()
counter.penup()
counter.color("black")  # CHANGED: text color to black so it shows on white bg
counter.goto(-50, 280)

#-----game configuration-----

font_setup = ("Arial", 20, "normal")
score = 0
timer = 15  # CHANGED: timer increased from 5 to 15 seconds
counter_interval = 1000
timer_up = False

#-----game functions-----

game_started = False
score = 0
timer = 15  # CHANGED: timer increased from 5 to 15 seconds


def start_game(x, y):
    global game_started
    if not game_started:
        game_started = True
        spot.onclick(score_counter)
        countdown()
        score_counter(x, y)


def change_position():
    random_size = rand.randint(1, 5)
    spot.shapesize(random_size)
    random_x = rand.randint(-200, 200)
    random_y = rand.randint(-150, 150)
    spot.penup()
    spot.hideturtle()
    spot.goto(random_x, random_y)
    spot.pendown()
    spot.showturtle()


def score_counter(x, y):
    global score
    if not timer_up:
        score += 1
        score_writer.clear()
        score_writer.write("Score: " + str(score), font=font_setup)
        random_color = rand.choice(spot_colors)
        spot.color(random_color)
        change_position()


def countdown():
    global timer, timer_up

    counter.clear()

    if timer <= 0:
        counter.write("Time's Up", font=font_setup)
        timer_up = True
        spot.hideturtle()
        spot.clear()  # FIXED: removes the leftover dot from the last position
        manage_leaderboard()
    else:
        counter.write("Timer: " + str(timer), font=font_setup)
        timer -= 1
        wn.ontimer(countdown, counter_interval)


def manage_leaderboard():
    global score
    global spot

    leader_names_list = lb.get_names(leaderboard_file_name)
    leader_scores_list = lb.get_scores(leaderboard_file_name)

    if (len(leader_scores_list) < 5 or score >= leader_scores_list[4]):
        lb.update_leaderboard(leaderboard_file_name, leader_names_list, leader_scores_list, player_name, score)
        lb.draw_leaderboard(True, leader_names_list, leader_scores_list, spot, score)
    else:
        lb.draw_leaderboard(False, leader_names_list, leader_scores_list, spot, score)


#-----events-----

# Draw the box once at the start
box.speed(0)
box.color("black")  # CHANGED: box color to black so it shows on white background

for step in range(2):
    box.forward(150)
    box.left(90)
    box.forward(75)
    box.left(90)
box.ht()

# Click event
spot.onclick(start_game)

# Keep window open
wn.mainloop()
