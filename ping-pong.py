from pygame import *

'''Описать классы'''
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, width, height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        self.speed = player_speed
        self.player_image = player_image
        self.height = height
        self.score = 0
    
    def change_size(self, new_width, new_height):
        self.image = transform.scale(image.load(self.player_image), (new_width, new_height))
        old_rect_x = self.rect.x
        old_rect_y = self.rect.y
        self.rect = self.image.get_rect()
        self.rect.x = old_rect_x
        self.rect.y = old_rect_y
    
    def change_speed(self, new_speed):
        self.speed = new_speed
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - 85:
            self.rect.y += self.speed
    
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 85:
            self.rect.y += self.speed

'''Класс для кнопок'''
class TextArea():
    def __init__(self, x=0, y=0, width=10, height=10, color=(255, 255, 255)):
        self.rect = Rect(x, y, width, height)
        self.fill_color = color
    
    def set_text(self, text, fsize=18, text_color = (0, 0, 0)):
        self.text = text
        self.image = font.Font(None, fsize).render(text, True, text_color)
    
    def draw(self, shift_x=0, shift_y=0):
        draw.rect(window, self.fill_color, self.rect)
        window.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))
    
    def collide_point(self, x, y):
        return self.rect.collidepoint(x, y)

'''Окно игры'''
win_width = 1376
win_height = 768
window = display.set_mode((win_width, win_height))
win_background = (128, 128, 128)
window.fill(win_background)


'''Вспомогательные переменные и шрифты'''
game = True
finish = True
in_game = False
in_settings = False
main_menu = True
clock = time.Clock()
FPS = 61
font.init()
main_font = font.Font(None, 48)
score_font = font.Font(None, 56)
pL_lose = main_font.render('ИГРОК СЛЕВА ПРОИГРАЛ!', True, (200, 0, 0))
pR_lose = main_font.render('ИГРОК СПРАВА ПРОИГРАЛ!', True, (200, 0, 0))

#Текст с названием игры в главное меню
title_font = font.Font(None, 96)
title_text = title_font.render('PING-PONG', True, (0, 255, 0))

#Подключение звука
mixer.init()
hit_sound = mixer.Sound('hit_the_ball.mp3')
funs_sund = mixer.Sound('funs_sound.mp3')


'''Игровые объекты'''
player_L = Player('left_rocket.png', 50, 344, 5, 15, 80)
player_R = Player('right_rocket.png', win_width - 50, win_height / 2 - 40, 5, 15, 80)
ball_start_x = win_width / 2 - 15
ball_start_y = win_height / 2 - 15
ball = GameSprite('ball.png', ball_start_x, ball_start_y, 5, 30, 30)

'''Настройки сложности. Уровень новичок'''
speed_x = 5
speed_y = 5

'''Меню'''
btn_start = TextArea(win_width / 2 - 100, win_height / 2 - 200, 200, 100)
btn_start.set_text('Начать игру', 40)

btn_settings = TextArea(win_width / 2 - 100, win_height / 2 - 50, 200, 100)
btn_settings.set_text('Настройки', 40)

'''Меню настроек'''
btn_easy = TextArea(win_width / 2 - 150, win_height / 2 - 250, 300, 100)
btn_easy.set_text('Новичок', 40)

btn_middle = TextArea(win_width / 2 - 150, win_height / 2 - 100, 300, 100)
btn_middle.set_text('Опытный', 40)

btn_hard = TextArea(win_width / 2 - 150, win_height / 2 + 50, 300, 100)
btn_hard.set_text('Профессионал', 40)

btn_back = TextArea(win_width / 2 - 150, win_height / 2 + 200, 300, 100)
btn_back.set_text('Назад', 40)



'''Игровой цикл'''
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        
        if e.type == MOUSEBUTTONDOWN and e.button == 1:
            x, y = e.pos
            if main_menu:
                if btn_start.collide_point(x, y):
                    finish = False
                    main_menu = False
                    in_game = True
                elif btn_settings.collide_point(x, y):
                    in_settings = True
                    main_menu = False

            if btn_back.collide_point(x, y) and in_settings:
                in_settings = False
                main_menu = True
            
            if btn_easy.collide_point(x, y) and in_settings:
                speed_x = 5
                speed_y = 5
                player_L.change_size(15, 80)
                player_R.change_size(15, 80)
                player_L.change_speed(15)
                player_R.change_speed(15)
                in_settings = False
                main_menu = True
            
            if btn_middle.collide_point(x, y) and in_settings:
                speed_x = 7.5
                speed_y = 7.5
                player_L.change_size(15, 55)
                player_R.change_size(15, 55)
                player_L.change_speed(16)
                player_R.change_speed(16)
                in_settings = False
                main_menu = True
            
            if btn_hard.collide_point(x, y) and in_settings:
                speed_x = 10
                speed_y = 10
                player_L.change_size(15, 40)
                player_R.change_size(15, 40)
                player_L.change_speed(17)
                player_R.change_speed(17)
                in_settings = False
                main_menu = True              

        
        if e.type == KEYDOWN:
            if e.key == K_ESCAPE:
                finish = True
                main_menu = True
                in_settings = False
    
    if finish == False:
        in_game = True
        in_settings = False
        main_menu = False
        #print("параметры игры:")
        #print("Скорость мяча:", speed_x, speed_y)
        #print("Размер ракетки:", player_L.height)
        #print("Скорость ракетки:", player_L.speed)
        window.fill(win_background)
        pL_score_text = score_font.render(str(player_L.score), 1, (255, 0, 0))
        pR_score_text = score_font.render(str(player_R.score), 1, (0, 255, 0))
        window.blit(pL_score_text, (win_width * 0.25, 20))
        window.blit(pR_score_text, (win_width * 0.75, 20))

        player_L.update_l()
        player_R.update_r()

        '''Перемещение мяча'''
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        '''Отскоки мяча от стен сверху и снизу'''
        if ball.rect.y <= 0 or ball.rect.y >= win_height - 30:
            speed_y *= -1
        
        '''Отскоки мяча от ракеток'''
        if sprite.collide_rect(player_L, ball) or sprite.collide_rect(player_R, ball):
            hit_sound.play()
            speed_x *= -1
        
        '''Проверка, что мяч ушел за край экрана (кто-то из игроков проиграл)'''
        if ball.rect.x <= 0:
            funs_sund.play()
            ball.rect.x = ball_start_x
            ball.rect.y = ball_start_y
            player_R.score += 1

            if player_R.score >= 3:
                #Очистка эрана
                window.fill(win_background)

                #Отрисовка ракеток и мяча
                player_L.reset()
                player_R.reset()
                ball.reset()

                #Вывод обновленного текста
                pL_score_text = score_font.render(str(player_L.score), 1, (255, 0, 0))
                pR_score_text = score_font.render(str(player_R.score), 1, (0, 255, 0))
                window.blit(pL_score_text, (win_width * 0.25, 20))
                window.blit(pR_score_text, (win_width * 0.75, 20))

                #Вывод надписи о победе
                window.blit(pL_lose, (450, 100))
                display.update()

                #Сброс очков и возврат  меню
                player_R.score = 0
                player_L.score = 0
                time.delay(3000)
                finish = True
                main_menu = True
                in_game = False
        
        if ball.rect.x >= win_width - 30:
            funs_sund.play()
            ball.rect.x = ball_start_x
            ball.rect.y = ball_start_y
            player_L.score += 1
            if player_L.score >= 3:
                #Очистка эрана
                window.fill(win_background)

                #Отрисовка ракеток и мяча
                player_L.reset()
                player_R.reset()
                ball.reset()

                #Вывод обновленного текста
                pL_score_text = score_font.render(str(player_L.score), 1, (255, 0, 0))
                pR_score_text = score_font.render(str(player_R.score), 1, (0, 255, 0))
                window.blit(pL_score_text, (win_width * 0.25, 20))
                window.blit(pR_score_text, (win_width * 0.75, 20))

                #Вывод надписи о победе
                window.blit(pR_lose, (450, 100))
                display.update()

                #Сброс очков и возврат  меню
                player_L.score = 0
                player_R.score = 0
                time.delay(3000)
                finish = True
                main_menu = True
                in_game = False
                

        player_L.reset()
        player_R.reset()
        ball.reset()

    elif in_settings:
        window.fill(win_background)
        btn_easy.draw(15, 40)
        btn_middle.draw(15, 40)
        btn_hard.draw(15, 40)
        btn_back.draw(15, 40)

    elif main_menu:
        window.fill(win_background)
        window.blit(title_text, (win_width * 0.38, 10))
        if in_game:
            btn_start.set_text('Продолжить игру', 30)
            btn_start.draw(15, 40)
        else:
            btn_start.set_text('Начать игру', 40)
            btn_start.draw(20, 40)
        btn_settings.draw(30, 40)
        

    display.update()
    clock.tick(FPS)

