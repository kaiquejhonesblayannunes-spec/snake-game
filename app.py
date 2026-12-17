import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Jogo da Cobrinha - Streamlit", page_icon="🐍", layout="centered")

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


st.title("🐍 Jogo da Cobrinha")

topo1, topo2 = st.columns(2)
with topo1:
    st.metric("Placar atual", st.session_state.placar_atual)
with topo2:
    st.metric("Recorde", st.session_state.storage["recorde"])

# Tela inicial com escolha de cor e acessórios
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

    st.caption("Controles na partida: Setas ou WASD no teclado, ponteiro do mouse ou toque na tela. Bater na parede ou em si mesma encerra o jogo e volta para esta tela.")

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
    touch-action: none;
    cursor: crosshair;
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
  <div class="dica">Teclado: Setas ou WASD | Mouse / Touch: direciona a cobrinha | Paredes encerram o jogo</div>

<script>
(() => {{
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

  const RAIO_NO = 9;
  const PASSO_BASE = 2.0;
  const INCREMENTO_VEL = 0.16;
  const ESPACAMENTO_MINIMO = 11;

  let snake = [];
  let rastro = [];
  let dir = {{ x: 1, y: 0 }};
  let alvoPont = null;
  let modoTeclado = false;
  let fruta = null;
  let indiceFruta = -1;
  let placar = 0;
  let velocidade = PASSO_BASE;
  let comprimentoAlvo = 6;
  let encerrado = false;
  let animId = null;

  function sortearFruta(indiceAnterior) {{
    let novoIdx = Math.floor(Math.random() * FRUTAS.length);
    if (FRUTAS.length > 1 && novoIdx === indiceAnterior) {{
      novoIdx = (novoIdx + 1) % FRUTAS.length;
    }}
    const margem = 36;
    const x = margem + Math.random() * (canvas.width - margem * 2);
    const y = margem + Math.random() * (canvas.height - margem * 2);
    return {{ x, y, ...FRUTAS[novoIdx], idx: novoIdx }};
  }}

  function atualizarHud() {{
    hudPlacar.textContent = String(placar);
    hudVel.textContent = (velocidade / PASSO_BASE).toFixed(1) + "x";
    hudFruta.textContent = fruta.emoji;
  }}

  function voltarTelaInicial() {{
    if (encerrado) return;
    encerrado = true;
    cancelAnimationFrame(animId);

    // Tenta notificar o documento pai (Streamlit) para voltar à tela inicial
    try {{
      const docPai = window.parent.document;
      const botoes = Array.from(docPai.querySelectorAll("button"));
      const btnVoltar = botoes.find((b) => b.textContent && b.textContent.includes("Voltar para tela inicial"));
      if (btnVoltar) {{
        btnVoltar.click();
        return;
      }}
    }} catch (_) {{}}

    // Fallback visual dentro do iframe caso acesso ao pai seja bloqueado
    ctx.fillStyle = "rgba(15, 23, 42, 0.88)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#f87171";
    ctx.font = "bold 28px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Fim de Jogo!", canvas.width / 2, canvas.height / 2 - 14);
    ctx.fillStyle = "#e2e8f0";
    ctx.font = "18px system-ui, sans-serif";
    ctx.fillText("Placar final: " + placar + " — Clique em Voltar para tela inicial", canvas.width / 2, canvas.height / 2 + 22);
  }}

  // Entrada por teclado (Setas e WASD)
  function definirDirecaoTeclado(nx, ny) {{
    modoTeclado = true;
    alvoPont = null;
    // Impede inversão direta de 180 graus
    if (dir.x === -nx && dir.y === -ny) return;
    dir = {{ x: nx, y: ny }};
  }}

  window.addEventListener("keydown", (e) => {{
    const tecla = e.key.toLowerCase();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", "w", "a", "s", "d"].includes(tecla)) {{
      e.preventDefault();
    }}
    if (tecla === "arrowup" || tecla === "w") definirDirecaoTeclado(0, -1);
    else if (tecla === "arrowdown" || tecla === "s") definirDirecaoTeclado(0, 1);
    else if (tecla === "arrowleft" || tecla === "a") definirDirecaoTeclado(-1, 0);
    else if (tecla === "arrowright" || tecla === "d") definirDirecaoTeclado(1, 0);
  }}, {{ passive: false }});

  // Entrada por mouse e toque na tela
  function atualizarAlvoPonteiro(clientX, clientY) {{
    if (encerrado) return;
    modoTeclado = false;
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;
    alvoPont = {{
      x: (clientX - rect.left) * scaleX,
      y: (clientY - rect.top) * scaleY
    }};
  }}

  canvas.addEventListener("mousemove", (e) => {{
    atualizarAlvoPonteiro(e.clientX, e.clientY);
  }});

  canvas.addEventListener("touchstart", (e) => {{
    e.preventDefault();
    if (e.touches.length > 0) {{
      atualizarAlvoPonteiro(e.touches[0].clientX, e.touches[0].clientY);
    }}
  }}, {{ passive: false }});

  canvas.addEventListener("touchmove", (e) => {{
    e.preventDefault();
    if (e.touches.length > 0) {{
      atualizarAlvoPonteiro(e.touches[0].clientX, e.touches[0].clientY);
    }}
  }}, {{ passive: false }});

  function colidiuComProprioCorpo(cabeca) {{
    for (let i = 14; i < snake.length; i++) {{
      const dx = cabeca.x - snake[i].x;
      const dy = cabeca.y - snake[i].y;
      if (Math.hypot(dx, dy) < RAIO_NO * 1.35) {{
        return true;
      }}
    }}
    return false;
  }}

  function atualizarProcessos() {{
    if (encerrado) return;

    const cabecaAtual = snake[0];
    if (!modoTeclado && alvoPont) {{
      const dx = alvoPont.x - cabecaAtual.x;
      const dy = alvoPont.y - cabecaAtual.y;
      const dist = Math.hypot(dx, dy);
      if (dist > 4) {{
        const dirDesejadaX = dx / dist;
        const dirDesejadaY = dy / dist;
        const giro = 0.14;
        const nx = dir.x + (dirDesejadaX - dir.x) * giro;
        const ny = dir.y + (dirDesejadaY - dir.y) * giro;
        const mag = Math.hypot(nx, ny) || 1;
        dir = {{ x: nx / mag, y: ny / mag }};
      }}
    }}

    const novaX = cabecaAtual.x + dir.x * velocidade;
    const novaY = cabecaAtual.y + dir.y * velocidade;

    // Morre ao esbarrar em qualquer parede da arena
    if (
      novaX - RAIO_NO <= 0 ||
      novaX + RAIO_NO >= canvas.width ||
      novaY - RAIO_NO <= 0 ||
      novaY + RAIO_NO >= canvas.height
    ) {{
      voltarTelaInicial();
      return;
    }}

    const novaCabeca = {{ x: novaX, y: novaY }};

    // Morre ao colidir com o próprio corpo
    if (colidiuComProprioCorpo(novaCabeca)) {{
      voltarTelaInicial();
      return;
    }}

    snake.unshift(novaCabeca);

    if (ACESSORIOS.has("rastro")) {{
      rastro.push({{ x: novaCabeca.x, y: novaCabeca.y, alpha: 0.55 }});
      if (rastro.length > 28) rastro.shift();
    }}

    const distFruta = Math.hypot(novaCabeca.x - fruta.x, novaCabeca.y - fruta.y);
    if (distFruta < RAIO_NO + 13) {{
      placar += 1;
      comprimentoAlvo += 5;
      velocidade = Math.min(velocidade + INCREMENTO_VEL, 7.5);
      fruta = sortearFruta(indiceFruta);
      indiceFruta = fruta.idx;
      atualizarHud();
    }}

    while (snake.length > comprimentoAlvo) {{
      snake.pop();
    }}
  }}

  function desenharAcessoriosCabeca(cabeca) {{
    const angulo = Math.atan2(dir.y, dir.x);
    ctx.save();
    ctx.translate(cabeca.x, cabeca.y);
    ctx.rotate(angulo);

    if (ACESSORIOS.has("faixa")) {{
      ctx.fillStyle = "#f43f5e";
      ctx.fillRect(-3, -RAIO_NO - 1, 6, RAIO_NO * 2 + 2);
    }}

    if (ACESSORIOS.has("oculos")) {{
      ctx.fillStyle = "#090d16";
      ctx.strokeStyle = "#f8fafc";
      ctx.lineWidth = 1.4;
      ctx.fillRect(1, -7, 6, 5);
      ctx.strokeRect(1, -7, 6, 5);
      ctx.fillRect(1, 2, 6, 5);
      ctx.strokeRect(1, 2, 6, 5);
      ctx.beginPath();
      ctx.moveTo(4, -2);
      ctx.lineTo(4, 2);
      ctx.stroke();
    }}

    if (ACESSORIOS.has("coroa")) {{
      ctx.fillStyle = "#facc15";
      ctx.beginPath();
      ctx.moveTo(-6, -RAIO_NO - 1);
      ctx.lineTo(-2, -RAIO_NO - 8);
      ctx.lineTo(1, -RAIO_NO - 3);
      ctx.lineTo(4, -RAIO_NO - 9);
      ctx.lineTo(7, -RAIO_NO - 1);
      ctx.closePath();
      ctx.fill();
    }}

    ctx.restore();
  }}

  function desenharSaida() {{
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    ctx.strokeStyle = "rgba(148, 163, 184, 0.07)";
    ctx.lineWidth = 1;
    for (let x = 0; x < canvas.width; x += 40) {{
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, canvas.height);
      ctx.stroke();
    }}
    for (let y = 0; y < canvas.height; y += 40) {{
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(canvas.width, y);
      ctx.stroke();
    }}

    if (ACESSORIOS.has("rastro")) {{
      for (let i = 0; i < rastro.length; i++) {{
        const p = rastro[i];
        const frac = (i + 1) / rastro.length;
        ctx.beginPath();
        ctx.arc(p.x, p.y, RAIO_NO * 0.55 * frac, 0, Math.PI * 2);
        ctx.fillStyle = COR_CABECA;
        ctx.globalAlpha = frac * 0.35;
        ctx.fill();
      }}
      ctx.globalAlpha = 1;
    }}

    ctx.font = "22px sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(fruta.emoji, fruta.x, fruta.y);

    for (let i = snake.length - 1; i >= 0; i--) {{
      const no = snake[i];
      const ehCabeca = i === 0;
      ctx.beginPath();
      ctx.arc(no.x, no.y, ehCabeca ? RAIO_NO + 1 : RAIO_NO, 0, Math.PI * 2);
      ctx.fillStyle = ehCabeca ? COR_CABECA : COR_CORPO;
      ctx.fill();
    }}

    if (snake.length > 0) {{
      desenharAcessoriosCabeca(snake[0]);
    }}
  }}

  function iniciar() {{
    const cx = canvas.width / 2;
    const cy = canvas.height / 2;
    snake = [];
    rastro = [];
    for (let i = 0; i < 6; i++) {{
      snake.push({{ x: cx - i * ESPACAMENTO_MINIMO, y: cy }});
    }}
    dir = {{ x: 1, y: 0 }};
    alvoPont = null;
    modoTeclado = false;
    placar = 0;
    velocidade = PASSO_BASE;
    comprimentoAlvo = 6;
    fruta = sortearFruta(-1);
    indiceFruta = fruta.idx;
    encerrado = false;
    atualizarHud();

    function loop() {{
      atualizarProcessos();
      desenharSaida();
      if (!encerrado) {{
        animId = requestAnimationFrame(loop);
      }}
    }}
    loop();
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
