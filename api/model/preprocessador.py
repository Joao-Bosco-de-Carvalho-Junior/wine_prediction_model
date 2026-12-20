from sklearn.model_selection import train_test_split
import pickle
import numpy as np
from pathlib import Path

MACHINE_LEARNING_DIR = Path(__file__).resolve().parent.parent / "MachineLearning"

class PreProcessador:

    def __init__(self):
        """Inicializa o preprocessador"""
        pass

    def separa_teste_treino(self, dataset, percentual_teste, seed=7):
        """ Cuida de todo o pré-processamento. """
        # limpeza dos dados e eliminação de outliers

        # feature selection

        # divisão em treino e teste
        X_train, X_test, Y_train, Y_test = self.__preparar_holdout(dataset,
                                                                  percentual_teste,
                                                                  seed)
        # normalização/padronização
        
        return (X_train, X_test, Y_train, Y_test)
    
    def __preparar_holdout(self, dataset, percentual_teste, seed):
        """ Divide os dados em treino e teste usando o método holdout.
        Assume que a variável target está na primeira coluna.
        O parâmetro test_size é o percentual de dados de teste.
        """
        dados = dataset.values
        X = dados[:, 1:14]
        Y = dados[:, 0]
        return train_test_split(X, Y, test_size=percentual_teste, random_state=seed)
    
    def preparar_form(self, form):
        """ Prepara os dados recebidos do front para serem usados no modelo. """
        X_input = np.array([form.alcohol,
                            form.malic_acid,
                            form.ash,
                            form.alcalinity_of_ash,
                            form.magnesium,
                            form.total_phenols,
                            form.flavanoids,
                            form.non_flavanoid_phenols,
                            form.proanthocyanins,
                            form.color_intensity,
                            form.hue,
                            form.od280_od315,
                            form.proline
                        ])
        # Faremos o reshape para que o modelo entenda que estamos passando
        X_input = X_input.reshape(1, -1)
        return X_input
    
    def scaler(self, X_train):
        """ Normaliza os dados. """
        # normalização/padronização
        scaler_path = MACHINE_LEARNING_DIR / "scalers" / "minmax_scaler_wine.pkl"
        with scaler_path.open("rb") as file:
            scaler = pickle.load(file)
        reescaled_X_train = scaler.transform(X_train)
        return reescaled_X_train
