from pygame import *
from config_game import walk
clock = time.Clock()
init() 
#розмір вікна з грою
sckrin = display.set_mode((736,490))
#назва гри 
display.set_caption("zombie apokalipsis beta") 
#іконка гри
icon = image.load(r'c:\YuraWoin\game\images\gameone.jpg')
display.set_icon(icon)
#фон
fon = image.load(r'images/fonforgame.jpg')
#фон для хати
fon1 = image.load(r'c:\YuraWoin\game\images\home.png')
#шрифт для тексту
myfount = font.Font(r'c:\YuraWoin\game\founts\Comic_Relief,Tagesschrift\Comic_Relief\ComicRelief-Bold.ttf', 50)
#скін зомбі
zombie1 = image.load(r'images/chasing.png')
#добавлення зомбі на екран гри
zombie_timer = USEREVENT + 1
#таймер швидкості спавну зомбі
time.set_timer(zombie_timer, 5000)
zombie_list_in_game = []
walk_left, walk_right = walk()
player_anim_count = 0

fon_x = 0
#фоновий звук гри
fon_sounds = mixer.Sound(r'звуки/horror-rumble-winds-253834.mp3')
fon_sounds.play()
#картинка патронів
piv_pav = image.load(r'images/pulya.jpg') 
pivs_pavs = []
pulki = 10
shoot = True
shoot_cooldown = 500
last_shot_time = 0


player_speed = 5
player_x = 150
player_y = 250
is_jamp = False
jamp_count = 10



game_play = True
text_gameover = myfount.render('GAME OVER', False, 25)
text_restart = myfount.render('restart', False, 25)
restart_rect = text_restart.get_rect(topleft=(245, 300))

e_presed = False

#цикл який запускає всю гру
ranning = True
while ranning:

    sckrin.blit(fon, (fon_x + 0, 0))
    sckrin.blit(fon, (fon_x + 736, 0))
    sckrin.blit(fon, (fon_x + 1472, 0))
    sckrin.blit(fon, (fon_x + 2208, 0))
    sckrin.blit(fon, (fon_x + 2944, 0))

    if game_play:
        keys = key.get_pressed()
        def zombie():
            global game_play
            player_rect = walk_left[0].get_rect(topleft=(player_x, player_y))
            if zombie_list_in_game:
                for (i, el) in enumerate(zombie_list_in_game):
                    sckrin.blit(zombie1, el)
                    el.x -= 10
                    if player_rect.colliderect(el):
                        game_play = False
                
                    if el.x < -10:
                        zombie_list_in_game.pop(i)
        zombie()
        current_time = time.get_ticks()

        #ходьба і анімація ходьби
        def hodba():
            global player_x, player_anim_count, fon_x
            abc = False 
            if keys[K_s or K_LEFT] and player_x > 50:
                player_x -= player_speed
                sckrin.blit(walk_left[player_anim_count], (player_x, player_y))
                abc = True
            elif keys[K_w or K_RIGHT]:
                if player_x >= 450 and fon_x > - 5000:
                    fon_x -= player_speed
                elif player_x < 450:
                    player_x += player_speed
                sckrin.blit(walk_right[player_anim_count], (player_x, player_y))
                abc = True 
            else: 
                sckrin.blit(walk_right[0], (player_x, player_y))
                if abc:
                    player_anim_count += 1
                    if player_anim_count >= len(walk_right):
                        player_anim_count = 0
                else:
                    player_anim_count = 0

            player_anim_count += 1
            if player_anim_count >= len(walk_right):
                player_anim_count = 0
        hodba()

        #дія і анімація стрибка
        def jump():
            global player_anim_count, is_jamp, jamp_count, player_y
            if not is_jamp:
                if keys[K_SPACE]:
                    is_jamp = True
            else:
                if jamp_count >= -10:
                    if jamp_count > 0:
                        player_y -= (jamp_count ** 2) / 2
                    else:
                        player_y += (jamp_count ** 2) / 2
                    jamp_count -= 1
                else:
                    is_jamp = False
                    jamp_count = 10
        jump()

        if current_time - last_shot_time > shoot_cooldown:
            shoot = True
            
        if pivs_pavs:
            for (i, el) in enumerate(pivs_pavs):
                el.x = el.x
                el.y = 300
                sckrin.blit(piv_pav, (el.x, el.y))
                el.x += 10

                if el.x > 736:
                    pivs_pavs.pop(i)    
                
                if zombie_list_in_game:
                    for (index, zombie_rect) in enumerate(zombie_list_in_game):
                        if el.colliderect(zombie_rect):
                            zombie_list_in_game.pop(index)
                            pivs_pavs.pop(i)
                            break
        if player_x == 500:
            fon_x += 50
        if player_x == 800:
            fon = fon1
            


           
                           

    else:
        sckrin.fill((242, 4, 4))
        sckrin.blit(text_gameover, (245, 200))
        sckrin.blit(text_restart, restart_rect)
        get_mouse = mouse.get_pos()
        if restart_rect.collidepoint(get_mouse) and mouse.get_pressed()[0]:
            game_play = True
            player_x = 150
            zombie_list_in_game.clear()
            pivs_pavs.clear()
            shoot = True
            last_shot_time = 0
            fon_x = 0


    
    

    #обнова дисплея
    display.update()
    #кінецю коду 
    
    for e in event.get():
        if e.type == QUIT:
            ranning = False
            quit()
        if e.type == zombie_timer:
            zombie_list_in_game.append(zombie1.get_rect(topleft=(740,290)))
    
    #стрільба мишкою
    if game_play and e.type == MOUSEBUTTONDOWN and e.button == 1 and pulki > 0 and shoot:
        pivs_pavs.append(piv_pav.get_rect(topleft=(player_x + 30, player_y + 10)))
        pulki -= 1
        shoot = False
        last_shot_time = time.get_ticks()

    clock.tick(15)