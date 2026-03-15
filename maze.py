from pygame import *
import time as t

mixer.init()
#import time
clock = time.Clock() #
FPS = 60
window = display.set_mode((700, 500))
display.set_caption('Лабиринт')
backwind = transform.scale(
    image.load('background.jpg'),
    (700, 500)
)
font.init()
keys_pressed = key.get_pressed()
game = True
finish = False
font = font.Font(None,70)
win = font.render('YOU WIN', True, (255, 215, 0))
lose = font.render('YOU LOSE', True, (253, 0, 0))
for e in event.get():
        if e.type == QUIT:
            game = False
    clock.tick(FPS)
    display.update()





mixer.music.load('jungles.ogg')

class Sprite(sprite.Sprite):
    def __init__(self, x, y, file, size_x, size_y):
        self.x = x
        self.y = y
        self.file = file
        self.size_x = size_x
        self.size_y = size_y
        self.sprite = transform.scale(image.load(self.file), (self.size_x, self.size_y))
        self.rect = self.sprite.get_rect()
        self.rect.x = x
        self.rect.y= y


    def spawn(self):
        
        window.blit(self.sprite, (self.rect.x, self.rect.y))

class Hero_sprite(Sprite):
    def __init__(self, x, y, file, size_x, size_y, speed):
        super().__init__(x, y, file, size_x, size_y)
        self.speed = speed
    def move(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_f] and self.y < 500:
            self.rect.y += self.speed
        if keys_pressed[K_w]:
            self.rect.y -= self.speed
        if keys_pressed[K_a]:
            self.rect.x -= self.speed
        if keys_pressed[K_d] and self.x < 700:
            self.rect.x += self.speed


class Enemy(Sprite):
    def __init__(self, x, y, file, size_x, size_y, speed, kon):
        super().__init__(x, y, file, size_x, size_y)
        self.speed = speed
        self.kon = kon
        self.direction = 'left'
    def quarte(self):
        if self.rect.x <= 375:
            self.direction = 'right'
        if self.rect.x > 600:
            self.direction = 'left'

        if self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, size_x, size_y, wall_x, wall_y):
        self.size_x = size_x
        self.size_y = size_y
        self.image = Surface((self.size_x, self.size_y))
        self.image.fill((131, 124, 51))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    def spawn(self):
        window.blit(self.image, (self.rect.x, self.rect.y))



hero = Hero_sprite(50, 400, 'hero.png', 45, 45, 10)
enemy = Enemy(500, 400, 'cyborg.png', 45, 45, 7, 1)
gold = Sprite(500, 450, 'treasure.png', 65, 65)
wall_1 = Wall(600, 15, 0, 0)
wall_enemy_left = Wall(15, 350, 450, 150)
wall_enemy_right = Wall(15, 350, 550, 150)


if sprite.collide_rect(hero, gold):
            window.blit(win, (200, 200))


while game == True and finish == False:
    window.blit(backwind, (0, 0))
    hero.spawn()
    enemy.spawn()
    gold.spawn()
    wall_1.spawn()
    wall_enemy_right.spawn()
    wall_enemy_left.spawn()
    hero.move()
    enemy.quarte()

    mixer.music.play()
    if sprite.collide_rect(hero, enemy) or sprite.collide_rect(hero, wall_1) or sprite.collide_rect(hero, wall_enemy_left) or sprite.collide_rect(hero, wall_enemy_right) :
        window.blit(lose, (200, 200))
        game = False




    if finish != True:
        if sprite.collide_rect(hero, gold):
            window.blit(win, (200, 200))
            finish = True
    