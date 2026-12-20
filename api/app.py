from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from urllib.parse import unquote
from pathlib import Path

from sqlalchemy.exc import IntegrityError

from model import *
from logger import logger
from schemas import *
from flask_cors import CORS

MACHINE_LEARNING_DIR = Path(__file__).resolve().parent / "MachineLearning"

# Instanciando o objeto OpenAPI
info = Info(title="Minha API", version="1.0.0")
app = OpenAPI(
    __name__, info=info, static_folder="../front", static_url_path="/front"
)
CORS(app)

# Definindo tags para agrupamento das rotas
home_tag = Tag(
    name="Documentação",
    description="Seleção de documentação: Swagger, Redoc ou RapiDoc",
)
wine_tag = Tag(
    name="Vinho",
    description="Adição, visualização, remoção e predição de vinhos",
)


# Rota home - redireciona para o frontend
@app.get("/", tags=[home_tag])
def home():
    """Redireciona para o index.html do frontend."""
    return redirect("/front/index.html")


# Rota para documentação OpenAPI
@app.get("/docs", tags=[home_tag])
def docs():
    """Redireciona para /openapi, tela que permite a escolha do estilo de documentação."""
    return redirect("/openapi")


# Rota de listagem de pacientes
@app.get(
    "/wines",
    tags=[wine_tag],
    responses={"200": WineViewSchema, "404": ErrorSchema},
)
def get_wines():
    """Lista todos os vinhos cadastrados na base
    Args:
       none

    Returns:
        list: lista de vinhos cadastrados na base
    """
    logger.debug("Coletando dados sobre todos os vinhos")
    # Criando conexão com a base
    session = Session()
    # Buscando todos os vinhos
    wines = session.query(Wine).all()

    if not wines:
        # Se não houver vinhos
        return {"wines": []}, 200
    else:
        logger.debug(f"%d vinhos econtrados" % len(wines))
        print(wines)
        return apresenta_wines(wines), 200


# Rota de adição de vinho
@app.post(
    "/wine",
    tags=[wine_tag],
    responses={
        "200": WineViewSchema,
        "400": ErrorSchema,
        "409": ErrorSchema,
    },
)
def predict(form: WineSchema):
    """Adiciona um novo vinho à base de dados
    Retorna uma representação dos vinhos e tipos associados.

    """
    # Instanciando classes
    preprocessador = PreProcessador()
    pipeline = Pipeline()

    # Recuperando os dados do formulário
    alcohol = form.alcohol
    malic_acid = form.malic_acid
    ash = form.ash
    alcalinity_of_ash = form.alcalinity_of_ash
    magnesium = form.magnesium
    flavanoids = form.flavanoids
    non_flavanoid_phenols = form.non_flavanoid_phenols
    proanthocyanins = form.proanthocyanins
    color_intensity = form.color_intensity
    hue = form.hue
    od280_od315 = form.od280_od315
    proline = form.proline

    # Preparando os dados para o modelo
    X_input = preprocessador.preparar_form(form)
    # Carregando modelo
    model_path = str(MACHINE_LEARNING_DIR / "pipelines" / "svc_wine_pipeline.pkl")
    modelo = pipeline.carrega_pipeline(model_path)
    # Realizando a predição
    outcome = int(modelo.predict(X_input)[0])

    wine = Wine(
        alcohol=alcohol,
        malic_acid=malic_acid,
        ash=ash,
        alcalinity_of_ash=alcalinity_of_ash,
        magnesium=magnesium,
        total_phenols=form.total_phenols,
        flavanoids=flavanoids,
        non_flavanoid_phenols=non_flavanoid_phenols,
        proanthocyanins=proanthocyanins,
        color_intensity=color_intensity,
        hue=hue,
        od280_od315=od280_od315,
        proline=proline,
        outcome=outcome,
    )
    logger.debug(f"Adicionando vinho de id: '{wine.id}'")

    try:
        # Criando conexão com a base
        session = Session()

        # Checando se vinho já existe na base
        
        if session.query(Wine).filter(
            Wine.alcohol == wine.alcohol,
            Wine.malic_acid == wine.malic_acid,
            Wine.ash == wine.ash,
            Wine.alcalinity_of_ash == wine.alcalinity_of_ash,
            Wine.magnesium == wine.magnesium,
            Wine.total_phenols == wine.total_phenols,
            Wine.flavanoids == wine.flavanoids,
            Wine.non_flavanoid_phenols == wine.non_flavanoid_phenols,
            Wine.proanthocyanins == wine.proanthocyanins,
            Wine.color_intensity == wine.color_intensity,
            Wine.hue == wine.hue,
            Wine.od280_od315 == wine.od280_od315,
            Wine.proline == wine.proline,
        ).first():
            error_msg = "Vinho já existente na base :/"
            logger.warning(
                f"Erro ao adicionar vinho, {error_msg}"
            )
            return {"message": error_msg}, 409

        # Adicionando vinho
        session.add(wine)
        # Efetivando o comando de adição
        session.commit()
        # Concluindo a transação
        logger.debug(f"Adicionado vinho de id: '{wine.id}'")
        return apresenta_wine(wine), 200

    # Caso ocorra algum erro na adição
    except Exception as e:
        error_msg = "Não foi possível salvar novo item :/"
        logger.warning(
            f"Erro ao adicionar vinho, {error_msg}"
        )
        return {"message": error_msg}, 400


# Métodos baseados em id
# Rota de busca de vinho por id
@app.get(
    "/wine",
    tags=[wine_tag],
    responses={"200": WineViewSchema, "404": ErrorSchema},
)
def get_wine(query: WineBuscaSchema):
    """Faz a busca por um vinho cadastrado na base a partir do id

    Args:
        id (int): id do vinho

    Returns:
        dict: representação do vinho e tipo associado
    """

    wine_id = query.id
    logger.debug(f"Coletando dados sobre vinho #{wine_id}")
    # criando conexão com a base
    session = Session()
    # fazendo a busca
    wine = (
        session.query(Wine).filter(Wine.id == wine_id).first()
    )

    if not wine:
        # se o vinho não foi encontrado
        error_msg = f"Vinho {wine_id} não encontrado na base :/"
        logger.warning(
            f"Erro ao buscar vinho '{wine_id}', {error_msg}"
        )
        return {"message": error_msg}, 404
    else:
        logger.debug(f"Vinho encontrado: '{wine.id}'")
        # retorna a representação do vinho
        return apresenta_wine(wine), 200


# Rota de remoção de vinho por id
@app.delete(
    "/wine",
    tags=[wine_tag],
    responses={"200": WineViewSchema, "404": ErrorSchema},
)
def delete_wine(query: WineBuscaSchema):
    """Remove um vinho cadastrado na base a partir do id

    Args:
        id (int): id do vinho

    Returns:
        msg: Mensagem de sucesso ou erro
    """

    wine_id = query.id
    logger.debug(f"Deletando dados sobre vinho '{wine_id}'")

    # Criando conexão com a base
    session = Session()

    # Buscando vinho
    wine = (
        session.query(Wine).filter(Wine.id == wine_id).first()
    )

    if not wine:
        error_msg = "Vinho não encontrado na base :/"
        logger.warning(
            f"Erro ao deletar vinho '{wine_id}', {error_msg}"
        )
        return {"message": error_msg}, 404
    else:
        session.delete(wine)
        session.commit()
        logger.debug(f"Deletado vinho #{wine_id}")
        return {
            "message": f"Vinho {wine_id} removido com sucesso!"
        }, 200


if __name__ == "__main__":
    app.run(debug=True)
