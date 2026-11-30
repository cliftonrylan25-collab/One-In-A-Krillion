import random
import re
import streamlit as st
from datetime import datetime

st.set_page_config(page_title="ABYSSAL — Endless Dive", page_icon="🌊", layout="wide", initial_sidebar_state="collapsed")

# -------------------- GAME DATA --------------------
# Each category contains accepted answers grouped by rarity tier.
# Add more answers/categories here to expand the game.
TIERS = [
    ("PLANKTON", 10, "#7da5b5"),
    ("TOO CLEVER", 15, "#8ca6ff"),
    ("SCHOOLER", 30, "#4ee0cf"),
    ("RARE", 60, "#55b9ff"),
    ("DEEP CUT", 85, "#c28cff"),
    ("ONE IN A KRILLION", 100, "#ffd36e"),
]

RAW_QUESTIONS = [
    ("Name a type of cloud", {
        "PLANKTON": ["cumulus", "stratus", "cirrus"],
        "TOO CLEVER": ["nimbus", "altostratus", "altocumulus"],
        "SCHOOLER": ["cumulonimbus", "cirrostratus", "cirrocumulus"],
        "RARE": ["lenticular", "mammatus", "noctilucent"],
        "DEEP CUT": ["asperitas", "pileus", "kelvin helmholtz"],
        "ONE IN A KRILLION": ["polar stratospheric", "nacreous", "fluctus"],
    }),
    ("Name a fruit", {
        "PLANKTON": ["apple", "banana", "orange"],
        "TOO CLEVER": ["pear", "grape", "peach"],
        "SCHOOLER": ["dragon fruit", "persimmon", "guava"],
        "RARE": ["rambutan", "soursop", "salak"],
        "DEEP CUT": ["jabuticaba", "cherimoya", "ackee"],
        "ONE IN A KRILLION": ["miracle berry", "monstera deliciosa", "black sapote"],
    }),
    ("Name a country in Africa", {
        "PLANKTON": ["egypt", "south africa", "nigeria"],
        "TOO CLEVER": ["kenya", "morocco", "ghana"],
        "SCHOOLER": ["namibia", "botswana", "senegal"],
        "RARE": ["lesotho", "eswatini", "djibouti"],
        "DEEP CUT": ["comoros", "eritrea", "sao tome and principe"],
        "ONE IN A KRILLION": ["seychelles", "guinea bissau", "central african republic"],
    }),
    ("Name an animal that lives in the ocean", {
        "PLANKTON": ["shark", "dolphin", "whale"],
        "TOO CLEVER": ["octopus", "jellyfish", "sea turtle"],
        "SCHOOLER": ["manta ray", "moray eel", "sea cucumber"],
        "RARE": ["oarfish", "nautilus", "mola mola"],
        "DEEP CUT": ["gulper eel", "vampire squid", "blobfish"],
        "ONE IN A KRILLION": ["yeti crab", "barreleye", "dumbo octopus"],
    }),
    ("Name a musical instrument", {
        "PLANKTON": ["guitar", "piano", "drums"],
        "TOO CLEVER": ["violin", "trumpet", "flute"],
        "SCHOOLER": ["theremin", "harpsichord", "bassoon"],
        "RARE": ["hurdy gurdy", "sitar", "kalimba"],
        "DEEP CUT": ["nyckelharpa", "glass armonica", "erhu"],
        "ONE IN A KRILLION": ["ondes martenot", "crwth", "tromba marina"],
    }),
    ("Name a planet or dwarf planet", {
        "PLANKTON": ["earth", "mars", "jupiter"],
        "TOO CLEVER": ["venus", "saturn", "neptune"],
        "SCHOOLER": ["mercury", "uranus", "pluto"],
        "RARE": ["eris", "haumea", "makemake"],
        "DEEP CUT": ["gonggong", "quaoar", "sedna"],
        "ONE IN A KRILLION": ["orcus", "salacia", "varda"],
    }),
    ("Name a board game", {
        "PLANKTON": ["monopoly", "chess", "checkers"],
        "TOO CLEVER": ["scrabble", "clue", "risk"],
        "SCHOOLER": ["catan", "carcassonne", "ticket to ride"],
        "RARE": ["azul", "wingspan", "root"],
        "DEEP CUT": ["gloomhaven", "brass birmingham", "spirit island"],
        "ONE IN A KRILLION": ["tigris and euphrates", "crokinole", "patchwork"],
    }),
    ("Name a bird", {
        "PLANKTON": ["eagle", "owl", "penguin"],
        "TOO CLEVER": ["flamingo", "toucan", "peacock"],
        "SCHOOLER": ["kookaburra", "shoebill", "cassowary"],
        "RARE": ["hoatzin", "kakapo", " secretary bird"],
        "DEEP CUT": [" potoo", " lyrebird", " frigatebird"],
        "ONE IN A KRILLION": ["oilbird", "kagu", "shoebill stork"],
    }),
    ("Name a US state", {
        "PLANKTON": ["california", "texas", "florida"],
        "TOO CLEVER": ["ohio", "alaska", "hawaii"],
        "SCHOOLER": ["vermont", "delaware", "wyoming"],
        "RARE": ["rhode island", "new hampshire", "west virginia"],
        "DEEP CUT": ["north dakota", "south dakota", "arkansas"],
        "ONE IN A KRILLION": ["connecticut", "massachusetts", "pennsylvania"],
    }),
    ("Name a gemstone", {
        "PLANKTON": ["diamond", "ruby", "sapphire"],
        "TOO CLEVER": ["emerald", "amethyst", "opal"],
        "SCHOOLER": ["garnet", "peridot", "topaz"],
        "RARE": ["alexandrite", "tanzanite", "moonstone"],
        "DEEP CUT": ["benitoite", "painite", "charoite"],
        "ONE IN A KRILLION": ["grandidierite", "musgravite", "jeremejevite"],
    }),
    ("Name a dog breed", {
        "PLANKTON": ["labrador", "poodle", "german shepherd"],
        "TOO CLEVER": ["beagle", "boxer", "dachshund"],
        "SCHOOLER": ["vizsla", "samoyed", "whippet"],
        "RARE": ["xoloitzcuintli", "komondor", "azawakh"],
        "DEEP CUT": ["lagotto romagnolo", "kai ken", "sloughi"],
        "ONE IN A KRILLION": ["mudi", "stabyhoun", "thai ridgeback"],
    }),
    ("Name a famous fictional wizard", {
        "PLANKTON": ["harry potter", "gandalf", "merlin"],
        "TOO CLEVER": ["dumbledore", "saruman", "radagast"],
        "SCHOOLER": ["rincewind", "doctor strange", "howl"],
        "RARE": ["ged", "raistlin", "elminster"],
        "DEEP CUT": ["tim the enchanter", "prospero", "zeddicus zul zorander"],
        "ONE IN A KRILLION": ["mustrum ridcully", "mazirian", "mordenkainen"],
    }),
    ("Name a language", {
        "PLANKTON": ["english", "spanish", "french"],
        "TOO CLEVER": ["german", "japanese", "arabic"],
        "SCHOOLER": ["welsh", "swahili", "basque"],
        "RARE": [" kalaallisut", "quechua", "guarani"],
        "DEEP CUT": ["ainu", "sámi", "ladino"],
        "ONE IN A KRILLION": ["livonian", "toki pona", "yuchi"],
    }),
    ("Name a type of pasta", {
        "PLANKTON": ["spaghetti", "penne", "macaroni"],
        "TOO CLEVER": ["ravioli", "fusilli", "linguine"],
        "SCHOOLER": ["orecchiette", "cavatappi", "farfalle"],
        "RARE": ["malloreddus", "pici", "trofie"],
        "DEEP CUT": ["sagne ncannulate", "cencioni", "corzetti"],
        "ONE IN A KRILLION": ["su filindeu", " testaroli", "lorighittas"],
    }),
    ("Name a mountain", {
        "PLANKTON": ["mount everest", "kilimanjaro", "denali"],
        "TOO CLEVER": ["matterhorn", "fuji", "mont blanc"],
        "SCHOOLER": ["aconcagua", "elbrus", "vinson massif"],
        "RARE": ["puncak jaya", "chimborazo", "logan"],
        "DEEP CUT": ["gunnbjorn fjeld", "mount tyree", "jengish chokusu"],
        "ONE IN A KRILLION": ["namcha barwa", "gangkhar puensum", "saser kangri"],
    }),
    ("Name a type of cheese", {
        "PLANKTON": ["cheddar", "mozzarella", "swiss"],
        "TOO CLEVER": ["brie", "gouda", "feta"],
        "SCHOOLER": ["halloumi", "manchego", "roquefort"],
        "RARE": ["epoisses", "taleggio", "ossau iraty"],
        "DEEP CUT": ["cabrales", "casu marzu", "pule"],
        "ONE IN A KRILLION": ["milbenkäse", "moose cheese", "serra da estrela"],
    }),
    ("Name a space mission", {
        "PLANKTON": ["apollo 11", "voyager 1", "curiosity"],
        "TOO CLEVER": ["apollo 13", "perseverance", "hubble"],
        "SCHOOLER": ["cassini", "juno", "new horizons"],
        "RARE": ["hayabusa2", "rosetta", "osiris rex"],
        "DEEP CUT": ["deep impact", "dawn", "akatsuki"],
        "ONE IN A KRILLION": ["hayabusa", "suisei", "ibex"],
    }),
    ("Name a mythical creature", {
        "PLANKTON": ["dragon", "unicorn", "phoenix"],
        "TOO CLEVER": ["griffin", "centaur", "mermaid"],
        "SCHOOLER": ["basilisk", "manticore", "kelpie"],
        "RARE": ["baku", "roc", "selkie"],
        "DEEP CUT": ["adlet", "nuckelavee", "ammit"],
        "ONE IN A KRILLION": ["bunyip", "soucouyant", "tatzelwurm"],
    }),
    ("Name a type of shark", {
        "PLANKTON": ["great white", "hammerhead", "tiger shark"],
        "TOO CLEVER": ["bull shark", "whale shark", "mako"],
        "SCHOOLER": ["thresher shark", "goblin shark", "nurse shark"],
        "RARE": ["cookiecutter shark", "frilled shark", "wobbegong"],
        "DEEP CUT": ["pyjama shark", "epaulette shark", "megamouth"],
        "ONE IN A KRILLION": ["pocket shark", "velvet belly lanternshark", "roughshark"],
    }),
    ("Name a musical genre", {
        "PLANKTON": ["rock", "pop", "jazz"],
        "TOO CLEVER": ["blues", "country", "reggae"],
        "SCHOOLER": ["shoegaze", "bluegrass", "drum and bass"],
        "RARE": ["math rock", "kuduro", "vaporwave"],
        "DEEP CUT": ["zeuhl", "kwaito", "soukous"],
        "ONE IN A KRILLION": ["lowercase", "skweee", "zolo"],
    }),
]

def clean(s: str) -> str:
    s = s.lower().strip()
    s = s.replace("&", "and")
    s = re.sub(r"[^a-z0-9\s'-]", "", s)
    s = re.sub(r"\s+", " ", s)
    return s

QUESTIONS = []
for prompt, tiers in RAW_QUESTIONS:
    answer_map = {}
    for tier_name, answers in tiers.items():
        for answer in answers:
            normalized = clean(answer)
            if normalized:
                answer_map[normalized] = tier_name
    QUESTIONS.append({"prompt": prompt, "answers": answer_map})

# -------------------- SESSION STATE --------------------
defaults = {
    "mode": "UNLIMITED",
    "active": False,
    "round_index": 0,
    "round_questions": [],
    "round_results": [],
    "score": 0,
    "lives": 3,
    "dive_number": 0,
    "history": [],
    "answered": False,
    "current_result": None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# -------------------- STYLE --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600;700&family=Orbitron:wght@500;600;700;800&display=swap');
:root { color-scheme: dark; }
html, body, [data-testid="stAppViewContainer"] {background:#06121b!important;color:#e8f8fb!important;}
[data-testid="stHeader"],[data-testid="stToolbar"],#MainMenu,footer{visibility:hidden;}
.block-container{max-width:1120px;padding:1.1rem 1.15rem 2.5rem!important;}
body, p, label, div{font-family:'Space Grotesk',sans-serif;}
h1,h2,h3{font-family:'Orbitron',sans-serif!important;letter-spacing:.04em;}
[data-testid="stSidebar"]{display:none;}
.hero{position:relative;overflow:hidden;border:1px solid #1c6671;border-radius:22px;padding:22px 24px;margin-bottom:14px;
background:radial-gradient(ellipse at 78% 0%,#155268 0%,#0b2a39 34%,#071722 72%);box-shadow:0 0 38px #00d9ff12,inset 0 0 50px #00d9ff0a;}
.hero:after{content:"";position:absolute;right:-45px;top:-100px;width:290px;height:290px;border:1px solid #38dff133;border-radius:50%;box-shadow:0 0 0 22px #38dff10c,0 0 0 48px #38dff108;}
.brand{font:700 10px 'DM Mono';letter-spacing:.28em;color:#68efff;}
.hero h1{font-size:clamp(34px,6vw,57px);margin:8px 0 2px;color:#f1fdff;line-height:1.04;}
.hero h1 span{color:#4eeaff;text-shadow:0 0 20px #4eeaff66;}
.hero p{color:#9dc5d0;font-size:15px;margin:7px 0 0;max-width:600px;}
.eyebrow{font:500 10px 'DM Mono';letter-spacing:.18em;color:#70c5d4;text-transform:uppercase;}
.metric{background:linear-gradient(145deg,#102b38,#0a1c27);border:1px solid #1b5361;border-radius:13px;padding:12px 14px;}
.metric .v{font:700 24px Orbitron;color:#e9fcff;margin-top:4px;}
.metric .l{font:500 9px 'DM Mono';letter-spacing:.16em;color:#79aeb9;}
.question{border:1px solid #276d7c;border-radius:18px;padding:clamp(18px,4vw,32px);background:radial-gradient(ellipse at 50% 0%,#123849,#0b202d 65%,#091923);box-shadow:0 0 32px #00cfe712;}
.question h2{font-size:clamp(23px,4vw,34px);line-height:1.22;margin:9px 0 6px;color:#f4fdff;}
.depthline{height:5px;background:#173642;border-radius:10px;overflow:hidden;margin:12px 0 18px;}
.depthline div{height:100%;background:linear-gradient(90deg,#32d9e9,#9a8cff);border-radius:10px;}
div.stButton>button,div.stFormSubmitButton>button{border-radius:10px;border:1px solid #3b9eae;background:linear-gradient(120deg,#43e6ee,#69d9d3);color:#03151b;font-weight:800;letter-spacing:.08em;min-height:46px;}
div.stButton>button:hover,div.stFormSubmitButton>button:hover{border-color:#a1fbff;box-shadow:0 0 18px #32e5ee55;color:#03151b;}
div[data-testid="stTextInput"] input{background:#071923;border:1px solid #2a6572;border-radius:10px;color:#edfcff;min-height:48px;font-size:17px;}
div[data-testid="stTextInput"] input:focus{border-color:#4be7f0;box-shadow:0 0 0 1px #4be7f0;}
.result{border:1px solid #2a6877;border-radius:14px;background:#0c222e;padding:16px;margin:8px 0;}
.tier{font:700 10px 'DM Mono';letter-spacing:.13em;}
.small{color:#89aeb8;font-size:12px;}
div[data-testid="stAlert"]{background:#102c37;border:1px solid #286878;}
.stTabs [data-baseweb="tab-list"]{gap:8px;}
.stTabs [data-baseweb="tab"]{background:#0b202b;border-radius:9px;padding:8px 14px;}
.stTabs [aria-selected="true"]{background:#143846!important;color:#64f2fa!important;}
hr{border-color:#1b4652!important;}
@media(max-width:640px){.block-container{padding:0.7rem .65rem 2rem!important}.hero{padding:18px}.metric{padding:9px}.metric .v{font-size:18px}}
</style>
""", unsafe_allow_html=True)

def start_dive():
    st.session_state.dive_number += 1
    st.session_state.active = True
    st.session_state.round_index = 0
    st.session_state.round_questions = random.sample(QUESTIONS, k=7)
    st.session_state.round_results = []
    st.session_state.score = 0
    st.session_state.lives = 3
    st.session_state.answered = False
    st.session_state.current_result = None

def evaluate_answer(answer, question):
    normalized = clean(answer)
    if not normalized:
        return None
    tier = question["answers"].get(normalized)
    if not tier:
        # Exact answer matching is intentionally transparent; unknown answers can be retried.
        return {"valid": False, "answer": answer.strip()}
    tier_data = next(x for x in TIERS if x[0] == tier)
    return {"valid": True, "answer": answer.strip(), "tier": tier, "points": tier_data[1], "color": tier_data[2]}

def finish_round(result):
    st.session_state.current_result = result
    st.session_state.answered = True
    if result and result.get("valid"):
        st.session_state.score += result["points"]
    else:
        st.session_state.lives -= 1
    st.session_state.round_results.append(result if result else {"valid": False, "answer": "Skipped"})
    if st.session_state.lives <= 0 or st.session_state.round_index >= 6:
        st.session_state.active = False
        st.session_state.history.insert(0, {
            "dive": st.session_state.dive_number,
            "score": st.session_state.score,
            "depth": st.session_state.score * 10,
            "rounds": len(st.session_state.round_results),
            "date": datetime.now().strftime("%b %d, %Y %H:%M"),
        })

# -------------------- HEADER --------------------
st.markdown("""
<div class="hero">
 <div class="brand">ABYSSAL EXPLORATION SYSTEMS &nbsp; // &nbsp; OPEN WATER PROTOCOL</div>
 <h1>ABYSS<span>//</span>AL</h1>
 <p>Seven prompts. Rare answers sink deeper. How far can your knowledge take you?</p>
</div>
""", unsafe_allow_html=True)

# Top stats
c1,c2,c3 = st.columns(3)
with c1:
    st.markdown(f'<div class="metric"><div class="l">TOTAL DIVES</div><div class="v">{len(st.session_state.history)}</div></div>', unsafe_allow_html=True)
with c2:
    best = max([x["score"] for x in st.session_state.history], default=0)
    st.markdown(f'<div class="metric"><div class="l">PERSONAL BEST</div><div class="v">{best:03d}</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="metric"><div class="l">CURRENT RECORD DEPTH</div><div class="v">{best*10:,}m</div></div>', unsafe_allow_html=True)

st.write("")

if st.session_state.active:
    idx = st.session_state.round_index
    question = st.session_state.round_questions[idx]
    st.markdown(f"""
    <div class="question">
      <div class="eyebrow">DIVE {st.session_state.dive_number:03d} &nbsp; // &nbsp; PROMPT {idx+1} OF 7</div>
      <div class="depthline"><div style="width:{(idx+1)/7*100:.1f}%"></div></div>
      <div class="eyebrow">CURRENT DEPTH &nbsp; {st.session_state.score*10:,} METRES</div>
      <h2>{question['prompt']}</h2>
      <div class="small">One answer per prompt. Accurate answers score; rarer answers score more.</div>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    if not st.session_state.answered:
        with st.form(key=f"answer_{st.session_state.dive_number}_{idx}", clear_on_submit=False):
            answer = st.text_input("YOUR ANSWER", placeholder="Type an answer...", label_visibility="collapsed")
            a,b = st.columns([3,1])
            with a:
                submitted = st.form_submit_button("DIVE  ↓", use_container_width=True)
            with b:
                skipped = st.form_submit_button("SKIP", use_container_width=True)
            if submitted:
                result = evaluate_answer(answer, question)
                if result is None:
                    st.warning("Type an answer or choose Skip.")
                elif result["valid"]:
                    finish_round(result)
                    st.rerun()
                else:
                    st.error("That answer isn't in this game's answer bank. Try another spelling or a different answer.")
            elif skipped:
                finish_round(None)
                st.rerun()
        st.markdown(f'<div class="small">AIR TANKS &nbsp; {"● " * st.session_state.lives}{"○ " * (3-st.session_state.lives)} &nbsp; · &nbsp; A missed or skipped prompt costs one tank.</div>', unsafe_allow_html=True)
    else:
        result = st.session_state.current_result
        if result and result.get("valid"):
            st.markdown(f"""<div class="result"><div class="tier" style="color:{result['color']}">{result['tier']}</div><h2 style="margin:7px 0">{result['points']} POINTS</h2><div>Accepted answer: <b>{result['answer']}</b></div><div class="small">You descended {result['points']*10:,} metres.</div></div>""", unsafe_allow_html=True)
        else:
            st.markdown('<div class="result"><div class="tier" style="color:#ff8c9f">NO SCORE</div><div>That round did not add depth.</div></div>', unsafe_allow_html=True)
        if st.button("DESCEND TO NEXT PROMPT  ↓", use_container_width=True):
            if st.session_state.lives <= 0 or idx >= 6:
                st.session_state.active = False
                st.session_state.history.insert(0, {
                    "dive": st.session_state.dive_number, "score": st.session_state.score,
                    "depth": st.session_state.score*10, "rounds": len(st.session_state.round_results),
                    "date": datetime.now().strftime("%b %d, %Y %H:%M")
                })
            else:
                st.session_state.round_index += 1
                st.session_state.answered = False
                st.session_state.current_result = None
            st.rerun()
else:
    if st.session_state.history and st.session_state.dive_number > 0:
        last = st.session_state.history[0]
        st.markdown(f"""
        <div class="question">
          <div class="eyebrow">DIVE COMPLETE // DATA RECOVERED</div>
          <h2>{last['score']} <span style="color:#55e9f1">POINTS</span></h2>
          <div class="small">FINAL DEPTH &nbsp; {last['depth']:,} METRES &nbsp; · &nbsp; DIVE #{last['dive']:03d}</div>
        </div>
        """, unsafe_allow_html=True)
        st.write("")
    else:
        st.markdown("""
        <div class="question">
          <div class="eyebrow">SYSTEM READY // PILOT DETECTED</div>
          <h2>THE OCEAN IS<br><span style="color:#55e9f1">CALLING.</span></h2>
          <p style="color:#a5c4cd">Enter a category, think beyond the obvious, and descend. Each run gives you seven new prompts.</p>
          <div class="small">3 AIR TANKS &nbsp; · &nbsp; 7 PROMPTS &nbsp; · &nbsp; UNLIMITED RUNS</div>
        </div>
        """, unsafe_allow_html=True)
    st.write("")
    if st.button("⚓  BEGIN NEW DIVE", use_container_width=True):
        start_dive()
        st.rerun()

with st.expander("HOW TO PLAY / SCORING"):
    st.markdown("""
    **The goal:** Give a correct answer that is less obvious than the first thing everyone thinks of.

    - Each dive contains **7 prompts**.
    - You have **3 air tanks**. A skipped prompt costs one tank.
    - Correct answers score from **10 to 100 points**.
    - Every point sends you **10 metres deeper**.
    - You can start another dive whenever you want.

    | Rarity | Points |
    |---|---:|
    | Plankton | 10 |
    | Too Clever | 15 |
    | Schooler | 30 |
    | Rare | 60 |
    | Deep Cut | 85 |
    | One in a Krillion | 100 |

    This starter uses a curated local answer bank. If a correct answer is missing, it may be rejected; expanding the answer bank is how the game gets smarter and more varied.
    """)

with st.expander("DIVE LOG / PERSONAL RECORDS"):
    if st.session_state.history:
        for item in st.session_state.history[:20]:
            st.markdown(f"**Dive #{item['dive']:03d}** — {item['score']} pts · {item['depth']:,} m · {item['date']}")
    else:
        st.caption("No dives recorded yet. Your records are saved in this browser session.")

st.markdown("<hr>", unsafe_allow_html=True)
st.markdown('<div style="text-align:center;color:#5f8995;font:10px DM Mono;letter-spacing:.18em">ABYSSAL EXPLORATION SYSTEMS · INDEPENDENT WORD-DIVE GAME · BUILT FOR TOUCHSCREENS</div>', unsafe_allow_html=True)
