import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Snake Arena Hex - Streamlit", page_icon="🐍", layout="centered")

ARQUIVO_ARMAZENAMENTO = Path("recorde_cobrinha.json")

CORES_COBRINHA = {
    "Arco-Íris": {"cabeca": "#f472b6", "corpo": "#38bdf8", "brilho": "#a855f7", "arcoiris": True},
    "Roxo Real": {"cabeca": "#c084fc", "corpo": "#7e22ce", "brilho": "#a855f7", "arcoiris": False},
    "Verde Esmeralda": {"cabeca": "#4ade80", "corpo": "#15803d", "brilho": "#22c55e", "arcoiris": False},
    "Laranja Brasa": {"cabeca": "#fb923c", "corpo": "#c2410c", "brilho": "#f97316", "arcoiris": False},
    "Azul Cobalto": {"cabeca": "#60a5fa", "corpo": "#1d4ed8", "brilho": "#38bdf8", "arcoiris": False},
}


def carregar_armazenamento() -> dict:
    """Armazenamento -> Memória: carrega recorde, última pontuação e preferências."""
    padrao = {
        "recorde": 0,
        "ultima_pontuacao": 0,
        "cor": "Arco-Íris",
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
        "Controles: Mova o mouse na arena ou use Setas / WASD no teclado. "
        "As bordas são abertas; bater no próprio corpo ou em adversários encerra a partida e volta para a tela inicial."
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
    max-width: 600px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 14px;
    margin-bottom: 8px;
    border-radius: 10px;
    background: #18181b;
    border: 1px solid #27272a;
    font-size: 14px;
  }}
  .wrapper {{
    position: relative;
    width: 100%;
    max-width: 600px;
    aspect-ratio: 1 / 1;
  }}
  canvas {{
    width: 100%;
    height: 100%;
    display: block;
    border-radius: 12px;
    background: #111216;
    border: 2px solid #27272a;
    cursor: crosshair;
  }}
  .dica {{
    margin-top: 8px;
    font-size: 12px;
    color: #a1a1aa;
    text-align: center;
  }}
</style>
</head>
<body>
  <div class="hud">
    <span>Placar: <strong id="hud-placar">0</strong></span>
    <span>Velocidade: <strong id="hud-vel">1.0x</strong></span>
    <span>Adversários: <strong id="hud-bots">4</strong></span>
  </div>

  <div class="wrapper">
    <canvas id="campo" width="600" height="600"></canvas>
  </div>
  <div class="dica">Mouse: move/aponta na arena | Teclado: Setas ou WASD | Bordas abertas | Corpo ou adversário = volta ao início</div>

<script>
(() => {{
  // Partida {st.session_state.partida_id}
  const canvas = document.getElementById("campo");
  const ctx = canvas.getContext("2d");
  const hudPlacar = document.getElementById("hud-placar");
  const hudVel = document.getElementById("hud-vel");
  const hudBots = document.getElementById("hud-bots");

  const COR_CABECA = "{paleta['cabeca']}";
  const COR_CORPO = "{paleta['corpo']}";
  const COR_BRILHO = "{paleta['brilho']}";
  const ARCO_IRIS = {arcoiris_js};
  const ACESSORIOS = new Set({acessorios_json});

  const PALETA_ARCO_IRIS = ["#f43f5e", "#fb923c", "#facc15", "#4ade80", "#38bdf8", "#a855f7"];
  const CORES_FRUTAS = ["#ff5555", "#ffd166", "#06d6a0", "#4cc9f0", "#f72585", "#c77dff"];
  const ESTILOS_BOTS = [
    {{ nome: "Laranja", base: "#f97316", destaque: "#fde047", brilho: "#fb923c", arcoiris: false }},
    {{ nome: "Roxo", base: "#9333ea", destaque: "#d8b4fe", brilho: "#a855f7", arcoiris: false }},
    {{ nome: "Azul", base: "#3b82f6", destaque: "#93c5fd", brilho: "#60a5fa", arcoiris: false }},
    {{ nome: "Colorido", base: "#ec4899", destaque: "#fef08a", brilho: "#f472b6", arcoiris: true }}
  ];

  const RAIO_NO = 9.5;
  const VELOCIDADE_INICIAL = 1.65;
  const VELOCIDADE_MAXIMA = 4.6;
  const INCREMENTO_VEL = 0.09;
  const PASSO_NO = 6.2;
  const QTD_BOTS = 4;
  const QTD_ORBES = 42;

  let jogador = null;
  let bots = [];
  let orbes = [];
  let rastro = [];
  let alvoMouse = null;
  let controleAtivo = "mouse";
  let placar = 0;
  let encerrado = false;
  let animId = null;

  function corSegmento(indice, arcoiris, corPadrao, corDestaque) {{
    if (arcoiris) {{
      const idx = Math.floor(indice / 3) % PALETA_ARCO_IRIS.length;
      return PALETA_ARCO_IRIS[idx];
    }}
    return indice % 6 === 0 ? corDestaque : corPadrao;
  }}

  function criarOrbe(x, y, corIdxAnterior = -1) {{
    let corIdx = Math.floor(Math.random() * CORES_FRUTAS.length);
    if (CORES_FRUTAS.length > 1 && corIdx === corIdxAnterior) {{
      corIdx = (corIdx + 1) % CORES_FRUTAS.length;
    }}
    const margem = 26;
    return {{
      x: x !== undefined ? x : margem + Math.random() * (canvas.width - margem * 2),
      y: y !== undefined ? y : margem + Math.random() * (canvas.height - margem * 2),
      cor: CORES_FRUTAS[corIdx],
      corIdx,
      raio: 5.5 + Math.random() * 2.5,
      fase: Math.random() * Math.PI * 2
    }};
  }}

  function criarCobra(x, y, angulo, tamanhoInicial, velocidade, config) {{
    const nos = [];
    for (let i = 0; i < tamanhoInicial; i++) {{
      nos.push({{
        x: x - Math.cos(angulo) * i * PASSO_NO,
        y: y - Math.sin(angulo) * i * PASSO_NO
      }});
    }}
    return {{
      nos,
      angulo,
      anguloAlvo: angulo,
      velocidade,
      comprimentoAlvo: tamanhoInicial,
      ...config
    }};
  }}

  function criarBot(idx) {{
    const estilo = ESTILOS_BOTS[idx % ESTILOS_BOTS.length];
    const margem = 85;
    const x = margem + Math.random() * (canvas.width - margem * 2);
    const y = margem + Math.random() * (canvas.height - margem * 2);
    const ang = Math.random() * Math.PI * 2;
    return criarCobra(x, y, ang, 16 + idx * 4, 1.45 + idx * 0.1, estilo);
  }}

  function atualizarHud() {{
    hudPlacar.textContent = String(placar);
    const fator = (jogador.velocidade / VELOCIDADE_INICIAL).toFixed(1);
    hudVel.textContent = fator + "x";
    hudBots.textContent = String(bots.length);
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

    ctx.fillStyle = "rgba(15, 16, 22, 0.9)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#f87171";
    ctx.font = "bold 28px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Fim de Jogo!", canvas.width / 2, canvas.height / 2 - 14);
    ctx.fillStyle = "#e4e4e7";
    ctx.font = "18px system-ui, sans-serif";
    ctx.fillText("Placar final: " + placar, canvas.width / 2, canvas.height / 2 + 22);
  }}

  function atualizarMouse(clientX, clientY) {{
    if (encerrado) return;
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;
    alvoMouse = {{
      x: (clientX - rect.left) * scaleX,
      y: (clientY - rect.top) * scaleY
    }};
    controleAtivo = "mouse";
  }}

  canvas.addEventListener("mousemove", (e) => {{
    atualizarMouse(e.clientX, e.clientY);
  }});

  canvas.addEventListener("mousedown", (e) => {{
    atualizarMouse(e.clientX, e.clientY);
  }});

  function definirAnguloTeclado(novoAngulo) {{
    if (encerrado || !jogador) return;
    let diff = novoAngulo - jogador.angulo;
    while (diff > Math.PI) diff -= Math.PI * 2;
    while (diff < -Math.PI) diff += Math.PI * 2;
    if (Math.abs(diff) > Math.PI * 0.85) return;
    controleAtivo = "teclado";
    jogador.anguloAlvo = novoAngulo;
  }}

  function tratarTecla(e) {{
    const tecla = e.key.toLowerCase();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", "w", "a", "s", "d"].includes(tecla)) {{
      e.preventDefault();
    }}
    if (tecla === "arrowright" || tecla === "d") definirAnguloTeclado(0);
    else if (tecla === "arrowdown" || tecla === "s") definirAnguloTeclado(Math.PI / 2);
    else if (tecla === "arrowleft" || tecla === "a") definirAnguloTeclado(Math.PI);
    else if (tecla === "arrowup" || tecla === "w") definirAnguloTeclado(-Math.PI / 2);
  }}

  window.addEventListener("keydown", tratarTecla, {{ passive: false }});
  try {{
    window.parent.document.addEventListener("keydown", tratarTecla, {{ passive: false }});
  }} catch (_) {{}}

  function atualizarAlvoJogador() {{
    if (controleAtivo === "mouse" && alvoMouse && jogador.nos.length > 0) {{
      const cab = jogador.nos[0];
      const dx = alvoMouse.x - cab.x;
      const dy = alvoMouse.y - cab.y;
      if (Math.hypot(dx, dy) > 6) {{
        jogador.anguloAlvo = Math.atan2(dy, dx);
      }}
    }}
  }}

  function atravessarBordasAbertas(ponto) {{
    if (ponto.x < 0) ponto.x += canvas.width;
    if (ponto.x >= canvas.width) ponto.x -= canvas.width;
    if (ponto.y < 0) ponto.y += canvas.height;
    if (ponto.y >= canvas.height) ponto.y -= canvas.height;
  }}

  function avancarCobra(cobra, giroTaxa) {{
    let diff = cobra.anguloAlvo - cobra.angulo;
    while (diff > Math.PI) diff -= Math.PI * 2;
    while (diff < -Math.PI) diff += Math.PI * 2;
    cobra.angulo += diff * giroTaxa;

    const cabeca = cobra.nos[0];
    const novaCabeca = {{
      x: cabeca.x + Math.cos(cobra.angulo) * cobra.velocidade,
      y: cabeca.y + Math.sin(cobra.angulo) * cobra.velocidade
    }};
    atravessarBordasAbertas(novaCabeca);

    cobra.nos.unshift(novaCabeca);

    for (let i = 1; i < cobra.nos.length; i++) {{
      const prev = cobra.nos[i - 1];
      const curr = cobra.nos[i];
      let dx = prev.x - curr.x;
      let dy = prev.y - curr.y;

      // Corrige salto quando o segmento anterior atravessa uma borda aberta
      if (Math.abs(dx) > canvas.width / 2) dx -= Math.sign(dx) * canvas.width;
      if (Math.abs(dy) > canvas.height / 2) dy -= Math.sign(dy) * canvas.height;

      const dist = Math.hypot(dx, dy) || 0.001;
      if (dist > PASSO_NO) {{
        curr.x = prev.x - (dx / dist) * PASSO_NO;
        curr.y = prev.y - (dy / dist) * PASSO_NO;
        atravessarBordasAbertas(curr);
      }}
    }}

    while (cobra.nos.length > cobra.comprimentoAlvo) {{
      cobra.nos.pop();
    }}
  }}

  function bateuNoProprioCorpo(cobra) {{
    const cabeca = cobra.nos[0];
    for (let i = 16; i < cobra.nos.length; i++) {{
      const no = cobra.nos[i];
      if (Math.hypot(cabeca.x - no.x, cabeca.y - no.y) < RAIO_NO * 1.25) {{
        return true;
      }}
    }}
    return false;
  }}

  function colidiuComOutraCobra(cabeca, outraCobra) {{
    for (let i = 0; i < outraCobra.nos.length; i++) {{
      const no = outraCobra.nos[i];
      if (Math.hypot(cabeca.x - no.x, cabeca.y - no.y) < RAIO_NO * 1.55) {{
        return true;
      }}
    }}
    return false;
  }}

  function atualizarIA(bot) {{
    const cabeca = bot.nos[0];

    let melhorOrbe = null;
    let menorDist = Infinity;
    for (const o of orbes) {{
      const d = Math.hypot(o.x - cabeca.x, o.y - cabeca.y);
      if (d < menorDist) {{
        menorDist = d;
        melhorOrbe = o;
      }}
    }}

    if (melhorOrbe) {{
      bot.anguloAlvo = Math.atan2(melhorOrbe.y - cabeca.y, melhorOrbe.x - cabeca.x);
    }}

    const frenteX = cabeca.x + Math.cos(bot.angulo) * 34;
    const frenteY = cabeca.y + Math.sin(bot.angulo) * 34;
    for (const no of jogador.nos) {{
      if (Math.hypot(frenteX - no.x, frenteY - no.y) < 26) {{
        bot.anguloAlvo = bot.angulo + Math.PI / 2;
        break;
      }}
    }}
  }}

  function transformarBotEmOrbes(bot) {{
    for (let i = 0; i < bot.nos.length; i += 2) {{
      const no = bot.nos[i];
      orbes.push(criarOrbe(no.x, no.y, i % CORES_FRUTAS.length));
    }}
  }}

  function atualizarProcessos() {{
    if (encerrado) return;

    atualizarAlvoJogador();
    avancarCobra(jogador, 0.2);

    if (ACESSORIOS.has("rastro")) {{
      const cab = jogador.nos[0];
      rastro.push({{ x: cab.x, y: cab.y }});
      if (rastro.length > 26) rastro.shift();
    }}

    const cabJogador = jogador.nos[0];

    // Sem morte na parede; morre apenas ao colidir com o próprio corpo ou com adversário
    if (bateuNoProprioCorpo(jogador)) {{
      voltarTelaInicial();
      return;
    }}

    for (let i = orbes.length - 1; i >= 0; i--) {{
      const o = orbes[i];
      if (Math.hypot(cabJogador.x - o.x, cabJogador.y - o.y) < RAIO_NO + o.raio + 4) {{
        orbes.splice(i, 1);
        placar += 1;
        jogador.comprimentoAlvo += 3;
        jogador.velocidade = Math.min(VELOCIDADE_MAXIMA, jogador.velocidade + INCREMENTO_VEL);
        orbes.push(criarOrbe(undefined, undefined, o.corIdx));
        atualizarHud();
      }}
    }}

    for (let b = bots.length - 1; b >= 0; b--) {{
      const bot = bots[b];
      atualizarIA(bot);
      avancarCobra(bot, 0.12);
      const cabBot = bot.nos[0];

      if (colidiuComOutraCobra(cabJogador, bot)) {{
        voltarTelaInicial();
        return;
      }}

      if (colidiuComOutraCobra(cabBot, jogador)) {{
        transformarBotEmOrbes(bot);
        bots.splice(b, 1);
        bots.push(criarBot(Math.floor(Math.random() * 100)));
        continue;
      }}

      for (let i = orbes.length - 1; i >= 0; i--) {{
        const o = orbes[i];
        if (Math.hypot(cabBot.x - o.x, cabBot.y - o.y) < RAIO_NO + o.raio + 3) {{
          orbes.splice(i, 1);
          bot.comprimentoAlvo += 2;
          orbes.push(criarOrbe(undefined, undefined, o.corIdx));
          break;
        }}
      }}
    }}

    while (orbes.length < QTD_ORBES) {{
      orbes.push(criarOrbe());
    }}
  }}

  function desenharGradeHexagonal() {{
    ctx.fillStyle = "#121318";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    const raioHex = 17;
    const dx = raioHex * 1.5;
    const dy = raioHex * Math.sqrt(3);

    ctx.strokeStyle = "#1d1f27";
    ctx.lineWidth = 1.4;

    for (let col = -1; col < canvas.width / dx + 2; col++) {{
      for (let row = -1; row < canvas.height / dy + 2; row++) {{
        const cx = col * dx;
        const cy = row * dy + (col % 2 === 0 ? 0 : dy / 2);

        ctx.beginPath();
        for (let i = 0; i < 6; i++) {{
          const ang = (Math.PI / 3) * i;
          const px = cx + raioHex * Math.cos(ang);
          const py = cy + raioHex * Math.sin(ang);
          if (i === 0) ctx.moveTo(px, py);
          else ctx.lineTo(px, py);
        }}
        ctx.closePath();
        ctx.stroke();
      }}
    }}
  }}

  function desenharAcessorios(cabeca, angulo) {{
    ctx.save();
    ctx.translate(cabeca.x, cabeca.y);
    ctx.rotate(angulo);

    if (ACESSORIOS.has("faixa")) {{
      ctx.fillStyle = "#f43f5e";
      ctx.fillRect(-4, -RAIO_NO, 8, RAIO_NO * 2);
    }}

    if (ACESSORIOS.has("oculos")) {{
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

  function desenharCobra(cobra, ehJogador) {{
    const nos = cobra.nos;
    if (nos.length === 0) return;

    ctx.save();
    ctx.shadowColor = cobra.brilho;
    ctx.shadowBlur = ehJogador ? 12 : 8;

    for (let i = nos.length - 1; i >= 0; i--) {{
      const no = nos[i];
      const afunilamento = i > nos.length - 7 ? Math.max(0.55, (nos.length - i) / 7) : 1;
      const r = (i === 0 ? RAIO_NO + 1.2 : RAIO_NO) * afunilamento;

      ctx.beginPath();
      ctx.arc(no.x, no.y, r, 0, Math.PI * 2);
      ctx.fillStyle = i === 0
        ? (ehJogador ? COR_CABECA : cobra.destaque)
        : corSegmento(i, cobra.arcoiris, ehJogador ? COR_CORPO : cobra.base, ehJogador ? COR_CABECA : cobra.destaque);
      ctx.fill();
    }}

    ctx.shadowBlur = 0;

    const cab = nos[0];
    const perpX = -Math.sin(cobra.angulo) * 4.5;
    const perpY = Math.cos(cobra.angulo) * 4.5;
    const fwdX = Math.cos(cobra.angulo) * 3.2;
    const fwdY = Math.sin(cobra.angulo) * 3.2;

    for (const sinal of [-1, 1]) {{
      const ox = cab.x + fwdX + perpX * sinal;
      const oy = cab.y + fwdY + perpY * sinal;
      ctx.beginPath();
      ctx.arc(ox, oy, 3.6, 0, Math.PI * 2);
      ctx.fillStyle = "#ffffff";
      ctx.fill();

      ctx.beginPath();
      ctx.arc(ox + Math.cos(cobra.angulo) * 1.2, oy + Math.sin(cobra.angulo) * 1.2, 1.8, 0, Math.PI * 2);
      ctx.fillStyle = "#09090b";
      ctx.fill();
    }}

    if (ehJogador) {{
      desenharAcessorios(cab, cobra.angulo);
    }}

    ctx.restore();
  }}

  function desenharSaida() {{
    desenharGradeHexagonal();

    if (controleAtivo === "mouse" && alvoMouse) {{
      ctx.save();
      ctx.strokeStyle = "rgba(248, 250, 252, 0.35)";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.arc(alvoMouse.x, alvoMouse.y, 7, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }}

    if (ACESSORIOS.has("rastro")) {{
      for (let i = 0; i < rastro.length; i++) {{
        const p = rastro[i];
        const frac = (i + 1) / rastro.length;
        ctx.beginPath();
        ctx.arc(p.x, p.y, RAIO_NO * 0.5 * frac, 0, Math.PI * 2);
        ctx.fillStyle = COR_CABECA;
        ctx.globalAlpha = frac * 0.35;
        ctx.fill();
      }}
      ctx.globalAlpha = 1;
    }}

    const agora = performance.now() * 0.005;
    for (const o of orbes) {{
      const pulso = 1 + Math.sin(agora + o.fase) * 0.18;
      ctx.save();
      ctx.shadowColor = o.cor;
      ctx.shadowBlur = 12;
      ctx.beginPath();
      ctx.arc(o.x, o.y, o.raio * pulso, 0, Math.PI * 2);
      ctx.fillStyle = o.cor;
      ctx.fill();
      ctx.restore();
    }}

    for (const bot of bots) {{
      desenharCobra(bot, false);
    }}

    desenharCobra(jogador, true);
  }}

  function iniciar() {{
    jogador = criarCobra(
      canvas.width / 2,
      canvas.height / 2,
      0,
      14,
      VELOCIDADE_INICIAL,
      {{ base: COR_CORPO, destaque: COR_CABECA, brilho: COR_BRILHO, arcoiris: ARCO_IRIS }}
    );
    bots = [];
    for (let i = 0; i < QTD_BOTS; i++) {{
      bots.push(criarBot(i));
    }}
    orbes = [];
    for (let i = 0; i < QTD_ORBES; i++) {{
      orbes.push(criarOrbe());
    }}
    rastro = [];
    alvoMouse = null;
    controleAtivo = "mouse";
    placar = 0;
    encerrado = false;
    atualizarHud();

    function loop() {{
      if (encerrado) return;
      atualizarProcessos();
      desenharSaida();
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

    components.html(jogo_html, height=690)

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
