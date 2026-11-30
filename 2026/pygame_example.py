import os
import time
import sys
import pygame as pg


def main():
    filename = 'day01.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    lines = infile.read().splitlines()
    infile.close()

    print(lines)

    pg.init()
    screen_size = (1200, 800)
    screen = pg.display.set_mode(size=screen_size, vsync=1, flags=pg.SCALED)
    pg.display.set_caption("Day 01")
    clock = pg.time.Clock()

    font = pg.font.Font(None, 36)
    text_surface = font.render(
        "Here's some text", True, (0, 255, 255), (255, 0, 0))
    text = {
        "pos": [0, 0],
        "vel": [100, 200],
        "surface": text_surface,
        "rect": text_surface.get_rect(),
        "animate": True
    }

    circle_text_surface = font.render("15", False, "white")

    running = True

    while running:
        dt = clock.tick() / 1000

        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_UP:
                    print("up arrow pressed")
                elif event.key == pg.K_DOWN:
                    print("down arrow pressed")
                elif event.key == pg.K_LEFT:
                    print("left arrow pressed")
                elif event.key == pg.K_RIGHT:
                    print("right arrow pressed")
            elif event.type == pg.KEYUP:
                if event.key == pg.K_UP:
                    print("up arrow release")
                elif event.key == pg.K_DOWN:
                    print("down arrow release")
                elif event.key == pg.K_LEFT:
                    print("left arrow release")
                elif event.key == pg.K_RIGHT:
                    print("right arrow release")
                elif event.key == pg.K_SPACE:
                    text["animate"] = not text["animate"]

        screen.fill("purple")

        pg.draw.line(screen, (240, 230, 220), (75, 75),
                     (screen.width/2, screen.height/2), 4)
        pg.draw.rect(screen, (0, 255, 0), (50, 50, 100, 100), 0, 20)
        circle_rect = pg.draw.circle(screen, (50, 50, 50),
                       (screen.width/2, screen.height/2), 42)
        screen.blit(circle_text_surface, (circle_rect.centerx - circle_text_surface.width / 2, circle_rect.centery - circle_text_surface.height / 2))

        screen.blit(text["surface"], text["pos"])
        if text["animate"]:
            text["pos"][0] += text["vel"][0] * dt
            text["pos"][1] += text["vel"][1] * dt
            bounce(text, screen_size)

        pg.display.flip()
    
    pg.quit()


def bounce(text, screen_size):
    if text["pos"][0] + text["rect"].width > screen_size[0]:
        text["pos"][0] = screen_size[0] - text["rect"].width
        text["vel"][0] *= -1
    if text["pos"][0] < 0:
        text["pos"][0] = 0
        text["vel"][0] *= -1
    if text["pos"][1] + text["rect"].height > screen_size[1]:
        text["pos"][1] = screen_size[1] - text["rect"].height
        text["vel"][1] *= -1
    if text["pos"][1] < 0:
        text["pos"][1] = 0
        text["vel"][1] *= -1


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
