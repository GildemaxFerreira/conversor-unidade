// Seleciona os elementos do HTML
const inputValue = document.getElementById('input-value');
const fromUnit = document.getElementById('from-unit');
const toUnit = document.getElementById('to-unit');
const convertBtn = document.getElementById('convert-btn');
const resultText = document.getElementById('result-text');

// Função principal de conversão
function convert() {
    const value = parseFloat(inputValue.value);
    const from = fromUnit.value;
    const to = toUnit.value;
    let result = 0;

    // Verifica se o valor de entrada é um número válido
    if (isNaN(value)) {
        resultText.textContent = "Por favor, insira um valor válido.";
        return;
    }

    // Lógica de conversão
    // A chave de conversão combina a unidade de origem e a de destino
    const conversionKey = `${from}-${to}`;

    switch (conversionKey) {
        // Temperatura
        case 'celsius-fahrenheit':
            result = (value * 9/5) + 32;
            break;
        case 'fahrenheit-celsius':
            result = (value - 32) * 5/9;
            break;
        // Distância
        case 'km-miles':
            result = value * 0.621371;
            break;
        case 'miles-km':
            result = value / 0.621371;
            break;
        // Peso
        case 'kg-pounds':
            result = value * 2.20462;
            break;
        case 'pounds-kg':
            result = value / 2.20462;
            break;
        // Caso as unidades sejam iguais
        default:
            if (from === to) {
                result = value;
            } else {
                resultText.textContent = "Conversão não suportada.";
                return;
            }
    }

    // Exibe o resultado formatado com 2 casas decimais
    resultText.textContent = `${value} ${from} = ${result.toFixed(2)} ${to}`;
}

// Adiciona o evento de clique ao botão
convertBtn.addEventListener('click', convert);