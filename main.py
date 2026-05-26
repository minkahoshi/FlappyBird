import spritePro as s
import random

class GameScene(s.Scene):
    def __init__(self):
        super().__init__()
        self.bg = s.Sprite("background.png", pos=s.WH_C, size=s.WH, scene = self)
        self.bird = s.Sprite("bird.png", pos=(100,300), size=(50,50), scene = self)
        self.bird_body = s.add_physics(self.bird, s.PhysicsConfig(bounce = 0.01))
        s.physics.set_gravity(980)
        s.physics.set_bounds(s.pygame.Rect(0,0,400,600))
        self.pipes = []
        self.spawn_timer = s.Timer(1.5, self.spawn_pipes, repeat=True, scene=self)
        self.spawn_pipes()
        self.is_game_over = False
    def update(self, dt):
        if s.input.was_pressed(s.pygame.K_SPACE) or s.input.was_mouse_pressed(1):
            self.bird_body.velocity.y = -400
        for pipe in self.pipes[:]:
            pipe.x -= 200 * s.dt
            if self.bird.collides_with(pipe):
                self.trigger_game_over()
            if pipe.x < -100:
                pipe.kill()
                self.pipes.remove(pipe)
        if self.bird.y > s.WH[1] or self.bird.y < 0:
            self.trigger_game_over()
        if self.is_game_over:
            if s.input.was_pressed(s.pygame.K_SPACE) or s.input.was_mouse_pressed(1):
                s.restart_scene()
            return
    def spawn_pipes(self):
        gap_y = random.randint(190, 410)
        gap_size = 145
        pipe_x = 450
        top = s.Sprite("pipe.png", pos=(pipe_x, gap_y - gap_size/2 - 300), size = (80, 600), scene = self, sorting_order = 5)
        top.angle = 180
        bottom = s.Sprite("pipe.png", pos=(pipe_x, gap_y + gap_size/2 + 300), size = (80, 600), scene = self, sorting_order = 5)
        self.pipes.extend([top, bottom])
    def trigger_game_over(self):
        if self.is_game_over:
            return
        self.is_game_over = True
        self.bird_body.velocity.y = 0
        s.TextSprite("ИГРА ОКОНЧЕНА", pos = s.WH_C, font_size = 40, color=(255, 0, 0), scene=self, sorting_order = 30)
        s.TextSprite("Нажмите ПРОБЕЛ для рестарта", pos = (s.WH_C[0], s.WH_C[1] + 50), font_size = 20, color=(255, 0, 0), scene=self, sorting_order = 30)

s.run(scene=GameScene, size=(400, 600), title="FlappyBird")
