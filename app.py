import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Snake Arena Hex - Mobile e PC", page_icon="🐍", layout="centered")

ARQUIVO_ARMAZENAMENTO = Path("recorde_cobrinha.json")

CORES_COBRINHA = {
    "Arco-Íris": {"cabeca": "#f472b6", "corpo": "#38bdf8", "brilho": "#a855f7", "arcoiris": True},
    "Roxo Real": {"cabeca": "#c084fc", "corpo": "#7e22ce", "brilho": "#a855f7", "arcoiris": False},
    "Verde Esmeralda": {"cabeca": "#4ade80", "corpo": "#15803d", "brilho": "#22c55e", "arcoiris": False},
    "Laranja Brasa": {"cabeca": "#fb923c", "corpo": "#c2410c", "brilho": "#f97316", "arcoiris": False},
    "Azul Cobalto": {"cabeca": "#60a5fa", "corpo": "#1d4ed8", "brilho": "#38bdf8", "arcoiris": False},
    "Dourado Solar": {"cabeca": "#fde047", "corpo": "#ca8a04", "brilho": "#facc15", "arcoiris": False},
}


def carregar_armazenamento() -> dict:
    """Armazenamento -> Memória: carrega recorde, última pontuação e preferências."""
    padrao = {
        "recorde": 0,
        "ultima_pontuacao": 0,
        "cor": "Arco-Íris",
        "acessorios": ["oculos", "coroa"],
    }
    if not ARQUIVO_ARMAZENAMENTO.exists():
        return padrao
    try:
        dados = json.loads(ARQUIVO_ARMAZENAMENTO.read_text(encoding="utf-8"))
        cor_salva = dados.get("cor", padrao["cor"])
        if cor_salva not in CORES_COBRINHA:
            cor_salva = padrao["cor"]
        acessorios_salvos = dados.get("acessorios", padrao["acessorios"])
        if not isinstance(acessorios_salvos, list):
            acessorios_salvos = padrao["acessorios"]
        return {
            "recorde": int(dados.get("recorde", 0)),
            "ultima_pontuacao": int(dados.get("ultima_pontuacao", 0)),
            "cor": cor_salva,
            "acessorios": acessorios_salvos,
        }
    except (json.JSONDecodeError, OSError, ValueError):
        return padrao


def salvar_armazenamento(dados: dict) -> None:
    """Memória -> Armazenamento: grava dados persistentes em disco."""
    ARQUIVO_ARMAZENAMENTO.write_text(
        json.dumps(dados, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


if "storage" not in st.session_state:
    st.session_state.storage = carregar_armazenamento()

if "cor_selecionada" not in st.session_state:
    st.session_state.cor_selecionada = st.session_state.storage["cor"]

if "acessorios_selecionados" not in st.session_state:
    st.session_state.acessorios_selecionados = list(st.session_state.storage["acessorios"])

if "na_tela_inicial" not in st.session_state:
    st.session_state.na_tela_inicial = True

if "partida_id" not in st.session_state:
    st.session_state.partida_id = 0

if "placar_atual" not in st.session_state:
    st.session_state.placar_atual = 0


def salvar_preferencias() -> None:
    st.session_state.storage["cor"] = st.session_state.cor_selecionada
    st.session_state.storage["acessorios"] = list(st.session_state.acessorios_selecionados)
    salvar_armazenamento(st.session_state.storage)


st.title("🐍 Snake Arena Hex")

topo1, topo2 = st.columns(2)
with topo1:
    st.metric("Placar atual", st.session_state.placar_atual)
with topo2:
    st.metric("Recorde", st.session_state.storage["recorde"])

if st.session_state.na_tela_inicial:
    st.subheader("Tela Inicial — Personalize sua cobra")

    cor_escolhida = st.selectbox(
        "Cor da cobrinha",
        options=list(CORES_COBRINHA.keys()),
        index=list(CORES_COBRINHA.keys()).index(st.session_state.cor_selecionada),
    )
    st.session_state.cor_selecionada = cor_escolhida

    st.write("Acessórios da cobrinha (combine quantos quiser):")
    acessorios_atuais = set(st.session_state.acessorios_selecionados)

    r1c1, r1c2, r1c3, r1c4 = st.columns(4)
    with r1c1:
        tem_oculos = st.checkbox("🕶️ Óculos", value="oculos" in acessorios_atuais)
    with r1c2:
        tem_coroa = st.checkbox("👑 Coroa", value="coroa" in acessorios_atuais)
    with r1c3:
        tem_faixa = st.checkbox("🎀 Faixa", value="faixa" in acessorios_atuais)
    with r1c4:
        tem_rastro = st.checkbox("✨ Rastro", value="rastro" in acessorios_atuais)

    r2c1, r2c2, r2c3, r2c4 = st.columns(4)
    with r2c1:
        tem_chapeu = st.checkbox("🎩 Cartola", value="chapeu" in acessorios_atuais)
    with r2c2:
        tem_bigode = st.checkbox("🥸 Bigode", value="bigode" in acessorios_atuais)
    with r2c3:
        tem_asas = st.checkbox("🪽 Asas", value="asas" in acessorios_atuais)
    with r2c4:
        tem_antenas = st.checkbox("📡 Antenas", value="antenas" in acessorios_atuais)

    nova_lista_acessorios = []
    if tem_oculos:
        nova_lista_acessorios.append("oculos")
    if tem_coroa:
        nova_lista_acessorios.append("coroa")
    if tem_faixa:
        nova_lista_acessorios.append("faixa")
    if tem_rastro:
        nova_lista_acessorios.append("rastro")
    if tem_chapeu:
        nova_lista_acessorios.append("chapeu")
    if tem_bigode:
        nova_lista_acessorios.append("bigode")
    if tem_asas:
        nova_lista_acessorios.append("asas")
    if tem_antenas:
        nova_lista_acessorios.append("antenas")
    st.session_state.acessorios_selecionados = nova_lista_acessorios

    st.caption(
        "PC: Mouse ou Setas/WASD = mover | Clique esq. = TURBO | 1, 2, 3 = poderes. "
        "Celular: Toque/joystick = mover | Botão TURBO no canto | Botões 1, 2, 3 no canto = poderes."
    )

    if st.button("Iniciar jogo", type="primary", use_container_width=True):
        salvar_preferencias()
        st.session_state.placar_atual = 0
        st.session_state.partida_id += 1
        st.session_state.na_tela_inicial = False
        st.rerun()

else:
    paleta = CORES_COBRINHA[st.session_state.cor_selecionada]
    acessorios_json = json.dumps(st.session_state.acessorios_selecionados)
    arcoiris_js = "true" if paleta["arcoiris"] else "false"

    template_html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
  body {
    display: flex;
    flex-direction: column;
    align-items: center;
    background: transparent;
    font-family: system-ui, -apple-system, sans-serif;
    color: #f8fafc;
    user-select: none;
  }
  .hud {
    width: 100%;
    max-width: 640px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 6px;
    align-items: center;
    padding: 7px 12px;
    margin-bottom: 6px;
    border-radius: 10px;
    background: #18181b;
    border: 1px solid #27272a;
    font-size: 12px;
  }
  .turbo-on {
    color: #facc15;
    font-weight: 700;
  }
  .barra-poderes {
    width: 100%;
    max-width: 640px;
    display: flex;
    justify-content: center;
    gap: 8px;
    margin-bottom: 6px;
    padding: 6px 8px;
    border-radius: 10px;
    background: #141418;
    border: 1px solid #27272a;
  }
  .slot-poder {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 2px;
    flex: 1;
    max-width: 150px;
  }
  .tecla-acima {
    font-size: 11px;
    font-weight: 700;
    color: #facc15;
    background: #27272a;
    padding: 1px 8px;
    border-radius: 5px;
    border: 1px solid #3f3f46;
  }
  .btn-poder {
    width: 100%;
    padding: 6px 6px;
    border-radius: 8px;
    border: 1px solid #3f3f46;
    background: #27272a;
    color: #f8fafc;
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
    touch-action: manipulation;
  }
  .btn-poder.ativo {
    border-color: #38bdf8;
    background: #0c4a6e;
    color: #e0f2fe;
  }
  .btn-poder:disabled {
    opacity: 0.45;
    cursor: not-allowed;
  }
  .aviso-bau {
    width: 100%;
    max-width: 640px;
    min-height: 24px;
    margin-bottom: 6px;
    padding: 4px 10px;
    border-radius: 8px;
    background: rgba(24, 24, 27, 0.85);
    border: 1px solid rgba(250, 204, 21, 0.25);
    color: #fde047;
    font-size: 11px;
    text-align: center;
  }
  .wrapper {
    position: relative;
    width: 100%;
    max-width: 640px;
    aspect-ratio: 1 / 1;
  }
  canvas {
    width: 100%;
    height: 100%;
    display: block;
    border-radius: 12px;
    background: #111216;
    border: 2px solid #27272a;
    cursor: crosshair;
    touch-action: none;
  }
  /* Canto inferior esquerdo: poderes no celular */
  .controles-celular-esq {
    position: absolute;
    left: 10px;
    bottom: 10px;
    display: flex;
    flex-direction: column;
    gap: 7px;
    z-index: 5;
  }
  .btn-mobile {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-width: 54px;
    padding: 5px 6px;
    border-radius: 10px;
    border: 1px solid rgba(250, 204, 21, 0.55);
    background: rgba(15, 16, 22, 0.86);
    color: #f8fafc;
    font-size: 11px;
    font-weight: 700;
    cursor: pointer;
    touch-action: manipulation;
  }
  .btn-mobile .num-mobile {
    font-size: 10px;
    color: #facc15;
  }
  .btn-mobile.ativo {
    border-color: #38bdf8;
    background: rgba(12, 74, 110, 0.92);
  }
  .btn-mobile:disabled {
    opacity: 0.38;
  }

  /* Canto inferior direito: turbo e joystick virtual para celular */
  .controles-celular-dir {
    position: absolute;
    right: 10px;
    bottom: 10px;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    z-index: 5;
  }
  .btn-turbo-mobile {
    padding: 6px 10px;
    border-radius: 10px;
    border: 1px solid rgba(250, 204, 21, 0.7);
    background: rgba(15, 16, 22, 0.88);
    color: #fde047;
    font-size: 11px;
    font-weight: 800;
    cursor: pointer;
    touch-action: none;
  }
  .btn-turbo-mobile.ativo {
    background: #ca8a04;
    color: #09090b;
  }
  .joystick-base {
    position: relative;
    width: 78px;
    height: 78px;
    border-radius: 50%;
    background: rgba(15, 16, 22, 0.72);
    border: 1.5px solid rgba(161, 161, 170, 0.45);
    touch-action: none;
  }
  .joystick-knob {
    position: absolute;
    left: 50%;
    top: 50%;
    width: 30px;
    height: 30px;
    margin-left: -15px;
    margin-top: -15px;
    border-radius: 50%;
    background: rgba(248, 250, 252, 0.82);
    border: 1.5px solid #09090b;
    pointer-events: none;
  }
  .dica {
    margin-top: 8px;
    font-size: 11px;
    color: #a1a1aa;
    text-align: center;
  }
  @media (max-width: 480px) {
    .btn-poder {
      font-size: 10px;
      padding: 5px 4px;
    }
    .joystick-base {
      width: 68px;
      height: 68px;
    }
    .joystick-knob {
      width: 26px;
      height: 26px;
      margin-left: -13px;
      margin-top: -13px;
    }
  }
</style>
</head>
<body>
  <div class="hud">
    <span>Placar: <strong id="hud-placar">0</strong></span>
    <span>Tamanho: <strong id="hud-tam">14</strong></span>
    <span>Turbo: <strong id="hud-turbo">OFF</strong></span>
    <span>Baús: <strong id="hud-baus">10</strong></span>
  </div>

  <div class="barra-poderes" aria-label="Poderes">
    <div class="slot-poder">
      <span class="tecla-acima">1</span>
      <button class="btn-poder" id="btn-p1" type="button">🧲 Ímã (0)</button>
    </div>
    <div class="slot-poder">
      <span class="tecla-acima">2</span>
      <button class="btn-poder" id="btn-p2" type="button">🔭 Luneta (0)</button>
    </div>
    <div class="slot-poder">
      <span class="tecla-acima">3</span>
      <button class="btn-poder" id="btn-p3" type="button">🛡️ Invenc. (0)</button>
    </div>
  </div>

  <div class="aviso-bau" id="aviso-bau">Abra baús (📦) para ganhar bolinhas ou guardar poderes (1, 2 ou 3)!</div>

  <div class="wrapper">
    <canvas id="campo" width="640" height="640"></canvas>

    <div class="controles-celular-esq" aria-label="Poderes no celular">
      <button class="btn-mobile" id="mob-p1" type="button">
        <span class="num-mobile">1</span>
        <span>🧲</span>
      </button>
      <button class="btn-mobile" id="mob-p2" type="button">
        <span class="num-mobile">2</span>
        <span>🔭</span>
      </button>
      <button class="btn-mobile" id="mob-p3" type="button">
        <span class="num-mobile">3</span>
        <span>🛡️</span>
      </button>
    </div>

    <div class="controles-celular-dir" aria-label="Controles de movimento e turbo no celular">
      <button class="btn-turbo-mobile" id="mob-turbo" type="button">⚡ TURBO</button>
      <div class="joystick-base" id="joystick-base">
        <div class="joystick-knob" id="joystick-knob"></div>
      </div>
    </div>
  </div>
  <div class="dica">PC: teclas 1, 2 e 3 ativam poderes | Celular: botões no canto, joystick e TURBO</div>

<script>
(() => {
  // Partida __PARTIDA_ID__
  const canvas = document.getElementById("campo");
  const ctx = canvas.getContext("2d");
  const hudPlacar = document.getElementById("hud-placar");
  const hudTam = document.getElementById("hud-tam");
  const hudTurbo = document.getElementById("hud-turbo");
  const hudBaus = document.getElementById("hud-baus");
  const avisoBau = document.getElementById("aviso-bau");

  const btnP1 = document.getElementById("btn-p1");
  const btnP2 = document.getElementById("btn-p2");
  const btnP3 = document.getElementById("btn-p3");
  const mobP1 = document.getElementById("mob-p1");
  const mobP2 = document.getElementById("mob-p2");
  const mobP3 = document.getElementById("mob-p3");
  const mobTurbo = document.getElementById("mob-turbo");
  const joystickBase = document.getElementById("joystick-base");
  const joystickKnob = document.getElementById("joystick-knob");

  const COR_CABECA = "__COR_CABECA__";
  const COR_CORPO = "__COR_CORPO__";
  const COR_BRILHO = "__COR_BRILHO__";
  const ARCO_IRIS = __ARCO_IRIS__;
  const ACESSORIOS = new Set(__ACESSORIOS__);

  const PALETA_ARCO_IRIS = ["#f43f5e", "#fb923c", "#facc15", "#4ade80", "#38bdf8", "#a855f7"];
  const CORES_FRUTAS = ["#ff5555", "#ffd166", "#06d6a0", "#4cc9f0", "#f72585", "#c77dff", "#80ed99"];
  const ESTILOS_BOTS = [
    { base: "#f97316", destaque: "#fde047", brilho: "#fb923c", arcoiris: false },
    { base: "#9333ea", destaque: "#d8b4fe", brilho: "#a855f7", arcoiris: false },
    { base: "#3b82f6", destaque: "#93c5fd", brilho: "#60a5fa", arcoiris: false },
    { base: "#10b981", destaque: "#a7f3d0", brilho: "#34d399", arcoiris: false },
    { base: "#e11d48", destaque: "#fda4af", brilho: "#fb7185", arcoiris: false },
    { base: "#ec4899", destaque: "#fef08a", brilho: "#f472b6", arcoiris: true }
  ];

  const MUNDO_LARGURA = 2400;
  const MUNDO_ALTURA = 2400;
  const RAIO_NO = 9.5;
  const VELOCIDADE_INICIAL = 1.75;
  const VELOCIDADE_MAXIMA = 4.6;
  const INCREMENTO_VEL = 0.08;
  const MULTIPLICADOR_TURBO = 1.85;
  const COMPRIMENTO_MINIMO_TURBO = 10;
  const PASSO_NO = 6.2;
  const QTD_BOTS = 12;
  const QTD_ORBES = 190;
  const QTD_BAUS = 10;
  const DURACAO_PODER_MS = 9000;

  let jogador = null;
  let bots = [];
  let orbes = [];
  let baus = [];
  let rastro = [];
  let camera = { x: MUNDO_LARGURA / 2, y: MUNDO_ALTURA / 2 };
  let mouseTela = null;
  let controleAtivo = "mouse";
  let turboAtivo = false;
  let turboAlternadoMobile = false;
  let framesTurbo = 0;
  let placar = 0;
  let encerrado = false;
  let animId = null;

  let estoquePoderes = {
    ima: 1,
    luneta: 1,
    indestrutivel: 1
  };
  let poderesAte = {
    ima: 0,
    luneta: 0,
    indestrutivel: 0
  };

  function corSegmento(indice, arcoiris, corPadrao, corDestaque) {
    if (arcoiris) {
      const idx = Math.floor(indice / 3) % PALETA_ARCO_IRIS.length;
      return PALETA_ARCO_IRIS[idx];
    }
    return indice % 6 === 0 ? corDestaque : corPadrao;
  }

  function deltaWrapped(a, b, tamanho) {
    let d = a - b;
    if (d > tamanho / 2) d -= tamanho;
    if (d < -tamanho / 2) d += tamanho;
    return d;
  }

  function distWrapped(x1, y1, x2, y2) {
    const dx = deltaWrapped(x1, x2, MUNDO_LARGURA);
    const dy = deltaWrapped(y1, y2, MUNDO_ALTURA);
    return Math.hypot(dx, dy);
  }

  function envolverMundo(ponto) {
    if (ponto.x < 0) ponto.x += MUNDO_LARGURA;
    if (ponto.x >= MUNDO_LARGURA) ponto.x -= MUNDO_LARGURA;
    if (ponto.y < 0) ponto.y += MUNDO_ALTURA;
    if (ponto.y >= MUNDO_ALTURA) ponto.y -= MUNDO_ALTURA;
  }

  function criarOrbe(x, y, corIdxAnterior = -1, raioCustom = null) {
    let corIdx = Math.floor(Math.random() * CORES_FRUTAS.length);
    if (CORES_FRUTAS.length > 1 && corIdx === corIdxAnterior) {
      corIdx = (corIdx + 1) % CORES_FRUTAS.length;
    }
    return {
      x: x !== undefined ? x : Math.random() * MUNDO_LARGURA,
      y: y !== undefined ? y : Math.random() * MUNDO_ALTURA,
      cor: CORES_FRUTAS[corIdx],
      corIdx,
      raio: raioCustom !== null ? raioCustom : (5.5 + Math.random() * 2.5),
      fase: Math.random() * Math.PI * 2
    };
  }

  function criarBau() {
    return {
      x: Math.random() * MUNDO_LARGURA,
      y: Math.random() * MUNDO_ALTURA,
      raio: 15,
      pulso: Math.random() * Math.PI * 2
    };
  }

  function criarCobra(x, y, angulo, tamanhoInicial, velocidade, config) {
    const nos = [];
    for (let i = 0; i < tamanhoInicial; i++) {
      const p = {
        x: x - Math.cos(angulo) * i * PASSO_NO,
        y: y - Math.sin(angulo) * i * PASSO_NO
      };
      envolverMundo(p);
      nos.push(p);
    }
    return {
      nos,
      angulo,
      anguloAlvo: angulo,
      velocidade,
      comprimentoAlvo: tamanhoInicial,
      ...config
    };
  }

  function criarBot(idx) {
    const estilo = ESTILOS_BOTS[idx % ESTILOS_BOTS.length];
    let x = Math.random() * MUNDO_LARGURA;
    let y = Math.random() * MUNDO_ALTURA;
    if (jogador && jogador.nos.length > 0) {
      const cab = jogador.nos[0];
      if (distWrapped(x, y, cab.x, cab.y) < 260) {
        x = (cab.x + 500) % MUNDO_LARGURA;
        y = (cab.y + 500) % MUNDO_ALTURA;
      }
    }
    const ang = Math.random() * Math.PI * 2;
    const tam = 14 + (idx % 6) * 5;
    const vel = 1.45 + (idx % 4) * 0.14;
    return criarCobra(x, y, ang, tam, vel, estilo);
  }

  function ativarPoder(slotNumero, agoraMs = performance.now()) {
    if (encerrado) return;
    let chave = null;
    let nomeBonito = "";
    if (slotNumero === 1) {
      chave = "ima";
      nomeBonito = "🧲 Ímã";
    } else if (slotNumero === 2) {
      chave = "luneta";
      nomeBonito = "🔭 Luneta";
    } else if (slotNumero === 3) {
      chave = "indestrutivel";
      nomeBonito = "🛡️ Indestrutível";
    }
    if (!chave) return;

    if (estoquePoderes[chave] <= 0) {
      avisoBau.textContent = `Sem carga de ${nomeBonito}. Abra baús (📦) para ganhar mais!`;
      return;
    }

    estoquePoderes[chave] -= 1;
    poderesAte[chave] = Math.max(poderesAte[chave], agoraMs) + DURACAO_PODER_MS;
    avisoBau.textContent = `${nomeBonito} ativado (tecla ${slotNumero})!`;
    atualizarHud(agoraMs);
  }

  function atualizarBotoesPoder(agoraMs) {
    const segIma = poderesAte.ima > agoraMs ? ` ${((poderesAte.ima - agoraMs) / 1000).toFixed(0)}s` : "";
    const segLun = poderesAte.luneta > agoraMs ? ` ${((poderesAte.luneta - agoraMs) / 1000).toFixed(0)}s` : "";
    const segInv = poderesAte.indestrutivel > agoraMs ? ` ${((poderesAte.indestrutivel - agoraMs) / 1000).toFixed(0)}s` : "";

    btnP1.textContent = `🧲 Ímã (${estoquePoderes.ima})${segIma}`;
    btnP2.textContent = `🔭 Luneta (${estoquePoderes.luneta})${segLun}`;
    btnP3.textContent = `🛡️ Invenc. (${estoquePoderes.indestrutivel})${segInv}`;

    btnP1.disabled = estoquePoderes.ima <= 0;
    btnP2.disabled = estoquePoderes.luneta <= 0;
    btnP3.disabled = estoquePoderes.indestrutivel <= 0;

    btnP1.className = poderesAte.ima > agoraMs ? "btn-poder ativo" : "btn-poder";
    btnP2.className = poderesAte.luneta > agoraMs ? "btn-poder ativo" : "btn-poder";
    btnP3.className = poderesAte.indestrutivel > agoraMs ? "btn-poder ativo" : "btn-poder";

    mobP1.disabled = estoquePoderes.ima <= 0;
    mobP2.disabled = estoquePoderes.luneta <= 0;
    mobP3.disabled = estoquePoderes.indestrutivel <= 0;

    mobP1.className = poderesAte.ima > agoraMs ? "btn-mobile ativo" : "btn-mobile";
    mobP2.className = poderesAte.luneta > agoraMs ? "btn-mobile ativo" : "btn-mobile";
    mobP3.className = poderesAte.indestrutivel > agoraMs ? "btn-mobile ativo" : "btn-mobile";

    const turboLigado = turboAtivo || turboAlternadoMobile;
    mobTurbo.className = turboLigado ? "btn-turbo-mobile ativo" : "btn-turbo-mobile";
  }

  function atualizarHud(agoraMs = performance.now()) {
    const turboLigado = turboAtivo || turboAlternadoMobile;
    const podeTurbo = turboLigado && jogador.comprimentoAlvo > COMPRIMENTO_MINIMO_TURBO;
    hudPlacar.textContent = String(placar);
    hudTam.textContent = String(jogador.nos.length);
    hudTurbo.textContent = podeTurbo ? "ON" : "OFF";
    hudTurbo.className = podeTurbo ? "turbo-on" : "";
    hudBaus.textContent = String(baus.length);
    atualizarBotoesPoder(agoraMs);
  }

  function abrirBau(bau, agoraMs) {
    const cab = jogador.nos[0];
    const opcoes = ["bolinhas", "ima", "luneta", "indestrutivel"];
    const sorteado = opcoes[Math.floor(Math.random() * opcoes.length)];

    if (sorteado === "bolinhas") {
      const qtdExtras = 14;
      for (let k = 0; k < qtdExtras; k++) {
        const ang = (Math.PI * 2 * k) / qtdExtras;
        const dist = 18 + (k % 3) * 14;
        const ox = (cab.x + Math.cos(ang) * dist + MUNDO_LARGURA) % MUNDO_LARGURA;
        const oy = (cab.y + Math.sin(ang) * dist + MUNDO_ALTURA) % MUNDO_ALTURA;
        orbes.push(criarOrbe(ox, oy, k % CORES_FRUTAS.length, 7.5));
      }
      jogador.comprimentoAlvo += 5;
      placar += 3;
      avisoBau.textContent = "📦 Baú aberto! Ganhou bolinhas de tamanho extras e +3 pontos!";
    } else if (sorteado === "ima") {
      estoquePoderes.ima += 1;
      avisoBau.textContent = "📦 Baú aberto! Ganhou +1 carga de 🧲 Ímã (tecla 1 ou botão no canto)!";
    } else if (sorteado === "luneta") {
      estoquePoderes.luneta += 1;
      avisoBau.textContent = "📦 Baú aberto! Ganhou +1 carga de 🔭 Luneta (tecla 2 ou botão no canto)!";
    } else if (sorteado === "indestrutivel") {
      estoquePoderes.indestrutivel += 1;
      avisoBau.textContent = "📦 Baú aberto! Ganhou +1 carga de 🛡️ Indestrutível (tecla 3 ou botão no canto)!";
    }
  }

  btnP1.addEventListener("click", () => ativarPoder(1));
  btnP2.addEventListener("click", () => ativarPoder(2));
  btnP3.addEventListener("click", () => ativarPoder(3));
  mobP1.addEventListener("click", () => ativarPoder(1));
  mobP2.addEventListener("click", () => ativarPoder(2));
  mobP3.addEventListener("click", () => ativarPoder(3));

  mobTurbo.addEventListener("touchstart", (e) => {
    e.preventDefault();
    turboAlternadoMobile = !turboAlternadoMobile;
    atualizarHud();
  }, { passive: false });

  mobTurbo.addEventListener("click", () => {
    turboAlternadoMobile = !turboAlternadoMobile;
    atualizarHud();
  });

  function resetarJoystick() {
    joystickKnob.style.transform = "translate(0px, 0px)";
  }

  function atualizarJoystick(clientX, clientY) {
    if (encerrado || !jogador) return;
    const rect = joystickBase.getBoundingClientRect();
    const cx = rect.left + rect.width / 2;
    const cy = rect.top + rect.height / 2;
    const dx = clientX - cx;
    const dy = clientY - cy;
    const maxOffset = rect.width * 0.34;
    const dist = Math.hypot(dx, dy);
    if (dist > 4) {
      const clampedDist = Math.min(dist, maxOffset);
      const ang = Math.atan2(dy, dx);
      joystickKnob.style.transform = `translate(${Math.cos(ang) * clampedDist}px, ${Math.sin(ang) * clampedDist}px)`;
      controleAtivo = "joystick";
      jogador.anguloAlvo = ang;
    }
  }

  joystickBase.addEventListener("touchstart", (e) => {
    e.preventDefault();
    if (e.touches.length > 0) {
      atualizarJoystick(e.touches[0].clientX, e.touches[0].clientY);
    }
  }, { passive: false });

  joystickBase.addEventListener("touchmove", (e) => {
    e.preventDefault();
    if (e.touches.length > 0) {
      atualizarJoystick(e.touches[0].clientX, e.touches[0].clientY);
    }
  }, { passive: false });

  joystickBase.addEventListener("touchend", (e) => {
    e.preventDefault();
    resetarJoystick();
  }, { passive: false });

  function voltarTelaInicial() {
    if (encerrado) return;
    encerrado = true;
    turboAtivo = false;
    turboAlternadoMobile = false;
    cancelAnimationFrame(animId);

    try {
      const docPai = window.parent.document;
      const botoes = Array.from(docPai.querySelectorAll("button"));
      const btnVoltar = botoes.find((b) => b.textContent && b.textContent.includes("Voltar para tela inicial"));
      if (btnVoltar) {
        btnVoltar.click();
        return;
      }
    } catch (_) {}

    ctx.fillStyle = "rgba(15, 16, 22, 0.9)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#f87171";
    ctx.font = "bold 28px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Fim de Jogo!", canvas.width / 2, canvas.height / 2 - 14);
    ctx.fillStyle = "#e4e4e7";
    ctx.font = "18px system-ui, sans-serif";
    ctx.fillText("Placar final: " + placar, canvas.width / 2, canvas.height / 2 + 22);
  }

  function atualizarPonteiro(clientX, clientY, modo = "mouse") {
    if (encerrado) return;
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;
    mouseTela = {
      x: (clientX - rect.left) * scaleX,
      y: (clientY - rect.top) * scaleY
    };
    controleAtivo = modo;
  }

  canvas.addEventListener("mousedown", (e) => {
    atualizarPonteiro(e.clientX, e.clientY, "mouse");
    if (e.button === 0) {
      turboAtivo = true;
    }
  });

  canvas.addEventListener("mousemove", (e) => {
    atualizarPonteiro(e.clientX, e.clientY, "mouse");
    if ((e.buttons & 1) === 1) {
      turboAtivo = true;
    }
  });

  window.addEventListener("mouseup", (e) => {
    if (e.button === 0) {
      turboAtivo = false;
    }
  });

  canvas.addEventListener("mouseleave", () => {
    turboAtivo = false;
  });

  canvas.addEventListener("touchstart", (e) => {
    e.preventDefault();
    if (e.touches.length > 0) {
      atualizarPonteiro(e.touches[0].clientX, e.touches[0].clientY, "mouse");
    }
  }, { passive: false });

  canvas.addEventListener("touchmove", (e) => {
    e.preventDefault();
    if (e.touches.length > 0) {
      atualizarPonteiro(e.touches[0].clientX, e.touches[0].clientY, "mouse");
    }
  }, { passive: false });

  function definirAnguloTeclado(novoAngulo) {
    if (encerrado || !jogador) return;
    let diff = novoAngulo - jogador.angulo;
    while (diff > Math.PI) diff -= Math.PI * 2;
    while (diff < -Math.PI) diff += Math.PI * 2;
    if (Math.abs(diff) > Math.PI * 0.85) return;
    controleAtivo = "teclado";
    jogador.anguloAlvo = novoAngulo;
  }

  function tratarTecla(e) {
    const tecla = e.key.toLowerCase();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", "w", "a", "s", "d", "1", "2", "3"].includes(tecla)) {
      e.preventDefault();
    }
    if (tecla === "1") {
      ativarPoder(1);
      return;
    }
    if (tecla === "2") {
      ativarPoder(2);
      return;
    }
    if (tecla === "3") {
      ativarPoder(3);
      return;
    }
    if (tecla === "arrowright" || tecla === "d") definirAnguloTeclado(0);
    else if (tecla === "arrowdown" || tecla === "s") definirAnguloTeclado(Math.PI / 2);
    else if (tecla === "arrowleft" || tecla === "a") definirAnguloTeclado(Math.PI);
    else if (tecla === "arrowup" || tecla === "w") definirAnguloTeclado(-Math.PI / 2);
  }

  window.addEventListener("keydown", tratarTecla, { passive: false });
  try {
    window.parent.document.addEventListener("keydown", tratarTecla, { passive: false });
  } catch (_) {}

  function atualizarAlvoJogador() {
    if (controleAtivo === "mouse" && mouseTela) {
      const dx = mouseTela.x - canvas.width / 2;
      const dy = mouseTela.y - canvas.height / 2;
      if (Math.hypot(dx, dy) > 8) {
        jogador.anguloAlvo = Math.atan2(dy, dx);
      }
    }
  }

  function avancarCobra(cobra, giroTaxa, velCustom = null) {
    let diff = cobra.anguloAlvo - cobra.angulo;
    while (diff > Math.PI) diff -= Math.PI * 2;
    while (diff < -Math.PI) diff += Math.PI * 2;
    cobra.angulo += diff * giroTaxa;

    const velAtual = velCustom !== null ? velCustom : cobra.velocidade;
    const cabeca = cobra.nos[0];
    const novaCabeca = {
      x: cabeca.x + Math.cos(cobra.angulo) * velAtual,
      y: cabeca.y + Math.sin(cobra.angulo) * velAtual
    };
    envolverMundo(novaCabeca);

    cobra.nos.unshift(novaCabeca);

    for (let i = 1; i < cobra.nos.length; i++) {
      const prev = cobra.nos[i - 1];
      const curr = cobra.nos[i];
      const dx = deltaWrapped(prev.x, curr.x, MUNDO_LARGURA);
      const dy = deltaWrapped(prev.y, curr.y, MUNDO_ALTURA);
      const dist = Math.hypot(dx, dy) || 0.001;
      if (dist > PASSO_NO) {
        curr.x = prev.x - (dx / dist) * PASSO_NO;
        curr.y = prev.y - (dy / dist) * PASSO_NO;
        envolverMundo(curr);
      }
    }

    while (cobra.nos.length > cobra.comprimentoAlvo) {
      cobra.nos.pop();
    }
  }

  function colidiuComOutraCobra(cabeca, outraCobra) {
    for (let i = 0; i < outraCobra.nos.length; i++) {
      const no = outraCobra.nos[i];
      if (distWrapped(cabeca.x, cabeca.y, no.x, no.y) < RAIO_NO * 1.55) {
        return true;
      }
    }
    return false;
  }

  function atualizarIA(bot) {
    const cabeca = bot.nos[0];

    let melhorOrbe = null;
    let menorDist = Infinity;
    for (const o of orbes) {
      const d = distWrapped(o.x, o.y, cabeca.x, cabeca.y);
      if (d < menorDist) {
        menorDist = d;
        melhorOrbe = o;
      }
    }

    if (melhorOrbe) {
      const dx = deltaWrapped(melhorOrbe.x, cabeca.x, MUNDO_LARGURA);
      const dy = deltaWrapped(melhorOrbe.y, cabeca.y, MUNDO_ALTURA);
      bot.anguloAlvo = Math.atan2(dy, dx);
    }

    const frenteX = (cabeca.x + Math.cos(bot.angulo) * 38 + MUNDO_LARGURA) % MUNDO_LARGURA;
    const frenteY = (cabeca.y + Math.sin(bot.angulo) * 38 + MUNDO_ALTURA) % MUNDO_ALTURA;

    for (const no of jogador.nos) {
      if (distWrapped(frenteX, frenteY, no.x, no.y) < 30) {
        bot.anguloAlvo = bot.angulo + Math.PI * 0.65;
        return;
      }
    }

    for (const outro of bots) {
      if (outro === bot) continue;
      for (const no of outro.nos) {
        if (distWrapped(frenteX, frenteY, no.x, no.y) < 28) {
          bot.anguloAlvo = bot.angulo - Math.PI * 0.65;
          return;
        }
      }
    }
  }

  function transformarBotEmPontinhos(bot) {
    for (let i = 0; i < bot.nos.length; i++) {
      const no = bot.nos[i];
      const offsetX = (Math.random() - 0.5) * 14;
      const offsetY = (Math.random() - 0.5) * 14;
      const p = {
        x: (no.x + offsetX + MUNDO_LARGURA) % MUNDO_LARGURA,
        y: (no.y + offsetY + MUNDO_ALTURA) % MUNDO_ALTURA
      };
      orbes.push(criarOrbe(p.x, p.y, i % CORES_FRUTAS.length, 7.2));
    }
  }

  function atualizarProcessos(agoraMs) {
    if (encerrado) return;

    atualizarAlvoJogador();

    const turboLigado = turboAtivo || turboAlternadoMobile;
    const podeTurbo = turboLigado && jogador.comprimentoAlvo > COMPRIMENTO_MINIMO_TURBO;
    const velJogador = podeTurbo ? jogador.velocidade * MULTIPLICADOR_TURBO : jogador.velocidade;
    avancarCobra(jogador, 0.2, velJogador);

    if (podeTurbo) {
      framesTurbo += 1;
      if (framesTurbo % 7 === 0 && jogador.comprimentoAlvo > COMPRIMENTO_MINIMO_TURBO) {
        jogador.comprimentoAlvo -= 1;
        const cauda = jogador.nos[jogador.nos.length - 1];
        if (cauda) {
          orbes.push(criarOrbe(cauda.x, cauda.y, 1, 5.5));
        }
      }
    } else {
      framesTurbo = 0;
    }

    const cabJogador = jogador.nos[0];
    camera.x = cabJogador.x;
    camera.y = cabJogador.y;

    if (ACESSORIOS.has("rastro")) {
      rastro.push({ x: cabJogador.x, y: cabJogador.y });
      if (rastro.length > 28) rastro.shift();
    }

    if (poderesAte.ima > agoraMs) {
      const raioIma = 220;
      for (const o of orbes) {
        const dx = deltaWrapped(cabJogador.x, o.x, MUNDO_LARGURA);
        const dy = deltaWrapped(cabJogador.y, o.y, MUNDO_ALTURA);
        const dist = Math.hypot(dx, dy);
        if (dist > 1 && dist < raioIma) {
          o.x = (o.x + (dx / dist) * 7.5 + MUNDO_LARGURA) % MUNDO_LARGURA;
          o.y = (o.y + (dy / dist) * 7.5 + MUNDO_ALTURA) % MUNDO_ALTURA;
        }
      }
    }

    for (let i = orbes.length - 1; i >= 0; i--) {
      const o = orbes[i];
      if (distWrapped(cabJogador.x, cabJogador.y, o.x, o.y) < RAIO_NO + o.raio + 4) {
        orbes.splice(i, 1);
        placar += 1;
        jogador.comprimentoAlvo += 3;
        jogador.velocidade = Math.min(VELOCIDADE_MAXIMA, jogador.velocidade + INCREMENTO_VEL);
        orbes.push(criarOrbe(undefined, undefined, o.corIdx));
      }
    }

    for (let bIdx = baus.length - 1; bIdx >= 0; bIdx--) {
      const bau = baus[bIdx];
      if (distWrapped(cabJogador.x, cabJogador.y, bau.x, bau.y) < RAIO_NO + bau.raio + 6) {
        baus.splice(bIdx, 1);
        abrirBau(bau, agoraMs);
        baus.push(criarBau());
      }
    }

    const estaIndestrutivel = poderesAte.indestrutivel > agoraMs;

    for (let b = bots.length - 1; b >= 0; b--) {
      const bot = bots[b];
      atualizarIA(bot);
      avancarCobra(bot, 0.12);
      const cabBot = bot.nos[0];

      if (colidiuComOutraCobra(cabJogador, bot)) {
        if (estaIndestrutivel) {
          transformarBotEmPontinhos(bot);
          bots.splice(b, 1);
          bots.push(criarBot(Math.floor(Math.random() * 100)));
          continue;
        } else {
          voltarTelaInicial();
          return;
        }
      }

      if (colidiuComOutraCobra(cabBot, jogador)) {
        transformarBotEmPontinhos(bot);
        bots.splice(b, 1);
        bots.push(criarBot(Math.floor(Math.random() * 100)));
        continue;
      }

      let botEliminado = false;
      for (let b2 = 0; b2 < bots.length; b2++) {
        if (b === b2) continue;
        if (colidiuComOutraCobra(cabBot, bots[b2])) {
          transformarBotEmPontinhos(bot);
          bots.splice(b, 1);
          bots.push(criarBot(Math.floor(Math.random() * 100)));
          botEliminado = true;
          break;
        }
      }
      if (botEliminado) continue;

      for (let i = orbes.length - 1; i >= 0; i--) {
        const o = orbes[i];
        if (distWrapped(cabBot.x, cabBot.y, o.x, o.y) < RAIO_NO + o.raio + 3) {
          orbes.splice(i, 1);
          bot.comprimentoAlvo += 2;
          orbes.push(criarOrbe(undefined, undefined, o.corIdx));
          break;
        }
      }
    }

    while (orbes.length < QTD_ORBES) {
      orbes.push(criarOrbe());
    }
    while (baus.length < QTD_BAUS) {
      baus.push(criarBau());
    }

    atualizarHud(agoraMs);
  }

  function mundoParaTela(wx, wy) {
    const dx = deltaWrapped(wx, camera.x, MUNDO_LARGURA);
    const dy = deltaWrapped(wy, camera.y, MUNDO_ALTURA);
    return {
      x: canvas.width / 2 + dx,
      y: canvas.height / 2 + dy
    };
  }

  function desenharGradeHexagonalCamera() {
    ctx.fillStyle = "#121318";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    const raioHex = 18;
    const dx = raioHex * 1.5;
    const dy = raioHex * Math.sqrt(3);

    const offsetX = ((camera.x % dx) + dx) % dx;
    const offsetY = ((camera.y % dy) + dy) % dy;
    const baseCol = Math.floor(camera.x / dx);

    ctx.strokeStyle = "#1e2029";
    ctx.lineWidth = 1.4;

    for (let col = -2; col < canvas.width / dx + 3; col++) {
      const colReal = baseCol + col;
      const paridade = ((colReal % 2) + 2) % 2;
      for (let row = -2; row < canvas.height / dy + 3; row++) {
        const cx = col * dx - offsetX;
        const cy = row * dy - offsetY + (paridade === 0 ? 0 : dy / 2);

        ctx.beginPath();
        for (let i = 0; i < 6; i++) {
          const ang = (Math.PI / 3) * i;
          const px = cx + raioHex * Math.cos(ang);
          const py = cy + raioHex * Math.sin(ang);
          if (i === 0) ctx.moveTo(px, py);
          else ctx.lineTo(px, py);
        }
        ctx.closePath();
        ctx.stroke();
      }
    }
  }

  function desenharBaus(agoraMs) {
    const t = agoraMs * 0.004;
    for (const bau of baus) {
      const pTela = mundoParaTela(bau.x, bau.y);
      if (pTela.x < -30 || pTela.x > canvas.width + 30 || pTela.y < -30 || pTela.y > canvas.height + 30) {
        continue;
      }
      const escala = 1 + Math.sin(t + bau.pulso) * 0.08;
      ctx.save();
      ctx.translate(pTela.x, pTela.y);
      ctx.scale(escala, escala);

      ctx.shadowColor = "#f59e0b";
      ctx.shadowBlur = 14;

      ctx.fillStyle = "#b45309";
      ctx.strokeStyle = "#fde047";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.roundRect(-12, -8, 24, 18, 4);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#d97706";
      ctx.beginPath();
      ctx.roundRect(-13, -11, 26, 7, 3);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#facc15";
      ctx.fillRect(-3, -4, 6, 7);

      ctx.restore();
    }
  }

  function desenharIndicadoresLuneta(agoraMs) {
    if (poderesAte.luneta <= agoraMs || baus.length === 0) return;

    const cab = jogador.nos[0];
    const ordenados = [...baus]
      .map((b) => ({
        bau: b,
        dist: distWrapped(cab.x, cab.y, b.x, b.y),
        dx: deltaWrapped(b.x, cab.x, MUNDO_LARGURA),
        dy: deltaWrapped(b.y, cab.y, MUNDO_ALTURA)
      }))
      .sort((a, b) => a.dist - b.dist)
      .slice(0, 3);

    const cx = canvas.width / 2;
    const cy = canvas.height / 2;

    for (const item of ordenados) {
      const ang = Math.atan2(item.dy, item.dx);
      const raioGuia = 78;
      const gx = cx + Math.cos(ang) * raioGuia;
      const gy = cy + Math.sin(ang) * raioGuia;

      ctx.save();
      ctx.translate(gx, gy);
      ctx.rotate(ang);
      ctx.fillStyle = "#38bdf8";
      ctx.beginPath();
      ctx.moveTo(8, 0);
      ctx.lineTo(-5, -5);
      ctx.lineTo(-2, 0);
      ctx.lineTo(-5, 5);
      ctx.closePath();
      ctx.fill();
      ctx.restore();

      ctx.save();
      ctx.fillStyle = "#e0f2fe";
      ctx.font = "11px system-ui, sans-serif";
      ctx.textAlign = "center";
      ctx.fillText(`📦 ${Math.round(item.dist / 10)}m`, gx, gy - 11);
      ctx.restore();
    }
  }

  function desenharAcessorios(telaCabeca, angulo) {
    ctx.save();
    ctx.translate(telaCabeca.x, telaCabeca.y);
    ctx.rotate(angulo);

    if (ACESSORIOS.has("asas")) {
      ctx.fillStyle = "rgba(248, 250, 252, 0.85)";
      ctx.beginPath();
      ctx.moveTo(-4, -RAIO_NO);
      ctx.quadraticCurveTo(-14, -RAIO_NO - 14, -2, -RAIO_NO - 16);
      ctx.quadraticCurveTo(3, -RAIO_NO - 8, 1, -RAIO_NO);
      ctx.fill();

      ctx.beginPath();
      ctx.moveTo(-4, RAIO_NO);
      ctx.quadraticCurveTo(-14, RAIO_NO + 14, -2, RAIO_NO + 16);
      ctx.quadraticCurveTo(3, RAIO_NO + 8, 1, RAIO_NO);
      ctx.fill();
    }

    if (ACESSORIOS.has("antenas")) {
      ctx.strokeStyle = "#38bdf8";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(5, -4);
      ctx.quadraticCurveTo(13, -10, 16, -8);
      ctx.moveTo(5, 4);
      ctx.quadraticCurveTo(13, 10, 16, 8);
      ctx.stroke();

      ctx.fillStyle = "#facc15";
      ctx.beginPath();
      ctx.arc(16, -8, 2.4, 0, Math.PI * 2);
      ctx.arc(16, 8, 2.4, 0, Math.PI * 2);
      ctx.fill();
    }

    if (ACESSORIOS.has("faixa")) {
      ctx.fillStyle = "#f43f5e";
      ctx.fillRect(-4, -RAIO_NO, 8, RAIO_NO * 2);
    }

    if (ACESSORIOS.has("oculos")) {
      ctx.fillStyle = "#09090b";
      ctx.strokeStyle = "#f8fafc";
      ctx.lineWidth = 1.4;
      ctx.fillRect(1, -7.5, 7, 5.5);
      ctx.strokeRect(1, -7.5, 7, 5.5);
      ctx.fillRect(1, 2, 7, 5.5);
      ctx.strokeRect(1, 2, 7, 5.5);
      ctx.beginPath();
      ctx.moveTo(4, -2);
      ctx.lineTo(4, 2);
      ctx.stroke();
    }

    if (ACESSORIOS.has("bigode")) {
      ctx.fillStyle = "#27272a";
      ctx.beginPath();
      ctx.ellipse(8.5, -3.2, 2.2, 4.2, 0.35, 0, Math.PI * 2);
      ctx.ellipse(8.5, 3.2, 2.2, 4.2, -0.35, 0, Math.PI * 2);
      ctx.fill();
    }

    if (ACESSORIOS.has("coroa")) {
      ctx.fillStyle = "#facc15";
      ctx.beginPath();
      ctx.moveTo(-6, -RAIO_NO - 1);
      ctx.lineTo(-2, -RAIO_NO - 8);
      ctx.lineTo(1, -RAIO_NO - 3);
      ctx.lineTo(4, -RAIO_NO - 9);
      ctx.lineTo(7, -RAIO_NO - 1);
      ctx.closePath();
      ctx.fill();
    }

    if (ACESSORIOS.has("chapeu")) {
      ctx.fillStyle = "#18181b";
      ctx.strokeStyle = "#e4e4e7";
      ctx.lineWidth = 1.2;
      ctx.fillRect(-7, -RAIO_NO - 2, 14, 2.5);
      ctx.fillRect(-4.5, -RAIO_NO - 11, 9, 9);
      ctx.strokeRect(-4.5, -RAIO_NO - 11, 9, 9);
      ctx.fillStyle = "#ef4444";
      ctx.fillRect(-4.5, -RAIO_NO - 4.5, 9, 2);
    }

    ctx.restore();
  }

  function desenharCobra(cobra, ehJogador, agoraMs) {
    const nos = cobra.nos;
    if (nos.length === 0) return;

    const cabTela = mundoParaTela(nos[0].x, nos[0].y);
    if (
      cabTela.x < -380 ||
      cabTela.x > canvas.width + 380 ||
      cabTela.y < -380 ||
      cabTela.y > canvas.height + 380
    ) {
      return;
    }

    const estaIndestrutivel = ehJogador && poderesAte.indestrutivel > agoraMs;
    const turboLigado = turboAtivo || turboAlternadoMobile;
    const turboVisual = ehJogador && turboLigado && cobra.comprimentoAlvo > COMPRIMENTO_MINIMO_TURBO;

    ctx.save();
    ctx.shadowColor = estaIndestrutivel ? "#38bdf8" : (turboVisual ? "#facc15" : cobra.brilho);
    ctx.shadowBlur = estaIndestrutivel ? 20 : (turboVisual ? 18 : (ehJogador ? 12 : 8));

    for (let i = nos.length - 1; i >= 0; i--) {
      const pTela = mundoParaTela(nos[i].x, nos[i].y);
      if (pTela.x < -30 || pTela.x > canvas.width + 30 || pTela.y < -30 || pTela.y > canvas.height + 30) {
        continue;
      }
      const afunilamento = i > nos.length - 7 ? Math.max(0.55, (nos.length - i) / 7) : 1;
      const r = (i === 0 ? RAIO_NO + 1.2 : RAIO_NO) * afunilamento;

      ctx.beginPath();
      ctx.arc(pTela.x, pTela.y, r, 0, Math.PI * 2);
      ctx.fillStyle = i === 0
        ? (ehJogador ? COR_CABECA : cobra.destaque)
        : corSegmento(i, cobra.arcoiris, ehJogador ? COR_CORPO : cobra.base, ehJogador ? COR_CABECA : cobra.destaque);
      ctx.fill();

      if (estaIndestrutivel && i % 2 === 0) {
        ctx.strokeStyle = "rgba(125, 211, 252, 0.75)";
        ctx.lineWidth = 1.6;
        ctx.stroke();
      }
    }

    ctx.shadowBlur = 0;

    const perpX = -Math.sin(cobra.angulo) * 4.5;
    const perpY = Math.cos(cobra.angulo) * 4.5;
    const fwdX = Math.cos(cobra.angulo) * 3.2;
    const fwdY = Math.sin(cobra.angulo) * 3.2;

    for (const sinal of [-1, 1]) {
      const ox = cabTela.x + fwdX + perpX * sinal;
      const oy = cabTela.y + fwdY + perpY * sinal;
      ctx.beginPath();
      ctx.arc(ox, oy, 3.6, 0, Math.PI * 2);
      ctx.fillStyle = "#ffffff";
      ctx.fill();

      ctx.beginPath();
      ctx.arc(ox + Math.cos(cobra.angulo) * 1.2, oy + Math.sin(cobra.angulo) * 1.2, 1.8, 0, Math.PI * 2);
      ctx.fillStyle = "#09090b";
      ctx.fill();
    }

    if (ehJogador) {
      desenharAcessorios(cabTela, cobra.angulo);
    }

    ctx.restore();
  }

  function desenharMinimapa() {
    const tam = 92;
    const margem = 10;
    const mx = canvas.width - tam - margem;
    const my = margem;

    ctx.save();
    ctx.fillStyle = "rgba(15, 16, 22, 0.78)";
    ctx.strokeStyle = "rgba(161, 161, 170, 0.35)";
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.roundRect(mx, my, tam, tam, 8);
    ctx.fill();
    ctx.stroke();

    for (const bau of baus) {
      const bx = mx + (bau.x / MUNDO_LARGURA) * tam;
      const by = my + (bau.y / MUNDO_ALTURA) * tam;
      ctx.fillStyle = "#facc15";
      ctx.fillRect(bx - 1.5, by - 1.5, 3, 3);
    }

    for (const bot of bots) {
      if (bot.nos.length === 0) continue;
      const bx = mx + (bot.nos[0].x / MUNDO_LARGURA) * tam;
      const by = my + (bot.nos[0].y / MUNDO_ALTURA) * tam;
      ctx.fillStyle = bot.destaque;
      ctx.beginPath();
      ctx.arc(bx, by, 2.2, 0, Math.PI * 2);
      ctx.fill();
    }

    const jx = mx + (jogador.nos[0].x / MUNDO_LARGURA) * tam;
    const jy = my + (jogador.nos[0].y / MUNDO_ALTURA) * tam;
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(jx, jy, 3.2, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore();
  }

  function desenharSaida(agoraMs) {
    desenharGradeHexagonalCamera();

    if (poderesAte.ima > agoraMs) {
      ctx.save();
      ctx.strokeStyle = "rgba(250, 204, 21, 0.25)";
      ctx.setLineDash([6, 6]);
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.arc(canvas.width / 2, canvas.height / 2, 160, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }

    const turboLigado = turboAtivo || turboAlternadoMobile;

    if (controleAtivo === "mouse" && mouseTela) {
      ctx.save();
      ctx.strokeStyle = turboLigado ? "rgba(250, 204, 21, 0.75)" : "rgba(248, 250, 252, 0.32)";
      ctx.lineWidth = turboLigado ? 2.2 : 1.5;
      ctx.beginPath();
      ctx.arc(mouseTela.x, mouseTela.y, turboLigado ? 10 : 7, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }

    if (ACESSORIOS.has("rastro")) {
      for (let i = 0; i < rastro.length; i++) {
        const pTela = mundoParaTela(rastro[i].x, rastro[i].y);
        const frac = (i + 1) / rastro.length;
        ctx.beginPath();
        ctx.arc(pTela.x, pTela.y, RAIO_NO * 0.5 * frac, 0, Math.PI * 2);
        ctx.fillStyle = COR_CABECA;
        ctx.globalAlpha = frac * 0.35;
        ctx.fill();
      }
      ctx.globalAlpha = 1;
    }

    const t = agoraMs * 0.005;
    for (const o of orbes) {
      const pTela = mundoParaTela(o.x, o.y);
      if (pTela.x < -20 || pTela.x > canvas.width + 20 || pTela.y < -20 || pTela.y > canvas.height + 20) {
        continue;
      }
      const pulso = 1 + Math.sin(t + o.fase) * 0.18;
      ctx.save();
      ctx.shadowColor = o.cor;
      ctx.shadowBlur = 12;
      ctx.beginPath();
      ctx.arc(pTela.x, pTela.y, o.raio * pulso, 0, Math.PI * 2);
      ctx.fillStyle = o.cor;
      ctx.fill();
      ctx.restore();
    }

    desenharBaus(agoraMs);

    for (const bot of bots) {
      desenharCobra(bot, false, agoraMs);
    }

    desenharCobra(jogador, true, agoraMs);
    desenharIndicadoresLuneta(agoraMs);
    desenharMinimapa();
  }

  function iniciar() {
    jogador = criarCobra(
      MUNDO_LARGURA / 2,
      MUNDO_ALTURA / 2,
      0,
      14,
      VELOCIDADE_INICIAL,
      { base: COR_CORPO, destaque: COR_CABECA, brilho: COR_BRILHO, arcoiris: ARCO_IRIS }
    );
    camera = { x: jogador.nos[0].x, y: jogador.nos[0].y };
    bots = [];
    for (let i = 0; i < QTD_BOTS; i++) {
      bots.push(criarBot(i));
    }
    orbes = [];
    for (let i = 0; i < QTD_ORBES; i++) {
      orbes.push(criarOrbe());
    }
    baus = [];
    for (let i = 0; i < QTD_BAUS; i++) {
      baus.push(criarBau());
    }
    rastro = [];
    estoquePoderes = { ima: 1, luneta: 1, indestrutivel: 1 };
    poderesAte = { ima: 0, luneta: 0, indestrutivel: 0 };
    mouseTela = null;
    controleAtivo = "mouse";
    turboAtivo = false;
    turboAlternadoMobile = false;
    resetarJoystick();
    framesTurbo = 0;
    placar = 0;
    encerrado = false;
    atualizarHud();

    function loop(agoraMs) {
      if (encerrado) return;
      atualizarProcessos(agoraMs);
      desenharSaida(agoraMs);
      animId = requestAnimationFrame(loop);
    }
    animId = requestAnimationFrame(loop);
  }

  iniciar();
})();
</script>
</body>
</html>"""

    jogo_html = (
        template_html.replace("__PARTIDA_ID__", str(st.session_state.partida_id))
        .replace("__COR_CABECA__", paleta["cabeca"])
        .replace("__COR_CORPO__", paleta["corpo"])
        .replace("__COR_BRILHO__", paleta["brilho"])
        .replace("__ARCO_IRIS__", arcoiris_js)
        .replace("__ACESSORIOS__", acessorios_json)
    )

    components.html(jogo_html, height=820)

    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("Voltar para tela inicial", use_container_width=True):
            st.session_state.na_tela_inicial = True
            st.rerun()

    with col_btn2:
        pontuacao_rodada = st.number_input(
            "Registrar pontuação da rodada",
            min_value=0,
            step=1,
            value=st.session_state.placar_atual,
            key="input_pont_rodada",
        )
        if st.button("Salvar placar e voltar", use_container_width=True):
            val = int(pontuacao_rodada)
            st.session_state.placar_atual = val
            st.session_state.storage["ultima_pontuacao"] = val
            st.session_state.storage["recorde"] = max(st.session_state.storage["recorde"], val)
            salvar_preferencias()
            st.session_state.na_tela_inicial = True
            st.rerun()
