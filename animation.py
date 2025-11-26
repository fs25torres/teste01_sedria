import pygame, os

class AnimationManager:
    def __init__(self, base_path, speed=1.6):
        self.animations = {}
        self.current_animation = None
        self.frame_index = 0
        self.speed = speed
        self.finished = False
        self.load_all(base_path)
        self.debug_print_loaded()

    def load_frames(self, path):
        frames = []
        for i in range(1, 500):
            file = os.path.join(path, f"{i:04}.png")
            if not os.path.exists(file):
                break
            frames.append(pygame.image.load(file).convert_alpha())
        return frames

    def load_all(self, base):
        self.animations = {
            "idle_right":  self.load_frames(f"{base}/idle_direita"),
            "idle_left":   self.load_frames(f"{base}/idle_esquerda"),

            "run_right":   self.load_frames(f"{base}/run_direita"),
            "run_left":    self.load_frames(f"{base}/run_esquerda"),

            "chute_right": self.load_frames(f"{base}/chute_direita"),
            "chute_left":  self.load_frames(f"{base}/chute_esquerda"),

            "jump_right":  self.load_frames(f"{base}/jump_direita"),
            "jump_left":   self.load_frames(f"{base}/jump_esquerda"),
            
             "jum_run_right":  self.load_frames(f"{base}/jump_run_direita"),
            "jump_run_left":   self.load_frames(f"{base}/jump_run_esquerda"),

            "kill_right":  self.load_frames(f"{base}/kill_direita"),
            "kill_left":   self.load_frames(f"{base}/kill_esquerda"),
        }

    def debug_print_loaded(self):
        print("\n=== ANIMAÇÕES CARREGADAS ===")
        for anim, frames in self.animations.items():
            status = f"{len(frames)} frames" if len(frames)>0 else "⚠ SEM FRAMES"
            print(f"{anim:<12} → {status}")

    def play(self, name):
        if self.current_animation != name:
            self.current_animation = name
            self.frame_index = 0
            self.finished = False

    def update(self, loop=True):
        frames = self.animations[self.current_animation]

        if len(frames)==0:
            print(f"⚠ ANIMAÇÃO VAZIA → {self.current_animation}")
            return pygame.Surface((1,1))

        self.frame_index += self.speed

        if self.frame_index >= len(frames):
            if loop:
                self.frame_index = 0
            else:
                self.frame_index = len(frames)-1
                self.finished = True

        return frames[int(self.frame_index)]
