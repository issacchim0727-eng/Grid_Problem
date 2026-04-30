import sys
import pygame
import pygame.gfxdraw
from pygame.locals import*
import NLF
from NLF import*
import math
#Thats a lot of things to import :O


pygame.font.init()
BG=pygame.display.set_mode((540,1000))
BG.fill((225,225,225))

GridCol=(0,0,0)
font = pygame.font.Font("Download/calibri-font-family/calibri-regular.ttf",70)
text = font.render("Grid", 1, (0,0,0))

#      -=-<[Start of functions]>-=-
#  •●• Re-evaluate function — gives data from the backround. This is used when I rotate my phone.
BGw=BG.get_width()
BGh=BG.get_height()
COS=(BGw/2,BGh/2)
Xgrid=math.floor(BGh/2 /100)*100
Ygrid=math.floor(BGw/2 /100)*100
XposList=seq((BGh/2)-Xgrid,(BGh/2)+Xgrid,100)
YposList=seq((BGw/2)-Ygrid,(BGw/2)+Ygrid,100)


# •●• Draw Vertical Line function — draws a vertical line in an easier way.
def DrawVertLine(pos,col):
	Line = pygame.draw.aaline(BG,col,(pos,0),(pos,BGh))
	return Line

# •●• Draw Horizontal Line function — draws a horizontal line in an easier way.
def DrawHoriLine(pos,col):
	Line = pygame.draw.aaline(BG,col,(0,pos),(BGw,pos))
	return Line

# •●• Map X axis Lines function — creates a row of vertical lines by a list of numbers. This is used for making a grid.
def MapXline(list):
	NOI = len(list) #Number Of Indexes
	result = []
	for index in range(0,NOI):
		Line = DrawVertLine(list[int(index)],GridCol)
		result.append(Line)
		index += 1
	return result

# •●• Map Y axis Lines function — creates a row of horizontal lines by a list of numbers. This is used gor making a grid.
def MapYline(list):
	NOI = len(list) #Number Of Indexes
	result = []
	for index in range(0,NOI):
		Line = DrawHoriLine(list[int(index)],GridCol)
		result.append(Line)
		index += 1
	return result

# •●• To Be Looped function — a series of things to be happened in an order. This can be stopped during getting new data after rotating your phone.
def loop():
	BG.blit(text,COS)
	Xlist=MapXline(YposList)
	Ylist=MapYline(XposList)
	pygame.display.flip()

PhoneRotate = False #This is a gate deciding whether loop() need to pause or continue.

def framing():
	if PhoneRotate == False:
		loop()
		framing()
	elif PhoneRotate == True:
		pygame.time.wait(2)
		framing()

#      -=-<[End of functions]>-=-

while True:
	for ev in pygame.event.get():
		if ev.type==QUIT:
			pygame.quit()
		if ev.type==VIDEORESIZE:
			PhoneRotate = True
			BG.fill((255,255,255))
			BGw=BG.get_width()
			BGh=BG.get_height()
			COS=(BGw/2,BGh/2)
			Xgrid=math.floor(BGh/2 /100)*100
			Ygrid=math.floor(BGw/2 /100)*100
			XposList=seq((BGh/2)-Xgrid,(BGh/2)+Xgrid,100)
			YposList=seq((BGw/2)-Ygrid,(BGw/2)+Ygrid,100)
			PhoneRotate = False
	if PhoneRotate == False:
		loop()
	
	
