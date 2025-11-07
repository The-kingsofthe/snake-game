from turtle import  Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.highscore = self.get_highscoor()
        self.color("white")
        self.penup()
        self.goto(0,350)
        self.hideturtle()
        self.update_score()
    def get_highscoor(self):
        with open("highscoor.txt","r") as file:
            return int(file.read())
    def save_highscore(self):
        with open("highscoor.txt","w") as file:
            file.write(str(self.highscore))
             
                  
        
        
    def update_score(self):
        self.write(f"Score: {self.score} High Score: {self.highscore}", align="center",font= ("Arial",24,"normal"))
    def increas_score(self):
        self.score +=1
        self.clear()
        self.update_score()
    def game_over(self):
        self.clear()
        self.screen.bgcolor("darkred")
        self.goto(0,0)
        if self.score > self.highscore:
            self.highscore = self.score
            self.save_highscore()
        self.write(f"----------------------Gama Over-------------------- \n\nFinial Score: {self.score} \n\n High Score: {self.highscore} ",align="center",font=("Arial",24,"normal"))