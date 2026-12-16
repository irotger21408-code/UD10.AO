import pygame
import sys

# Inicialitzem Pygame
pygame.init()

# Configuració de la pantalla
AMPLADA = 800
ALCADA = 600
pantalla = pygame.display.set_mode((AMPLADA, ALCADA))
pygame.display.set_caption("Arkanoid - Tasca 11")
rellotge = pygame.time.Clock()

# Colors de reserva (per si falta alguna imatge)
NEGRE = (0, 0, 0)
BLANC = (255, 255, 255)
BLAU = (50, 150, 255)
VERMELL = (220, 50, 50)
GROC = (240, 220, 50)

# Rutes absolutes de les imatges (canvia 'Nom.png' pel nom real de cada imatge)
RUTA_BASE = "/home/cicles/AO/Tasca11/"
RUTES_IMATGES = {
    "barra": RUTA_BASE + "barra.png",
    "pilota": RUTA_BASE + "pilota.png",
    "totxo": RUTA_BASE + "totxo.png",
    "fons": RUTA_BASE + "fons.png"
}

def carregar_imatge(ruta, mida, color_defecte):
    try:
        img = pygame.image.load(ruta).convert_alpha()
        return pygame.transform.scale(img, mida)
    except Exception:
        # Si no troba la imatge a la ruta, crea un rectangle de color perquè no peti el joc
        superficie = pygame.Surface(mida)
        superficie.fill(color_defecte)
        return superficie

# Carreguem les imatges
img_fons = carregar_imatge(RUTES_IMATGES["fons"], (AMPLADA, ALCADA), NEGRE)
img_barra = carregar_imatge(RUTES_IMATGES["barra"], (120, 20), BLAU)
img_pilota = carregar_imatge(RUTES_IMATGES["pilota"], (20, 20), BLANC)
img_totxo = carregar_imatge(RUTES_IMATGES["totxo"], (70, 25), VERMELL)

# Lletres per als textos
font_gran = pygame.font.SysFont("Arial", 36, bold=True)
font_petita = pygame.font.SysFont("Arial", 24)

def crear_totxos():
    totxos = []
    files = 5
    columnes = 9
    for fila in range(files):
        for col in range(columnes):
            x = 45 + col * 80
            y = 50 + fila * 35
            rect = pygame.Rect(x, y, 70, 25)
            totxos.append(rect)
    return totxos

def jugar():
    # Posició inicial de la barra i la pilota
    barra = pygame.Rect(AMPLADA // 2 - 60, ALCADA - 40, 120, 20)
    pilota = pygame.Rect(AMPLADA // 2 - 10, ALCADA - 60, 20, 20)
    
    vel_barra = 8
    vel_pilota_x = 5
    vel_pilota_y = -5
    
    totxos = crear_totxos()
    joc_iniciat = False
    game_over = False
    victoria = False

    while True:
        # 1. Gestió d'esdeveniments (teclat i tancar finestra)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                # Començar el joc pitjant la barra d'espai
                if event.key == pygame.K_SPACE:
                    if not joc_iniciat and not game_over and not victoria:
                        joc_iniciat = True
                    elif game_over or victoria:
                        # Reiniciar partida si s'ha acabat
                        jugar()

        # 2. Moviment de la barra amb les fletxes esquerra i dreta
        tecles = pygame.key.get_pressed()
        if tecles[pygame.K_LEFT] and barra.left > 0:
            barra.x -= vel_barra
        if tecles[pygame.K_RIGHT] and barra.right < AMPLADA:
            barra.x += vel_barra

        # Si encara no hem pitjat espai, la pilota segueix la barra
        if not joc_iniciat and not game_over and not victoria:
            pilota.centerx = barra.centerx
            pilota.bottom = barra.top

        # 3. Lògica de moviment de la pilota
        if joc_iniciat:
            pilota.x += vel_pilota_x
            pilota.y += vel_pilota_y

            # Rebots amb les parets esquerra, dreta i sostre
            if pilota.left <= 0 or pilota.right >= AMPLADA:
                vel_pilota_x = -vel_pilota_x
            if pilota.top <= 0:
                vel_pilota_y = -vel_pilota_y

            # Rebot amb la barra del jugador
            if pilota.colliderect(barra) and vel_pilota_y > 0:
                vel_pilota_y = -vel_pilota_y

            # Col·lisió amb els totxos
            for totxo in totxos[:]:
                if pilota.colliderect(totxo):
                    totxos.remove(totxo)
                    vel_pilota_y = -vel_pilota_y
                    break

            # Comprovar si hem perdut (la pilota cau per baix)
            if pilota.bottom >= ALCADA:
                joc_iniciat = False
                game_over = True

            # Comprovar si hem guanyat (no queden totxos)
            if len(totxos) == 0:
                joc_iniciat = False
                victoria = True

        # 4. Dibuixar tot a la pantalla
        pantalla.blit(img_fons, (0, 0))
        pantalla.blit(img_barra, barra)
        pantalla.blit(img_pilota, pilota)

        for totxo in totxos:
            pantalla.blit(img_totxo, totxo)

        # Missatges d'estat
        if not joc_iniciat and not game_over and not victoria:
            text_inici = font_petita.render("Pitja ESPAI per començar", True, BLANC)
            pantalla.blit(text_inici, (AMPLADA // 2 - text_inici.get_width() // 2, ALCADA // 2))
        elif game_over:
            text_fi = font_gran.render("HAS PERDUT! Pitja ESPAI per tornar a jugar", True, VERMELL)
            pantalla.blit(text_fi, (AMPLADA // 2 - text_fi.get_width() // 2, ALCADA // 2))
        elif victoria:
            text_guanyar = font_gran.render("HAS GUANYAT! Pitja ESPAI per repetir", True, GROC)
            pantalla.blit(text_guanyar, (AMPLADA // 2 - text_guanyar.get_width() // 2, ALCADA // 2))

        pygame.display.flip()
        rellotge.tick(60)

if __name__ == "__main__":
    jugar()
