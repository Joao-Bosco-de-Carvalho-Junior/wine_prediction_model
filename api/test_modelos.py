from model import *
from pathlib import Path

MACHINE_LEARNING_DIR = Path(__file__).resolve().parent / "MachineLearning"

# To run: pytest -v api/test_modelos.py (se raiz terminal em wine_prediction_model)

# Instanciação das Classes
carregador = Carregador()
modelo = Model()
avaliador = Avaliador()
pipeline = Pipeline()
preprocessador = PreProcessador()

# Parâmetros    
url_dados = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine/wine.data"
colunas = ['vinho', 'alcool', 'acido_malico', 'cinzas', 'alcalinidade_cinzas', 'magnesio',
                    'total_fenois', 'flavonoides', 'flavonoides_nao_fenois', 'proantocianinas',
                    'intensidade_cor', 'hue', 'OD280_OD315', 'prolina']

# Carga dos dados
dataset = carregador.carregar_dados(url_dados, colunas)
array = dataset.values
X = array[:,1:14]
y = array[:,0]
    
# Método para testar o modelo de SVM a partir do arquivo correspondente
# O nome do método a ser testado necessita começar com "test_"
def test_modelo_svm():  
    # Importando o modelo de SVM
    svm_path = str(MACHINE_LEARNING_DIR / 'models' / 'svc_wine_classifier.pkl')
    modelo_svm = modelo.carrega_modelo(svm_path)

    # Obtendo as métricas do SVM
    acuracia_svm = avaliador.avaliar(modelo_svm, preprocessador.scaler(X), y)
    
    # Testando as métricas do SVM 
    # Modifique as métricas de acordo com seus requisitos
    assert acuracia_svm >= 0.90 
    # assert recall_svm >= 0.5 
    # assert precisao_svm >= 0.5 
    # assert f1_svm >= 0.5 

# Método para testar pipeline SVM a partir do arquivo correspondente
def test_modelo_svm_pipeline():
    # Importando pipeline de SVM
    svm_path = str(MACHINE_LEARNING_DIR / 'pipelines' / 'svc_wine_pipeline.pkl')
    modelo_svm = pipeline.carrega_pipeline(svm_path)

    # Obtendo as métricas do SVM
    acuracia_svm = avaliador.avaliar(modelo_svm, X, y)
    
    # Testando as métricas do SVM
    # Modifique as métricas de acordo com seus requisitos
    assert acuracia_svm >= 0.90
    # assert recall_svm >= 0.5 
    # assert precisao_svm >= 0.5 
    # assert f1_svm >= 0.5
    

