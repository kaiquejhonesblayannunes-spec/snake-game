import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Jogo da Cobrinha - Streamlit", page_icon="🐍", layout="centered")

ARQUIVO_ARMAZENAMENTO = Path("recorde_cobrinha.json")


def carregar_armazenamento() -> dict:
    """Armazenamento -> Memória: carrega o recorde salvo em disco."""
    if not ARQUIVO_ARMAZENAMENTO.exists():
        return {"recorde": 0, "ultima_pontuacao": 0}
    try:
        dados = json.loads(ARQUIVO_ARMAZENAMENTO.read_text(encoding="utf-8"))
        return {
            "recorde": int(dados.get("recorde", 0)),
            "ultima_pontuacao": int(dados.get("ultima_pontuacao", 0)),
        }
    except (json.JSONDecodeError, OSError, ValueError):
        return {"recorde": 0, "ultima_pontuacao": 0}


def salvar_armazenamento(recorde: int, ultima_pontuacao: int) -> None:
    """Memória -> Armazenamento: persiste recorde e última pontuação."""
    payload = {
        "recorde": int(recorde),
        "ultima_pontuacao": int(ultima_pontuacao),
    }
    ARQUIVO_ARMAZENAMENTO.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


# Memória da sessão no Streamlit
if "storage" not in st.session_state:
    st.session_state.storage = carregar_armazenamento()

if "partida_id" not in st.session_state:
    st.session_state.partida_id = 0

if "placar_atual" not in st.session_state:
    st.session_state.placar_atual = 0

if "fim_de_jogo" not in st.session_state:
    st.session_state.fim_de_jogo = False


def reiniciar_jogo() -> None:
    """Reinicia o estado da partida mantendo o recorde armazenado."""
    st.session_state.partida_id += 1
    st.session_state.placar_atual = 0
    st.session_state.fim_de_jogo = False


st.title("🐍 Jogo da Cobrinha")
st.caption("Mova o mouse ou arraste o dedo na tela para direcionar a cobrinha.")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Placar", st.session_state.placar_atual)
with col2:
    st.metric("Recorde (Armazenado)", st.session_state.storage["recorde"])
with col3:
    st.metric("Status", "Fim de Jogo" if st.session_state.fim_de_jogo else "Em andamento")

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
    border: 2px solid #334155;
    touch-action: none;
    cursor: crosshair;
  }}
  .overlay {{
    position: absolute;
    inset: 0;
    display: none;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: 12px;
    background: rgba(15, 23, 42, 0.86);
    border-radius: 12px;
    text-align: center;
    padding: 20px;
  }}
  .overlay.ativo {{
    display: flex;
  }}
  .overlay h2 {{
    font-size: 28px;
    color: #f87171;
  }}
  .overlay p {{
    font-size: 18px;
    color: #e2e8f0;
  }}
  button.reiniciar {{
    margin-top: 6px;
    padding: 10px 22px;
    font-size: 15px;
    font-weight: 600;
    border: none;
    border-radius: 8px;
    background: #22c55e;
    color: #052e16;
    cursor: pointer;
  }}
  button.reiniciar:hover {{
    background: #4ade80;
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
    <div id="tela-fim" class="overlay">
      <h2>Fim de Jogo</h2>
      <p id="texto-final">Placar final: 0</p>
      <button class="reiniciar" id="btn-reiniciar" type="button">Reiniciar</button>
    </div>
  </div>

<script>
(() => {{
  // Partida ID: {st.session_state.partida_id}
  const canvas = document.getElementById("campo");
  const ctx = canvas.getContext("2d");
  const hudPlacar = document.getElementById("hud-placar");
  const hudVel = document.getElementById("hud-vel");
  const hudFruta = document.getElementById("hud-fruta");
  const telaFim = document.getElementById("tela-fim");
  const textoFinal = document.getElementById("texto-final");
  const btnReiniciar = document.getElementById("btn-reiniciar");

  const FRUTAS = [
    {{ emoji: "🍎", cor: "#ef4444" }},
    {{ emoji: "🍌", cor: "#eab308" }},
    {{ emoji: "🍇", cor: "#a855f7" }},
    {{ emoji: "🍊", cor: "#f97316" }},
    {{ emoji: "🍓", cor: "#f43f5e" }},
    {{ emoji: "🥝", cor: "#22c55e" }}
  ];

  const RAIO_NO = 9;
  const PASSO_BASE = 2.1; // Velocidade inicial pequena
  const INCREMENTO_VEL = 0.16;
  const ESPACAMENTO_MINIMO = 11;

  // Memória em execução da partida
  let snake = [];
  let dir = {{ x: 1, y: 0 }};
  let alvoPont = null;
  let fruta = null;
  let indiceFruta = 0;
  let placar = 0;
  let velocidade = PASSO_BASE;
  let comprimentoAlvo = 6;
  let gameOver = false;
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

  function iniciarPartida() {{
    cancelAnimationFrame(animId);
    const cx = canvas.width / 2;
    const cy = canvas.height / 2;
    snake = [];
    for (let i = 0; i < 6; i++) {{
      snake.push({{ x: cx - i * ESPACAMENTO_MINIMO, y: cy }});
    }}
    dir = {{ x: 1, y: 0 }};
    alvoPont = {{ x: cx + 80, y: cy }};
    placar = 0;
    velocidade = PASSO_BASE;
    comprimentoAlvo = 6;
    indiceFruta = -1;
    fruta = sortearFruta(-1);
    indiceFruta = fruta.idx;
    gameOver = false;

    telaFim.classList.remove("ativo");
    atualizarHud();
    loop();
  }}

  function atualizarHud() {{
    hudPlacar.textContent = String(placar);
    hudVel.textContent = (velocidade / PASSO_BASE).toFixed(1) + "x";
    hudFruta.textContent = fruta.emoji;
  }}

  // Entrada: ponteiro do mouse e toque na tela
  function atualizarAlvoPonteiro(clientX, clientY) {{
    if (gameOver) return;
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

  btnReiniciar.addEventListener("click", iniciarPartida);

  function colidiuComProprioCorpo(cabeca) {{
    // Ignora os primeiros nós próximos à cabeça para evitar falso positivo em curvas suaves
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
    if (gameOver) return;

    const cabecaAtual = snake[0];
    if (alvoPont) {{
      const dx = alvoPont.x - cabecaAtual.x;
      const dy = alvoPont.y - cabecaAtual.y;
      const dist = Math.hypot(dx, dy);
      if (dist > 4) {{
        const dirDesejadaX = dx / dist;
        const dirDesejadaY = dy / dist;
        // Giro suave para manter trajetória controlável
        const giro = 0.14;
        const nx = dir.x + (dirDesejadaX - dir.x) * giro;
        const ny = dir.y + (dirDesejadaY - dir.y) * giro;
        const mag = Math.hypot(nx, ny) || 1;
        dir = {{ x: nx / mag, y: ny / mag }};
      }}
    }}

    let novaX = cabecaAtual.x + dir.x * velocidade;
    let novaY = cabecaAtual.y + dir.y * velocidade;

    // Tela aberta (sem obstáculos nas bordas: atravessa de um lado ao outro)
    if (novaX < 0) novaX += canvas.width;
    if (novaX >= canvas.width) novaX -= canvas.width;
    if (novaY < 0) novaY += canvas.height;
    if (novaY >= canvas.height) novaY -= canvas.height;

    const novaCabeca = {{ x: novaX, y: novaY }};

    // Verifica colisão com o próprio corpo
    if (colidiuComProprioCorpo(novaCabeca)) {{
      gameOver = true;
      textoFinal.textContent = "Placar final: " + placar;
      telaFim.classList.add("ativo");
      return;
    }}

    snake.unshift(novaCabeca);

    // Verifica se comeu a fruta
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

  function desenharSaida() {{
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Grade sutil de referência em campo aberto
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

    // Desenha fruta
    ctx.font = "22px sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(fruta.emoji, fruta.x, fruta.y);

    // Desenha corpo da cobrinha
    for (let i = snake.length - 1; i >= 0; i--) {{
      const no = snake[i];
      const ehCabeca = i === 0;
      ctx.beginPath();
      ctx.arc(no.x, no.y, ehCabeca ? RAIO_NO + 1 : RAIO_NO, 0, Math.PI * 2);
      ctx.fillStyle = ehCabeca ? "#4ade80" : "#16a34a";
      ctx.fill();
    }}
  }}

  function loop() {{
    atualizarProcessos();
    desenharSaida();
    if (!gameOver) {{
      animId = requestAnimationFrame(loop);
    }}
  }}

  iniciarPartida();
}})();
</script>
</body>
</html>
"""

components.html(jogo_html, height=600)

if st.button("Reiniciar partida (Streamlit)", on_click=reiniciar_jogo):
    pass

# Exemplo de atualização de armazenamento quando o usuário informa/salva pontuação da rodada
with st.expander("Salvar pontuação da partida no armazenamento local (`recorde_cobrinha.json`)"):
    pontuacao_encerrada = st.number_input(
        "Pontuação final obtida na partida",
        min_value=0,
        step=1,
        value=st.session_state.placar_atual,
    )
    if st.button("Registrar pontuação"):
        novo_recorde = max(st.session_state.storage["recorde"], int(pontuacao_encerrada))
        st.session_state.storage = {
            "recorde": novo_recorde,
            "ultima_pontuacao": int(pontuacao_encerrada),
        }
        salvar_armazenamento(novo_recorde, int(pontuacao_encerrada))
        st.rerun()
