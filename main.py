import math
import random
from pygame import Rect
import pgzrun
from pgzero.actor import Actor

WIDTH = 800
HEIGHT = 600
CELL = 64
STATE = "menu"
sound_on = True

GRID_W = WIDTH // CELL
GRID_H = HEIGHT // CELL
world = [[0] * GRID_W for _ in range(GRID_H)]

for y in range(GRID_H):
    for x in range(GRID_W):
        if x == 0 or y == 0 or x == GRID_W - 1 or y == GRID_H - 1:
            world[y][x] = 1
for x in range(3, GRID_W - 3, 5):
    world[GRID_H // 2][x] = 1

def blocked(x, y):
    if x < 0 or y < 0 or x >= GRID_W or y >= GRID_H:
        return True
    return world[y][x] == 1

class Hero:
    def __init__(self, x, y):
        self.cx, self.cy = x, y
        self.px = x * CELL + CELL // 2
        self.py = y * CELL + CELL // 2
        self.actor = Actor("hero_idle_0", (self.px, self.py))
        self.speed = 8
        self.frames = [f"hero_move_{i}" for i in range(4)]
        self.frame = 0
        self.timer = 0
        self.target = (self.px, self.py)
        self.moving = False

    def move(self, dx, dy):
        if self.moving:
            return
        nx, ny = self.cx + dx, self.cy + dy
        if blocked(nx, ny):
            return
        self.cx, self.cy = nx, ny
        self.target = (nx * CELL + CELL // 2, ny * CELL + CELL // 2)
        self.moving = True
        if sound_on:
            sounds.step.play()

    def update(self, dt):
        if self.moving:
            tx, ty = self.target
            dx, dy = tx - self.px, ty - self.py
            dist = math.hypot(dx, dy)
            if dist < self.speed:
                self.px, self.py = tx, ty
                self.moving = False
            else:
                self.px += self.speed * dx / dist
                self.py += self.speed * dy / dist
        self.timer += dt
        if self.timer > 0.1:
            self.timer = 0
            self.frame = (self.frame + 1) % 4
        self.actor.image = self.frames[self.frame]
        self.actor.pos = (self.px, self.py)

    def rect(self):
        return Rect(self.px - 20, self.py - 20, 40, 40)

class Enemy:
    def __init__(self, x, y, area_w, area_h, sprite="slime"):
        self.cx, self.cy = x, y
        self.px = x * CELL + CELL // 2
        self.py = y * CELL + CELL // 2
        self.area = Rect( (x - area_w // 2) * CELL, (y - area_h // 2) * CELL, area_w * CELL, area_h * CELL )
        self.actor = Actor(f"{sprite}_idle_0", (self.px, self.py))
        self.frames = [f"{sprite}_move_{i}" for i in range(4)]
        self.frame = 0
        self.timer = 0
        self.speed = 4
        self.pause = 1.0
        self.moving = False
        self.target = (self.px, self.py)

    def update(self, dt):
        self.timer += dt
        if self.timer > 0.15:
            self.timer = 0
            self.frame = (self.frame + 1) % 4
        if not self.moving:
            self.pause -= dt
            if self.pause <= 0:
                self.pause = random.uniform(0.5, 1.5)
                dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                random.shuffle(dirs)
                for dx, dy in dirs:
                    nx, ny = self.cx + dx, self.cy + dy
                    px, py = nx * CELL + CELL // 2, ny * CELL + CELL // 2
                    if not blocked(nx, ny) and self.area.collidepoint(px, py):
                        self.cx, self.cy = nx, ny
                        self.target = (px, py)
                        self.moving = True
                        break
        else:
            tx, ty = self.target
            dx, dy = tx - self.px, ty - self.py
            dist = math.hypot(dx, dy)
            if dist < self.speed:
                self.px, self.py = tx, ty
                self.moving = False
            else:
                self.px += self.speed * dx / dist
                self.py += self.speed * dy / dist
        self.actor.image = self.frames[self.frame]
        self.actor.pos = (self.px, self.py)

    def rect(self):
        return Rect(self.px - 20, self.py - 20, 40, 40)

BTN_W, BTN_H = 250, 60
BTN_START = Rect(WIDTH//2 - BTN_W//2, 260, BTN_W, BTN_H)
BTN_SOUND = Rect(WIDTH//2 - BTN_W//2, 340, BTN_W, BTN_H)
BTN_EXIT = Rect(WIDTH//2 - BTN_W//2, 420, BTN_W, BTN_H)

def draw_button(r, label, active=True):
    color = (70, 110, 190) if active else (90, 90, 90)
    screen.draw.filled_rect(r, color)
    screen.draw.rect(r, (255, 255, 255))
    screen.draw.text(label, center=r.center, fontsize=32, color="white")

hero = Hero(2, 2)
enemies = [Enemy(5, 5, 4, 4), Enemy(9, 3, 4, 3), Enemy(11, 6, 3, 3)]

if sound_on:
    music.play("bgm")
    music.set_volume(0.3)

def start_game():
    global STATE, hero, enemies
    STATE = "playing"
    hero = Hero(2, 2)
    enemies[:] = [Enemy(5, 5, 4, 4), Enemy(9, 3, 4, 3), Enemy(11, 6, 3, 3)]

def on_mouse_down(pos, button):
    global sound_on, STATE
    if STATE != "menu":
        return
    if BTN_START.collidepoint(pos):
        start_game()
    elif BTN_SOUND.collidepoint(pos):
        sound_on = not sound_on
        music.set_volume(0.3 if sound_on else 0.0)
    elif BTN_EXIT.collidepoint(pos):
        raise SystemExit

def on_key_up(key):
    if STATE == "playing":
        if key.name == "LEFT":
            hero.move(-1, 0)
        elif key.name == "RIGHT":
            hero.move(1, 0)
        elif key.name == "UP":
            hero.move(0, -1)
        elif key.name == "DOWN":
            hero.move(0, 1)

def update(dt):
    global STATE
    if STATE != "playing":
        return
    hero.update(dt)
    for e in enemies:
        e.update(dt)
        if e.rect().colliderect(hero.rect()):
            sounds.hit.play()
            music.stop()
            STATE = "gameover"

def draw_world():
    for y in range(GRID_H):
        for x in range(GRID_W):
            tile = "wall" if world[y][x] else "floor"
            screen.blit(tile, (x * CELL, y * CELL))
    for e in enemies:
        e.actor.draw()
    hero.actor.draw()

def draw():
    screen.clear()
    if STATE == "menu":
        screen.fill((30, 30, 60))
        screen.draw.text("Tiny Dungeon", center=(WIDTH//2, 160), fontsize=72, color="white")
        draw_button(BTN_START, "Start Game")
        draw_button(BTN_SOUND, f"Sound: {'ON' if sound_on else 'OFF'}")
        draw_button(BTN_EXIT, "Exit")
    elif STATE == "playing":
        draw_world()
    elif STATE == "gameover":
        draw_world()
        screen.draw.text("GAME OVER", center=(WIDTH//2, HEIGHT//2), fontsize=70, color="red")

pgzrun.go()