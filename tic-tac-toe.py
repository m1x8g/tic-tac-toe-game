import pygame

pygame.init()

#fonts
font=pygame.font.Font(None, 50)
score_font=pygame.font.Font(None, 30)

# Colours
black = (0, 0, 0)
background=("#090F1a")
white = (255, 255, 255)

# images
playing_x=pygame.image.load("x.asesprite.png")
playing_o=pygame.image.load("o.asesprite.png")
play_button=pygame.image.load("play_button1.png")
exit_button=pygame.image.load("exit.png")

screen = pygame.display.set_mode((600, 800))

clock=pygame.time.Clock()

#positions
x0y0=""
x0y1=""
x0y2=""
x1y0=""
x2y0=""
x1y1=""
x2y1=""
x2y2=""
x1y2=""

event_position=(0,0)

# turn and winner
turn="x"
winner=""
wins_x=0
wins_o=0

#text on screen
restart_text=font.render("Press R to restart",True, white)


#menu
menu_text_to_play=font.render("Press here to play!",True, white)

running = True

#Game_state
game_over=False
game_over_draw=False
game_state="menu"

#click position
position_x=0
position_y=0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

            #Detecting click and marking click location
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game_over and not game_over_draw:
            position_x = event.pos[0]
            position_y = event.pos[1]
                    
            if game_state=="playing":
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
            if game_state=="menu":
                if position_x > 110 and position_x < 510 and position_y < 197 and position_y>137:
                    game_state="playing"
                if position_x > 110 and position_x < 510 and position_y < 397 and position_y>337:
                    running=False


    keys=pygame.key.get_pressed()

    screen.fill(background)

    #Drawing menu
    if game_state=="menu":
        screen.blit(exit_button,(110, 337))
        screen.blit(play_button,(110, 137))
        
        

    if game_state=="playing":
        #Text on screen
        turn_text=font.render(f"Current turn: {turn}",True, white)
        score_text_x=score_font.render(f"x wins: {wins_x}",True, white)
        score_text_o=score_font.render(f"o wins: {wins_o}",True, white)
        screen.blit(score_text_x, (10,610))
        screen.blit(score_text_o, (500,610))
        screen.blit(turn_text, (180,610))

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

        #check game_over or draw and execute text
        if game_over:
            win_text=font.render(f"winner is: {winner}",True, white)
            screen.blit(win_text, (200,650))
            screen.blit(restart_text, (150,700))
        if game_over_draw:
            win_text=font.render("Its a draw!",True, white)
            screen.blit(win_text, (200,650))
            screen.blit(restart_text, (150,700))

        #check for restart and restart
        if keys[pygame.K_r]:
            if winner=="x":
                wins_x+=1
            if winner=="o":
                wins_o+=1
            winner=""
            turn="x"
            game_over_draw=False
            game_over=False
            x0y0=""
            x0y1=""
            x0y2=""
            x1y0=""
            x2y0=""
            x1y1=""
            x2y1=""
            x2y2=""
            x1y2=""
         
    pygame.display.flip()

    clock.tick(60)

pygame.quit()