import time
from vector import Vector3
import math
import sys
import keyboard


class Scene:
    def __init__(self, width, height, delta=1e-1):
        self.width = width
        self.height = height
        self.delta = delta

        self.vertexes = []

        self.angle_hor = 0
        self.angle_ver = 0

        self.pos = Vector3()

    def _get_pos_on_screen(self, vec):
        return (vec.z / vec.x, vec.y/vec.x)

    def _get_relativity_pos(self, vec, sinv, cosv, sinh, cosh):
        vec-=self.pos

        return Vector3(
            cosv * cosh * vec.x + sinv * vec.y + cosv * sinh * vec.z,
            -sinv * cosh * vec.x + cosv * vec.y - sinv * sinh * vec.z,
            -sinh * vec.x + 0 + cosh * vec.z
        )

    def _add_dot_screen(self,x,y):
        x*=15
        y*=15
        x=int(x*2.4+0.5)
        y=int(y+0.5)
        if not -self.width<=x<=self.width:
            return
        if not -self.height<=y<=self.height:
            return
        self.screen[-y+self.height][x+self.width]="*"

    def get_dir(self):
        sinv = math.sin(self.angle_ver)
        cosv = math.cos(self.angle_ver)
        sinh = math.sin(self.angle_hor)
        cosh = math.cos(self.angle_hor)

        return Vector3(cosv * cosh, sinv, cosv * sinh)

    def get_dir_right(self):
        sinv = math.sin(self.angle_ver)
        cosv = math.cos(self.angle_ver)
        sinh = math.sin(self.angle_hor+math.pi/2)
        cosh = math.cos(self.angle_hor+math.pi/2)

        return Vector3(cosv * cosh, sinv, cosv * sinh)

    def add_dot(self, vec):
        self.vertexes.append(vec)

    def clear_dot(self):
        self.vertexes=[]

    def print(self):
        self.screen = [[" "] * (self.width * 2 + 1) for _ in range(self.height * 2 + 1)]

        sinv = math.sin(self.angle_ver)
        cosv = math.cos(self.angle_ver)
        sinh = math.sin(self.angle_hor)
        cosh = math.cos(self.angle_hor)

        for v in self.vertexes:
            rpos=self._get_relativity_pos(v, sinv, cosv, sinh, cosh)
            if rpos.x <= 0:
                continue
            pos=self._get_pos_on_screen(rpos)
            if pos:

                self._add_dot_screen(*pos)

        sys.stdout.write("\n"+"\n".join(["".join(i) for i in self.screen])+"\n")
        sys.stdout.flush()


scene = Scene(91,18)

velocity=2
sensitivity=2


def dr(x, y, z):
    for h in range(20):
        for w in range(100):
            vertex = Vector3(w / 100 + x, h / 20 + y, z)
            scene.add_dot(vertex)


def dr2(x, y, z):
    for h in range(20):
        for w in range(100):
            vertex = Vector3(x, h / 20 + y, w / 100 + z)
            scene.add_dot(vertex)


#dr(-0.5, -0.5, -0.5)
dr(-0.5, -0.5, 0.5)

dr2(-0.5, -0.5, -0.5)
dr2(0.5, -0.5, -0.5)


fps=0
delta=0

while True:
    st=time.time()
    righr_vec = scene.get_dir_right()
    righr_vec.y=0
    righr_vec = righr_vec.normalize()
    if keyboard.is_pressed("w"):
        scene.pos += scene.get_dir() * delta * velocity
    if keyboard.is_pressed("s"):
        scene.pos -= scene.get_dir() * delta * velocity
    if keyboard.is_pressed("a"):
        scene.pos -= righr_vec * delta * velocity
    if keyboard.is_pressed("d"):
        scene.pos += righr_vec * delta * velocity

    if keyboard.is_pressed("shift"):
        scene.pos.y -= delta * velocity
    if keyboard.is_pressed("space"):
        scene.pos.y += delta * velocity

    if keyboard.is_pressed("up"):
        scene.angle_ver += delta * sensitivity
    if keyboard.is_pressed("down"):
        scene.angle_ver -= delta * sensitivity
    if keyboard.is_pressed("left"):
        scene.angle_hor -= delta * sensitivity
    if keyboard.is_pressed("right"):
        scene.angle_hor += delta * sensitivity

    scene.print()
    delta = time.time() - st
    fps=int(1/delta)
    print("FPS",fps)
