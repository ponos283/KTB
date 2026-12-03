import random
import sys

import pygame

pygame.init()

WIDTH = 1920
HEIGHT = 1080


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("KTB")
clock = pygame.time.Clock()
FPS = 60

font_letter = pygame.font.SysFont("arial", 36, bold=True)
font_info = pygame.font.SysFont("arial", 20, bold=True)
Cool = pygame.image.load("font1.png").convert_alpha()
outside = pygame.image.load("outside.png").convert_alpha()
main =  [
       pygame.image.load("fonan1.png").convert_alpha(),
       pygame.image.load("fonan2.png").convert_alpha(),
       pygame.image.load("fonan3.png").convert_alpha(),
       pygame.image.load("fonan4.png").convert_alpha(),
]
COLOR_EMPTY = (18, 18, 19)
COLOR_BORDER_IDLE = (58, 58, 60)
COLOR_BORDER_ACTIVE = (130, 130, 135, 0)

player_rect = pygame.Rect(1800, 970, 20, 108)
PLAYER_SPEED = 5
class Camera:
    def __init__(self, width, height):
        self.offset = pygame.Vector2(0, 0) #xy
        self.width = width
        self.height = height

    def update(self, player):
        self.offset.x = player_rect.x - 1000
        self.offset.y = player_rect.y - 600
        
camera = Camera(WIDTH, HEIGHT)
wall_rect = pygame.Rect(450, 180, 120, 240)
trigger_rect = pygame.Rect(200, 100, 140, 140)

walkright = [
    pygame.image.load("walk1.png").convert_alpha(),
    pygame.image.load("walk2.png").convert_alpha(),
    pygame.image.load("walk3.png").convert_alpha(),
    pygame.image.load("walk4.png").convert_alpha()
]
walkleft = [
    pygame.image.load("walkl1.png").convert_alpha(),
    pygame.image.load("walkL2.png").convert_alpha(),
    pygame.image.load("walkl3.png").convert_alpha(),
    pygame.image.load("walkL4.png").convert_alpha()
]
idle = [
    pygame.image.load("idle1.png").convert_alpha(),
    pygame.image.load("idle2.png").convert_alpha(),
    pygame.image.load("idle3.png").convert_alpha(),
    pygame.image.load("idle4.png").convert_alpha()

]
putgloves = [
    pygame.image.load("gloves1.png").convert_alpha(),
    pygame.image.load("gloves2.png").convert_alpha(),
    pygame.image.load("gloves3.png").convert_alpha(),
    pygame.image.load("gloves4.png").convert_alpha(),
    pygame.image.load("gloves5.png").convert_alpha(),
    pygame.image.load("gloves6.png").convert_alpha(),
    pygame.image.load("gloves7.png").convert_alpha(),
    pygame.image.load("gloves8.png").convert_alpha(),
    pygame.image.load("gloves9.png").convert_alpha(),
    pygame.image.load("gloves10.png").convert_alpha(),
    pygame.image.load("gloves11.png").convert_alpha(),
    pygame.image.load("gloves12.png").convert_alpha(),
    pygame.image.load("gloves13.png").convert_alpha(),
    pygame.image.load("gloves14.png").convert_alpha(),
    pygame.image.load("gloves15.png").convert_alpha(),
    pygame.image.load("gloves16.png").convert_alpha(),
    pygame.image.load("gloves17.png").convert_alpha(),
    pygame.image.load("gloves18.png").convert_alpha(),
    pygame.image.load("gloves19.png").convert_alpha(),
    pygame.image.load("gloves20.png").convert_alpha(),
    pygame.image.load("gloves21.png").convert_alpha(),
    pygame.image.load("gloves22.png").convert_alpha(),
    pygame.image.load("gloves23.png").convert_alpha()
]
frame_index = 0
animation_timer = 0.0
frame_duration = 0.06
frame_indexmorethan4 = 0
approve_btn = pygame.Rect(0, 445, 108, 100)
elev_btn = pygame.Rect(1065, 970, 100, 165)
# Игровые переменные

inventory = []          
persent1 = False
persent28 = False
persent42 = False
percent58 = False
percent72 = False
persent88 = False
percent100 = False
is_win = False
main_menu = None
font = None
running = True
elvevator_up = None
elevator_down = None
player_decisionabout_gloves = None #1
player_decisionabout_music = None #2
player_decisionabout_note = None 
player_decisionabout_windowcat = None #3
player_decisionabout_doorlock = None #4
player_decisionabout_takethegunof = None #7
player_decisionabout_fridgealcohol = None
player_decisionabout_alcohol = None #5
player_decisionabout_putguninbosshand = None #6
wire_1 = None
wire_2 = None
wire_3 = None
pen = None
put_note_deck = None
magnet = None
ruller_metal = None
#гэги для прикола хыхыхы
play_with_bucket = None
pee = None
#qeb yrkkv fp zljfkd clo vlr
tbicfy = None
while running:
    mouse_pos = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

         
            if approve_btn.collidepoint(event.pos):
                player_decisionabout_gloves = True
                animation_timer = 0 
                frame_indexmorethan4 = 0
                inventory.append ("перчатки")
                print (inventory)
                approve_btn = pygame.Rect(0, 9999, 0, 0)
            elev_btn_world_pos = (
                event.pos[0] + int(camera.offset.x),
                event.pos[1] + int(camera.offset.y),
            )
            if elev_btn.collidepoint(elev_btn_world_pos):
                elvevator_up = True
                animation_timer = 0 
                frame_indexmorethan4 = 0
                print ("da")
               

        
            
            
        keys = pygame.key.get_pressed()

        if keys [pygame.K_RETURN]:
            main_menu = True
            print ("start")
        if main_menu :
            dx = 0
            dy = 0
            camera.update(player_rect)
        
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                    dx -= PLAYER_SPEED
                    print (player_rect.x)
                    print (player_rect.y)
                    

            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                    dx += PLAYER_SPEED
                    print (elev_btn.y)
                    print (elev_btn.x)
            if elvevator_up == True:
                    dy = -20 
                    dx = 0.1     
                    PLAYER_SPEED = 0 
        
            player_rect.x += dx
            player_rect.y += dy

        if player_rect.y == 290 :
            keys = pygame.key.get_pressed()
            dy -= 0
            dy = 0 
            dx = 0
            PLAYER_SPEED = 5
            elvevator_up = None
   
    dt = clock.tick(60) / 1000.0  

    animation_timer += dt
    if animation_timer >= frame_duration:
        animation_timer -= frame_duration
        frame_index = (frame_index + 1) % len(walkright)
    
    if frame_indexmorethan4 < len(putgloves) - 1:
            frame_indexmorethan4 += 1
    else:
            player_decisionabout_gloves = False
            frame_indexmorethan4 = 0
    player_rect.clamp_ip(screen.get_rect())


    is_hover_approve = approve_btn.collidepoint(mouse_pos)
    mouse_world_pos = (
        mouse_pos[0] + int(camera.offset.x),
        mouse_pos[1] + int(camera.offset.y),
    )
    is_hover_approve2 = elev_btn.collidepoint(mouse_world_pos)

    
    screen.blit(main[frame_index], (130, 100))
    surface = pygame.Surface((player_rect.width, player_rect.height), pygame.SRCALPHA)
    ui_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    surface.fill((0, 0, 0, 100))  
    if main_menu:
        frame_duration = 0.15
        screen.blit (outside, (0, 0))
        screen.blit(Cool, (-camera.offset.x, -camera.offset.y))
    
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            screen.blit(walkright[frame_index], (player_rect.x - camera.offset.x, player_rect.y - camera.offset.y))
    elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
            screen.blit(walkleft[frame_index], (player_rect.x - camera.offset.x, player_rect.y - camera.offset.y))
    elif player_decisionabout_gloves:
            screen.blit(putgloves[frame_indexmorethan4], (player_rect.x - camera.offset.x, player_rect.y - camera.offset.y))      
    else:
           screen.blit(idle[frame_index], (player_rect.x - camera.offset.x, player_rect.y - camera.offset.y))
    
    ui_surface.fill((0, 0, 0, 0))

    pygame.draw.rect(Cool, (0, 0, 0, 100), approve_btn, border_radius=10)
    elev_btn_screen = elev_btn.move(-int(camera.offset.x), -int(camera.offset.y))
    pygame.draw.rect(ui_surface, (0, 0, 0, 100), elev_btn_screen, border_radius=10)

    screen.blit(ui_surface, (0, 0))

    screen.blit(surface, (player_rect.x - camera.offset.x, player_rect.y - camera.offset.y))
    
    pygame.draw.rect(screen, (0, 0, 0, 0), surface.get_rect())
    
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()