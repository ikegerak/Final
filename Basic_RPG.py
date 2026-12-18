#All required imports for program to function
from gpiozero import Button
from RPLCD.i2c import CharLCD
import random
from time import sleep
import sys

#Used to define the player
class Player():
    def __init__(self):
        self.name = "Player"
        self.hp = 25
        #self.defending = False - Unused Code

#Used to define enemies
class Enemy():
    def __init__(self,name,type):
        self.name = name.title()
        self.hp = bestiary[type]["hp"]
        self.attacks = bestiary[type]["moves"]

    def take_damage(self,damage):
        global enemies
        self.hp -= damage
        if self.hp <= 0:
            enemies.pop("enemy" + self.name[-1])
        return


#Sets up extra functions to easily change the screen for how i'm using it
class The_Screen():
    def __init__(self,screen):
        self.base_screen = screen
        self.arrow_pos = 1
        self.max_arrow_pos = 1
        self.text_set = ""

    def write_line(self,text,line):
        self.base_screen.cursor_pos = (line - 1, 1)
        self.base_screen.write_string(text)

    def move_arrow(self,new_pos = None):
        if new_pos == None:
            if self.arrow_pos == self.max_arrow_pos:
                self.move_arrow(1)
            else:
                self.move_arrow(self.arrow_pos + 1)
        else:
            self.arrow_pos = new_pos
            for i in range(4):
                self.base_screen.cursor_pos = (i, 0)
                self.base_screen.write_string(" ")
            self.base_screen.cursor_pos = (new_pos - 1, 0)
            self.base_screen.write_string(">")                     

    def took_damage(self,target,damage):
        lcd.clear()
        sleep(1)
        self.write_line(f"{target} took", 1)
        self.write_line(f"{damage} damage", 2)

        Select.wait_for_press()

        return

    def set_screen(self,screen_type,p = None):
        #contains all types of text sets that will be dislayed
        match screen_type:
            case "attack_menu":
                global enemies
                lcd.clear()
                sleep(1)
                ordered_enemies = list(enemies.keys())
                self.max_arrow_pos = len(enemies)
                for i in range(len(enemies)):
                    self.write_line(str(enemies[str(ordered_enemies[i])].name), i + 1)
                self.move_arrow(1)

                while not Select.is_pressed:
                    Scroll.when_pressed = self.move_arrow
                    sleep(0.1)
                
                damage = random.randint(3,8)

                match self.arrow_pos:
                    case 1:
                        self.took_damage(str(enemies[ordered_enemies[0]].name),str(damage))
                        enemies[ordered_enemies[0]].take_damage(damage)
                    case 2:
                        self.took_damage(str(enemies[ordered_enemies[1]].name),str(damage))
                        enemies[ordered_enemies[1]].take_damage(damage)
                    case 3:
                        self.took_damage(str(enemies[ordered_enemies[2]].name),str(damage))
                        enemies[ordered_enemies[2]].take_damage(damage)
                return

            case "enemy_attack":
                #global enemies
                for i in enemies:
                    lcd.clear()
                    sleep(1)
                    current_attack = random.choice(list(enemies[i].attacks))
                    damage = random.randint(e_attacks[current_attack]["min_damage"],e_attacks[current_attack]["max_damage"])
                    p.hp -= damage

                    lcd_extra.write_line(f"{enemies[i].name} uses {current_attack}",1)
                    lcd_extra.write_line(f"{p.name} loses {damage} hp", 2)

                    Select.wait_for_press()

                    if p.hp <= 0:
                        break

            case "main_menu":
                lcd.clear()
                sleep(1)
                self.max_arrow_pos = 4
                self.write_line("Attack",1)
                self.write_line("Defend",2)
                self.write_line("Check stats",3)
                self.write_line("Run",4)
                self.move_arrow(1)

                while not Select.is_pressed:
                    Scroll.when_pressed = self.move_arrow
                    sleep(0.1)
                    
                match self.arrow_pos:
                    case 1:
                        self.set_screen("attack_menu")
                    case 2:
                        lcd.clear()
                        sys.exit(0)
                        #self.set_screen()
                    case 3:
                        lcd.clear()
                        sys.exit(0)
                        #self.set_screen()
                    case 4:
                        lcd.clear()
                        sys.exit(0)
                return

#Dictionary of all enemies' stats and moves
bestiary = {
    "goblin" : {"hp" : 5, "moves" : ["whack"]}
}

#Dictionary of all enemy attacks and their possible damage
e_attacks = {
    "whack" : { "min_damage" : 2, "max_damage" : 6}
}

#IDK why I made scroll and select capitalized, but I'm too lazy to change it
Scroll = Button(26) #Black
Select = Button(21) #Red
lcd = CharLCD('PCF8574', 0x27) #change arguments to match system
lcd_extra = The_Screen(lcd)
lcd.clear()

enemies = {}

#The battle takes place inside a function so it will be to occur several times if needed in the future
def battle():
    player = Player()
    enemies_remaining = random.randint(1,3)
    global enemies
    enemies = {}
    for i in range(enemies_remaining):
        new_enemy = random.choice(list(bestiary))
        enemies["enemy" + str(i + 1)] = Enemy(new_enemy + str(i+1),new_enemy)
        lcd_extra.write_line(f"{enemies["enemy" + str(i + 1)].name.title()} attacks!",i+1)
    
    Select.wait_for_press()

    while len(enemies) > 0:
        lcd_extra.set_screen("main_menu")

        if len(enemies) <= 0:
            lcd.clear()
            sleep(1)

            lcd_extra.write_line("You won",1)

            Select.wait_for_press()

            lcd.clear()
            sys.exit(0)

        lcd_extra.set_screen("enemy_attack",player)

        if player.hp <= 0:
            lcd.clear()
            sleep(1)

            lcd_extra.write_line("You lost",1)

            Select.wait_for_press()

            lcd.clear()
            sys.exit(0)

battle()
