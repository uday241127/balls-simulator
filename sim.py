import pygame
import math
import sys

h=800
w=600
pygame.init()
screen=pygame.display.set_mode((h,w))
pygame.display.set_caption("simulator")

run=True
clock=pygame.time.Clock()
font=pygame.font.SysFont("Arial",40)
counter=0

g=500
dt=1/80
e=0

class Ball:
    def __init__(self,radius,x,y,vx,vy):
        self.mass=math.pi*(radius**2)
        self.radius=radius
        self.x=x
        self.y=y
        self.vy=vy
        self.vx=vx

    def update(self,g,dt):
        self.vy+=g*dt
        self.y+=self.vy*dt
        self.x+=self.vx*dt

    def bounce(self,e,counter):
        if self.y+self.radius>w and self.y>0:
            self.y=600-self.radius
            self.vy*=-e
            counter+=1

        if self.x+self.radius>h and self.x>0:
            self.x=800-self.radius
            self.vx*=-e
            counter+=1
        
        if self.x-self.radius<0 and self.x<0:
            self.x=self.radius
            self.vx*=-e
            counter+=1

        if self.y-self.radius<0 and self.y<0:
            self.y=self.radius
            self.vy*=-e
            counter+=1

        return counter
    def draw(self,screen):
        pygame.draw.circle(screen,(255,0,0),(int(self.x),int(self.y)),self.radius)

radius=25
x=400
y=0
vx=100
vy=500
b=Ball(radius,x,y,vx,vy)
while run:
    screen.fill((0,0,100))
    b.draw(screen)
    b.update(g,dt)
    counter=b.bounce(e,counter)
    col=font.render(f"collisions:{counter}",True,(0,0,0))
    x_cor=font.render(f"X:{int(b.x)}",True,(0,0,0))
    y_cor=font.render(f"Y:{int(b.y)}",True,(0,0,0))
    screen.blit(col,(500,100))
    screen.blit(x_cor,(500,200))
    screen.blit(y_cor,(500,300))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        
    pygame.display.update()
    clock.tick(60)
pygame.quit()