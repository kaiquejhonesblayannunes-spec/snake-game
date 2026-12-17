import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Snake Clássico - Streamlit", page_icon="🐍", layout="centered")

ARQUIVO_ARMAZENAMENTO = Path("recorde_cobrinha.json")

CORES_COBRINHA = {
    "Verde Clássico": {"cabeca": "#4ade80", "corpo": "#16a34a"},
    "Azul Neon": {"cabeca": "#38bdf8", "corpo": "#0284c7"},
    "Roxo Elétrico": {"cabeca": "#c084fc", "corpo": "#9333ea"},
    "Laranja Solar": {"cabeca": "#fb923c", "corpo": "#ea580c"},
    "Rosa Cereja": {"cabeca": "#f472b6", "corpo": "#db2777"},
}


def carregar_armazenamento() -> dict:
    """Armazenamento -> Memória: carrega recorde, última pontuação e preferências."""
    padrao = {
        "recorde": 0,
        "ultima_pontuacao": 0,
        "cor": "Verde Clássico",
        "acessorios": ["oculos"],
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


st.title("🐍 Snake Clássico")

topo1, topo2 = st.columns(2)
with topo1:
    st.metric("Placar atual", st.session_state.placar_atual)
with topo2:
    st.metric("Recorde", st.session_state.storage["recorde"])

if st.session_state.na_tela_inicial:
    st.subheader("Tela Inicial — Personalize sua cobrinha")

    cor_escolhida = st.selectbox(
        "Cor da cobrinha",
        options=list(CORES_COBRINHA.keys()),
        index=list(CORES_COBRINHA.keys()).index(st.session_state.cor_selecionada),
    )
    st.session_state.cor_selecionada = cor_escolhida

    st.write("Acessórios da cobrinha:")
    c1, c2, c3, c4 = st.columns(4)
    acessorios_atuais = set(st.session_state.acessorios_selecionados)

    with c1:
        tem_oculos = st.checkbox("🕶️ Óculos", value="oculos" in acessorios_atuais)
    with c2:
        tem_coroa = st.checkbox("👑 Coroa", value="coroa" in acessorios_atuais)
    with c3:
        tem_faixa = st.checkbox("🎀 Faixa", value="faixa" in acessorios_atuais)
    with c4:
        tem_rastro = st.checkbox("✨ Rastro", value="rastro" in acessorios_atuais)

    nova_lista_acessorios = []
    if tem_oculos:
        nova_lista_acessorios.append("oculos")
    if tem_coroa:
        nova_lista_acessorios.append("coroa")
    if tem_faixa:
        nova_lista_acessorios.append("faixa")
    if tem_rastro:
        nova_lista_acessorios.append("rastro")
    st.session_state.acessorios_selecionados = nova_lista_acessorios

    st.caption(
        "Controle pelo teclado: Setas ou WASD mudam a direção em linha reta na grade. "
        "Bater na parede ou no próprio corpo encerra o jogo e volta para a tela inicial."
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

    jogo_html = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    display: flex;
    flex-direction: column;
    align-items: center;
    background: transparent;
    font-family: system-ui, -apple-system, sans-serif;
    color: #f8fafc;
  }}
  .hud {{
    width: 100%;
    max-width: 520px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 14px;
    margin-bottom: 8px;
    border-radius: 10px;
    background: #1e293b;
    font-size: 14px;
  }}
  .wrapper {{
    position: relative;
    width: 100%;
    max-width: 520px;
    aspect-ratio: 1 / 1;
  }}
  canvas {{
    width: 100%;
    height: 100%;
    display: block;
    border-radius: 12px;
    background: #0f172a;
    border: 3px solid #ef4444;
  }}
  .dica {{
    margin-top: 8px;
    font-size: 12px;
    color: #94a3b8;
    text-align: center;
  }}
</style>
</head>
<body>
  <div class="hud">
    <span>Placar: <strong id="hud-placar">0</strong></span>
    <span>Velocidade: <strong id="hud-vel">1.0x</strong></span>
    <span>Fruta: <strong id="hud-fruta">🍎</strong></span>
  </div>

  <div class="wrapper">
    <canvas id="campo" width="520" height="520"></canvas>
  </div>
  <div class="dica">Teclado: Setas ou WASD para virar em linha reta na grade | Parede ou corpo = volta ao início</div>

<script>
(() => {{
  // Partida {st.session_state.partida_id}
  const canvas = document.getElementById("campo");
  const ctx = canvas.getContext("2d");
  const hudPlacar = document.getElementById("hud-placar");
  const hudVel = document.getElementById("hud-vel");
  const hudFruta = document.getElementById("hud-fruta");

  const COR_CABECA = "{paleta['cabeca']}";
  const COR_CORPO = "{paleta['corpo']}";
  const ACESSORIOS = new Set({acessorios_json});

  const FRUTAS = [
    {{ emoji: "🍎" }},
    {{ emoji: "🍌" }},
    {{ emoji: "🍇" }},
    {{ emoji: "🍊" }},
    {{ emoji: "🍓" }},
    {{ emoji: "🥝" }}
  ];

  const CELULAS = 20;
  const TAM_CELULA = canvas.width / CELULAS; // 26px por célula
  const INTERVALO_INICIAL = 175; // Velocidade inicial pequena (ms por passo)
  const INTERVALO_MINIMO = 68;
  const PASSO_ACELERACAO = 5;

  let snake = [];
  let rastro = [];
  let dirAtual = {{ x: 1, y: 0 }};
  let filaDirecao = [];
  let fruta = null;
  let indiceFruta = -1;
  let placar = 0;
  let intervaloMs = INTERVALO_INICIAL;
  let encerrado = false;
  let ultimoPasso = 0;
  let animId = null;

  function sortearFruta(indiceAnterior) {{
    let novoIdx = Math.floor(Math.random() * FRUTAS.length);
    if (FRUTAS.length > 1 && novoIdx === indiceAnterior) {{
      novoIdx = (novoIdx + 1) % FRUTAS.length;
    }}

    const ocupadas = new Set(snake.map((seg) => `${{seg.x}},${{seg.y}}`));
    const livres = [];
    for (let y = 0; y < CELULAS; y++) {{
      for (let x = 0; x < CELULAS; x++) {{
        if (!ocupadas.has(`${{x}},${{y}}`)) {{
          livres.push({{ x, y }});
        }}
      }}
    }}
    const escolhida = livres.length > 0
      ? livres[Math.floor(Math.random() * livres.length)]
      : {{ x: 5, y: 5 }};

    return {{ x: escolhida.x, y: escolhida.y, ...FRUTAS[novoIdx], idx: novoIdx }};
  }}

  function atualizarHud() {{
    hudPlacar.textContent = String(placar);
    const fatorVel = (INTERVALO_INICIAL / intervaloMs).toFixed(1);
    hudVel.textContent = fatorVel + "x";
    hudFruta.textContent = fruta.emoji;
  }}

  function voltarTelaInicial() {{
    if (encerrado) return;
    encerrado = true;
    cancelAnimationFrame(animId);

    try {{
      const docPai = window.parent.document;
      const botoes = Array.from(docPai.querySelectorAll("button"));
      const btnVoltar = botoes.find((b) => b.textContent && b.textContent.includes("Voltar para tela inicial"));
      if (btnVoltar) {{
        btnVoltar.click();
        return;
      }}
    }} catch (_) {{}}

    ctx.fillStyle = "rgba(15, 23, 42, 0.88)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#f87171";
    ctx.font = "bold 28px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Fim de Jogo!", canvas.width / 2, canvas.height / 2 - 14);
    ctx.fillStyle = "#e2e8f0";
    ctx.font = "18px system-ui, sans-serif";
    ctx.fillText("Placar final: " + placar, canvas.width / 2, canvas.height / 2 + 22);
  }}

  // Entrada exclusivamente por teclado (Setas ou WASD)
  function enfileirarDirecao(nx, ny) {{
    if (encerrado) return;
    const referencia = filaDirecao.length > 0 ? filaDirecao[filaDirecao.length - 1] : dirAtual;
    // Evita curva de 180° oposta ou duplicata consecutiva
    if ((referencia.x === nx && referencia.y === ny) || (referencia.x === -nx && referencia.y === -ny)) {{
      return;
    }}
    if (filaDirecao.length < 2) {{
      filaDirecao.push({{ x: nx, y: ny }});
    }}
  }}

  function tratarTecla(e) {{
    const tecla = e.key.toLowerCase();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", "w", "a", "s", "d"].includes(tecla)) {{
      e.preventDefault();
    }}
    if (tecla === "arrowup" || tecla === "w") enfileirarDirecao(0, -1);
    else if (tecla === "arrowdown" || tecla === "s") enfileirarDirecao(0, 1);
    else if (tecla === "arrowleft" || tecla === "a") enfileirarDirecao(-1, 0);
    else if (tecla === "arrowright" || tecla === "d") enfileirarDirecao(1, 0);
  }}

  window.addEventListener("keydown", tratarTecla, {{ passive: false }});
  try {{
    window.parent.document.addEventListener("keydown", tratarTecla, {{ passive: false }});
  }} catch (_) {{}}

  function darPasso() {{
    if (encerrado) return;

    if (filaDirecao.length > 0) {{
      dirAtual = filaDirecao.shift();
    }}

    const cabeca = snake[0];
    const novaX = cabeca.x + dirAtual.x;
    const novaY = cabeca.y + dirAtual.y;

    // Morre ao esbarrar em qualquer parede da grade
    if (novaX < 0 || novaX >= CELULAS || novaY < 0 || novaY >= CELULAS) {{
      voltarTelaInicial();
      return;
    }}

    const comeuFruta = (novaX === fruta.x && novaY === fruta.y);
    const corpoVerificar = comeuFruta ? snake : snake.slice(0, -1);

    // Morre ao colidir com o próprio corpo
    const bateuEmSi = corpoVerificar.some((seg) => seg.x === novaX && seg.y === novaY);
    if (bateuEmSi) {{
      voltarTelaInicial();
      return;
    }}

    if (ACESSORIOS.has("rastro")) {{
      const cauda = snake[snake.length - 1];
      rastro.push({{ x: cauda.x, y: cauda.y }});
      if (rastro.length > 8) rastro.shift();
    }}

    snake.unshift({{ x: novaX, y: novaY }});

    if (comeuFruta) {{
      placar += 1;
      intervaloMs = Math.max(INTERVALO_MINIMO, intervaloMs - PASSO_ACELERACAO);
      fruta = sortearFruta(indiceFruta);
      indiceFruta = fruta.idx;
      atualizarHud();
    }} else {{
      snake.pop();
    }}
  }}

  function desenharAcessoriosCabeca(cabeca) {{
    const cx = (cabeca.x + 0.5) * TAM_CELULA;
    const cy = (cabeca.y + 0.5) * TAM_CELULA;
    const angulo = Math.atan2(dirAtual.y, dirAtual.x);

    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(angulo);

    if (ACESSORIOS.has("faixa")) {{
      ctx.fillStyle = "#f43f5e";
      ctx.fillRect(-4, -TAM_CELULA * 0.42, 8, TAM_CELULA * 0.84);
    }}

    if (ACESSORIOS.has("oculos")) {{
      ctx.fillStyle = "#090d16";
      ctx.strokeStyle = "#f8fafc";
      ctx.lineWidth = 1.4;
      ctx.fillRect(1, -8, 7, 6);
      ctx.strokeRect(1, -8, 7, 6);
      ctx.fillRect(1, 2, 7, 6);
      ctx.strokeRect(1, 2, 7, 6);
      ctx.beginPath();
      ctx.moveTo(4, -2);
      ctx.lineTo(4, 2);
      ctx.stroke();
    }}

    if (ACESSORIOS.has("coroa")) {{
      ctx.fillStyle = "#facc15";
      ctx.beginPath();
      ctx.moveTo(-7, -TAM_CELULA * 0.42);
      ctx.lineTo(-3, -TAM_CELULA * 0.72);
      ctx.lineTo(0, -TAM_CELULA * 0.48);
      ctx.lineTo(4, -TAM_CELULA * 0.75);
      ctx.lineTo(7, -TAM_CELULA * 0.42);
      ctx.closePath();
      ctx.fill();
    }}

    ctx.restore();
  }}

  function desenharSaida() {{
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Grade clássica
    ctx.strokeStyle = "rgba(148, 163, 184, 0.09)";
    ctx.lineWidth = 1;
    for (let i = 0; i <= CELULAS; i++) {{
      const pos = i * TAM_CELULA;
      ctx.beginPath();
      ctx.moveTo(pos, 0);
      ctx.lineTo(pos, canvas.height);
      ctx.stroke();

      ctx.beginPath();
      ctx.moveTo(0, pos);
      ctx.lineTo(canvas.width, pos);
      ctx.stroke();
    }}

    if (ACESSORIOS.has("rastro")) {{
      for (let i = 0; i < rastro.length; i++) {{
        const p = rastro[i];
        const frac = (i + 1) / rastro.length;
        ctx.fillStyle = COR_CABECA;
        ctx.globalAlpha = frac * 0.25;
        ctx.fillRect(
          p.x * TAM_CELULA + 4,
          p.y * TAM_CELULA + 4,
          TAM_CELULA - 8,
          TAM_CELULA - 8
        );
      }}
      ctx.globalAlpha = 1;
    }}

    // Fruta centralizada na célula
    ctx.font = `${{Math.floor(TAM_CELULA * 0.78)}}px sans-serif`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(
      fruta.emoji,
      (fruta.x + 0.5) * TAM_CELULA,
      (fruta.y + 0.5) * TAM_CELULA + 1
    );

    // Corpo da cobrinha em blocos na grade
    for (let i = snake.length - 1; i >= 0; i--) {{
      const seg = snake[i];
      const ehCabeca = i === 0;
      ctx.fillStyle = ehCabeca ? COR_CABECA : COR_CORPO;
      const pad = ehCabeca ? 1.5 : 2.5;
      ctx.beginPath();
      ctx.roundRect(
        seg.x * TAM_CELULA + pad,
        seg.y * TAM_CELULA + pad,
        TAM_CELULA - pad * 2,
        TAM_CELULA - pad * 2,
        5
      );
      ctx.fill();
    }}

    if (snake.length > 0) {{
      desenharAcessoriosCabeca(snake[0]);
    }}
  }}

  function iniciar() {{
    const meio = Math.floor(CELULAS / 2);
    snake = [
      {{ x: meio, y: meio }},
      {{ x: meio - 1, y: meio }},
      {{ x: meio - 2, y: meio }},
      {{ x: meio - 3, y: meio }}
    ];
    rastro = [];
    dirAtual = {{ x: 1, y: 0 }};
    filaDirecao = [];
    placar = 0;
    intervaloMs = INTERVALO_INICIAL;
    fruta = sortearFruta(-1);
    indiceFruta = fruta.idx;
    encerrado = false;
    ultimoPasso = performance.now();
    atualizarHud();
    desenharSaida();

    function loop(agora) {{
      if (encerrado) return;
      if (agora - ultimoPasso >= intervaloMs) {{
        ultimoPasso = agora;
        darPasso();
        if (!encerrado) {{
          desenharSaida();
        }}
      }}
      animId = requestAnimationFrame(loop);
    }}

    animId = requestAnimationFrame(loop);
  }}

  iniciar();
}})();
</script>
</body>
</html>
"""

    components.html(jogo_html, height=610)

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
