import pygame
import sys
import os    # aprendi ao pesquisar 
import math

pygame.init()

tela = pygame.display.set_mode((1300, 620))
pygame.display.set_caption("RB Adventure")

clock = pygame.time.Clock()

fonte_grande = pygame.font.SysFont("Arial", 60, bold=True)
fonte_media = pygame.font.SysFont("Arial", 34, bold=True)
fonte_pequena = pygame.font.SysFont("Arial", 21)

pasta_raiz = os.path.dirname(__file__)
pasta_tiles = os.path.join(pasta_raiz, "kenney_pixel-platformer", "Tiles")
pasta_personagens = os.path.join(pasta_tiles, "Characters")
pasta_fundos = os.path.join(pasta_tiles, "Backgrounds")

def carregar_bloco(numero):
    caminho = os.path.join(pasta_tiles, f"tile_{numero:04d}.png")
    imagem = pygame.image.load(caminho).convert_alpha()
    imagem = pygame.transform.scale(imagem, (54, 54))
    return imagem

def carregar_personagem(numero):
    caminho = os.path.join(pasta_personagens, f"tile_{numero:04d}.png")
    imagem = pygame.image.load(caminho).convert_alpha()
    imagem = pygame.transform.scale(imagem, (48, 48))
    return imagem

def carregar_fundo(numero):
    caminho = os.path.join(pasta_fundos, f"tile_{numero:04d}.png")
    imagem = pygame.image.load(caminho).convert_alpha()
    imagem = pygame.transform.scale(imagem, (54, 54))
    return imagem

imagem_jogador_andando_1 = carregar_personagem(0)
imagem_jogador_andando_2 = carregar_personagem(1)
imagem_jogador_parado = carregar_personagem(2)

imagem_inimigo_a_1 = carregar_personagem(9)
imagem_inimigo_a_2 = carregar_personagem(10)
imagem_inimigo_b_1 = carregar_personagem(8)
imagem_inimigo_b_2 = carregar_personagem(8)

bloco_canto_esquerdo = carregar_bloco(0)
bloco_meio = carregar_bloco(1)
bloco_canto_direito = carregar_bloco(3)
bloco_preenchimento = carregar_bloco(4)

bloco_moeda = pygame.transform.scale(carregar_bloco(151), (32, 32))

fundo_longe = carregar_fundo(0)
fundo_perto = carregar_fundo(9)

imagem_trampolim = pygame.image.load(os.path.join(pasta_tiles, "tile_0107.png")).convert_alpha()
imagem_trampolim = pygame.transform.scale(imagem_trampolim, (54, 54))

imagem_bandeira = pygame.image.load(os.path.join(pasta_tiles, "tile_0111.png")).convert_alpha()
imagem_bandeira = pygame.transform.scale(imagem_bandeira, (54, 54))

imagem_bloco_deco = pygame.image.load(os.path.join(pasta_tiles, "tile_0088.png")).convert_alpha()
imagem_bloco_deco = pygame.transform.scale(imagem_bloco_deco, (40, 40))

superficie_ceu = pygame.Surface((1300, 620))

for y in range(620):
    progresso = y / (620 - 1)

    vermelho = int(18 + (128 - 18) * progresso)
    verde = int(28 + (190 - 28) * progresso)
    azul = int(85 + (228 - 85) * progresso)

    pygame.draw.line(superficie_ceu, (vermelho, verde, azul), (0, y), (1300 - 1, y))

def desenhar_fundo(camera_x):
    tela.blit(superficie_ceu, (0, 0))

    numero_de_colunas = 1300 // 54 + 2

    deslocamento_longe = -(int(camera_x * 0.18) % 54)
    for coluna in range(numero_de_colunas):
        x = deslocamento_longe + coluna * 54
        tela.blit(fundo_longe, (x, 620 - 225))

    deslocamento_perto = -(int(camera_x * 0.65) % 54)
    for coluna in range(numero_de_colunas):
        x = deslocamento_perto + coluna * 54
        tela.blit(fundo_perto, (x, 620 - 110))

lista_plataformas = []

def criar_plataforma(x, y, largura_em_blocos, altura_em_blocos=1):
    largura_pixels = largura_em_blocos * 54
    altura_pixels = altura_em_blocos * 54

    imagem = pygame.Surface((largura_pixels, altura_pixels), pygame.SRCALPHA)

    for coluna in range(largura_em_blocos):
        if coluna == 0:
            imagem.blit(bloco_canto_esquerdo, (coluna * 54, 0))
        elif coluna == largura_em_blocos - 1:
            imagem.blit(bloco_canto_direito, (coluna * 54, 0))
        else:
            imagem.blit(bloco_meio, (coluna * 54, 0))

    for linha in range(1, altura_em_blocos):
        for coluna in range(largura_em_blocos):
            imagem.blit(bloco_preenchimento, (coluna * 54, linha * 54))

    rect = imagem.get_rect(topleft=(x, y))

    plataforma = {"imagem": imagem, "rect": rect}

    lista_plataformas.append(plataforma)

criar_plataforma(0, 540, 8, 2)
criar_plataforma(540, 540, 10, 2)
criar_plataforma(1188, 540, 8, 2)
criar_plataforma(1836, 540, 7, 2)
criar_plataforma(216, 432, 5)
criar_plataforma(540, 378, 3)
criar_plataforma(756, 324, 4)
criar_plataforma(1134, 378, 5)
criar_plataforma(1458, 270, 4)
criar_plataforma(1728, 432, 4)
criar_plataforma(2000, 378, 3)
criar_plataforma(310, 270, 3)
criar_plataforma(864, 216, 3)
criar_plataforma(1566, 162, 4)

lista_moedas = []

def criar_moeda(x, y):
    moeda = {"imagem":bloco_moeda, "rect": bloco_moeda.get_rect(center=(x, y)), "y_original": y, "tempo":0.0,
             "coletada":False}
    lista_moedas.append(moeda)

criar_moeda(243, 395)
criar_moeda(450, 395)
criar_moeda(513, 341)
criar_moeda(680, 341)
criar_moeda(783, 287)
criar_moeda(900, 287)
criar_moeda(700, 500)
criar_moeda(900, 500)
criar_moeda(1270, 341)
criar_moeda(1370, 341)
criar_moeda(1485, 233)
criar_moeda(1539, 233)
criar_moeda(2010, 341)
criar_moeda(2110, 341)
criar_moeda(350, 233)
criar_moeda(460, 233)
criar_moeda(890, 179)
criar_moeda(1000, 179)
criar_moeda(1593, 125)
criar_moeda(1700, 125)
criar_moeda(1674, 395)
criar_moeda(1760, 370)
criar_moeda(1840, 395)


lista_voids = []


def criar_void(x, y, largura_em_blocos):
    largura_pixels = largura_em_blocos * 54

    imagem = pygame.Surface((largura_pixels, 108), pygame.SRCALPHA)

    tile_agua_topo = carregar_bloco(53)
    tile_agua_dentro = carregar_bloco(54)

    for coluna in range(largura_em_blocos):
        imagem.blit(tile_agua_topo, (coluna * 54, 0))
        imagem.blit(tile_agua_dentro, (coluna * 54, 54))

    void = {"imagem": imagem, "rect": imagem.get_rect(topleft=(x, y))}

    lista_voids.append(void)

criar_void(432, 580, 2)
criar_void(1080, 580, 2)
criar_void(1620, 580, 4)

lista_trampolins = []

def criar_trampolim(x, y):
    trampolim = {"imagem": imagem_trampolim, "rect": imagem_trampolim.get_rect(topleft=(x, y))}
    lista_trampolins.append(trampolim)

criar_trampolim(1020, 490)
criar_trampolim(1565, 490)

lista_inimigos = []

def criar_inimigo(x, y_base, x_minimo, x_maximo, tipo):
    if tipo == 0:
        quadros = [imagem_inimigo_a_1, imagem_inimigo_a_2]
    else:
        quadros = [imagem_inimigo_b_1, imagem_inimigo_b_2]

    inimigo = {
        "imagem": quadros[0],
        "rect": quadros[0].get_rect(midbottom=(x, y_base)),
        "quadros": quadros,
        "quadro_atual": 0,
        "x_minimo": x_minimo,
        "x_maximo": x_maximo,
        "velocidade": 2,
        "direcao": 1,
        "contador_animacao": 0
    }

    lista_inimigos.append(inimigo)

def recriar_inimigos():
    lista_inimigos.clear()
    criar_inimigo(600, 544, 545, 1075, 1)
    criar_inimigo(1250, 550, 1192, 1615, 0)
    criar_inimigo(1890, 550, 1840, 2260, 1)
    criar_inimigo(250, 440, 216, 480, 0)
    criar_inimigo(1170, 390, 1134, 1350, 1)

recriar_inimigos()

bandeira_rect = imagem_bandeira.get_rect(topleft=(2180, 490))
bloco_deco_rect = imagem_bloco_deco.get_rect(topleft=(100, 500))

def mostrar_tela_titulo():
    while True:
        desenhar_fundo(0)
        for _texto, _fonte, _cor, _cx, _cy in [
            ("RB  ADVENTURE", fonte_grande, (255, 215, 0), 1300 // 2, 170),
            ("Pressione ENTER para jogar", fonte_media, (255, 255, 255), 1300 // 2, 280),
        ]:
            _s = _fonte.render(_texto, True, (20, 20, 20))
            _r = _fonte.render(_texto, True, _cor)
            _x = _cx - _r.get_width() // 2
            _y = _cy - _r.get_height() // 2
            tela.blit(_s, (_x + 3, _y + 3))
            tela.blit(_r, (_x, _y))
        pygame.display.flip()
        clock.tick(60)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN or evento.key == pygame.K_KP_ENTER:
                    return

def mostrar_tela_fim(ganhou, moedas_coletadas, total_de_moedas):
    if ganhou:
        titulo = "VOCÊ VENCEU!"
        cor_titulo = (255, 215, 0)
    else:
        titulo = "GAME OVER"
        cor_titulo = (220, 50, 50)

    while True:
        sobreposicao = pygame.Surface((1300, 620), pygame.SRCALPHA)
        sobreposicao.fill((0, 0, 0, 175))
        tela.blit(sobreposicao, (0, 0))

        for _texto, _fonte, _cor, _cx, _cy in [
            (titulo, fonte_grande, cor_titulo, 1300 // 2, 200),
            (f"moedas: {moedas_coletadas}/{total_de_moedas}", fonte_media, (255, 255, 255), 1300 // 2, 295),
            ("ENTER = jogar de novo    ESC = sair", fonte_pequena, (170, 170, 170), 1300 // 2, 365),
        ]:
            _s = _fonte.render(_texto, True, (20, 20, 20))
            _r = _fonte.render(_texto, True, _cor)
            _x = _cx - _r.get_width() // 2
            _y = _cy - _r.get_height() // 2
            tela.blit(_s, (_x + 3, _y + 3))
            tela.blit(_r, (_x, _y))
        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN or evento.key == pygame.K_KP_ENTER:
                    return True
                if evento.key == pygame.K_ESCAPE:
                    return False

jogador_rect = imagem_jogador_parado.get_rect(topleft=(50, 470))
jogador_velocidade_x = 0.0
jogador_velocidade_y = 0.0
jogador_no_chao = False
jogador_olhando_direita = True
jogador_quadro_atual = 0
jogador_contador_anim = 0
jogador_imagem_atual = imagem_jogador_parado

mostrar_tela_titulo()

moedas_coletadas = 0
total_de_moedas = len(lista_moedas)
jogador_ganhou = False
jogador_morreu = False
posicao_camera = 0.0
jogo_rodando = True

while jogo_rodando:
    clock.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

    if not jogador_ganhou and not jogador_morreu:

        teclas = pygame.key.get_pressed()
        jogador_esta_andando = False
        jogador_velocidade_x = 0

        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            jogador_velocidade_x = -4
            jogador_olhando_direita = False
            jogador_esta_andando = True

        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            jogador_velocidade_x = 4
            jogador_olhando_direita = True
            jogador_esta_andando = True

        if (teclas[pygame.K_SPACE] or teclas[pygame.K_UP] or teclas[pygame.K_w]) and jogador_no_chao:
            jogador_velocidade_y = -13.5

        jogador_velocidade_y += 0.55

        jogador_rect.x += int(jogador_velocidade_x)
        if jogador_rect.x < 0:
            jogador_rect.x = 0
        if jogador_rect.x > (42 * 54) - 48:
            jogador_rect.x = (42 * 54) - 48

        jogador_rect.y += int(jogador_velocidade_y)
        jogador_no_chao = False

        for plataforma in lista_plataformas:
            if jogador_rect.colliderect(plataforma["rect"]):
                if jogador_velocidade_y > 0 and jogador_rect.bottom - int(jogador_velocidade_y) <= plataforma["rect"].top + 12:
                    jogador_rect.bottom = plataforma["rect"].top
                    jogador_velocidade_y = 0
                    jogador_no_chao = True
                elif jogador_velocidade_y < 0:
                    jogador_rect.top = plataforma["rect"].bottom
                    jogador_velocidade_y = 0

        if not jogador_no_chao:
            quadro_escolhido = imagem_jogador_parado
        elif jogador_esta_andando:
            jogador_contador_anim += 1
            if jogador_contador_anim % 10 == 0:
                jogador_quadro_atual = 1 if jogador_quadro_atual == 0 else 0

            quadro_escolhido = imagem_jogador_andando_1 if jogador_quadro_atual == 0 else imagem_jogador_andando_2
        else:
            quadro_escolhido = imagem_jogador_parado

        if jogador_olhando_direita:
            jogador_imagem_atual = quadro_escolhido
        else:
            jogador_imagem_atual = pygame.transform.flip(quadro_escolhido, True, False)

        for inimigo in lista_inimigos:
            inimigo["rect"].x += inimigo["velocidade"] * inimigo["direcao"]

            if inimigo["rect"].left <= inimigo["x_minimo"] or inimigo["rect"].right >= inimigo["x_maximo"]:
                inimigo["direcao"] *= -1

            inimigo["contador_animacao"] += 1
            if inimigo["contador_animacao"] % 15 == 0:
                inimigo["quadro_atual"] = 1 if inimigo["quadro_atual"] == 0 else 0

            quadro_inimigo = inimigo["quadros"][inimigo["quadro_atual"]]

            if inimigo["direcao"] > 0:
                inimigo["imagem"] = quadro_inimigo
            else:
                inimigo["imagem"] = pygame.transform.flip(quadro_inimigo, True, False)

        for moeda in lista_moedas:
            moeda["tempo"] += 0.07
            moeda["rect"].y = int(moeda["y_original"] + math.sin(moeda["tempo"]) * 5)

        for moeda in lista_moedas:
            if not moeda["coletada"] and jogador_rect.colliderect(moeda["rect"]):
                moeda["coletada"] = True
                moedas_coletadas += 1

        for trampolim in lista_trampolins:
            if jogador_rect.colliderect(trampolim["rect"]):
                if jogador_velocidade_y > 0 and jogador_rect.bottom - int(jogador_velocidade_y) <= trampolim["rect"].top + 12:
                    jogador_rect.bottom = trampolim["rect"].top
                    jogador_velocidade_y = -15
                    jogador_no_chao = False

        for inimigo in lista_inimigos:
            if jogador_rect.colliderect(inimigo["rect"]):
                jogador_morreu = True

        for void in lista_voids:
            if jogador_rect.colliderect(void["rect"]):
                jogador_morreu = True

        if jogador_rect.top > 620 + 80:
            jogador_morreu = True

        if jogador_rect.colliderect(bandeira_rect):
            jogador_ganhou = True

        if moedas_coletadas == total_de_moedas:
            jogador_ganhou = True

        alvo_camera = jogador_rect.centerx - 1300 // 2

        if alvo_camera < 0:
            alvo_camera = 0

        if alvo_camera > (42 * 54) - 1300:
            alvo_camera = (42 * 54) - 1300

        posicao_camera += (alvo_camera - posicao_camera) * 0.12

    camera = int(posicao_camera)

    desenhar_fundo(camera)

    for void in lista_voids:
        tela.blit(void["imagem"], (void["rect"].x - camera, void["rect"].y))

    tela.blit(imagem_bandeira, (bandeira_rect.x - camera, bandeira_rect.y))
    tela.blit(imagem_bloco_deco, (bloco_deco_rect.x - camera, bloco_deco_rect.y))

    for trampolim in lista_trampolins:
        tela.blit(trampolim["imagem"], (trampolim["rect"].x - camera, trampolim["rect"].y))

    for plataforma in lista_plataformas:
        tela.blit(plataforma["imagem"], (plataforma["rect"].x - camera, plataforma["rect"].y))

    for moeda in lista_moedas:
        if not moeda["coletada"]:
            tela.blit(moeda["imagem"], (moeda["rect"].x - camera, moeda["rect"].y))

    for inimigo in lista_inimigos:
        tela.blit(inimigo["imagem"], (inimigo["rect"].x - camera, inimigo["rect"].y))

    tela.blit(jogador_imagem_atual, (jogador_rect.x - camera, jogador_rect.y))

    texto_moedas = fonte_pequena.render(f"Moedas: {moedas_coletadas} / {total_de_moedas}", True, (255, 255, 255))
    largura_caixa = texto_moedas.get_width() + 16
    altura_caixa = texto_moedas.get_height() + 8
    pygame.draw.rect(tela, (0, 0, 0), (8, 8, largura_caixa, altura_caixa), border_radius=6)
    tela.blit(texto_moedas, (16, 12))

    if jogador_ganhou or jogador_morreu:
        quer_jogar_de_novo = mostrar_tela_fim(jogador_ganhou, moedas_coletadas, total_de_moedas)

        if quer_jogar_de_novo:
            jogador_rect = imagem_jogador_parado.get_rect(topleft=(50, 470))
            jogador_velocidade_x = 0.0
            jogador_velocidade_y = 0.0
            jogador_no_chao = False
            jogador_olhando_direita = True
            jogador_quadro_atual = 0
            jogador_contador_anim = 0
            jogador_imagem_atual = imagem_jogador_parado

            for moeda in lista_moedas:
                moeda["coletada"] = False

            recriar_inimigos()

            moedas_coletadas = 0
            jogador_ganhou = False
            jogador_morreu = False
            posicao_camera = 0.0
        else:
            jogo_rodando = False

    pygame.display.flip()

pygame.quit()
sys.exit()