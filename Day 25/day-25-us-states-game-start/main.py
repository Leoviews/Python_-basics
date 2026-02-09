import turtle
import pandas



screen = turtle.Screen()
screen.title("U.S States Game")
image ="blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
all_states = data.state.to_list()
guessed_states =[]

while len(guessed_states) <50:
    answer_state = screen.textinput(title=f"{len(guessed_states)}/50 state's name?", prompt="what's another state?").title()

    if answer_state == "Exit":
        # missing_states =[]
        # for state in all_states:
        #     if state not in guessed_states:
        #         missing_states.append(state)
        # new_data = pandas.DataFrame(missing_states)
        # new_data.to_csv("states_to_learn")

        missing_states = [state for state in all_states if state not in guessed_states]
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn")
        break
    from turtle import Turtle
    if answer_state in all_states:
        answer  = Turtle()
        answer.hideturtle()
        answer.penup()
        state_data = data[data.state == answer_state] #.item() gets the particular value
        guessed_states.append(answer_state)

        answer.goto(int(state_data.x.item()),int(state_data.y.item()))
        answer.write(state_data.state.item())



# state to learn.csv
