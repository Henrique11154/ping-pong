from pygame import sprite,key,K_r,K_q,K_RIGHT,K_LEFT,event,Rect,color,font,display,time,draw,init,QUIT,quit,mouse
from random import randint
init()
txt = font.SysFont("consolas",18,True)
class Player(sprite.Sprite):
    def __init__(self, color,surface):
        self.cor = color
        self.rect = Rect((250,20),(30,8))
        self.surface = surface
    def update(self):
        self.draw()
        self.moviment()
    def moviment(self):
        # Realiza o movimento do retangulo
        chave = key.get_pressed()
        if chave[K_RIGHT] and self.rect.right<=540:
            self.rect.x+=3
        if chave[K_LEFT] and self.rect.left>=0:
            self.rect.x-=3
    def draw(self):
        # desenha o retangulo na tela
        draw.rect(self.surface,self.cor,self.rect)
    def set_color(self,color:tuple):
        self.cor = color

class Ball(sprite.Sprite):
    def __init__(self, color,surface):
        # Inicia a bola em uma posição aleatoria
        # sua velocidade, se ela bateu no topo da tela
        # e pontuação a cada vez em que a bola bater no retangulo
        self.color = color
        x = randint(100,380)
        y = randint(300,380)
        self.circle = Rect((x,y),(12,20))
        self.velocy_x = 2
        self.velocy_y = randint(-2,2)
        self.bateu = 0
        self.ponto = 0
        self.safe_dist = 7
        self.surface = surface
    def update(self,rect,gol,color):
        self.draw()
        self.moviment(rect,gol,color)
    def moviment(self,rect,gol,color):
        # Realiza a movementação da bola com base em que ela está colidindo
        if self.colision(rect,color):
            self.velocy_y = (self.velocy_y*-1) +0.7
            self.ponto+=1
        if self.colision(gol,(0,0,0)):
            self.bateu = 1
            self.velocy_x = 0
            self.velocy_y = 0
        if self.circle.right >= self.surface.get_width() or self.circle.left <= 0:
            self.velocy_x*=-1
            self.set_color(color)
        if self.circle.bottom >= self.surface.get_height():
            self.velocy_y*=-1
            self.set_color(color)
        if self.velocy_y == 0:
            self.velocy_y = randint(-2,2)
        self.circle.x+=int(self.velocy_x)
        self.circle.y+=int(self.velocy_y)
    def draw(self):
        # Desenha um circulo na tela
        draw.circle(self.surface, self.color, self.circle.center, float((self.circle.width + self.circle.height)/4))
    def colision(self,rect2:Rect,color):
        # Verifica se o retangulo do circulo sobrepos outro retangulo
        if self.circle.colliderect(rect2):
            # Realiza os calculos para garantir uma colisão mais precisa
            # evita erros de colisão lateral
            cimaBaixo = self.circle.top - rect2.bottom
            esq_dir = self.circle.left - rect2.right
            dir_esq = rect2.left - self.circle.right
            if cimaBaixo < self.safe_dist and cimaBaixo > esq_dir and cimaBaixo > dir_esq:    
                self.set_color(color)
                return True
            if esq_dir < self.safe_dist and esq_dir > cimaBaixo:    
                self.set_color(color)
                self.velocy_x *= -1
                return True
            if dir_esq < self.safe_dist and dir_esq > cimaBaixo:    
                self.set_color(color)
                self.velocy_x *= -1
                return True
        return False
    def set_color(self,color:tuple):
        self.color = color

class Gol(sprite.Sprite):
    def __init__(self,largura,surface):
        # Inicia Retangulo de colisão para fim de jogo
        self.rect = Rect((0,0),(largura,1))
        self.surface = surface
    def draw(self):
        # Desenha o retangulo na tela
        draw.rect(self.surface,'red',self.rect)
    def update(self):
        self.draw()


class Botoes(sprite.Sprite):
    def __init__(self,surface,texto,pos):
        super().__init__()
        self.text = txt.render(texto,True,'white','black')
        self.rect = self.text.get_rect()
        self.surface = surface
        self.rect.center = (pos)
    def draw(self):
        self.surface.blit(self.text,self.rect)
    def update(self):
        self.draw()
    def aperta_botao(self):
        if self.rect.collidepoint(mouse.get_pos()) and mouse.get_pressed()[0]:
            return True
        return False