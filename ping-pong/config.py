from classe import *
WIDTH = 540
HEIGTH = 400
cores = [255,255,255]
tela = display.set_mode((WIDTH,HEIGTH))
clock = time.Clock()
r=0
g=1
b = 2
maior_pontuacao = 0

def reiniciar():
    global tela, cores
    cores = [255,255,255]
    ball = Ball(tuple(cores),tela)
    player = Player(tuple(cores),tela)
    gol = Gol(tela.get_width(),tela)
    return ball, player, gol

def pontos(ball):
    ponto = txt.render("Pontos: {}".format(ball.ponto),1,(255,255,255))
    return ponto

def get_rect_ponto(pontos):
    ponto = pontos
    rect_ponto = ponto.get_rect()
    rect_ponto.center = [50,10]
    return rect_ponto

def maior_pontos(ball):
    global maior_pontuacao
    if maior_pontuacao < ball.ponto:
        maior_pontuacao +=1
    maior_ponto = txt.render("Maior pontuação: {}".format(maior_pontuacao),1,(255,255,255))
    return maior_ponto

def get_rect_maior_ponto(maior_ponto):
    ponto = maior_ponto
    rect_maior_ponto = ponto.get_rect()
    rect_maior_ponto.center = [96,385]
    return rect_maior_ponto

def iniciar():
    global tela, texto, clock
    start = True
    inicio = Botoes(tela,"Inicio",(tela.get_width()//2,tela.get_height()//2))
    reinicio = Botoes(tela,"reiniciar",(tela.get_width()//2,tela.get_height()//3))
    sair = Botoes(tela,"Sair",(tela.get_width()//2,tela.get_height()//1.5))
    inicio.update()
    comecar = False
    while not comecar:
        display.update()
        for i in event.get():
            if i.type == QUIT:
                quit()
                exit()
        if inicio.aperta_botao():
            ball = Ball(tuple(cores),tela)
            player = Player(tuple(cores),tela)
            gol = Gol(tela.get_width(),tela)
            comecar = not comecar
    while start:
        display.update()
        for i in event.get():
            if i.type == QUIT:
                quit()
                exit()
        if ball.bateu == 1:
            tela.fill('black')
            reinicio.update()
            sair.update()
            if reinicio.aperta_botao():
                ball, player, gol = reiniciar()
                ball.bateu = 0
            elif sair.aperta_botao():
                quit()
                start = False
        else:
            tela.fill('black')
            tela.blit(pontos(ball),get_rect_ponto(pontos(ball)))
            tela.blit(maior_pontos(ball),get_rect_maior_ponto(maior_pontos(ball)))
            player.update()
            gol.update()
            ball.update(player.rect,gol.rect,tuple(cores))
            clock.tick(60)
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