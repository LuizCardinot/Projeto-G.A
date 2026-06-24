import numpy as np


def calcular_distancia(x1, y1, x2, y2):
    d = np.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return d


def calcular_ponto_medio(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2
    return mx, my


def calcular_baricentro(x1, y1, x2, y2, x3, y3):
    bx = (x1 + x2 + x3) / 3
    by = (y1 + y2 + y3) / 3
    return bx, by


def calcular_area_triangulo(x1, y1, x2, y2, x3, y3):
    area = abs((x1*(y2 - y3) + x2*(y3 - y1) + x3*(y1 - y2)) / 2)
    return area


def calcular_equacao_reta(x1, y1, x2, y2):
    if x2 - x1 == 0:
        return None, None  # reta vertical
    m = (y2 - y1) / (x2 - x1)
    b = y1 - m * x1
    return m, b


def calcular_distancia_ponto_reta(a, b, c, px, py):
    # reta na forma ax + by + c = 0
    d = abs(a*px + b*py + c) / np.sqrt(a**2 + b**2)
    return d


def calcular_angulo_retas(m1, m2):
    if 1 + m1*m2 == 0:
        return 90.0  # perpendiculares
    tg = abs((m2 - m1) / (1 + m1*m2))
    return np.degrees(np.arctan(tg))


def verificar_posicao_retas(a1, b1, c1, a2, b2, c2):
    det = a1*b2 - a2*b1
    if det != 0:
        xi = (b1*c2 - b2*c1) / (a1*b2 - a2*b1) * -1
        yi = (a1*c2 - a2*c1) / (a1*b2 - a2*b1)
        return "concorrentes", (xi, yi)
    elif a1*c2 == a2*c1:
        return "coincidentes", None
    else:
        return "paralelas", None


def calcular_circunferencia(cx, cy, r):
    forma_geral = (cx**2 + cy**2 - r**2)
    return -2*cx, -2*cy, forma_geral  # coef de x, y e termo ind na forma geral


def verificar_ponto_circunferencia(cx, cy, r, px, py):
    dist = np.sqrt((px - cx)**2 + (py - cy)**2)
    if abs(dist - r) < 1e-6:
        return "na circunferencia"
    elif dist < r:
        return "dentro"
    else:
        return "fora"


def identificar_conica(a, b, c):
    # equacao geral ax² + bxy + cy² + ... = 0
    delta = b**2 - 4*a*c
    if delta < 0:
        if a == c and b == 0:
            return "circunferencia"
        return "elipse"
    elif delta == 0:
        return "parabola"
    else:
        return "hiperbole"


def calcular_vetor(u, v):
    u = np.array(u)
    v = np.array(v)

    soma      = u + v
    subtracao = u - v
    prod_esc  = np.dot(u, v)
    mod_u     = np.linalg.norm(u)
    mod_v     = np.linalg.norm(v)
    prod_vet  = np.cross(u, v) if len(u) == 3 else None
    cos_ang   = np.clip(prod_esc / (mod_u * mod_v), -1, 1)
    angulo    = np.degrees(np.arccos(cos_ang))

    return soma, subtracao, prod_esc, mod_u, mod_v, prod_vet, angulo
