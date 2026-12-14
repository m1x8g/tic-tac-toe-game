import pygame

pygame.init()

font=pygame.font.Font(None, 50)

# Colours
black = (0, 0, 0)
background=(20,20,20)
white = (255, 255, 255)

# X and O
playing_x=pygame.image.load("x.asesprite.png")
playing_o=pygame.image.load("o.asesprite.png")

screen = pygame.display.set_mode((600, 800))

clock=pygame.time.Clock()

x0y0=""
x0y1=""
x0y2=""
x1y0=""
x2y0=""
x1y1=""
x2y1=""
x2y2=""
x1y2=""

winner=""

event_position=(0,0)

turn="x"

running = True

game_over=False
game_over_draw=False

position_x=0
position_y=0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

            #Detecting click and marking click location
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            position_x = event.pos[0]
            position_y = event.pos[1]

            if position_x > 1 and position_x < 205 and position_y < 205:
                if x0y0 == "":
                    x0y0 = turn
                    turn = "o" if turn == "x" else "x"

            elif position_x >= 205 and position_x < 405 and position_y < 205:
                if x1y0 == "":
                    x1y0 = turn
                    turn = "o" if turn == "x" else "x"

            elif position_x >= 405 and position_y < 205:
                if x2y0 == "":
                    x2y0 = turn
                    turn = "o" if turn == "x" else "x"

            elif position_x > 1 and position_x < 205 and 205 <= position_y < 405:
                if x0y1 == "":
                    x0y1 = turn
                    turn = "o" if turn == "x" else "x"

            elif 205 <= position_x < 405 and 205 <= position_y < 405:
                if x1y1 == "":
                    x1y1 = turn
                    turn = "o" if turn == "x" else "x"

            elif position_x >= 405 and 205 <= position_y < 405:
                if x2y1 == "":
                    x2y1 = turn
                    turn = "o" if turn == "x" else "x"

            elif position_x > 1 and position_x < 205 and 405 <= position_y < 600:
                if x0y2 == "":
                    x0y2 = turn
                    turn = "o" if turn == "x" else "x"

            elif 205 <= position_x < 405 and 405 <= position_y < 600:
                if x1y2 == "":
                    x1y2 = turn
                    turn = "o" if turn == "x" else "x"

            elif position_x >= 405 and 405 <= position_y < 600:
                if x2y2 == "":
                    x2y2 = turn
                    turn = "o" if turn == "x" else "x"

                    



    screen.fill(background)



    #Grid
    pygame.draw.line(screen, (white),(200,0),(200,600),5)
    pygame.draw.line(screen, (white),(400,0),(400,600),5)
    pygame.draw.line(screen, (white),(0,200),(600,200),5)
    pygame.draw.line(screen, (white),(0,400),(600,400),5)
    pygame.draw.line(screen, (white),(0,600),(600,600),5)

    #x and o drawing
    if x0y0=="x":
        screen.blit(playing_x,(5,5))
    if x0y0=="o":    
        screen.blit(playing_o,(5,5))

    if x1y0=="x":
            screen.blit(playing_x,(205,5))
    if x1y0=="o":    
            screen.blit(playing_o,(205,5))

    if x2y0=="x":
            screen.blit(playing_x,(405,5))
    if x2y0=="o":    
            screen.blit(playing_o,(405,5))

    if x0y1=="x":
            screen.blit(playing_x,(5,205))
    if x0y1=="o":    
            screen.blit(playing_o,(5,205))
            

    if x0y2=="x":
            screen.blit(playing_x,(5,405))
    if x0y2=="o":    
            screen.blit(playing_o,(5,405))

    if x1y1=="x":
            screen.blit(playing_x,(205,205))
    if x1y1=="o":    
            screen.blit(playing_o,(205,205))
            

    if x1y2=="x":
            screen.blit(playing_x,(205,405))
    if x1y2=="o":    
            screen.blit(playing_o,(205,405))                 

    if x2y1=="x":
            screen.blit(playing_x,(405,205))
    if x2y1=="o":    
            screen.blit(playing_o,(405,205))
            

    if x2y2=="x":
            screen.blit(playing_x,(405,405))
    if x2y2=="o":    
            screen.blit(playing_o,(405,405))  
                   
    # Winning and draw conditions
    if x0y0==x0y1 and x0y0==x0y2 and x0y0!="":
        if x0y0=="x":
            winner="x"
        if x0y0=="o":
            winner="o"
        game_over=True

    if x0y0==x1y0 and x0y0==x2y0 and x0y0!="":
        if x0y0=="x":
            winner="x"
        if x0y0=="o":
            winner="o"  
        game_over=True

    if x1y0==x1y1 and x1y0==x1y2 and x1y0!="":
        if x1y0=="x":
            winner="x"
        if x1y0=="o":
            winner="o"  
        game_over=True  

    if x0y1==x1y1 and x0y1==x2y1 and x0y1!="":
        if x0y1=="x":
            winner="x"
        if x0y1=="o":
            winner="o"
        game_over=True

    if x0y2==x1y2 and x0y2==x2y2 and x0y2!="":
        if x0y2=="x":
            winner="x"
        if x0y2=="o":
            winner="o"
        game_over=True

    if x2y0==x2y1 and x2y0==x2y2 and x2y0!="":
        if x2y0=="x":
            winner="x"
        if x2y0=="o":
            winner="o"
        game_over=True

    if x0y0==x1y1 and x0y0==x2y2 and x0y0!="":          
        if x0y0=="x":
            winner="x"
        if x0y0=="o":
            winner="o"
        game_over=True

    if x0y2==x1y1 and x0y2==x2y0 and x0y2!="":
        if x0y2=="x":
            winner="x"
        if x0y2=="o":
            winner="o"
        game_over=True

    if x0y0!=""and x0y1!="" and x0y2!="" and x1y0!="" and x2y0!="" and x1y1!="" and x2y1!="" and x2y2!="" and x1y2!="" and game_over==False:
        game_over_draw=True

    if game_over:
        win_text=font.render(f"winner is: {winner}",True, white)
        screen.blit(win_text, (200,685))
    if game_over_draw:
        win_text=font.render("Its a draw!",True, white)
        screen.blit(win_text, (200,685))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()