import pgzrun
import pygame


WIDTH = 1024
HEIGHT = 768

TITLE = "Tor Pygame Zero"

BG_COLOR = (0, 0, 0)

color_surface = pygame.Surface((WIDTH, HEIGHT))
color_surface.fill(BG_COLOR)

directions = [(0, -1), (-1, 0), (0, 1), (1, 0)] # Up, Left, Down, Right

player1 = Actor("blue")
player1.pos = (WIDTH // 4, HEIGHT // 2)
player1.speed = 4
player1.direction_index = 0
player1.angle = 180
player1.color = (0, 0, 255)
player1.dead = False

player2 = Actor("red")
player2.pos = (3 * WIDTH // 4, HEIGHT // 2)
player2.speed = 4
player2.direction_index = 2
player2.angle = 0
player2.color = (255, 0, 0)
player2.dead = False

players = [player1, player2]

def draw():
    screen.blit(color_surface, (0, 0))
    for player in players:
        pygame.draw.circle(color_surface, player.color, player.pos, 3)

    for player in players:    
        player.draw()

def update():
    for player in players:
        if not player.dead:
            dx, dy = directions[player.direction_index]
            player.x += dx * player.speed
            player.y += dy * player.speed
            player.x %= WIDTH
            player.y %= HEIGHT

    for player in players:
        if not player.dead:
            if color_surface.get_at((int(player.x), int(player.y))) != BG_COLOR and color_surface.get_at((int(player.x), int(player.y))) != player.color:
                player.dead = True

def on_key_down(key):
    if key == keys.E:
        player1.direction_index = (player1.direction_index - 1) % 4
        player1.angle -= 90
    elif key == keys.Q:
        player1.direction_index = (player1.direction_index + 1) % 4
        player1.angle += 90
    
    if key == keys.RIGHT:
        player2.direction_index = (player2.direction_index - 1) % 4
        player2.angle -= 90
    elif key == keys.LEFT:
        player2.direction_index = (player2.direction_index + 1) % 4
        player2.angle += 90


pgzrun.go()