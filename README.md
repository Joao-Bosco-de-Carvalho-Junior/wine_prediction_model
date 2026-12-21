# Wine Prediction Model

Este projeto envolve a criação de um modelo de Machine Learning para classificação de tipo de vinho.

O modelo foi embarcado em um aplicativo que permite entrada de novos dados e predição do tipo de vinho (1, 2 ou 3) a partir deles.

Os dados são:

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

Foram avaliados os modelos KNN, Árvore de Classificação, Naive Bayes e SVM.
O que teve melhor resultado foi o SVM com normalização com os hiperparâmetros {'SVM__C': 1, 'SVM__gamma': 1, 'SVM__kernel': 'rbf'}, com acurácia de 99% no treino e 97% no teste.

Obs: modelo treinado a partir do dataset [Wine](https://archive.ics.uci.edu/dataset/109/wine) da UCI Machine Learning Repository


---
## Como executar

Fazer o download do projeto, instalar requerimentos, rodar flask e abrir local host (ou index.html)