from sqlalchemy import Column, String, Integer, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union

from  model import Base

"""
Descrição de Cada Coluna

0) Identificação do vinho
1) Alcohol
2) Malic acid
3) Ash
4) Alcalinity of ash  
5) Magnesium
6) Total phenols
7) Flavanoids
8) Nonflavanoid phenols
9) Proanthocyanins
10) Color intensity
11) Hue
12) OD280/OD315 of diluted dataset
13) Proline
"""
# Mapeamento das colunas do dataset para os atributos da classe Wine
class Wine(Base):
    __tablename__ = 'wines'
    
    id = Column(Integer, primary_key=True)
    outcome= Column("Wine", Integer, nullable=True)
    alcohol = Column("Alcohol", Float)
    malic_acid = Column("Malic acid", Float)
    ash = Column("Ash", Float)
    alcalinity_of_ash = Column("Alcalinity of ash", Float)
    magnesium = Column("Magnesium", Integer)
    total_phenols = Column("Total phenols", Float)
    flavanoids = Column("Flavanoids", Float)
    non_flavanoid_phenols = Column("Nonflavanoid phenols", Float)
    proanthocyanins = Column("Proanthocyanins", Float)
    color_intensity = Column("Color intensity", Float)
    hue = Column("Hue", Float)
    od280_od315 = Column("OD280/OD315 of diluted dataset", Float)
    proline = Column("Proline", Integer)
    data_insercao = Column(DateTime, default=datetime.now())
    
    def __init__(self, outcome:int, alcohol:float, malic_acid:float, ash:float,
                 alcalinity_of_ash:float, magnesium:int, total_phenols:float,
                 flavanoids:float, non_flavanoid_phenols:float, proanthocyanins:float,
                 color_intensity:float, hue:float, od280_od315:float, proline:int,
                 data_insercao:Union[DateTime, None] = None):
        """
        Cria um registro de vinho

        Arguments:

            outcome: classificação do vinho
            alcohol: teor alcoólico
            malic_acid: ácido málico
            ash: cinzas
            alcalinity_of_ash: alcalinidade das cinzas
            magnesium: magnésio
            total_phenols: fenóis totais
            flavanoids: flavonoides
            non_flavanoid_phenols: fenóis não flavonoides
            proanthocyanins: proantocianinas
            color_intensity: intensidade da cor
            hue: matiz
            od280_od315: OD280/OD315 do dataset diluído
            proline: prolina
            data_insercao: data de quando o vinho foi inserido à base
        """

        self.outcome = outcome
        self.alcohol = alcohol
        self.malic_acid = malic_acid
        self.ash = ash
        self.alcalinity_of_ash = alcalinity_of_ash
        self.magnesium = magnesium
        self.total_phenols = total_phenols
        self.flavanoids = flavanoids
        self.non_flavanoid_phenols = non_flavanoid_phenols
        self.proanthocyanins = proanthocyanins
        self.color_intensity = color_intensity
        self.hue = hue
        self.od280_od315 = od280_od315
        self.proline = proline

        # se não for informada, será o data exata da inserção no banco
        if data_insercao:
            self.data_insercao = data_insercao