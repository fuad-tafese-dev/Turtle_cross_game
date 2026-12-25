# Turtle Crossing Game

This is a small game I made with Python's Turtle module while learning object-oriented programming. You control a turtle that has to cross a road full of moving cars. Every time you reach the other side, you go to the next level and the cars get faster.

I split the code into classes: `Player` for the turtle, `CarManager` for creating and moving the cars, and `Scoreboard` for showing the level and the game over message. `main.py` runs the game loop and checks if the turtle touches a car.

The collision detection was the tricky part for me at first. I learned to check the distance between the turtle and each car on every frame.

## How to play

```
python main.py
```

Press the Up arrow key to move the turtle forward. Try to reach the top without touching any car.

Fuad Tafese — github.com/fuad-tafese-dev
