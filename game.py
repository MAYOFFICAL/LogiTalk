from pygame import *
from random import *
class GameSprite(sprite.Sprite):
    def __init__(self, img, x, y, width, height, speed):
        super().__init__()
        self.old_size_x = width
        self.old_size_y = height
        width = int(width/700*win_width)
        height = int(height/500*win_height)
        x = int(x / 700 * win_width)
        y = int(y / 500 * win_height)
        self.image = transform.scale(image.load(img), (width, height)) #завантажити картинку і змінити розмір
        self.speed = speed
        self.rect = self.image.get_rect() #отримати хітбокс з картинки
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))#відмальовка пресонажа в координатах хітбокса
class Player(GameSprite):
    #
    direction = ''
    def update(self):
        keys = key.get_pressed()#отримати списко усіх натиснутих клавіш
        if keys[K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
            self.direction = 'left'
        elif keys[K_RIGHT] and self.rect.x < win_width - 50:
            self.rect.x += self.speed
            self.direction = 'right'
        elif keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
            self.direction = 'up'
        elif keys[K_DOWN] and self.rect.y < win_height - 50:
            self.rect.y += self.speed
            self.direction = 'down'
        
        if sprite.spritecollide(self, walls, False):
            if self.direction == 'left':
                self.rect.x += self.speed
            if self.direction == 'right':
                self.rect.x -= self.speed
            if self.direction == 'up':
                self.rect.y += self.speed
            if self.direction == 'down':
                self.rect.y -= self.speed
        #
win_height = 500
win_width = 700
window = display.set_mode((win_width, win_height)) #створення вікна гри
display.set_caption('Лабіринт') #заголовок вікна
background = transform.scale(image.load('background.png'), (win_width, win_height)) #завантажити фон
player = Player('player.png', 25, 425, 50, 50, 10)
walls = sprite.Group()

wall1 = GameSprite('obj.png', 100, 100, 100, 20, 0)
walls.add(wall1)
wall2 = GameSprite('obj.png', 80, 150, 20, 100, 0)
walls.add(wall2)

clock = time.Clock() #об'єкт для обмеження кількості кадрів в секунду
font.init()
font1 = font.Font(None, 40) #створити шрифт1 розміром 40
win = font1.render('YOU WIN!!!', True, (0, 220, 0))#створити надпис
lose = font1.render('YOU LOSE!!!', True,(220, 0, 0))
game = True
finish = False
#
cil = GameSprite('obj.png', 200, 300, 50, 50, 0)
enemy = GameSprite('player.png', 300, 300, 50, 50, 4)
fps = 0
#
while game:
    for e in event.get(): #перебір усіх подій які сталися за цей кадр
        if e.type == QUIT: #перевірка на закриття вікна
            game = False #закрити гру
    if finish == False:
        window.blit(background, (0, 0)) #відмалювати фонову картинку в координатах 0, 0
        player.reset()
        player.update()
        walls.draw(window)
        #
        fps += 1
        if fps < 70:
            enemy.rect.y -= enemy.speed
        elif fps < 140:
            enemy.rect.y += enemy.speed
        elif fps < 210:
            enemy.rect.x += enemy.speed
        elif fps < 280:
            enemy.rect.x -= enemy.speed   
        else:
            fps = 0     
        enemy.reset()
        cil.reset()
        if sprite.collide_rect(player, cil):
            window.blit(win, (200, 200))
            finish = True
        if sprite.collide_rect(player, enemy):
            window.blit(lose, (200, 200))
            finish = True
        #
    display.update()#оновити екран
    clock.tick(60)#60 кадрів в секунду

