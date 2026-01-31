import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# ================= KUBUS 3D =================
vertices = (
    (-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),
    (-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)
)

edges = (
    (0,1),(1,2),(2,3),(3,0),
    (4,5),(5,6),(6,7),(7,4),
    (0,4),(1,5),(2,6),(3,7)
)

def draw_cube():
    glColor3f(1,1,1)
    glBegin(GL_LINES)
    for edge in edges:
        for v in edge:
            glVertex3fv(vertices[v])
    glEnd()

# ================= PERSEGI 2D =================
def draw_square():
    glBegin(GL_QUADS)
    glColor3f(0,1,0)
    glVertex2f(-0.3,-0.3)
    glVertex2f( 0.3,-0.3)
    glVertex2f( 0.3, 0.3)
    glVertex2f(-0.3, 0.3)
    glEnd()

# ================= MAIN =================
def main():
    pygame.init()
    display = (800,600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("UTS Grafika - Kubus 3D & Persegi 2D")

    glEnable(GL_DEPTH_TEST)
    glMatrixMode(GL_PROJECTION)
    gluPerspective(45, display[0]/display[1], 0.1, 50)
    glMatrixMode(GL_MODELVIEW)

    # Transformasi Kubus
    cube_x, cube_y = -2, 0
    cube_rot = 0
    cube_scale = 1

    # Transformasi Persegi
    sq_x, sq_y = 2, 0
    sq_rot = 0
    sq_scale = 1
    shear_x = 0
    reflect = 1

    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                quit()

        keys = pygame.key.get_pressed()

        # ===== KONTROL KUBUS (W A S D) =====
        if keys[K_a]: cube_x -= 0.05
        if keys[K_d]: cube_x += 0.05
        if keys[K_w]: cube_y += 0.05
        if keys[K_s]: cube_y -= 0.05
        if keys[K_q]: cube_rot += 2
        if keys[K_e]: cube_rot -= 2
        if keys[K_z]: cube_scale += 0.02
        if keys[K_x]: cube_scale -= 0.02

        # ===== KONTROL PERSEGI (I J K L) =====
        if keys[K_j]: sq_x -= 0.05
        if keys[K_l]: sq_x += 0.05
        if keys[K_i]: sq_y += 0.05
        if keys[K_k]: sq_y -= 0.05
        if keys[K_u]: sq_rot += 2
        if keys[K_o]: sq_rot -= 2
        if keys[K_n]: sq_scale += 0.02
        if keys[K_m]: sq_scale -= 0.02
        if keys[K_h]: shear_x += 0.02
        if keys[K_r]: reflect *= -1

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # ===== GAMBARKAN KUBUS =====
        glPushMatrix()
        glLoadIdentity()
        glTranslatef(cube_x, cube_y, -7)
        glRotatef(cube_rot, 1, 1, 1)
        glScalef(cube_scale, cube_scale, cube_scale)
        draw_cube()
        glPopMatrix()

        # ===== GAMBARKAN PERSEGI =====
        glDisable(GL_DEPTH_TEST)

        glPushMatrix()
        glLoadIdentity()
        glTranslatef(sq_x, sq_y, -4)
        glRotatef(sq_rot, 0, 0, 1)
        glScalef(sq_scale * reflect, sq_scale, 1)

        glMultMatrixf((
            1, 0, 0, 0,
            shear_x, 1, 0, 0,
            0, 0, 1, 0,
            0, 0, 0, 1
        ))

        draw_square()
        glPopMatrix()

        glEnable(GL_DEPTH_TEST)

        pygame.display.flip()
        clock.tick(60)

main()
