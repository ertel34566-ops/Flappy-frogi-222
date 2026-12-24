import pygame
import random
import sys
import os
import math

WIDTH, HEIGHT = 400, 720
FPS = 60

GRAVITY = 0.45
FLAP_POWER = -7.8
MAX_FALL = 11.0

PIPE_W = 56
PIPE_CAP_W = 68
PIPE_CAP_H = 26
PIPE_GAP_START = 185
PIPE_GAP_MIN = 150
PIPE_SPEED_START = 3.2
PIPE_SPEED_MAX = 4.6
PIPE_SPACING = 215
GROUND_H = 96
GROUND_Y = HEIGHT - GROUND_H

pygame.init()

# --- Безопасное создание окна ---
try:
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
    real_w, real_h = screen.get_size()
except Exception:
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    real_w, real_h = screen.get_size()

pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()

canvas = pygame.Surface((WIDTH, HEIGHT)).convert()

FONT_BIG = pygame.font.Font(None, 64)
FONT_MED = pygame.font.Font(None, 42)
FONT_SMALL = pygame.font.Font(None, 28)

# --- Фон ---
def build_background():
    bg = pygame.Surface((WIDTH, HEIGHT))
    for y in range(HEIGHT):
        t = y / HEIGHT
        r = int(62 + (175 - 62) * t)
        g = int(158 + (228 - 158) * t)
        b = int(232 + (255 - 232) * t)
        pygame.draw.line(bg, (r, g, b), (0, y), (WIDTH, y))
    pygame.draw.circle(bg, (255, 245, 190), (320, 105), 52)
    pygame.draw.circle(bg, (255, 252, 225), (320, 105), 40)
    for i in range(-1, 5):
        cx = i * 150 + 40
        pygame.draw.ellipse(bg, (88, 168, 105), (cx, GROUND_Y - 150, 240, 170))
        pygame.draw.ellipse(bg, (118, 196, 130), (cx + 50, GROUND_Y - 125, 210, 145))
    for i in range(-1, 6):
        bx = i * 95
        pygame.draw.ellipse(bg, (65, 152, 75), (bx, GROUND_Y - 42, 75, 55))
        pygame.draw.ellipse(bg, (82, 175, 88), (bx + 22, GROUND_Y - 52, 62, 55))
    return bg

def make_cloud(w, h):
    s = pygame.Surface((w, h), pygame.SRCALPHA)
    for cx, cy, r in [(0.28, 0.58, 0.35), (0.5, 0.45, 0.46), (0.72, 0.58, 0.33)]:
        pygame.draw.circle(s, (255, 255, 255), (int(w * cx), int(h * cy)), int(h * r))
    return s

def build_ground():
    gw = WIDTH * 2
    g = pygame.Surface((gw, GROUND_H))
    g.fill((222, 194, 128))
    for y in range(18, GROUND_H, 18):
        for x in range(0, gw, 28):
            if (x // 28 + y // 18) % 2 == 0:
                pygame.draw.rect(g, (212, 182, 116), (x + 4, y, 18, 10))
    for x in range(0, gw, 16):
        pygame.draw.polygon(g, (74, 175, 52), [(x, 16), (x + 8, 24), (x + 16, 16)])
    pygame.draw.rect(g, (88, 196, 62), (0, 0, gw, 16))
    pygame.draw.rect(g, (110, 220, 78), (0, 0, gw, 6))
    return g

def build_pipes():
    body = pygame.Surface((PIPE_W, 1))
    for x in range(PIPE_W):
        t = x / (PIPE_W - 1)
        if t < 0.18:
            c = (24, 92, 26)
        elif t < 0.42:
            k = (t - 0.18) / 0.24
            c = (int(24 + 94 * k), int(92 + 122 * k), int(26 + 58 * k))
        elif t < 0.68:
            k = (t - 0.42) / 0.26
            c = (int(118 - 52 * k), int(214 - 44 * k), int(84 - 30 * k))
        elif t < 0.88:
            k = (t - 0.68) / 0.20
            c = (int(66 - 40 * k), int(170 - 66 * k), int(54 - 24 * k))
        else:
            c = (20, 82, 22)
        pygame.draw.line(body, c, (x, 0), (x, 0))

    cap = pygame.Surface((PIPE_CAP_W, PIPE_CAP_H), pygame.SRCALPHA)
    pygame.draw.rect(cap, (18, 76, 20), (0, 0, PIPE_CAP_W, PIPE_CAP_H))
    inner_x = 4
    inner_w = PIPE_CAP_W - 8
    for x in range(inner_w):
        t = x / (inner_w - 1)
        if t < 0.18:
            c = (26, 98, 28)
        elif t < 0.42:
            k = (t - 0.18) / 0.24
            c = (int(26 + 106 * k), int(98 + 130 * k), int(28 + 68 * k))
        elif t < 0.72:
            k = (t - 0.42) / 0.30
            c = (int(132 - 62 * k), int(228 - 48 * k), int(96 - 38 * k))
        else:
            c = (22, 86, 24)
        pygame.draw.line(cap, c, (inner_x + x, 3), (inner_x + x, PIPE_CAP_H - 4))
    return body, cap

def build_bird_frames():
    frames = []
    for wf in range(3):
        s = pygame.Surface((88, 68), pygame.SRCALPHA)
        pygame.draw.polygon(s, (230, 140, 15), [(12, 34), (0, 26), (4, 38), (0, 48), (14, 42)])
        pygame.draw.ellipse(s, (255, 205, 25), (10, 12, 66, 46))
        pygame.draw.ellipse(s, (190, 120, 0), (10, 12, 66, 46), 3)
        pygame.draw.ellipse(s, (255, 244, 175), (18, 32, 42, 22))
        pygame.draw.ellipse(s, (235, 205, 110), (18, 32, 42, 22), 2)
        pygame.draw.circle(s, (255, 255, 255), (56, 26), 11)
        pygame.draw.circle(s, (20, 20, 20), (60, 26), 5)
        pygame.draw.polygon(s, (255, 105, 20), [(68, 32), (88, 37), (68, 42)])
        pygame.draw.polygon(s, (200, 70, 5), [(68, 32), (88, 37), (68, 42)], 2)
        if wf == 0:
            wr, fy = (20, 18, 32, 22), 22
        elif wf == 1:
            wr, fy = (18, 28, 34, 20), 33
        else:
            wr, fy = (20, 40, 32, 22), 45
        pygame.draw.ellipse(s, (240, 180, 10), wr)
        pygame.draw.ellipse(s, (175, 110, 0), wr, 2)
        for k in range(3):
            pygame.draw.line(s, (175, 110, 0), (wr[0] + 8 + k * 7, fy), (wr[0] + 13 + k * 7, fy + 5), 2)
        frames.append(pygame.transform.smoothscale(s, (44, 34)))
    return frames

BG_MAIN = build_background()
GROUND_SURF = build_ground()
PIPE_BODY, PIPE_CAP = build_pipes()
BIRD_FRAMES = build_bird_frames()

clouds = []
rnd = random.Random(7)
for _ in range(5):
    cw = rnd.randint(90, 160)
    ch = rnd.randint(36, 62)
    clouds.append({
        "surf": make_cloud(cw, ch),
        "x": rnd.uniform(0, WIDTH),
        "y": rnd.randint(40, 300),
        "speed": rnd.uniform(0.25, 0.65),
        "w": cw,
    })

def load_best():
    try:
        with open(os.path.join(os.path.dirname(__file__), "flappy_best.txt"), "r") as f:
            return max(0, int(f.read().strip()))
    except Exception:
        return 0

def save_best(val):
    try:
        with open(os.path.join(os.path.dirname(__file__), "flappy_best.txt"), "w") as f:
            f.write(str(val))
    except Exception:
        pass

best_score = load_best()

state = "MENU"
bird_x = 118.0
bird_y = HEIGHT * 0.45
bird_vel = 0.0
bird_angle = 0.0
pipes = []
score = 0
score_flash = 0
wing_timer = 0
wing_frame = 1
ground_scroll = 0.0
cloud_shift = 0.0
menu_time = 0.0
pipe_speed = PIPE_SPEED_START
pipe_gap = PIPE_GAP_START

def reset_game():
    global state, bird_x, bird_y, bird_vel, bird_angle, pipes, score
    global pipe_speed, pipe_gap, menu_time
    state = "MENU"
    bird_x = 118.0
    bird_y = HEIGHT * 0.45
    bird_vel = 0.0
    bird_angle = 0.0
    pipes.clear()
    score = 0
    pipe_speed = PIPE_SPEED_START
    pipe_gap = PIPE_GAP_START
    menu_time = 0.0

def start_play():
    global state, bird_vel
    state = "PLAY"
    bird_vel = -4.5

def spawn_pipe():
    margin_top = 70
    margin_bot = GROUND_Y - 80
    top_h = random.uniform(margin_top, margin_bot - pipe_gap)
    pipes.append({"x": float(WIDTH + 20), "top": top_h, "passed": False})

def handle_tap():
    global bird_vel, state
    if state == "MENU":
        start_play()
    elif state == "PLAY":
        bird_vel = FLAP_POWER
    elif state == "GAMEOVER":
        reset_game()

running = True
while running:
    dt = clock.tick(FPS) / 16.6667

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_RETURN):
                handle_tap()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            handle_tap()

    if state == "MENU":
        menu_time += 0.05 * dt
        bird_y = HEIGHT * 0.45 + math.sin(menu_time) * 9
        bird_angle = math.sin(menu_time) * 8
        wing_timer += 1
        if wing_timer >= 7:
            wing_timer = 0
            wing_frame = (wing_frame + 1) % 3
        cloud_shift = (cloud_shift + 0.25 * dt) % WIDTH
        ground_scroll = (ground_scroll + PIPE_SPEED_START * dt) % (WIDTH * 2)

    elif state == "PLAY":
        bird_vel = min(bird_vel + GRAVITY * dt, MAX_FALL)
        bird_y += bird_vel * dt

        if bird_vel < 0:
            target_angle = max(-26, bird_vel * 4.2)
        else:
            target_angle = min(88, bird_vel * 8.5)
        bird_angle += (target_angle - bird_angle) * 0.16 * dt

        wing_timer += 1
        if wing_timer >= (4 if bird_vel < 0 else 7):
            wing_timer = 0
            wing_frame = (wing_frame + 1) % 3

        pipe_speed = min(PIPE_SPEED_MAX, PIPE_SPEED_START + score * 0.035)
        pipe_gap = max(PIPE_GAP_MIN, PIPE_GAP_START - score * 1.4)

        cloud_shift = (cloud_shift + 0.35 * dt) % WIDTH
        ground_scroll = (ground_scroll + pipe_speed * dt) % (WIDTH * 2)

        if not pipes or pipes[-1]["x"] < WIDTH - PIPE_SPACING:
            spawn_pipe()

        for p in pipes:
            p["x"] -= pipe_speed * dt

        if pipes and pipes[0]["x"] < -PIPE_CAP_W - 10:
            pipes.pop(0)

        bx1, bx2 = bird_x - 14, bird_x + 14
        by1, by2 = bird_y - 11, bird_y + 11

        if by1 < -8:
            bird_y = 11 - 8
            bird_vel = max(bird_vel, 0)

        if by2 >= GROUND_Y:
            bird_y = GROUND_Y - 11
            state = "DYING"

        for p in pipes:
            px1 = p["x"]
            px2 = p["x"] + PIPE_W
            top_end = p["top"]
            bot_start = p["top"] + pipe_gap
            if bx2 > px1 + 2 and bx1 < px2 - 2:
                if by1 < top_end or by2 > bot_start:
                    state = "DYING"
                    break
            if not p["passed"] and p["x"] + PIPE_W < bird_x - 14:
                p["passed"] = True
                score += 1
                score_flash = 16

        if score_flash > 0:
            score_flash -= 1

    elif state == "DYING":
        bird_vel = min(bird_vel + GRAVITY * 1.15 * dt, MAX_FALL + 2)
        bird_y += bird_vel * dt
        bird_angle += (90 - bird_angle) * 0.2 * dt
        if bird_y + 11 >= GROUND_Y:
            bird_y = GROUND_Y - 11
            bird_angle = 90
            state = "GAMEOVER"
            if score > best_score:
                best_score = score
                save_best(best_score)

    elif state == "GAMEOVER":
        if score > best_score:
            best_score = score
            save_best(best_score)

    # Рисуем на canvas
    canvas.blit(BG_MAIN, (0, 0))
    for c in clouds:
        cx = (c["x"] - cloud_shift * c["speed"] * 2.2) % (WIDTH + c["w"] + 40) - c["w"]
        canvas.blit(c["surf"], (int(cx), int(c["y"])))

    gx = -int(ground_scroll)
    canvas.blit(GROUND_SURF, (gx, GROUND_Y))
    canvas.blit(GROUND_SURF, (gx + WIDTH * 2, GROUND_Y))

    if state in ("PLAY", "DYING"):
        for p in pipes:
            px = int(p["x"])
            top_h = int(p["top"])
            bot_start = int(p["top"] + pipe_gap)
            bot_h = GROUND_Y - bot_start + 8
            if top_h > 0:
                body_s = pygame.transform.scale(PIPE_BODY, (PIPE_W, top_h))
                canvas.blit(body_s, (px, 0))
                canvas.blit(PIPE_CAP, (px - (PIPE_CAP_W - PIPE_W) // 2, top_h - PIPE_CAP_H))
            if bot_h > 0:
                body_s = pygame.transform.scale(PIPE_BODY, (PIPE_W, bot_h))
                canvas.blit(body_s, (px, bot_start))
                canvas.blit(PIPE_CAP, (px - (PIPE_CAP_W - PIPE_W) // 2, bot_start))

    frame = BIRD_FRAMES[wing_frame]
    rotated = pygame.transform.rotozoom(frame, -bird_angle, 1.0)
    rect = rotated.get_rect(center=(int(bird_x), int(bird_y)))
    canvas.blit(rotated, rect)

    if state == "MENU":
        title = FONT_BIG.render("FLAPPY BIRD", True, (255, 255, 255))
        canvas.blit(title, (WIDTH // 2 - title.get_width() // 2, 130))
        hint = FONT_MED.render("Нажми, чтобы начать", True, (255, 250, 210))
        canvas.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT * 0.68))
        if best_score > 0:
            b_txt = FONT_SMALL.render(f"Рекорд: {best_score}", True, (255, 255, 255))
            canvas.blit(b_txt, (WIDTH // 2 - b_txt.get_width() // 2, HEIGHT * 0.74))
    elif state in ("PLAY", "DYING"):
        sc = FONT_BIG.render(str(score), True, (255, 245, 160) if score_flash > 0 else (255, 255, 255))
        canvas.blit(sc, (WIDTH // 2 - sc.get_width() // 2, 50))
    elif state == "GAMEOVER":
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 20, 35, 110))
        canvas.blit(overlay, (0, 0))
        panel = pygame.Surface((300, 220), pygame.SRCALPHA)
        pygame.draw.rect(panel, (250, 246, 225, 245), (0, 0, 300, 220))
        canvas.blit(panel, (50, 180))
        go = FONT_MED.render("Игра окончена", True, (150, 50, 30))
        canvas.blit(go, (WIDTH // 2 - go.get_width() // 2, 200))
        sc_lbl = FONT_SMALL.render(f"Ваш счёт: {score}", True, (50, 50, 60))
        canvas.blit(sc_lbl, (WIDTH // 2 - sc_lbl.get_width() // 2, 255))
        bs_lbl = FONT_SMALL.render(f"Рекорд: {best_score}", True, (150, 100, 20))
        canvas.blit(bs_lbl, (WIDTH // 2 - bs_lbl.get_width() // 2, 290))
        again = FONT_SMALL.render("Нажми, чтобы сыграть снова", True, (40, 60, 90))
        canvas.blit(again, (WIDTH // 2 - again.get_width() // 2, 345))

    # Масштабирование под реальный экран
    if (real_w, real_h) == (WIDTH, HEIGHT):
        screen.blit(canvas, (0, 0))
    else:
        scale = min(real_w / WIDTH, real_h / HEIGHT)
        sw = max(1, int(WIDTH * scale))
        sh = max(1, int(HEIGHT * scale))
        ox = (real_w - sw) // 2
        oy = (real_h - sh) // 2
        scaled = pygame.transform.scale(canvas, (sw, sh))
        screen.fill((12, 22, 38))
        screen.blit(scaled, (ox, oy))

    pygame.display.flip()

pygame.quit()
sys.exit()
