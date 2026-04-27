console.log("JS carregado");

// DADOS
const dadosBackend = JSON.parse(document.getElementById("dados-backend").textContent)

// CAIXA DE SELEÇÃO
const selectFormas = document.getElementById("formas");

// VIDA
const vidaAtualSpan = document.getElementById("vida-atual");
const vidaMaxSpan = document.getElementById("vida-max");
const barra = document.getElementById("vida-barra");

// BOTÕES
const botaoReset = document.getElementById("resetar-vida");
const botaoDano = document.getElementById("dano");
const botaoCura = document.getElementById("cura");

// VARIÁVEIS
let vidaAtual = 0
let vidaPercentual = dadosBackend.personagem.vida_percentual;

// ---------------- FUNÇÕES ---------------- 

function obterVidaMax() {

    return Number(selectFormas.options[selectFormas.selectedIndex].dataset.vida);

}

// ---------------- ATUALIZAR TELA ----------------

function atualizarTela() {

    if (!selectFormas.value) {

        selectFormas.value = "Base";

    }

    const vidaMax = obterVidaMax()

    if (vidaPercentual < 0) {vidaPercentual = 0}
    if (vidaPercentual > 1) {vidaPercentual = 1}

    vidaAtual = Math.round(vidaPercentual * vidaMax);

    vidaAtualSpan.textContent = vidaAtual;
    vidaMaxSpan.textContent = vidaMax;

    //Controle da Barra de Vida
    porcentagemBarra = vidaPercentual * 100;
    barra.style.width = porcentagemBarra + "%";

    if (porcentagemBarra >= 51) {barra.style.backgroundColor = "var(--vida-alta)"}
    else if (porcentagemBarra >= 21) {barra.style.backgroundColor = "var(--vida-media)"}
    else {barra.style.backgroundColor = "var(--vida-baixa)"}

}

// ---------------- SALVANDO ----------------

function salvar() {

    fetch("/salvar", {

        method: "POST",
        headers: {

            "Content-Type": "application/json"

        },
        body: JSON.stringify({

            forma: selectFormas.value,
            vida_percentual: vidaPercentual

            })

    })

}

// ---------------- EVENTOS FORMAS ----------------

selectFormas.addEventListener("change", () => {

    atualizarTela();
    salvar();

});

// ---------------- BOTÕES ---------------- 

botaoDano.addEventListener("click", () => {

    const vidaMax = obterVidaMax()

    vidaPercentual -= (1 / vidaMax);

    atualizarTela();
    salvar();

});

botaoCura.addEventListener("click", () => {

    const vidaMax = obterVidaMax()

    vidaPercentual += (1 / vidaMax);

    atualizarTela();
    salvar();

});

botaoReset.addEventListener("click", () => {

    vidaPercentual = 1;

    atualizarTela();
    salvar();

});

atualizarTela();