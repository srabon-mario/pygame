import pygame 
from sys import exit
from random import randint

def display_score():
    current_time = int(pygame.time.get_ticks()/200) - start_time
    score_surface = test_font.render(f"SCORE- {current_time}",False,(64,64,64))

    score_rect = score_surface.get_rect(center =(380,30))
    screen.blit(score_surface,score_rect)
    return current_time
    
def obstacle_movement(obstacle_list):
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -= 6

            if obstacle_rect.bottom == 350:
                screen.blit(enemy2_surface,obstacle_rect)
            elif obstacle_rect.bottom == 408 and obstacle_rect.width == enemy_surface.get_width():
                screen.blit(enemy_surface, obstacle_rect)
            elif obstacle_rect.bottom == 408 and obstacle_rect.width == enemy3_surface.get_width():
                screen.blit(enemy3_surface, obstacle_rect)
                 
        obstacle_list = [obstacle for obstacle in obstacle_list if obstacle.x > - 100]

        return obstacle_list
    else : return []

def collision(player, obstacles):
    if obstacles:
        for obstacle_rect in obstacles:
            if player.colliderect(obstacle_rect):
            
                if player.bottom <= obstacle_rect.top + 10:return True               
                elif obstacle_rect.left <= player.left: return True
                else:return False
    return True

pygame.init()
screen = pygame.display.set_mode((800,500))
pygame.display.set_caption('GOAT’s Flight X ')
clock = pygame.time.Clock()
test_font = pygame.font.Font("E:\CODE\Python\PYGAME\GOAT’s Flight X\La Machine Company.ttf",30)
test_font2 = pygame.font.Font("E:\CODE\Python\PYGAME\GOAT’s Flight X\X Varsity Regular.ttf",30)
test_font3 = pygame.font.Font("E:\CODE\Python\PYGAME\GOAT’s Flight X\Super Kindly.ttf",50)

game_active = False
start_time = 0
score = 0
background_sound = pygame.mixer.Sound("E:\CODE\Python\PYGAME\GOAT’s Flight X\game-background.mp3")
background_sound.set_volume(0.7)
background_sound.play()





#Surface
sky_surface = pygame.image.load('E:\CODE\Python\PYGAME\GOAT’s Flight X\sky.png').convert()
ground_surface = pygame.image.load('E:\CODE\Python\PYGAME\GOAT’s Flight X\ground.jpg').convert()


#obstacles :
enemy_surface = pygame.image.load("E:\CODE\Python\PYGAME\GOAT’s Flight X\ishowspeed.png").convert_alpha()
enemy2_surface = pygame.image.load("E:\CODE\Python\PYGAME\GOAT’s Flight X\cr7.png").convert_alpha()
enemy3_surface = pygame.image.load("E:\CODE\Python\PYGAME\GOAT’s Flight X\s.ramos.png").convert_alpha()


obstacle_rect_list = []

player_surface = pygame.image.load("E:\CODE\Python\PYGAME\GOAT’s Flight X\messi.png").convert_alpha()
player_rect = player_surface.get_rect(midbottom= (70,410))
player_gravity = 0

#Intro screen
player_stand = pygame.image.load("E:\CODE\Python\PYGAME\GOAT’s Flight X\messi_intro.png").convert_alpha()
player_stand_rect = player_stand.get_rect(center = (390,200))
player_y_pos = 30

game_name = test_font3.render('GOAT’s Flight X',False,'Black')
game_name_rect = game_name.get_rect(center = (380,30))

game_message =test_font2.render('# Press space to run #',False,'Black')
game_message_rect = game_message.get_rect(center = (400,400))

#Timer 
obstacle_timer = pygame.USEREVENT +1
pygame.time.set_timer(obstacle_timer,1200)

#Sounds
jump_sound = pygame.mixer.Sound("E:\CODE\Python\PYGAME\GOAT’s Flight X\jump.mp3")
game_sound = pygame.mixer.Sound("E:\CODE\Python\PYGAME\GOAT’s Flight X\messi.mp3")
game_sound.set_volume(0.4)
end_sound = pygame.mixer.Sound("E:\CODE\Python\PYGAME\GOAT’s Flight X\suiii.mp3")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.QUIT()
            exit()
    
        if game_active:
            if event.type == pygame.MOUSEMOTION and player_rect.bottom >= 410:
                if player_rect.collidepoint(event.pos) :
                    player_gravity = -22
                    jump_sound.play()


            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and player_rect.bottom >= 410:
                    player_gravity = -22
                    jump_sound.play() 

        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                start_time = int(pygame.time.get_ticks()/200) 
                background_sound.stop()


        if event.type == obstacle_timer :
            if randint(0,2):
                obstacle_rect_list.append(enemy_surface.get_rect(bottomleft = (randint(900,1100),408)))
            elif randint(0,2):
                obstacle_rect_list.append(enemy3_surface.get_rect(bottomleft = (randint(950,1150),408)))
            else :
                obstacle_rect_list.append(enemy2_surface.get_rect(bottomleft = (randint(900,1100),350)))
    

    if game_active:
        screen.blit(sky_surface,(0,0))
        screen.blit(ground_surface,(0,400))
        
        score = display_score()
        
        if not pygame.mixer.Channel(1).get_busy():
            pygame.mixer.Channel(1).play(game_sound, loops=-1)


        
        #Player 
        player_gravity +=1
        player_rect.y += player_gravity
        if player_rect.bottom >= 410:
            player_rect.bottom = 410
        screen.blit(player_surface,player_rect)
        
        #Obstacle movement:
        obstacle_rect_list =obstacle_movement (obstacle_rect_list)

        if not collision(player_rect, obstacle_rect_list):
            game_active = False
            obstacle_rect_list.clear()
            pygame.mixer.Channel(1).stop() 
            end_sound.play() 


    else :
        screen.fill((94,129,162))
        screen.blit(player_stand,player_stand_rect)
        obstacle_rect_list.clear()
        player_rect.midbottom = (80,300)
        player_gravity = 0

        score_massage = test_font2.render(f"You socre : {score}",False,'Black')
        score_massage_rect = score_massage.get_rect(center =(400,400))
        screen.blit(game_name,game_name_rect)

        if score == 0:
            screen.blit(game_message,game_message_rect)
        else :
            screen.blit(score_massage,score_massage_rect)


    
    

    pygame.display.update()
    clock.tick(60)