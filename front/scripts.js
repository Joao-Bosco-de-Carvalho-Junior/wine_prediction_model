// Script para gerenciar a interface de vinhos e comunicação com a API

//Caminho comum da API
const API_BASE_URL = 'http://127.0.0.1:5000';


// Campos do modelo/schema de vinho
const WINE_FIELDS = [
  'alcohol',
  'malic_acid',
  'ash',
  'alcalinity_of_ash',
  'magnesium',
  'total_phenols',
  'flavanoids',
  'non_flavanoid_phenols',
  'proanthocyanins',
  'color_intensity',
  'hue',
  'od280_od315',
  'proline',
];

// IDs dos campos do formulário de novo vinho
const FORM_IDS = {
  alcohol: 'newAlcohol',
  malic_acid: 'newMalic',
  ash: 'newAsh',
  alcalinity_of_ash: 'newAlcalinity',
  magnesium: 'newMagnesium',
  total_phenols: 'newTotalPhenols',
  flavanoids: 'newFlavanoids',
  non_flavanoid_phenols: 'newNonFlavanoidPhenols',
  proanthocyanins: 'newProanthocyanins',
  color_intensity: 'newColorIntensity',
  hue: 'newHue',
  od280_od315: 'newOd280Od315',
  proline: 'newProline',
};


// Função auxiliar para realizar requisições HTTP e tratar erros
const getJson = async (url, options) => {
  const response = await fetch(url, options);
  const data = await response.json().catch(() => ({}));

  if (!response.ok) {
    const error = new Error(data.message || 'Erro na comunicação com a API');
    error.status = response.status;
    throw error;
  }

  return data;
};

// Limpa a tabela de vinhos
const clearTable = () => {
  const table = document.getElementById('myTable');
  while (table.rows.length > 1) {
    table.deleteRow(1);
  }
};

// Obtém a lista de vinhos do servidor
const getList = async () => {
  try {
    const data = await getJson(`${API_BASE_URL}/wines`);
    clearTable();
    data.wines.forEach(insertWine);
  } catch (error) {
    console.error('Erro ao listar vinhos:', error);
    alert(`Não foi possível carregar os vinhos. ${error.message}`);
  }
};

// Atualiza a lista de vinhos
const refreshList = async () => {
  await getList();
};

// Envia um novo vinho para o servidor
const postItem = async (wine) => {
  const formData = new FormData();
  WINE_FIELDS.forEach((field) => formData.append(field, wine[field]));

  return getJson(`${API_BASE_URL}/wine`, {
    method: 'POST',
    body: formData,
  });
};

// Remove um vinho do servidor
const deleteItem = async (wineId) => {
  await getJson(`${API_BASE_URL}/wine?id=${encodeURIComponent(wineId)}`, {
    method: 'DELETE',
  });
};

// Formata o resultado da predição do modelo
const formatOutcome = (outcome) => `Tipo ${outcome}`;


// Insere o botão de deletar em uma célula da tabela
const insertDeleteButton = (parent, wineId) => {
  const span = document.createElement('span');
  span.className = 'close';
  span.textContent = '\u00D7';
  span.title = 'Remover vinho';

  span.addEventListener('click', async () => {
    if (!confirm('Você tem certeza que deseja remover este vinho?')) return;

    try {
      await deleteItem(wineId);
      parent.parentElement.remove();
      alert('Vinho removido!');
    } catch (error) {
      console.error('Erro ao remover vinho:', error);
      alert(`Não foi possível remover o vinho. ${error.message}`);
    }
  });

  parent.appendChild(span);
};

// Insere um vinho na tabela
const insertWine = (wine) => {
  const table = document.getElementById('myTable');
  const row = table.insertRow();
  row.dataset.wineId = wine.id;

  WINE_FIELDS.forEach((field) => {
    const cell = row.insertCell();
    cell.textContent = wine[field];
  });

  const outcomeCell = row.insertCell();
  outcomeCell.textContent = formatOutcome(wine.outcome);
  outcomeCell.className = `wine-type-${wine.outcome}`;

  const deleteCell = row.insertCell();
  insertDeleteButton(deleteCell, wine.id);
};


// Lê os valores do formulário de novo vinho
const readWineForm = () => {
  const wine = {};

  for (const [field, elementId] of Object.entries(FORM_IDS)) {
    const rawValue = document.getElementById(elementId).value.trim();

    if (rawValue === '') {
      throw new Error('Preencha todos os campos antes de realizar a predição.');
    }

    const value = Number(rawValue);
    if (!Number.isFinite(value)) {
      throw new Error(`O campo ${field} precisa ser um número válido.`);
    }

    wine[field] = value;
  }

  return wine;
};

// Limpa os campos do formulário de novo vinho
const clearWineForm = () => {
  Object.values(FORM_IDS).forEach((elementId) => {
    document.getElementById(elementId).value = '';
  });
};

// Adiciona um novo vinho
const newItem = async (event) => {
  if (event) event.preventDefault();

  try {
    const wine = readWineForm();
    const result = await postItem(wine);

    clearWineForm();
    await refreshList();
    alert(`Vinho adicionado com sucesso!\nPredição: ${formatOutcome(result.outcome)}`);

    document.querySelector('.items').scrollIntoView({
      behavior: 'smooth',
      block: 'center',
    });
  } catch (error) {
    console.error('Erro ao adicionar vinho:', error);

    if (error.status === 409) {
      alert(error.message);
    } else {
      alert(error.message);
    }
  }
};

document.addEventListener('DOMContentLoaded', () => {
  getList();

  const button = document.querySelector('.addBtn');
  if (button) {
    button.addEventListener('click', newItem);
  }
});