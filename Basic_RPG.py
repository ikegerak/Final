from gpiozero import Button
from RPLCD.i2c import CharLCD
import random

#Used to define the player
class Player():
    def __init__(self):
        self.name = "Player"
        self.hp = 100

#Used to define enemies
class Enemy():
    def __init__(self,name,type):
        self.name = name
        self.hp = bestiary[type]["hp"]

#Sets up extra functions to easily change the screen for how i'm using it
class The_Screen():
    def __init__(self,screen):
        self.base_screen = screen
        self.arrow_pos = 0
        self.max_arrow_pos = 0
        self.text_set = ""

    def write_line(self,text,line):
        self.base_screen.cursor_pos = (line - 1, 1)
        self.base_screen.write_string(text)

    def move_arrow(self,new_pos=none):
        if new_pos == none:
            if self.arrow_pos == self.max_arrow_pos:
                self.move_arrow(1)
            else:
                self.move_arrow(self.arrow_pos + 1)
        else:
            self.arrow_pos = new_pos
            for i in range 4:
                lcd.
                

    def set_screen(self,screen_type):
        #contains all types of text sets that will be dislayed
        match screen_type:
            case "main_menu":
                lcd.clear()
                self.max_arrow_pos = 3
                self.write_line("Attack",1)
                self.write_line("Defend",2)
                self.write_line("Check stats",3)
                self.write_line("Run",4)



#Dictionary of all enemies' stats and moves
bestiary = {
    "goblin" : {"hp" : 50, "moves" : ["whack"]}
}
Scroll = Button(26) #Black
Select = Button(21) #Red
lcd = CharLCD('PCF8574', 0x27) #change this to match system
lcd_extra = The_Screen(lcd)
lcd.clear()

#The battle takes place inside a function so it will be to occur several times
def battle():
    player = Player()
    enemies_remaining = random.randint(1,3)
    enemies = {}
    for i in range(enemies_remaining):
        new_enemy = random.choice(list(bestiary))
        enemies["enemy" + str(i + 1)] = Enemy(new_enemy + str(i+1),new_enemy)
        lcd_extra.write_line(f"{enemies["enemy" + str(i + 1)].name.title()} attacks!",i+1)
    
    Select.wait_for_press()

    lcd_extra.set_screen("main_menu")
    #while enemies_remaining != 0:
        


battle()