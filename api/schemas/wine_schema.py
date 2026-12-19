from pydantic import BaseModel
from typing import Optional, List
from api.model.wine import Wine
import json
import numpy as np

class WineSchema(BaseModel):
    """ Define como um novo vinho a ser inserido deve ser representado
    """

    alcohol: float = 13.5
    malic_acid: float = 1.0
    ash: float = 2.0
    alcalinity_of_ash: float = 10.0
    magnesium: int = 100
    total_phenols: float = 2.0
    flavanoids: float = 2.0
    non_flavanoid_phenols: float = 0.0
    proanthocyanins: float = 1.0
    color_intensity: float = 2.0
    hue: float = 0.75
    od280_od315: float = 2.5
    proline: int = 700

class WineViewSchema(BaseModel):
    """Define como um vinho será retornado
    """
    id: int = 1
    alcohol: float = 13.5
    malic_acid: float = 1.0
    ash: float = 2.0
    alcalinity_of_ash: float = 10.0
    magnesium: int = 100
    total_phenols: float = 2.0
    flavanoids: float = 2.0
    non_flavanoid_phenols: float = 0.0
    proanthocyanins: float = 1.0
    color_intensity: float = 2.0
    hue: float = 0.75
    od280_od315: float = 2.5
    proline: int = 700
    outcome: int = None
    
class WineBuscaSchema(BaseModel):
    """Define como deve ser a estrutura que representa a busca.
    Ela será feita com base no id do vinho.
    """
    id: int = 1

class ListaWinesSchema(BaseModel):
    """Define como uma lista de vinhos será representada
    """
    wines: List[WineSchema]

    
class WineDelSchema(BaseModel):
    """Define como um vinho para deleção será representado
    """
    id: int = 1
    
# Apresenta apenas os dados de um vinho    
def apresenta_wine(wine: Wine):
    """ Retorna uma representação do vinho seguindo o schema definido em
        WineViewSchema.
    """
    return {

        "id": wine.id,
        "alcohol": wine.alcohol,
        "malic_acid": wine.malic_acid,
        "ash": wine.ash,
        "alcalinity_of_ash": wine.alcalinity_of_ash,
        "magnesium": wine.magnesium,
        "total_phenols": wine.total_phenols,
        "flavanoids": wine.flavanoids,
        "non_flavanoid_phenols": wine.non_flavanoid_phenols,
        "proanthocyanins": wine.proanthocyanins,
        "color_intensity": wine.color_intensity,
        "hue": wine.hue,
        "od280_od315": wine.od280_od315,
        "proline": wine.proline,
        "outcome": wine.outcome
    }
    
# Apresenta uma lista de vinhos
def apresenta_wines(wines: List[Wine]):
    """ Retorna uma representação dos vinhos seguindo o schema definido em
        WineViewSchema.
    """
    result = []
    for wine in wines:
        result.append({
            "id": wine.id,
            "alcohol": wine.alcohol,
            "malic_acid": wine.malic_acid,
            "ash": wine.ash,
            "alcalinity_of_ash": wine.alcalinity_of_ash,
            "magnesium": wine.magnesium,
            "total_phenols": wine.total_phenols,
            "flavanoids": wine.flavanoids,
            "non_flavanoid_phenols": wine.non_flavanoid_phenols,
            "proanthocyanins": wine.proanthocyanins,
            "color_intensity": wine.color_intensity,
            "hue": wine.hue,
            "od280_od315": wine.od280_od315,
            "proline": wine.proline,
            "outcome": wine.outcome
        })

    return {"wines": result}

