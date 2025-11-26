import pygame
from animation import AnimationManager

class Sedria(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()

        self.anim = AnimationManager("assets/move_animation", speed=1.4)

        self.direction = "right"
        self.speed = 5
        self.attacking = False
        self.jumping = False
        self.dead = False

        self.image = self.anim.animations["idle_right"][0]
        self.rect = self.image.get_rect(center=pos)

    def kill_animation(self):
        self.dead = True
        self.anim.play(f"kill_{self.direction}")

    def update(self, controller):

        # ======== KILL POR TECLA =======
        if controller.kill and not self.dead:
            self.kill_animation()

        # ======== MORTE ========
        if self.dead:
            self.image = self.anim.update(loop=False)
            if self.anim.finished:
                pygame.time.delay(2500)
                pygame.quit()
                exit()
            return

        # ======== CHUTE ========
        if controller.attack and not self.attacking and not self.jumping:
            self.attacking = True
            self.anim.play(f"chute_{self.direction}")

        if self.attacking:
            self.image = self.anim.update(loop=False)
            if self.anim.finished:
                self.attacking = False
                self.anim.play(f"idle_{self.direction}")
            return

        # ======== PULO ========
        if controller.jump and not self.jumping:
            self.jumping = True
            self.jump_power = -14
            self.horizontal = 0

            if controller.move_left or controller.move_right:
                self.jump_power = -19
                self.horizontal = 4 if self.direction=="right" else -4

            self.anim.play(f"jump_{self.direction}")

        if self.jumping:
            self.image = self.anim.update(loop=False)
            self.rect.y += self.jump_power
            self.jump_power += 1
            self.rect.x += self.horizontal

            if self.anim.finished or self.rect.y >= 100:
                self.jumping = False
                self.rect.y = 100
                self.anim.play(f"idle_{self.direction}")
            return

        # ======== MOVIMENTO ========
        moving = False

        if controller.move_right:
            self.rect.x += self.speed
            self.direction = "right"
            moving = True
            self.anim.play("run_right")

        elif controller.move_left:
            self.rect.x -= self.speed
            self.direction = "left"
            moving = True
            self.anim.play("run_left")

        if not moving:
            self.anim.play(f"idle_{self.direction}")

        self.image = self.anim.update(loop=True)
