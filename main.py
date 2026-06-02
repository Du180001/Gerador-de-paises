import service as src
import random as r

"""
O pais organiza o estado, o estado organiza as cidades, e as cidades representam os reais dados do território. Como
uma análise por provincia em outras palavras.

O país deve receber uma população absoluta e tamanho de território, ambas as informações serão partilhadas ao estado.
Cada estado então, vai conter um percentual deste territorio e povo, e distribuilo para as cidades.

Nas cidades é onde é configurado o percentual étnico, onde cada etinia possui: IDH, taxa de natalidade, 
densidade demografica ou população relativa, taxa de mortalidade geral e infantil, t
axa de fecundidade e crescimento vegetativo, expectativa de vida e etc.

O mesmo também serve para a economia e os mercados e bancos internos.
"""

class Gov(): # Classe mãe que atribui funções globais aos sistemas
    def __init__(self, pop, area):
        self.pop = pop
        self.area = area

    def dist_area(self, divisoes:int, tipo:"Estado"|"Cidade"):
        percentual = [r.randrange(0,divisoes//100+1) for i in range(0,divisoes)]
        media = (sum(percentual)-self.pop)/divisoes
        
        divisoes_ = []
        for porcen in percentual:
            divisoes_.append(tipo(self.area/(porcen+media)))

        return divisoes_

class Pais(Gov):
    def __init__(self, pop_abs, area_abs):
        self.pop = pop_abs
        self.area = area_abs

        self.estados = []

class Estado(Gov):
    def __init__(self, pop_local, area_local):
        self.pos = pop_local
        self.area = area_local

        self.cidades = []

class Cidade(Gov):
    def __init__(self, pop_local, area_local):
        self.pos = pop_local
        self.area = area_local

        self.populacao = []