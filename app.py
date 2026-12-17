import base64
import json
import random
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Snake Arena Hex - Híbrido", page_icon="🐍", layout="centered")

ARQUIVO_ARMAZENAMENTO = Path("recorde_cobrinha.json")

MUSICAS_DISPONIVEIS = [
    {
        "id": "sem_musica",
        "titulo": "🔇 Sem música (Silêncio)",
        "youtube_id": "",
        "bpm": 0,
        "notas": [],
    },
    {
        "id": "lofi_madrugada_yt",
        "titulo": "🌐 é madrugada e você está ouvindo lofi para esquecer os problemas, relaxar e dormir (Com internet)",
        "youtube_id": "mOPN9PC0cSY",
        "bpm": 82,
        "notas": [130.81, 164.81, 196.00, 246.94, 220.00, 196.00, 164.81, 146.83],
    },
    {
        "id": "lofi_madrugada_offline",
        "titulo": "💾 é madrugada - lofi relaxar e dormir (Batida Offline)",
        "youtube_id": "",
        "bpm": 82,
        "notas": [130.81, 164.81, 196.00, 246.94, 220.00, 196.00, 164.81, 146.83],
    },
]

MAPA_MUSICAS = {m["id"]: m for m in MUSICAS_DISPONIVEIS}

PALETAS_PRONTAS = {
    "Personalizada (Escolher Cores)": {"cabeca": "#f472b6", "corpo": "#38bdf8", "detalhe": "#facc15", "brilho": "#a855f7", "padrao": "degrade"},
    "Arco-Íris Vibrante": {"cabeca": "#f472b6", "corpo": "#38bdf8", "detalhe": "#facc15", "brilho": "#a855f7", "padrao": "arcoiris"},
    "Galáxia Cósmica": {"cabeca": "#e879f9", "corpo": "#312e81", "detalhe": "#38bdf8", "brilho": "#c084fc", "padrao": "galaxia"},
    "Neon Cyberpunk": {"cabeca": "#22d3ee", "corpo": "#0f172a", "detalhe": "#f43f5e", "brilho": "#22d3ee", "padrao": "neon"},
    "Lava Vulcânica": {"cabeca": "#fde047", "corpo": "#991b1b", "detalhe": "#f97316", "brilho": "#ef4444", "padrao": "degrade"},
    "Roxo Real": {"cabeca": "#c084fc", "corpo": "#6b21a8", "detalhe": "#facc15", "brilho": "#a855f7", "padrao": "listrado"},
    "Verde Esmeralda": {"cabeca": "#4ade80", "corpo": "#15803d", "detalhe": "#bbf7d0", "brilho": "#22c55e", "padrao": "degrade"},
    "Azul Cobalto": {"cabeca": "#60a5fa", "corpo": "#1d4ed8", "detalhe": "#bae6fd", "brilho": "#38bdf8", "padrao": "listrado"},
    "Dourado Solar": {"cabeca": "#fef08a", "corpo": "#ca8a04", "detalhe": "#ffffff", "brilho": "#facc15", "padrao": "neon"},
    "Rosa Chiclete": {"cabeca": "#fbcfe8", "corpo": "#db2777", "detalhe": "#f472b6", "brilho": "#ec4899", "padrao": "degrade"},
    "Menta Glacial": {"cabeca": "#99f6e4", "corpo": "#0d9488", "detalhe": "#ecfeff", "brilho": "#2dd4bf", "padrao": "degrade"},
    "Tigre Selvagem": {"cabeca": "#fb923c", "corpo": "#ea580c", "detalhe": "#18181b", "brilho": "#f97316", "padrao": "listrado"},
    "Zebra Elétrica": {"cabeca": "#f8fafc", "corpo": "#18181b", "detalhe": "#f8fafc", "brilho": "#38bdf8", "padrao": "listrado"},
    "Veneno Tóxico": {"cabeca": "#bef264", "corpo": "#3f6212", "detalhe": "#a855f7", "brilho": "#84cc16", "padrao": "neon"},
    "Oceano Profundo": {"cabeca": "#7dd3fc", "corpo": "#0369a1", "detalhe": "#2dd4bf", "brilho": "#0ea5e9", "padrao": "galaxia"},
    "Rubi Imperial": {"cabeca": "#fda4af", "corpo": "#9f1239", "detalhe": "#fde047", "brilho": "#f43f5e", "padrao": "degrade"},
    "Ametista Mística": {"cabeca": "#ddd6fe", "corpo": "#5b21b6", "detalhe": "#f472b6", "brilho": "#8b5cf6", "padrao": "galaxia"},
    "Fogo Azul": {"cabeca": "#e0f2fe", "corpo": "#2563eb", "detalhe": "#38bdf8", "brilho": "#60a5fa", "padrao": "neon"},
    "Ouro & Obsidiana": {"cabeca": "#facc15", "corpo": "#18181b", "detalhe": "#eab308", "brilho": "#facc15", "padrao": "listrado"},
    "Floresta Encantada": {"cabeca": "#86efac", "corpo": "#166534", "detalhe": "#facc15", "brilho": "#4ade80", "padrao": "galaxia"},
    "Pôr do Sol": {"cabeca": "#fde047", "corpo": "#be185d", "detalhe": "#fb923c", "brilho": "#f43f5e", "padrao": "degrade"},
    "Cromado Prata": {"cabeca": "#ffffff", "corpo": "#64748b", "detalhe": "#cbd5e1", "brilho": "#e2e8f0", "padrao": "degrade"},
    "Morango & Creme": {"cabeca": "#fff1f2", "corpo": "#e11d48", "detalhe": "#fda4af", "brilho": "#fb7185", "padrao": "listrado"},
    "Prisma Total": {"cabeca": "#ffffff", "corpo": "#38bdf8", "detalhe": "#f472b6", "brilho": "#facc15", "padrao": "arcoiris"},
}

PADROES_PINTURA = {
    "degrade": "Degradê Suave",
    "listrado": "Listrado",
    "solido": "Cor Sólida",
    "arcoiris": "Arco-Íris Dinâmico",
    "neon": "Neon Pulsante",
    "galaxia": "Galáxia Estrelada",
}

ACESSORIOS_BASE = [
    ("coroa", "👑 Coroa"),
    ("cartola", "🎩 Cartola"),
    ("bone", "🧢 Boné"),
    ("formatura", "🎓 Formatura"),
    ("laco", "🎀 Laço"),
    ("fones", "🎧 Fones DJ"),
    ("unicornio", "🦄 Unicórnio"),
    ("antenas", "📡 Antenas"),
    ("aureola", "😇 Auréola"),
    ("oculos", "🕶️ Óculos"),
    ("visor", "🥽 Visor Cyber"),
    ("monoculo", "🧐 Monóculo"),
    ("bigode", "🥸 Bigode"),
    ("mascara", "🎭 Máscara"),
    ("asas_anjo", "🪽 Asas Anjo"),
    ("asas_morcego", "🦇 Asas Morcego"),
    ("cachecol", "🧣 Cachecol"),
    ("armadura", "🛡️ Armadura"),
    ("rastro", "✨ Rastro"),
    ("aura", "⚡ Aura"),
]

EMOJIS_EXTRAS = [
    "🔥", "❄️", "💎", "🌟", "🍀", "🌙", "☀️", "🪐", "👾", "🤖",
    "🐲", "🦊", "🐺", "🦁", "🐯", "🐼", "🐨", "🐸", "🐙", "🦋",
    "🌸", "🌻", "🍄", "🌵", "🍉", "🍓", "🍒", "🍍", "🍩", "🍭",
    "🎂", "🎈", "🎉", "🏅", "🏆", "🎯", "🔮", "🧿", "🪄", "⚔️",
]

NOMES_EXTRAS = [
    "Chama", "Gelo", "Cristal", "Estrela", "Trevo", "Lua", "Sol", "Cosmos", "Pixel", "Cyber",
    "Dragão", "Raposa", "Lobo", "Leão", "Tigre", "Panda", "Coala", "Sapo", "Polvo", "Borboleta",
    "Flor", "Girassol", "Cogumelo", "Cacto", "Melancia", "Morango", "Cereja", "Abacaxi", "Rosquinha", "Pirulito",
    "Festa", "Balão", "Confete", "Medalha", "Troféu", "Alvo", "Prisma", "Amuleto", "Magia", "Lâmina",
]


def construir_100_acessorios() -> list[tuple[str, str]]:
    itens = list(ACESSORIOS_BASE)
    for idx in range(100 - len(ACESSORIOS_BASE)):
        emoji = EMOJIS_EXTRAS[idx % len(EMOJIS_EXTRAS)]
        nome = NOMES_EXTRAS[idx % len(NOMES_EXTRAS)]
        ciclo = (idx // len(EMOJIS_EXTRAS)) + 1
        rotulo = f"{emoji} {nome} v{ciclo}" if ciclo > 1 else f"{emoji} {nome}"
        itens.append((f"ac_{idx + 1:02d}", rotulo))
    return itens[:100]


LISTA_ACESSORIOS = construir_100_acessorios()
CHAVES_ACESSORIOS_VALIDAS = {chave for chave, _ in LISTA_ACESSORIOS}

CATEGORIAS_ACESSORIOS: list[tuple[str, list[str]]] = [
    (
        "👑 Cabeça e Rosto",
        [
            "coroa", "cartola", "bone", "formatura", "laco", "fones",
            "unicornio", "antenas", "aureola", "oculos", "visor",
            "monoculo", "bigode", "mascara",
        ],
    ),
    (
        "✨ Corpo e Efeitos",
        ["asas_anjo", "asas_morcego", "cachecol", "armadura", "rastro", "aura"],
    ),
    (
        "🔥 Elementos e Natureza",
        [
            "ac_01", "ac_02", "ac_03", "ac_04", "ac_05", "ac_06", "ac_07", "ac_08",
            "ac_21", "ac_22", "ac_23", "ac_24",
            "ac_41", "ac_42", "ac_43", "ac_44", "ac_45", "ac_46", "ac_47", "ac_48",
            "ac_61", "ac_62", "ac_63", "ac_64",
            "ac_81", "ac_82", "ac_83", "ac_84",
        ],
    ),
    (
        "🐲 Criaturas e Fantasia",
        [
            "ac_09", "ac_10", "ac_11", "ac_12", "ac_13", "ac_14", "ac_15",
            "ac_16", "ac_17", "ac_18", "ac_19", "ac_20",
            "ac_49", "ac_50", "ac_51", "ac_52", "ac_53", "ac_54", "ac_55",
            "ac_56", "ac_57", "ac_58", "ac_59", "ac_60",
            "ac_85", "ac_86", "ac_87", "ac_88", "ac_89", "ac_90",
        ],
    ),
    (
        "🍓 Comidas e Festa",
        [
            "ac_25", "ac_26", "ac_27", "ac_28", "ac_29", "ac_30", "ac_31", "ac_32", "ac_33",
            "ac_65", "ac_66", "ac_67", "ac_68", "ac_69", "ac_70", "ac_71", "ac_72", "ac_73",
            "ac_91", "ac_92", "ac_93",
        ],
    ),
    (
        "🏆 Itens e Magia",
        [
            "ac_34", "ac_35", "ac_36", "ac_37", "ac_38", "ac_39", "ac_40",
            "ac_74", "ac_75", "ac_76", "ac_77", "ac_78", "ac_79", "ac_80",
            "ac_94", "ac_95", "ac_96", "ac_97", "ac_98", "ac_99", "ac_100",
        ],
    ),
]


def organizar_acessorios_por_categoria() -> list[tuple[str, list[tuple[str, str]]]]:
    mapa_itens = dict(LISTA_ACESSORIOS)
    usados: set[str] = set()
    resultado: list[tuple[str, list[tuple[str, str]]]] = []

    for nome_cat, chaves in CATEGORIAS_ACESSORIOS:
        itens_cat = []
        for chave in chaves:
            if chave in mapa_itens and chave not in usados:
                itens_cat.append((chave, mapa_itens[chave]))
                usados.add(chave)
        if itens_cat:
            resultado.append((nome_cat, itens_cat))

    restantes = [(k, v) for k, v in LISTA_ACESSORIOS if k not in usados]
    if restantes:
        resultado.append(("📦 Outros Acessórios", restantes))

    return resultado


CATEGORIAS_ORGANIZADAS = organizar_acessorios_por_categoria()


def carregar_armazenamento() -> dict:
    padrao = {
        "recorde": 0,
        "ultima_pontuacao": 0,
        "nome": "Cobrinha",
        "musica_id": "lofi_madrugada_yt",
        "volume": 80,
        "paleta": "Arco-Íris Vibrante",
        "cor_cabeca": "#f472b6",
        "cor_corpo": "#38bdf8",
        "cor_detalhe": "#facc15",
        "cor_brilho": "#a855f7",
        "padrao_pintura": "arcoiris",
        "acessorios": ["oculos", "coroa", "rastro"],
    }
    if not ARQUIVO_ARMAZENAMENTO.exists():
        return padrao
    try:
        dados = json.loads(ARQUIVO_ARMAZENAMENTO.read_text(encoding="utf-8"))
        paleta_salva = dados.get("paleta", padrao["paleta"])
        if paleta_salva not in PALETAS_PRONTAS:
            paleta_salva = padrao["paleta"]
        padrao_salvo = dados.get("padrao_pintura", padrao["padrao_pintura"])
        if padrao_salvo not in PADROES_PINTURA:
            padrao_salvo = padrao["padrao_pintura"]
        musica_salva = dados.get("musica_id", padrao["musica_id"])
        if musica_salva not in MAPA_MUSICAS:
            musica_salva = padrao["musica_id"]
        try:
            vol_salvo = int(dados.get("volume", padrao["volume"]))
        except (TypeError, ValueError):
            vol_salvo = padrao["volume"]
        vol_salvo = max(0, min(100, vol_salvo))
        acessorios_salvos = dados.get("acessorios", padrao["acessorios"])
        if not isinstance(acessorios_salvos, list):
            acessorios_salvos = padrao["acessorios"]
        acessorios_filtrados = [a for a in acessorios_salvos if a in CHAVES_ACESSORIOS_VALIDAS]
        nome_salvo = str(dados.get("nome", padrao["nome"])).strip()[:24] or padrao["nome"]
        return {
            "recorde": int(dados.get("recorde", 0)),
            "ultima_pontuacao": int(dados.get("ultima_pontuacao", 0)),
            "nome": nome_salvo,
            "musica_id": musica_salva,
            "volume": vol_salvo,
            "paleta": paleta_salva,
            "cor_cabeca": str(dados.get("cor_cabeca", padrao["cor_cabeca"])),
            "cor_corpo": str(dados.get("cor_corpo", padrao["cor_corpo"])),
            "cor_detalhe": str(dados.get("cor_detalhe", padrao["cor_detalhe"])),
            "cor_brilho": str(dados.get("cor_brilho", padrao["cor_brilho"])),
            "padrao_pintura": padrao_salvo,
            "acessorios": acessorios_filtrados,
        }
    except (json.JSONDecodeError, OSError, ValueError):
        return padrao


def salvar_armazenamento(dados: dict) -> None:
    ARQUIVO_ARMAZENAMENTO.write_text(
        json.dumps(dados, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def renderizar_previa_cores_mesmo_tamanho(
    nome_cobra: str,
    cor_cabeca: str,
    cor_corpo: str,
    cor_detalhe: str,
    cor_brilho: str,
    padrao_pintura: str,
    acessorios: list[str],
) -> None:
    nome_seguro = (nome_cobra or "Cobrinha").strip()[:24] or "Cobrinha"
    nome_escapado = nome_seguro.replace("\\", "\\\\").replace('"', '\\"')
    acessorios_json = json.dumps(acessorios)

    previa_html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    display: flex;
    justify-content: center;
    align-items: center;
    background: transparent;
    font-family: system-ui, -apple-system, sans-serif;
    color: #f8fafc;
    user-select: none;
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
  }
</style>
</head>
<body>
  <div class="wrapper">
    <canvas id="campo-previa" width="640" height="640"></canvas>
  </div>

<script>
(() => {
  const canvas = document.getElementById("campo-previa");
  const ctx = canvas.getContext("2d");

  const NOME_COBRA = "__NOME_COBRA__";
  const COR_CABECA = "__COR_CABECA__";
  const COR_CORPO = "__COR_CORPO__";
  const COR_DETALHE = "__COR_DETALHE__";
  const COR_BRILHO = "__COR_BRILHO__";
  const PADRAO_PINTURA = "__PADRAO_PINTURA__";
  const ACESSORIOS = new Set(__ACESSORIOS__);

  const PALETA_ARCO_IRIS = ["#f43f5e", "#fb923c", "#facc15", "#4ade80", "#38bdf8", "#a855f7"];
  const RAIO_NO = 9.5;
  const PASSO_NO = 6.2;
  const QTD_NOS = 26;

  function hexParaRgb(hex) {
    const limpo = hex.replace("#", "");
    const num = parseInt(limpo, 16);
    return {
      r: (num >> 16) & 255,
      g: (num >> 8) & 255,
      b: num & 255
    };
  }

  function misturarCores(hexA, hexB, fator) {
    const a = hexParaRgb(hexA);
    const b = hexParaRgb(hexB);
    const r = Math.round(a.r + (b.r - a.r) * fator);
    const g = Math.round(a.g + (b.g - a.g) * fator);
    const bl = Math.round(a.b + (b.b - a.b) * fator);
    return `rgb(${r}, ${g}, ${bl})`;
  }

  function corSegmentoJogador(indice, total, agoraMs) {
    if (PADRAO_PINTURA === "arcoiris") {
      const desloc = Math.floor(agoraMs * 0.012);
      const idx = (Math.floor(indice / 2) + desloc) % PALETA_ARCO_IRIS.length;
      return PALETA_ARCO_IRIS[idx];
    }
    if (PADRAO_PINTURA === "solido") {
      return COR_CORPO;
    }
    if (PADRAO_PINTURA === "listrado") {
      return Math.floor(indice / 3) % 2 === 0 ? COR_CORPO : COR_DETALHE;
    }
    if (PADRAO_PINTURA === "degrade") {
      const t = total > 1 ? indice / (total - 1) : 0;
      return misturarCores(COR_CABECA, COR_CORPO, t);
    }
    if (PADRAO_PINTURA === "neon") {
      const pulso = 0.5 + 0.5 * Math.sin(agoraMs * 0.01 - indice * 0.35);
      return misturarCores(COR_CORPO, COR_DETALHE, pulso);
    }
    if (PADRAO_PINTURA === "galaxia") {
      if (indice % 5 === 0) return "#ffffff";
      const t = 0.5 + 0.5 * Math.sin(indice * 0.25);
      return misturarCores(COR_CORPO, COR_DETALHE, t);
    }
    return indice % 5 === 0 ? COR_DETALHE : COR_CORPO;
  }

  function desenharGradeHexagonal(deslocX, deslocY) {
    ctx.fillStyle = "#121318";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    const raioHex = 18;
    const dx = raioHex * 1.5;
    const dy = raioHex * Math.sqrt(3);

    const offsetX = ((deslocX % dx) + dx) % dx;
    const offsetY = ((deslocY % dy) + dy) % dy;
    const baseCol = Math.floor(deslocX / dx);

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

  function desenharAcessorios(telaCabeca, angulo) {
    ctx.save();
    ctx.translate(telaCabeca.x, telaCabeca.y);
    ctx.rotate(angulo);

    if (ACESSORIOS.has("asas_anjo")) {
      ctx.fillStyle = "rgba(248, 250, 252, 0.88)";
      ctx.beginPath();
      ctx.moveTo(-4, -RAIO_NO);
      ctx.quadraticCurveTo(-15, -RAIO_NO - 15, -2, -RAIO_NO - 17);
      ctx.quadraticCurveTo(4, -RAIO_NO - 8, 1, -RAIO_NO);
      ctx.fill();

      ctx.beginPath();
      ctx.moveTo(-4, RAIO_NO);
      ctx.quadraticCurveTo(-15, RAIO_NO + 15, -2, RAIO_NO + 17);
      ctx.quadraticCurveTo(4, RAIO_NO + 8, 1, RAIO_NO);
      ctx.fill();
    }

    if (ACESSORIOS.has("asas_morcego")) {
      ctx.fillStyle = "#312e81";
      ctx.strokeStyle = "#a855f7";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.moveTo(-4, -RAIO_NO);
      ctx.lineTo(-14, -RAIO_NO - 14);
      ctx.lineTo(-7, -RAIO_NO - 11);
      ctx.lineTo(-2, -RAIO_NO - 15);
      ctx.lineTo(2, -RAIO_NO);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      ctx.beginPath();
      ctx.moveTo(-4, RAIO_NO);
      ctx.lineTo(-14, RAIO_NO + 14);
      ctx.lineTo(-7, RAIO_NO + 11);
      ctx.lineTo(-2, RAIO_NO + 15);
      ctx.lineTo(2, RAIO_NO);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }

    if (ACESSORIOS.has("cachecol")) {
      ctx.fillStyle = "#ef4444";
      ctx.fillRect(-7, -RAIO_NO, 5, RAIO_NO * 2);
      ctx.fillStyle = "#facc15";
      ctx.fillRect(-6, -RAIO_NO, 2, RAIO_NO * 2);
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

    if (ACESSORIOS.has("unicornio")) {
      ctx.fillStyle = "#fde047";
      ctx.strokeStyle = "#f472b6";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.moveTo(7, -3.5);
      ctx.lineTo(20, 0);
      ctx.lineTo(7, 3.5);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }

    if (ACESSORIOS.has("laco")) {
      ctx.fillStyle = "#f43f5e";
      ctx.beginPath();
      ctx.moveTo(-2, -RAIO_NO - 2);
      ctx.lineTo(-7, -RAIO_NO - 7);
      ctx.lineTo(-7, -RAIO_NO + 2);
      ctx.closePath();
      ctx.fill();
      ctx.beginPath();
      ctx.moveTo(-2, -RAIO_NO - 2);
      ctx.lineTo(3, -RAIO_NO - 7);
      ctx.lineTo(3, -RAIO_NO + 2);
      ctx.closePath();
      ctx.fill();
    }

    if (ACESSORIOS.has("mascara")) {
      ctx.fillStyle = "#18181b";
      ctx.fillRect(0, -RAIO_NO + 0.5, 6, RAIO_NO * 2 - 1);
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

    if (ACESSORIOS.has("visor")) {
      ctx.fillStyle = "rgba(34, 211, 238, 0.78)";
      ctx.strokeStyle = "#f8fafc";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.roundRect(1, -8, 7, 16, 3);
      ctx.fill();
      ctx.stroke();
    }

    if (ACESSORIOS.has("monoculo")) {
      ctx.strokeStyle = "#facc15";
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.arc(4, 4.5, 3.6, 0, Math.PI * 2);
      ctx.stroke();
    }

    if (ACESSORIOS.has("bigode")) {
      ctx.fillStyle = "#27272a";
      ctx.beginPath();
      ctx.ellipse(8.5, -3.2, 2.2, 4.2, 0.35, 0, Math.PI * 2);
      ctx.ellipse(8.5, 3.2, 2.2, 4.2, -0.35, 0, Math.PI * 2);
      ctx.fill();
    }

    if (ACESSORIOS.has("fones")) {
      ctx.fillStyle = "#ef4444";
      ctx.fillRect(-3, -RAIO_NO - 3, 6, 4);
      ctx.fillRect(-3, RAIO_NO - 1, 6, 4);
      ctx.strokeStyle = "#e4e4e7";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(0, 0, RAIO_NO + 1.5, -Math.PI / 2, Math.PI / 2, true);
      ctx.stroke();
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

    if (ACESSORIOS.has("cartola")) {
      ctx.fillStyle = "#18181b";
      ctx.strokeStyle = "#e4e4e7";
      ctx.lineWidth = 1.2;
      ctx.fillRect(-7, -RAIO_NO - 2, 14, 2.5);
      ctx.fillRect(-4.5, -RAIO_NO - 11, 9, 9);
      ctx.strokeRect(-4.5, -RAIO_NO - 11, 9, 9);
      ctx.fillStyle = "#ef4444";
      ctx.fillRect(-4.5, -RAIO_NO - 4.5, 9, 2);
    }

    if (ACESSORIOS.has("bone")) {
      ctx.fillStyle = "#2563eb";
      ctx.beginPath();
      ctx.arc(-1, -RAIO_NO - 1, 6, Math.PI, 0);
      ctx.fill();
      ctx.fillRect(2, -RAIO_NO - 2.5, 8, 2.2);
    }

    if (ACESSORIOS.has("formatura")) {
      ctx.fillStyle = "#09090b";
      ctx.fillRect(-7, -RAIO_NO - 5, 14, 3);
      ctx.strokeStyle = "#facc15";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.moveTo(4, -RAIO_NO - 4);
      ctx.lineTo(7, -RAIO_NO + 2);
      ctx.stroke();
    }

    if (ACESSORIOS.has("aureola")) {
      ctx.strokeStyle = "#fef08a";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.ellipse(-2, -RAIO_NO - 8, 7, 2.5, 0, 0, Math.PI * 2);
      ctx.stroke();
    }

    ctx.restore();
  }

  function loop(agoraMs) {
    const t = agoraMs * 0.0022;
    const cx = canvas.width / 2;
    const cy = canvas.height / 2;
    const cabX = cx + Math.cos(t * 0.8) * 32;
    const cabY = cy + Math.sin(t * 1.3) * 24;
    const angulo = Math.atan2(Math.cos(t * 1.3) * 24 * 1.3, -Math.sin(t * 0.8) * 32 * 0.8);

    desenharGradeHexagonal(t * 26, t * 18);

    const nos = [];
    for (let i = 0; i < QTD_NOS; i++) {
      const dist = i * PASSO_NO;
      const onda = Math.sin(t * 2.2 - i * 0.34) * 14;
      const px = cabX - Math.cos(angulo) * dist - Math.sin(angulo) * onda;
      const py = cabY - Math.sin(angulo) * dist + Math.cos(angulo) * onda;
      nos.push({ x: px, y: py });
    }

    if (ACESSORIOS.has("rastro")) {
      for (let i = 1; i <= 10; i++) {
        const frac = i / 10;
        const rx = cabX - Math.cos(angulo) * (i * 8);
        const ry = cabY - Math.sin(angulo) * (i * 8);
        ctx.beginPath();
        ctx.arc(rx, ry, RAIO_NO * 0.55 * frac, 0, Math.PI * 2);
        ctx.fillStyle = i % 2 === 0 ? COR_CABECA : COR_DETALHE;
        ctx.globalAlpha = frac * 0.35;
        ctx.fill();
      }
      ctx.globalAlpha = 1;
    }

    ctx.save();
    if (ACESSORIOS.has("aura")) {
      ctx.save();
      ctx.strokeStyle = COR_BRILHO;
      ctx.globalAlpha = 0.45 + 0.25 * Math.sin(agoraMs * 0.01);
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.arc(cabX, cabY, RAIO_NO + 9, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }

    ctx.shadowColor = COR_BRILHO;
    ctx.shadowBlur = 14;

    for (let i = nos.length - 1; i >= 0; i--) {
      const afunilamento = i > nos.length - 7 ? Math.max(0.55, (nos.length - i) / 7) : 1;
      const r = (i === 0 ? RAIO_NO + 1.2 : RAIO_NO) * afunilamento;
      ctx.beginPath();
      ctx.arc(nos[i].x, nos[i].y, r, 0, Math.PI * 2);
      ctx.fillStyle = i === 0 ? COR_CABECA : corSegmentoJogador(i, nos.length, agoraMs);
      ctx.fill();

      if (ACESSORIOS.has("armadura") && i % 2 === 1) {
        ctx.strokeStyle = "#cbd5e1";
        ctx.lineWidth = 1.5;
        ctx.stroke();
      }
    }

    ctx.shadowBlur = 0;

    const perpX = -Math.sin(angulo) * 4.5;
    const perpY = Math.cos(angulo) * 4.5;
    const fwdX = Math.cos(angulo) * 3.2;
    const fwdY = Math.sin(angulo) * 3.2;

    for (const sinal of [-1, 1]) {
      const ox = cabX + fwdX + perpX * sinal;
      const oy = cabY + fwdY + perpY * sinal;
      ctx.beginPath();
      ctx.arc(ox, oy, 3.6, 0, Math.PI * 2);
      ctx.fillStyle = "#ffffff";
      ctx.fill();

      ctx.beginPath();
      ctx.arc(ox + Math.cos(angulo) * 1.2, oy + Math.sin(angulo) * 1.2, 1.8, 0, Math.PI * 2);
      ctx.fillStyle = "#09090b";
      ctx.fill();
    }

    desenharAcessorios({ x: cabX, y: cabY }, angulo);

    ctx.font = "bold 12px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillStyle = "#f8fafc";
    ctx.shadowColor = "#09090b";
    ctx.shadowBlur = 6;
    ctx.fillText(NOME_COBRA, cabX, cabY - RAIO_NO - 16);
    ctx.restore();

    requestAnimationFrame(loop);
  }

  requestAnimationFrame(loop);
})();
</script>
</body>
</html>"""

    html_pronto = (
        previa_html.replace("__NOME_COBRA__", nome_escapado)
        .replace("__COR_CABECA__", cor_cabeca)
        .replace("__COR_CORPO__", cor_corpo)
        .replace("__COR_DETALHE__", cor_detalhe)
        .replace("__COR_BRILHO__", cor_brilho)
        .replace("__PADRAO_PINTURA__", padrao_pintura)
        .replace("__ACESSORIOS__", acessorios_json)
    )
    components.html(html_pronto, height=660)


if "storage" not in st.session_state:
    st.session_state.storage = carregar_armazenamento()

if "nome_cobra" not in st.session_state:
    st.session_state.nome_cobra = st.session_state.storage["nome"]

if "musica_id" not in st.session_state:
    st.session_state.musica_id = st.session_state.storage["musica_id"]

if "volume_musica" not in st.session_state:
    st.session_state.volume_musica = st.session_state.storage["volume"]

if "audio_custom_data_url" not in st.session_state:
    st.session_state.audio_custom_data_url = ""

if "audio_custom_nome" not in st.session_state:
    st.session_state.audio_custom_nome = ""

for campo in ["paleta", "cor_cabeca", "cor_corpo", "cor_detalhe", "cor_brilho", "padrao_pintura"]:
    if campo not in st.session_state:
        st.session_state[campo] = st.session_state.storage[campo]

if "acessorios_selecionados" not in st.session_state:
    st.session_state.acessorios_selecionados = list(st.session_state.storage["acessorios"])

if "na_tela_inicial" not in st.session_state:
    st.session_state.na_tela_inicial = True

if "partida_id" not in st.session_state:
    st.session_state.partida_id = 0

if "placar_atual" not in st.session_state:
    st.session_state.placar_atual = 0


def cor_aleatoria_hex() -> str:
    return f"#{random.randint(0, 0xFFFFFF):06x}"


def salvar_preferencias() -> None:
    nome_limpo = (st.session_state.nome_cobra or "").strip()[:24] or "Cobrinha"
    st.session_state.nome_cobra = nome_limpo
    st.session_state.storage["nome"] = nome_limpo
    st.session_state.storage["musica_id"] = st.session_state.musica_id
    st.session_state.storage["volume"] = int(st.session_state.volume_musica)
    st.session_state.storage["paleta"] = st.session_state.paleta
    st.session_state.storage["cor_cabeca"] = st.session_state.cor_cabeca
    st.session_state.storage["cor_corpo"] = st.session_state.cor_corpo
    st.session_state.storage["cor_detalhe"] = st.session_state.cor_detalhe
    st.session_state.storage["cor_brilho"] = st.session_state.cor_brilho
    st.session_state.storage["padrao_pintura"] = st.session_state.padrao_pintura
    st.session_state.storage["acessorios"] = list(st.session_state.acessorios_selecionados)
    salvar_armazenamento(st.session_state.storage)


st.title("🐍 Snake Arena Hex")

topo1, topo2 = st.columns(2)
with topo1:
    st.metric("Placar atual", st.session_state.placar_atual)
with topo2:
    st.metric("Recorde", st.session_state.storage["recorde"])

if st.session_state.na_tela_inicial:
    st.subheader("Tela Inicial — Amostra da Cobrinha (Mesmo Tamanho do Jogo), Músicas e Categorias de Acessórios")

    ids_musicas = [m["id"] for m in MUSICAS_DISPONIVEIS]
    musica_escolhida = st.selectbox(
        "Escolha a música (com internet ou modo offline)",
        options=ids_musicas,
        format_func=lambda mid: MAPA_MUSICAS[mid]["titulo"],
        index=ids_musicas.index(st.session_state.musica_id),
    )
    st.session_state.musica_id = musica_escolhida

    arquivo_audio = st.file_uploader(
        "Opcional (100% offline): envie um arquivo de música salvo no aparelho (.mp3, .wav, .ogg, .m4a)",
        type=["mp3", "wav", "ogg", "m4a"],
    )
    if arquivo_audio is not None:
        raw_bytes = arquivo_audio.getvalue()
        mime = arquivo_audio.type or "audio/mpeg"
        b64 = base64.b64encode(raw_bytes).decode("ascii")
        st.session_state.audio_custom_data_url = f"data:{mime};base64,{b64}"
        st.session_state.audio_custom_nome = arquivo_audio.name
        st.success(f"Música local carregada: {arquivo_audio.name}")
    elif st.session_state.audio_custom_nome:
        st.info(f"Música local pronta: {st.session_state.audio_custom_nome}")
        if st.button("Remover música enviada"):
            st.session_state.audio_custom_data_url = ""
            st.session_state.audio_custom_nome = ""
            st.rerun()

    vol_inicial = st.slider(
        "Volume inicial da música (%)",
        min_value=0,
        max_value=100,
        value=int(st.session_state.volume_musica),
        step=5,
    )
    st.session_state.volume_musica = int(vol_inicial)

    nome_digitado = st.text_input(
        "Escolha o nome da sua cobrinha",
        value=st.session_state.nome_cobra,
        max_chars=24,
        placeholder="Ex.: Relâmpago, Nebulosa, Mestre...",
    )
    st.session_state.nome_cobra = nome_digitado

    col_pal, col_rand = st.columns([3, 1])
    with col_pal:
        nomes_paletas = list(PALETAS_PRONTAS.keys())
        paleta_escolhida = st.selectbox(
            "Tema de cores pronto (ou escolha 'Personalizada')",
            options=nomes_paletas,
            index=nomes_paletas.index(st.session_state.paleta),
        )
        if paleta_escolhida != st.session_state.paleta:
            st.session_state.paleta = paleta_escolhida
            if paleta_escolhida != "Personalizada (Escolher Cores)":
                cfg = PALETAS_PRONTAS[paleta_escolhida]
                st.session_state.cor_cabeca = cfg["cabeca"]
                st.session_state.cor_corpo = cfg["corpo"]
                st.session_state.cor_detalhe = cfg["detalhe"]
                st.session_state.cor_brilho = cfg["brilho"]
                st.session_state.padrao_pintura = cfg["padrao"]
            st.rerun()

    with col_rand:
        st.write("")
        st.write("")
        if st.button("🎲 Aleatório", use_container_width=True):
            st.session_state.paleta = "Personalizada (Escolher Cores)"
            st.session_state.cor_cabeca = cor_aleatoria_hex()
            st.session_state.cor_corpo = cor_aleatoria_hex()
            st.session_state.cor_detalhe = cor_aleatoria_hex()
            st.session_state.cor_brilho = cor_aleatoria_hex()
            st.session_state.padrao_pintura = random.choice(list(PADROES_PINTURA.keys()))
            qtd_sorteada = random.randint(2, 8)
            st.session_state.acessorios_selecionados = random.sample(
                [item[0] for item in LISTA_ACESSORIOS],
                k=qtd_sorteada,
            )
            st.rerun()

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        nova_cab = st.color_picker("Cabeça", value=st.session_state.cor_cabeca)
    with c2:
        novo_corpo = st.color_picker("Corpo", value=st.session_state.cor_corpo)
    with c3:
        novo_det = st.color_picker("Detalhe", value=st.session_state.cor_detalhe)
    with c4:
        novo_brilho = st.color_picker("Brilho", value=st.session_state.cor_brilho)

    if (
        nova_cab != st.session_state.cor_cabeca
        or novo_corpo != st.session_state.cor_corpo
        or novo_det != st.session_state.cor_detalhe
        or novo_brilho != st.session_state.cor_brilho
    ):
        st.session_state.cor_cabeca = nova_cab
        st.session_state.cor_corpo = novo_corpo
        st.session_state.cor_detalhe = novo_det
        st.session_state.cor_brilho = novo_brilho
        st.session_state.paleta = "Personalizada (Escolher Cores)"

    chaves_padroes = list(PADROES_PINTURA.keys())
    padrao_escolhido = st.selectbox(
        "Estilo de pintura do corpo",
        options=chaves_padroes,
        format_func=lambda k: PADROES_PINTURA[k],
        index=chaves_padroes.index(st.session_state.padrao_pintura),
    )
    st.session_state.padrao_pintura = padrao_escolhido

    st.markdown("**Amostra ao vivo de como vai ficar a cobrinha (mesmo tamanho do campo de jogo):**")
    renderizar_previa_cores_mesmo_tamanho(
        nome_cobra=st.session_state.nome_cobra,
        cor_cabeca=st.session_state.cor_cabeca,
        cor_corpo=st.session_state.cor_corpo,
        cor_detalhe=st.session_state.cor_detalhe,
        cor_brilho=st.session_state.cor_brilho,
        padrao_pintura=st.session_state.padrao_pintura,
        acessorios=st.session_state.acessorios_selecionados,
    )

    st.write(
        f"Acessórios por categoria ({len(LISTA_ACESSORIOS)} disponíveis — "
        f"{len(st.session_state.acessorios_selecionados)} selecionados):"
    )
    acessorios_atuais = set(st.session_state.acessorios_selecionados)
    novos_acessorios = []

    for idx_cat, (nome_categoria, itens_categoria) in enumerate(CATEGORIAS_ORGANIZADAS):
        marcados_na_cat = sum(1 for chave_ac, _ in itens_categoria if chave_ac in acessorios_atuais)
        with st.expander(
            f"{nome_categoria} ({marcados_na_cat}/{len(itens_categoria)} selecionados)",
            expanded=(idx_cat < 2),
        ):
            for i in range(0, len(itens_categoria), 4):
                cols = st.columns(4)
                for j in range(4):
                    if i + j < len(itens_categoria):
                        chave_ac, label_ac = itens_categoria[i + j]
                        with cols[j]:
                            marcado = st.checkbox(
                                label_ac,
                                value=chave_ac in acessorios_atuais,
                                key=f"chk_ac_{chave_ac}",
                            )
                            if marcado:
                                novos_acessorios.append(chave_ac)

    st.session_state.acessorios_selecionados = novos_acessorios

    st.caption(
        "PC: Mouse ou Setas/WASD = mover | Clique esq. = TURBO | 1, 2, 3 = poderes | - e + = volume. "
        "Celular: Joystick/toque = mover | Botão TURBO, botões 1, 2, 3 e controles de volume."
    )

    if st.button("Iniciar jogo", type="primary", use_container_width=True):
        salvar_preferencias()
        st.session_state.placar_atual = 0
        st.session_state.partida_id += 1
        st.session_state.na_tela_inicial = False
        st.rerun()

else:
    nome_seguro = (st.session_state.nome_cobra or "Cobrinha").strip()[:24] or "Cobrinha"
    acessorios_json = json.dumps(st.session_state.acessorios_selecionados)
    musica_cfg = MAPA_MUSICAS.get(st.session_state.musica_id, MAPA_MUSICAS["sem_musica"])
    vol_seguro = max(0, min(100, int(st.session_state.volume_musica)))
    yt_id = musica_cfg.get("youtube_id", "")
    bpm_musica = int(musica_cfg.get("bpm", 0))
    notas_musica_json = json.dumps(musica_cfg.get("notas", []))

    usando_custom = bool(st.session_state.audio_custom_data_url)
    titulo_exibido = (
        f"💾 {st.session_state.audio_custom_nome}"
        if usando_custom
        else musica_cfg["titulo"]
    )
    yt_id_efetivo = "" if usando_custom else yt_id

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
  .barra-som {
    width: 100%;
    max-width: 640px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    padding: 8px 12px;
    margin-bottom: 6px;
    border-radius: 10px;
    background: #141418;
    border: 1px solid #3f3f46;
    font-size: 12px;
  }
  .faixa-nome {
    flex: 1 1 180px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    color: #e4e4e7;
    font-weight: 600;
  }
  .controles-som {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .btn-som {
    padding: 5px 10px;
    border-radius: 7px;
    border: 1px solid #3f3f46;
    background: #27272a;
    color: #f8fafc;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    touch-action: manipulation;
  }
  .btn-tocar {
    border-color: #22c55e;
    background: #14532d;
    color: #dcfce7;
  }
  .btn-som.ativo {
    border-color: #facc15;
    color: #fde047;
  }
  .slider-vol {
    width: 82px;
    accent-color: #38bdf8;
    cursor: pointer;
  }
  .vol-num {
    min-width: 36px;
    text-align: right;
    font-weight: 700;
    color: #38bdf8;
  }
  #yt-audio-oculto {
    position: fixed;
    width: 1px;
    height: 1px;
    opacity: 0.001;
    pointer-events: none;
    overflow: hidden;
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
  <div class="barra-som">
    <span class="faixa-nome" id="label-musica">__TITULO_MUSICA__</span>
    <div class="controles-som">
      <button class="btn-som btn-tocar" id="btn-playpause" type="button">▶ Tocar</button>
      <button class="btn-som" id="btn-vol-menos" type="button">🔉 -</button>
      <input class="slider-vol" id="slider-vol" type="range" min="0" max="100" step="5" value="__VOLUME_INICIAL__" />
      <button class="btn-som" id="btn-vol-mais" type="button">🔊 +</button>
      <span class="vol-num" id="label-vol">__VOLUME_INICIAL__%</span>
      <button class="btn-som" id="btn-mudo" type="button">🔇</button>
    </div>
  </div>

  <div id="yt-audio-oculto"><div id="yt-player"></div></div>
  <audio id="audio-local" loop preload="auto"></audio>

  <div class="hud">
    <span>Jogador: <strong id="hud-nome">Cobrinha</strong></span>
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

  <div class="aviso-bau" id="aviso-bau">Toque na tela ou clique em "▶ Tocar" para iniciar o som!</div>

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
  <div class="dica">PC: teclas 1, 2 e 3 = poderes | - e + = volume | Celular: botões, joystick e TURBO</div>

<script>
(() => {
  // Partida __PARTIDA_ID__
  const canvas = document.getElementById("campo");
  const ctx = canvas.getContext("2d");
  const hudNome = document.getElementById("hud-nome");
  const hudPlacar = document.getElementById("hud-placar");
  const hudTam = document.getElementById("hud-tam");
  const hudTurbo = document.getElementById("hud-turbo");
  const hudBaus = document.getElementById("hud-baus");
  const avisoBau = document.getElementById("aviso-bau");

  const btnPlayPause = document.getElementById("btn-playpause");
  const btnVolMenos = document.getElementById("btn-vol-menos");
  const btnVolMais = document.getElementById("btn-vol-mais");
  const sliderVol = document.getElementById("slider-vol");
  const labelVol = document.getElementById("label-vol");
  const btnMudo = document.getElementById("btn-mudo");
  const audioLocal = document.getElementById("audio-local");

  const btnP1 = document.getElementById("btn-p1");
  const btnP2 = document.getElementById("btn-p2");
  const btnP3 = document.getElementById("btn-p3");
  const mobP1 = document.getElementById("mob-p1");
  const mobP2 = document.getElementById("mob-p2");
  const mobP3 = document.getElementById("mob-p3");
  const mobTurbo = document.getElementById("mob-turbo");
  const joystickBase = document.getElementById("joystick-base");
  const joystickKnob = document.getElementById("joystick-knob");

  const NOME_COBRA = "__NOME_COBRA__";
  const COR_CABECA = "__COR_CABECA__";
  const COR_CORPO = "__COR_CORPO__";
  const COR_DETALHE = "__COR_DETALHE__";
  const COR_BRILHO = "__COR_BRILHO__";
  const PADRAO_PINTURA = "__PADRAO_PINTURA__";
  const ACESSORIOS = new Set(__ACESSORIOS__);
  const VOLUME_INICIAL = Number("__VOLUME_INICIAL__") || 80;
  const YOUTUBE_ID = "__YOUTUBE_ID__";
  const BPM_MUSICA = Number("__BPM_MUSICA__") || 0;
  const NOTAS_MUSICA = __NOTAS_MUSICA__;
  const AUDIO_CUSTOM_URL = "__AUDIO_CUSTOM_URL__";

  let ytPlayer = null;
  let ytPronto = false;
  let audioCtx = null;
  let masterGain = null;
  let timerBatida = null;
  let passoAudio = 0;
  let volumeAtual = Math.max(0, Math.min(100, VOLUME_INICIAL));
  let mudoAtivo = false;
  let musicaTocando = false;

  const temAudioCustom = AUDIO_CUSTOM_URL.length > 0;
  const temYoutube = !temAudioCustom && YOUTUBE_ID.length > 0;
  const temBatidaSint = !temAudioCustom && !temYoutube && BPM_MUSICA > 0 && NOTAS_MUSICA.length > 0;
  const temQualquerSom = temAudioCustom || temYoutube || temBatidaSint;

  if (temAudioCustom) {
    audioLocal.src = AUDIO_CUSTOM_URL;
  }

  function atualizarBotaoPlayUi() {
    if (!temQualquerSom) {
      btnPlayPause.textContent = "Sem som";
      btnPlayPause.disabled = true;
      btnVolMenos.disabled = true;
      btnVolMais.disabled = true;
      btnMudo.disabled = true;
      sliderVol.disabled = true;
      return;
    }
    btnPlayPause.textContent = musicaTocando ? "⏸ Pausar" : "▶ Tocar";
  }

  function aplicarVolumeGeral() {
    sliderVol.value = String(volumeAtual);
    labelVol.textContent = mudoAtivo ? "0%" : `${volumeAtual}%`;
    btnMudo.className = mudoAtivo || volumeAtual === 0 ? "btn-som ativo" : "btn-som";

    const nivel = mudoAtivo ? 0 : volumeAtual / 100;

    if (temAudioCustom) {
      audioLocal.muted = mudoAtivo;
      audioLocal.volume = nivel;
    }

    if (temYoutube && ytPlayer && ytPronto) {
      try {
        if (mudoAtivo || volumeAtual === 0) {
          ytPlayer.mute();
        } else {
          ytPlayer.unMute();
          ytPlayer.setVolume(volumeAtual);
        }
      } catch (_) {}
    }

    if (masterGain && audioCtx) {
      const ganho = (mudoAtivo || !musicaTocando) ? 0 : nivel * 0.9;
      masterGain.gain.setValueAtTime(ganho, audioCtx.currentTime);
    }
  }

  function tocarPassoSint() {
    if (!temBatidaSint || !audioCtx || !masterGain || !musicaTocando || mudoAtivo || volumeAtual === 0) return;
    if (audioCtx.state !== "running") return;

    const agora = audioCtx.currentTime;
    const freq = NOTAS_MUSICA[passoAudio % NOTAS_MUSICA.length];

    const osc = audioCtx.createOscillator();
    const env = audioCtx.createGain();
    osc.type = "sawtooth";
    osc.frequency.setValueAtTime(freq, agora);
    env.gain.setValueAtTime(0.001, agora);
    env.gain.exponentialRampToValueAtTime(0.35, agora + 0.015);
    env.gain.exponentialRampToValueAtTime(0.001, agora + 0.22);
    osc.connect(env);
    env.connect(masterGain);
    osc.start(agora);
    osc.stop(agora + 0.23);

    if (passoAudio % 2 === 0) {
      const kick = audioCtx.createOscillator();
      const kEnv = audioCtx.createGain();
      kick.type = "sine";
      kick.frequency.setValueAtTime(140, agora);
      kick.frequency.exponentialRampToValueAtTime(45, agora + 0.14);
      kEnv.gain.setValueAtTime(0.85, agora);
      kEnv.gain.exponentialRampToValueAtTime(0.001, agora + 0.15);
      kick.connect(kEnv);
      kEnv.connect(masterGain);
      kick.start(agora);
      kick.stop(agora + 0.16);
    }

    passoAudio += 1;
  }

  function iniciarSomAgora() {
    if (!temQualquerSom) return;

    if (temAudioCustom) {
      musicaTocando = true;
      aplicarVolumeGeral();
      audioLocal.play().then(() => {
        atualizarBotaoPlayUi();
      }).catch(() => {
        musicaTocando = false;
        atualizarBotaoPlayUi();
      });
      return;
    }

    if (temYoutube) {
      musicaTocando = true;
      atualizarBotaoPlayUi();
      if (ytPlayer && ytPronto) {
        aplicarVolumeGeral();
        try { ytPlayer.playVideo(); } catch (_) {}
      }
      return;
    }

    if (temBatidaSint) {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return;
      if (!audioCtx) {
        audioCtx = new Ctx();
        masterGain = audioCtx.createGain();
        masterGain.connect(audioCtx.destination);
      }
      if (audioCtx.state === "suspended") {
        audioCtx.resume().catch(() => {});
      }
      musicaTocando = true;
      aplicarVolumeGeral();
      atualizarBotaoPlayUi();

      if (!timerBatida) {
        const intervaloMs = Math.max(120, Math.round((60 / BPM_MUSICA / 2) * 1000));
        tocarPassoSint();
        timerBatida = setInterval(tocarPassoSint, intervaloMs);
      }
    }
  }

  function pausarSomAgora() {
    musicaTocando = false;
    if (temAudioCustom) {
      audioLocal.pause();
    }
    if (temYoutube && ytPlayer && ytPronto) {
      try { ytPlayer.pauseVideo(); } catch (_) {}
    }
    aplicarVolumeGeral();
    atualizarBotaoPlayUi();
  }

  function pararLoopMusicalOffline() {
    musicaTocando = false;
    if (temAudioCustom) {
      audioLocal.pause();
    }
    if (temYoutube && ytPlayer && ytPronto) {
      try { ytPlayer.stopVideo(); } catch (_) {}
    }
    if (timerBatida) {
      clearInterval(timerBatida);
      timerBatida = null;
    }
    if (audioCtx) {
      audioCtx.close().catch(() => {});
      audioCtx = null;
    }
  }

  function alterarVolume(delta) {
    mudoAtivo = false;
    volumeAtual = Math.max(0, Math.min(100, volumeAtual + delta));
    if (!musicaTocando && temQualquerSom) {
      iniciarSomAgora();
    } else {
      aplicarVolumeGeral();
    }
  }

  function alternarMudo() {
    mudoAtivo = !mudoAtivo;
    if (!mudoAtivo && volumeAtual === 0) {
      volumeAtual = 50;
    }
    if (!musicaTocando && temQualquerSom) {
      iniciarSomAgora();
    } else {
      aplicarVolumeGeral();
    }
  }

  function alternarPlayPause() {
    if (!temQualquerSom) return;
    if (musicaTocando) {
      pausarSomAgora();
    } else {
      iniciarSomAgora();
    }
  }

  btnVolMenos.addEventListener("click", () => alterarVolume(-10));
  btnVolMais.addEventListener("click", () => alterarVolume(10));
  btnMudo.addEventListener("click", alternarMudo);
  btnPlayPause.addEventListener("click", alternarPlayPause);

  sliderVol.addEventListener("input", (e) => {
    mudoAtivo = false;
    volumeAtual = Math.max(0, Math.min(100, Number(e.target.value) || 0));
    if (!musicaTocando && temQualquerSom) {
      iniciarSomAgora();
    } else {
      aplicarVolumeGeral();
    }
  });

  if (temYoutube) {
    window.onYouTubeIframeAPIReady = function () {
      ytPlayer = new YT.Player("yt-player", {
        height: "1",
        width: "1",
        videoId: YOUTUBE_ID,
        playerVars: {
          autoplay: 1,
          loop: 1,
          playlist: YOUTUBE_ID,
          controls: 0,
          rel: 0,
          modestbranding: 1,
          playsinline: 1
        },
        events: {
          onReady: function (ev) {
            ytPronto = true;
            aplicarVolumeGeral();
            if (musicaTocando) {
              try { ev.target.playVideo(); } catch (_) {}
            }
          },
          onStateChange: function (ev) {
            if (ev.data === 1) {
              musicaTocando = true;
              atualizarBotaoPlayUi();
            } else if (ev.data === 2) {
              musicaTocando = false;
              atualizarBotaoPlayUi();
            }
          }
        }
      });
    };

    const tag = document.createElement("script");
    tag.src = "https://www.youtube.com/iframe_api";
    document.head.appendChild(tag);
  }

  iniciarSomAgora();
  function desbloquearNoPrimeiroGesto() {
    if (!musicaTocando && temQualquerSom) {
      iniciarSomAgora();
    }
  }
  canvas.addEventListener("pointerdown", desbloquearNoPrimeiroGesto, { passive: true });
  canvas.addEventListener("touchstart", desbloquearNoPrimeiroGesto, { passive: true });
  window.addEventListener("keydown", desbloquearNoPrimeiroGesto, { passive: true });

  aplicarVolumeGeral();
  atualizarBotaoPlayUi();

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

  let estoquePoderes = { ima: 1, luneta: 1, indestrutivel: 1 };
  let poderesAte = { ima: 0, luneta: 0, indestrutivel: 0 };

  function hexParaRgb(hex) {
    const limpo = hex.replace("#", "");
    const num = parseInt(limpo, 16);
    return {
      r: (num >> 16) & 255,
      g: (num >> 8) & 255,
      b: num & 255
    };
  }

  function misturarCores(hexA, hexB, fator) {
    const a = hexParaRgb(hexA);
    const b = hexParaRgb(hexB);
    const r = Math.round(a.r + (b.r - a.r) * fator);
    const g = Math.round(a.g + (b.g - a.g) * fator);
    const bl = Math.round(a.b + (b.b - a.b) * fator);
    return `rgb(${r}, ${g}, ${bl})`;
  }

  function corSegmentoJogador(indice, total, agoraMs) {
    if (PADRAO_PINTURA === "arcoiris") {
      const desloc = Math.floor(agoraMs * 0.012);
      const idx = (Math.floor(indice / 2) + desloc) % PALETA_ARCO_IRIS.length;
      return PALETA_ARCO_IRIS[idx];
    }
    if (PADRAO_PINTURA === "solido") {
      return COR_CORPO;
    }
    if (PADRAO_PINTURA === "listrado") {
      return Math.floor(indice / 3) % 2 === 0 ? COR_CORPO : COR_DETALHE;
    }
    if (PADRAO_PINTURA === "degrade") {
      const t = total > 1 ? indice / (total - 1) : 0;
      return misturarCores(COR_CABECA, COR_CORPO, t);
    }
    if (PADRAO_PINTURA === "neon") {
      const pulso = 0.5 + 0.5 * Math.sin(agoraMs * 0.01 - indice * 0.35);
      return misturarCores(COR_CORPO, COR_DETALHE, pulso);
    }
    if (PADRAO_PINTURA === "galaxia") {
      if (indice % 5 === 0) return "#ffffff";
      const t = 0.5 + 0.5 * Math.sin(indice * 0.25);
      return misturarCores(COR_CORPO, COR_DETALHE, t);
    }
    return indice % 5 === 0 ? COR_DETALHE : COR_CORPO;
  }

  function corSegmentoBot(indice, cobra) {
    if (cobra.arcoiris) {
      const idx = Math.floor(indice / 3) % PALETA_ARCO_IRIS.length;
      return PALETA_ARCO_IRIS[idx];
    }
    return indice % 6 === 0 ? cobra.destaque : cobra.base;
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
    hudNome.textContent = NOME_COBRA;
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
    desbloquearNoPrimeiroGesto();
    turboAlternadoMobile = !turboAlternadoMobile;
    atualizarHud();
  }, { passive: false });

  mobTurbo.addEventListener("click", () => {
    desbloquearNoPrimeiroGesto();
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
    desbloquearNoPrimeiroGesto();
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
    pararLoopMusicalOffline();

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
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", "w", "a", "s", "d", "1", "2", "3", "+", "=", "-", "_"].includes(tecla)) {
      e.preventDefault();
    }
    if (tecla === "+" || tecla === "=") {
      alterarVolume(10);
      return;
    }
    if (tecla === "-" || tecla === "_") {
      alterarVolume(-10);
      return;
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
      if (rastro.length > 34) rastro.shift();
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

    if (ACESSORIOS.has("asas_anjo")) {
      ctx.fillStyle = "rgba(248, 250, 252, 0.88)";
      ctx.beginPath();
      ctx.moveTo(-4, -RAIO_NO);
      ctx.quadraticCurveTo(-15, -RAIO_NO - 15, -2, -RAIO_NO - 17);
      ctx.quadraticCurveTo(4, -RAIO_NO - 8, 1, -RAIO_NO);
      ctx.fill();

      ctx.beginPath();
      ctx.moveTo(-4, RAIO_NO);
      ctx.quadraticCurveTo(-15, RAIO_NO + 15, -2, RAIO_NO + 17);
      ctx.quadraticCurveTo(4, RAIO_NO + 8, 1, RAIO_NO);
      ctx.fill();
    }

    if (ACESSORIOS.has("asas_morcego")) {
      ctx.fillStyle = "#312e81";
      ctx.strokeStyle = "#a855f7";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.moveTo(-4, -RAIO_NO);
      ctx.lineTo(-14, -RAIO_NO - 14);
      ctx.lineTo(-7, -RAIO_NO - 11);
      ctx.lineTo(-2, -RAIO_NO - 15);
      ctx.lineTo(2, -RAIO_NO);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      ctx.beginPath();
      ctx.moveTo(-4, RAIO_NO);
      ctx.lineTo(-14, RAIO_NO + 14);
      ctx.lineTo(-7, RAIO_NO + 11);
      ctx.lineTo(-2, RAIO_NO + 15);
      ctx.lineTo(2, RAIO_NO);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }

    if (ACESSORIOS.has("cachecol")) {
      ctx.fillStyle = "#ef4444";
      ctx.fillRect(-7, -RAIO_NO, 5, RAIO_NO * 2);
      ctx.fillStyle = "#facc15";
      ctx.fillRect(-6, -RAIO_NO, 2, RAIO_NO * 2);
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

    if (ACESSORIOS.has("unicornio")) {
      ctx.fillStyle = "#fde047";
      ctx.strokeStyle = "#f472b6";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.moveTo(7, -3.5);
      ctx.lineTo(20, 0);
      ctx.lineTo(7, 3.5);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }

    if (ACESSORIOS.has("laco")) {
      ctx.fillStyle = "#f43f5e";
      ctx.beginPath();
      ctx.moveTo(-2, -RAIO_NO - 2);
      ctx.lineTo(-7, -RAIO_NO - 7);
      ctx.lineTo(-7, -RAIO_NO + 2);
      ctx.closePath();
      ctx.fill();
      ctx.beginPath();
      ctx.moveTo(-2, -RAIO_NO - 2);
      ctx.lineTo(3, -RAIO_NO - 7);
      ctx.lineTo(3, -RAIO_NO + 2);
      ctx.closePath();
      ctx.fill();
    }

    if (ACESSORIOS.has("mascara")) {
      ctx.fillStyle = "#18181b";
      ctx.fillRect(0, -RAIO_NO + 0.5, 6, RAIO_NO * 2 - 1);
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

    if (ACESSORIOS.has("visor")) {
      ctx.fillStyle = "rgba(34, 211, 238, 0.78)";
      ctx.strokeStyle = "#f8fafc";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.roundRect(1, -8, 7, 16, 3);
      ctx.fill();
      ctx.stroke();
    }

    if (ACESSORIOS.has("monoculo")) {
      ctx.strokeStyle = "#facc15";
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.arc(4, 4.5, 3.6, 0, Math.PI * 2);
      ctx.stroke();
    }

    if (ACESSORIOS.has("bigode")) {
      ctx.fillStyle = "#27272a";
      ctx.beginPath();
      ctx.ellipse(8.5, -3.2, 2.2, 4.2, 0.35, 0, Math.PI * 2);
      ctx.ellipse(8.5, 3.2, 2.2, 4.2, -0.35, 0, Math.PI * 2);
      ctx.fill();
    }

    if (ACESSORIOS.has("fones")) {
      ctx.fillStyle = "#ef4444";
      ctx.fillRect(-3, -RAIO_NO - 3, 6, 4);
      ctx.fillRect(-3, RAIO_NO - 1, 6, 4);
      ctx.strokeStyle = "#e4e4e7";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(0, 0, RAIO_NO + 1.5, -Math.PI / 2, Math.PI / 2, true);
      ctx.stroke();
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

    if (ACESSORIOS.has("cartola")) {
      ctx.fillStyle = "#18181b";
      ctx.strokeStyle = "#e4e4e7";
      ctx.lineWidth = 1.2;
      ctx.fillRect(-7, -RAIO_NO - 2, 14, 2.5);
      ctx.fillRect(-4.5, -RAIO_NO - 11, 9, 9);
      ctx.strokeRect(-4.5, -RAIO_NO - 11, 9, 9);
      ctx.fillStyle = "#ef4444";
      ctx.fillRect(-4.5, -RAIO_NO - 4.5, 9, 2);
    }

    if (ACESSORIOS.has("bone")) {
      ctx.fillStyle = "#2563eb";
      ctx.beginPath();
      ctx.arc(-1, -RAIO_NO - 1, 6, Math.PI, 0);
      ctx.fill();
      ctx.fillRect(2, -RAIO_NO - 2.5, 8, 2.2);
    }

    if (ACESSORIOS.has("formatura")) {
      ctx.fillStyle = "#09090b";
      ctx.fillRect(-7, -RAIO_NO - 5, 14, 3);
      ctx.strokeStyle = "#facc15";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.moveTo(4, -RAIO_NO - 4);
      ctx.lineTo(7, -RAIO_NO + 2);
      ctx.stroke();
    }

    if (ACESSORIOS.has("aureola")) {
      ctx.strokeStyle = "#fef08a";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.ellipse(-2, -RAIO_NO - 8, 7, 2.5, 0, 0, Math.PI * 2);
      ctx.stroke();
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

    if (ehJogador && ACESSORIOS.has("aura")) {
      ctx.save();
      ctx.strokeStyle = COR_BRILHO;
      ctx.globalAlpha = 0.45 + 0.25 * Math.sin(agoraMs * 0.01);
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.arc(cabTela.x, cabTela.y, RAIO_NO + 9, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }

    ctx.shadowColor = estaIndestrutivel ? "#38bdf8" : (turboVisual ? "#facc15" : (ehJogador ? COR_BRILHO : cobra.brilho));
    ctx.shadowBlur = estaIndestrutivel ? 20 : (turboVisual ? 18 : (ehJogador ? 14 : 8));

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
        : (ehJogador ? corSegmentoJogador(i, nos.length, agoraMs) : corSegmentoBot(i, cobra));
      ctx.fill();

      if (ehJogador && ACESSORIOS.has("armadura") && i % 2 === 1) {
        ctx.strokeStyle = "#cbd5e1";
        ctx.lineWidth = 1.5;
        ctx.stroke();
      }

      if (estaIndestrutivel && i % 2 === 0) {
        ctx.strokeStyle = "rgba(125, 211, 252, 0.8)";
        ctx.lineWidth = 1.7;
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
      ctx.save();
      ctx.font = "bold 12px system-ui, sans-serif";
      ctx.textAlign = "center";
      ctx.fillStyle = "#f8fafc";
      ctx.shadowColor = "#09090b";
      ctx.shadowBlur = 6;
      ctx.fillText(NOME_COBRA, cabTela.x, cabTela.y - RAIO_NO - 16);
      ctx.restore();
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
        ctx.arc(pTela.x, pTela.y, RAIO_NO * 0.55 * frac, 0, Math.PI * 2);
        ctx.fillStyle = i % 2 === 0 ? COR_CABECA : COR_DETALHE;
        ctx.globalAlpha = frac * 0.4;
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
      { base: COR_CORPO, destaque: COR_CABECA, brilho: COR_BRILHO, arcoiris: PADRAO_PINTURA === "arcoiris" }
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

    nome_escapado = nome_seguro.replace("\\", "\\\\").replace('"', '\\"')
    titulo_musica_escapado = (
        titulo_exibido
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )

    jogo_html = (
        template_html.replace("__PARTIDA_ID__", str(st.session_state.partida_id))
        .replace("__NOME_COBRA__", nome_escapado)
        .replace("__COR_CABECA__", st.session_state.cor_cabeca)
        .replace("__COR_CORPO__", st.session_state.cor_corpo)
        .replace("__COR_DETALHE__", st.session_state.cor_detalhe)
        .replace("__COR_BRILHO__", st.session_state.cor_brilho)
        .replace("__PADRAO_PINTURA__", st.session_state.padrao_pintura)
        .replace("__ACESSORIOS__", acessorios_json)
        .replace("__VOLUME_INICIAL__", str(vol_seguro))
        .replace("__TITULO_MUSICA__", titulo_musica_escapado)
        .replace("__YOUTUBE_ID__", yt_id_efetivo)
        .replace("__BPM_MUSICA__", str(bpm_musica))
        .replace("__NOTAS_MUSICA__", notas_musica_json)
        .replace("__AUDIO_CUSTOM_URL__", st.session_state.audio_custom_data_url)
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
