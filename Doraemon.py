from asyncio import sleep
import turtle as t
import pygame as py
import time
import os
import math

def play():
    py.mixer.music.load("Doraemon.mp3")
    py.mixer.music.play(loops=0)

def coord(x, y):
        t.penup()
        t.goto(x, y)
        t.pendown()
    

def ellipse(rad):
     for i in range(2):
        t.circle(rad, 90)
        t.circle(rad//2, 90)
  
def dora():
        play()
        t.getscreen()
        t.pensize(4)
        
        t.hideturtle()
        time.sleep(1)
        
        t.speed(1)
#left eye 
        coord(-11,200)     
        t.seth(45)
        ellipse(30)
        
#right eye   
        coord(30, 200)   
        ellipse(30)
     
#left eye dot  
        
        coord(-15, 210)    
        t.dot()
        
#right eye dot          
        coord(15, 210)
        t.dot()
        
#nose
        coord(8, 180)   
        t.circle(12)
        coord(0,176)
        t.goto(0,133)

        t.speed(10)
#innerface
        coord(90,20)        
        t.circle(120, 119)
        t.penup()
        t.circle(120, 40)
        t.pendown()
        t.circle(120, 210)
        
#outerface 
        coord(122,44)        
        t.circle(150)

        t.speed(1)
#left hand
        coord(-80,0)
        t.circle(-400, -35)
        t.circle(-25)
        
        t.speed(6)
#right hand    
        coord(80,0)
        t.seth(130)
        t.circle(400, -35)
        t.circle(25)

#bell
        coord(25,-40)
        t.circle(25)
        coord(-25, -40)
        t.goto(25, -40)
        
#belt   
        coord(25,-40)
        t.seth(20)
        t.circle(120, 35)
        coord(-25,-40)
        t.seth(-20)
        t.circle(120, -35)

        t.speed(3)     
#Tummy  
        coord(-80,0)
        t.seth(60)
        t.circle(-290, -60)
        
        coord(80,0)
        t.seth(123)
        t.circle(290, -60)

#Foot  
        coord(-7, -300)
        t.seth(135)
        ellipse(60)

        coord(98, -300)
        ellipse(60)

        t.speed(1)
#Pocket
        t.seth(50)
        coord(-80,0)
        t.circle(-100, -260)
        
        t.seth(-90)
        coord(-60, -75)
        t.circle(60, 180)

        t.goto(-60, -75)

#Smile       
        coord(-80, 120)
        t.circle(-80, -180)
        t.goto(-80, 120)

#Moustache

        coord(-20, 170)
        t.goto(-160, 190)
        coord(-20, 150)
        t.goto(-160, 150)
        coord(-20, 130)
        t.goto(-160, 110)

        coord(20, 170)
        t.goto(160, 190)
        coord(20, 150)
        t.goto(160, 150)
        coord(20, 130)
        t.goto(160, 110)
        
        t.exitonclick()
        t.done()
        
        
 
def main():
        py.mixer.init()         # initialise the pygame
        dora()

if __name__ == "__main__":
        main()







