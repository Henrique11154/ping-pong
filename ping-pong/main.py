from classe import *
WIDTH = 540
HEIGTH = 400
cores = [255,255,255]
tela = display.set_mode((WIDTH,HEIGTH))
tmp = time.Clock()
ball = Ball(tuple(cores))
player = Player(tuple(cores))
gol = Gol(tela.get_width())
r=0
g=1
b = 2
maior_pontuacao = 0
texto = txt.render("Aperte q para sair ou r para repetir",1,tuple(cores))
rect_text = texto.get_rect()
rect_text.center = [WIDTH/2,HEIGTH/2]

def iniciar():
    inicio = Botoes(tela,"Inicio")
    if inicio.c

def reiniciar():
    global ball, player, gol, cores
    cores = [255,255,255]
    ball = Ball(tuple(cores))
    player = Player(tuple(cores))
    gol = Gol(tela.get_width())   

def pontos():
    ponto = txt.render("Pontos: {}".format(ball.ponto),1,(255,255,255))
    return ponto

def get_rect_ponto():
    ponto = pontos()
    rect_ponto = ponto.get_rect()
    rect_ponto.center = [50,10]
    return rect_ponto

def maior_pontos():
    global maior_pontuacao
    if maior_pontuacao < ball.ponto:
        maior_pontuacao +=1
    maior_ponto = txt.render("Maior pontuação: {}".format(maior_pontuacao),1,(255,255,255))
    return maior_ponto

def get_rect_maior_ponto():
    ponto = maior_pontos()
    rect_maior_ponto = ponto.get_rect()
    rect_maior_ponto.center = [96,385]
    return rect_maior_ponto

while True:
    for i in event.get():
        if i.type == QUIT:
            quit()
            exit()
    display.update()
    if ball.bateu == 1:
        tela.fill('black')
        tela.blit(texto,rect_text)
        tecla = key.get_pressed()
        if tecla[K_r]:
            reiniciar()
        elif tecla[K_q]:
            print("END GAME")
            quit()
            exit()
    else:
        tela.fill('black')
        tela.blit(pontos(),get_rect_ponto())
        tela.blit(maior_pontos(),get_rect_maior_ponto())
        player.update(tela)
        gol.update(tela)
        ball.update(player.rect,gol.rect,tela,tuple(cores))
        tmp.tick(60)
        if cores[r] <= 3:
            cores[r] = 255
        if cores[g] <= 5:
            cores[g] = 255
        if cores[b] <= 3:
            cores[b] = 255
        cores[r]-=5
        cores[g]-=4
        cores[b]-=2         
        player.set_color(tuple(cores))