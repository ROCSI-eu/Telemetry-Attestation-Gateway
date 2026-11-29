"""EXPERIMENTAL · SYNTHETIC_ONLY · A0_SYNTHETIC · NOT VALIDATION OR PRODUCTION AUTHORIZATION.

Public research page: static editorial evidence and native HTML disclosure only.
"""
from html import escape
from localization import LANGUAGE_DROPDOWN_CSS, language_dropdown, sponsor_cta

ORIGIN = "https://tag.rocsi.eu"
REPO = "https://github.com/ROCSI-eu/Telemetry-Attestation-Gateway"
CSS = """
.research-page{margin:0;background:#101a1d;color:#e9e8df;font:16px/1.65 system-ui,-apple-system,BlinkMacSystemFont,sans-serif}
.research-page *{box-sizing:border-box}
.research-page a{color:#eacb91;text-underline-offset:4px}
.research-page a:focus-visible,.research-page summary:focus-visible{outline:3px solid #eacb91;outline-offset:5px}
.r-wrap{width:min(1120px,100% - 64px);margin:auto}
.r-header{display:flex;align-items:center;justify-content:space-between;gap:18px;padding:22px 0;border-bottom:1px solid #405052;flex-wrap:wrap}
.r-brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:#e9e8df!important;font-weight:700;letter-spacing:.04em}
.r-brand img{width:34px;height:34px;object-fit:contain}
.r-hero{padding:64px 0 42px;border-bottom:1px solid #405052}
.r-kicker{font-size:.73rem;text-transform:uppercase;letter-spacing:.16em;font-weight:750;color:#eacb91;margin:0 0 10px}
.r-hero h1{font-size:clamp(2.2rem,5vw,4.35rem);letter-spacing:-.045em;line-height:1.06;max-width:850px;margin:0 0 18px;color:#f5f1e6}
.r-lead{font-size:1.15rem;color:#c6d0cb;max-width:74ch;margin:0 0 24px}
.r-boundary{display:inline-block;padding:8px 12px;border:1px solid #68706a;font-size:.75rem;color:#eeddb9;line-height:1.5}
.r-nav{display:flex;gap:12px 26px;flex-wrap:wrap;margin-top:24px}
.r-section{padding:42px 0;border-bottom:1px solid #405052;scroll-margin-top:20px}
.r-section h2{font-size:clamp(1.6rem,3vw,2.25rem);line-height:1.17;letter-spacing:-.025em;margin:0 0 12px;color:#f3efe2}
.r-section-intro{color:#bbc7c3;max-width:78ch;margin:0 0 24px}
.r-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.r-entry{background:#162427;border:1px solid #415254;padding:24px;min-width:0;display:flex;flex-direction:column;align-items:flex-start}
.r-entry h4{font-size:1.2rem;line-height:1.3;color:#f1e4cb;margin:5px 0 12px}
.r-entry p{margin:0 0 12px;color:#d2dbd5}
.r-entry .r-limit{border-top:1px solid #405052;padding-top:12px;color:#c3cbc4;font-size:.92rem}
.r-entry a{margin-top:auto;font-size:.88rem}
.r-article{max-width:880px;margin:0 auto;padding:28px 0 60px}
.r-article h1{font-size:clamp(2rem,4.5vw,3.6rem);line-height:1.12;margin:0 0 15px;color:#f5f1e6}
.r-article h2{font-size:1.45rem;line-height:1.25;margin:28px 0 10px;color:#eacb91}
.r-article p{color:#d2dbd5;margin:0 0 16px}
.r-article .r-equation{border:1px solid #596567;background:#141f22;padding:19px;white-space:pre-wrap;overflow-wrap:anywhere;color:#f1e4cb;font-size:1rem}
/* Static visual atlas: text labels, not color alone, carry meaning. */
.r-diagram{border:1px dashed #7b8d92;border-radius:12px;background:#121e22;padding:clamp(12px,3vw,24px);margin:24px 0}
.r-diagram .r-atlas-boundary{font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:#b8c5c6;text-align:center;margin:0 0 16px}
.r-diagram .r-atlas-mode{color:#eacb91;letter-spacing:0;text-transform:none;font-size:.85rem;font-weight:650}
.r-diagram ol,.r-visual-path{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin:0;padding:0;list-style:none}
.r-diagram li,.r-visual-node{position:relative;min-width:0;overflow-wrap:anywhere;border:1px solid #6c8490;border-radius:8px;background:#202e35;padding:12px 10px;text-align:center;color:#eef3f3;display:flex;align-items:center;justify-content:center;min-height:74px;font-size:.95rem;line-height:1.45}
.r-diagram li:not(:last-child):after,.r-visual-node:not(:last-child):after{content:'→';position:absolute;right:-20px;top:50%;transform:translateY(-50%);font-size:1.2rem;color:#bac9ce}
.r-diagram ol li:nth-child(2){border-color:#3ba7a0;background:#173333}
.r-visual-heading{margin:22px 0 8px;font-size:.8rem;letter-spacing:.07em;text-transform:uppercase;color:#c3d1d1;font-weight:700}
.r-visual-case{margin:12px 0;padding:12px;border:1px solid #4a6267;border-radius:10px;background:#182529}
.r-visual-case h3{margin:0 0 10px;font-size:.83rem;letter-spacing:.06em;text-transform:uppercase;color:#c9d6d5}
.r-visual-case .r-visual-node:nth-child(2){border-color:#3ba7a0;background:#173333}
.r-visual-case-observed .r-visual-node:last-child{border-color:#79bfa0;background:#20382e;color:#c5f0d8}
.r-visual-case-control .r-visual-node:last-child{border-color:#df9292;background:#38292b;color:#ffdddd}
.r-visual-case-limit .r-visual-node:last-child{border-color:#c3a369;background:#352f25;color:#f3e4c5}
.r-visual-case-limit{border-style:dashed}
.r-diagram figcaption{color:#c5cecb;font-size:.85rem;margin-top:16px}
.r-atlas-map{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.r-atlas-group{min-width:0;border:1px solid #4b6469;border-radius:10px;background:#162427;padding:18px}
.r-atlas-group{display:flex;flex-direction:column;justify-content:center;gap:6px;min-height:84px;text-decoration:none;overflow-wrap:anywhere}
.r-atlas-group strong{color:#a6e0d9;font-size:1.02rem;line-height:1.4;text-decoration:underline;text-underline-offset:4px}
.r-atlas-group span{color:#c3cbc4;font-size:.82rem}
.r-atlas-group:hover,.r-atlas-group:focus-visible{background:#203134}
.r-theme{margin:28px 0 0;scroll-margin-top:20px}
.r-theme>h3{font-size:1.25rem;color:#a6e0d9;margin:0 0 12px;line-height:1.3}
.r-theme-back{display:inline-block;margin-top:12px;font-size:.85rem}
.r-article a{overflow-wrap:anywhere}
@media(max-width:700px){.r-atlas-map{grid-template-columns:1fr}}
@media(max-width:640px){.r-diagram ol,.r-visual-path{grid-template-columns:1fr;gap:24px}.r-diagram li,.r-visual-node{min-height:0;padding:12px}.r-diagram li:not(:last-child):after,.r-visual-node:not(:last-child):after{content:'↓';right:50%;top:auto;bottom:-24px;transform:translateX(50%)}}
.r-feature{border-left:3px solid #bda36d;background:#1b282a;padding:22px 24px;margin:0 0 20px}
.r-feature h3{font-size:1.2rem;margin:0 0 8px;color:#f2e8d2}
.r-feature p{margin:6px 0;color:#d2dbd5}
.r-demo{border:1px solid #415254;background:#162427;margin-top:10px}
.r-demo summary{cursor:pointer;padding:17px 20px;font-weight:650;color:#f1e4cb}
.r-demo summary:hover{background:#203134}
.r-demo[open] summary{border-bottom:1px solid #415254}
.r-demo-body{padding:16px 20px;color:#d2dbd5}
.r-demo-body p{margin:0 0 8px}
.r-status{font-size:.76rem;letter-spacing:.04em;text-transform:uppercase;color:#eacb91;font-weight:700}
.r-questions{padding:24px;border:1px solid #596567;background:#141f22}
.r-questions h3{margin:0 0 10px;color:#f1e4cb}
.r-questions p{margin:0;color:#c6d0cb}
.r-footer{padding:24px 0 36px;font-size:.82rem;color:#aab8b2}
.r-footer p{margin:8px 0}
@media(max-width:700px){.r-wrap{width:calc(100% - 36px)}.r-hero{padding:38px 0 28px}.r-section{padding:30px 0}.r-grid{grid-template-columns:1fr}.r-entry{padding:19px}.r-lead{font-size:1rem}.r-brand{font-size:.9rem}.r-feature,.r-questions{padding:18px}}
@media(max-width:360px){.r-wrap{width:calc(100% - 28px)}.r-header{gap:10px}.r-nav{gap:8px 16px}.r-entry{padding:16px}.r-demo summary,.r-demo-body{padding:14px}}

/* Shared journal visual language; homepage is deliberately unaffected. */
.research-page{background:radial-gradient(ellipse at top right,#202d33 0,transparent 650px),#0b1113;color:#f1eee7;font:16px/1.7 system-ui,-apple-system,BlinkMacSystemFont,sans-serif}
.r-wrap{width:min(1120px,100% - 64px)}
.r-brand{gap:10px;letter-spacing:0;max-width:390px}
.r-brand-tag{font-size:1.55rem;font-weight:850;letter-spacing:-.05em}
.r-brand img{width:34px;height:34px;flex:none}
.r-brand-name{font-size:.72rem;line-height:1.35;letter-spacing:.07em;text-transform:uppercase;font-weight:500;max-width:215px}
.r-header-nav{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.r-header-nav>a,.r-secondary,.r-primary{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:8px 14px;border:1px solid #bca47c;text-decoration:none;font-weight:650;font-size:.88rem}
.r-primary{background:#e5c18a;color:#111617!important}
.r-secondary:hover,.r-header-nav>a:hover{background:#e5c18a;color:#111617}
.r-primary:hover{background:#f4d8a8}
.r-kicker,.r-entry .r-kicker,.r-article .r-kicker{color:#e5c18a}
.r-hero h1,.r-article h1{letter-spacing:-.045em}
.r-hero{padding:48px 0 32px}
.r-metrics{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;max-width:520px;margin:20px 0}
.r-metrics div{background:#14272c;border-top:2px solid #e5c18a;padding:12px 16px}
.r-metrics dt{font-size:.9rem;color:#c6d0cd}
.r-metrics dd{margin:0;color:#e5c18a;font-size:2rem;font-weight:750;line-height:1.2}
.r-nav{gap:8px 14px;margin-top:18px}
.r-nav a,.r-contents a{display:inline-flex;align-items:center;min-height:44px;text-decoration:none;border-bottom:1px solid #5b625c;padding:5px 3px}
.r-section{padding:40px 0}
.r-section h2{color:#f3efe2}
.r-section-intro{max-width:76ch}
.r-atlas-map{grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.r-atlas-group{border-radius:0;background:#112329;display:grid;grid-template-columns:42px minmax(0,1fr);align-content:center;column-gap:13px;row-gap:2px;min-height:112px}
.r-atlas-group svg{grid-row:span 2;color:#96cfcc;width:40px;height:40px}
.r-atlas-group strong{color:#f1e4cb;text-decoration:none;font-size:1rem}
.r-atlas-group span{font-size:.88rem}
.r-icon{width:28px;height:28px;flex:none;color:#96cfcc;vertical-align:middle}
.r-theme{margin:36px 0 0}
.r-theme>h3{display:flex;align-items:center;gap:10px;color:#a6e0d9;font-size:1.35rem}
.r-entry{background:#112329;padding:22px;gap:0;align-items:stretch}
.r-entry h4{font-size:1.25rem}
.r-entry .r-limit{font-size:.98rem;line-height:1.6}
.r-entry-label{display:block;color:#9bd3cf;font-size:.82rem;font-weight:700;margin-bottom:4px}
.r-limit .r-entry-label{color:#e5c18a}
.r-entry-actions{display:flex;flex-wrap:wrap;gap:10px 14px;align-items:center;margin-top:auto;padding-top:8px}
.r-entry-actions a{margin-top:0}
.r-grid>.r-entry:last-child:nth-child(odd){grid-column:1/-1}
.r-grid>.r-entry:last-child:nth-child(odd)>p{max-width:90ch}
.r-theme-back{padding:9px 0;min-height:44px}
.r-article{max-width:880px;padding:36px 0 50px}
.r-article h2{margin-top:32px;font-size:1.5rem;color:#f0e2c9;scroll-margin-top:24px}
.r-article>p:not(.r-kicker):not(.r-boundary),.r-article-section p{font-size:1.04rem;line-height:1.75}
.r-article-meta{display:flex;align-items:center;gap:10px;flex-wrap:wrap;color:#a6e0d9;font-size:.9rem;margin:14px 0}
.r-article-meta .r-icon{width:26px;height:26px}
.r-contents{display:flex;flex-wrap:wrap;gap:4px 14px;border-block:1px solid #405052;padding:10px 0;margin:20px 0}
.r-contents a{font-size:.86rem}
.r-article-section{scroll-margin-top:24px}
.r-article-section h2{margin-top:0}
.r-article-section{margin:28px 0}
.r-article-section-observed,.r-article-section-limitations{padding:20px 22px;background:#112329;border:1px solid #415254;border-left:3px solid #96cfcc}
.r-article-section-limitations{border-left-color:#e5c18a}
.r-article-section-observed p:last-child,.r-article-section-limitations p:last-child{margin-bottom:0}
.r-article .r-equation{border-left:3px solid #e5c18a;background:#112329;padding:20px;line-height:1.65}
.r-diagram{border-radius:0;background:linear-gradient(145deg,#13292f,#101d22);border:1px solid #415254;padding:clamp(12px,3vw,24px)}
.r-figure-title{display:flex;align-items:center;gap:12px;margin:0 0 16px;color:#e5c18a;font-size:1.12rem;font-weight:700}
.r-figure-title .r-icon{width:38px;height:38px}
.r-diagram .r-atlas-boundary{text-align:left}
.r-diagram ol,.r-visual-path{gap:24px}
.r-diagram li,.r-visual-node{border-radius:0;background:#16292e;border-color:#587278;font-size:.98rem}
.r-visual-case{border-radius:0;background:#101e22}
.r-visual-case h3{display:flex;align-items:center;gap:8px}
.r-visual-case h3 .r-icon{width:22px;height:22px}
.r-visual-case-control h3 .r-icon{color:#e4a5a0}
.r-visual-case-limit h3 .r-icon{color:#e5c18a}
.r-visual-case-observed .r-visual-node:last-child{background:#193329}
.r-visual-case-control .r-visual-node:last-child{background:#302426}
.r-visual-case-limit .r-visual-node:last-child{background:#302b20}
.r-diagram figcaption{font-size:.95rem}
.r-demo summary{display:flex;align-items:center;gap:12px;min-height:64px;list-style:none}
.r-demo summary::-webkit-details-marker{display:none}
.r-demo summary:after{content:'⌄';margin-left:auto;color:#e5c18a;font-size:1.3rem}
.r-demo[open] summary:after{transform:rotate(180deg)}
.r-demo summary strong,.r-demo summary small{display:block}
.r-demo summary small{font-size:.82rem;color:#b9c9c6;font-weight:500}
.r-demo summary .r-icon{width:30px;height:30px}
.r-demo summary[data-kind="control"] .r-icon{color:#e5c18a}
.r-questions{border-left:3px solid #e5c18a;background:#112329}
.r-questions h3{display:flex;gap:12px;align-items:flex-start;font-size:1.3rem}
.r-questions .r-icon{color:#e5c18a}
.r-affiliation{display:flex;gap:14px;align-items:center;flex-wrap:wrap;padding:22px 0;margin-bottom:20px;border-bottom:1px solid #405052}
.r-affiliation img{width:48px;height:48px;flex:none}
.r-affiliation div{flex:1;min-width:170px}
.r-affiliation strong{color:#f1eee7;font-size:1rem}
.r-affiliation p{margin:4px 0;font-size:.9rem}
.r-footer{border-top:1px solid #405052;font-size:.85rem}
.r-provenance{display:flex;gap:12px;align-items:center;flex-wrap:wrap;border-top:1px solid #405052;padding-top:20px}
@media(max-width:900px){.r-atlas-map{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:700px){.r-wrap{width:calc(100% - 36px)}.r-atlas-map{grid-template-columns:1fr}.r-brand{max-width:100%}.r-header{gap:12px}.r-header-nav{width:100%;justify-content:space-between}.r-entry{padding:18px}.r-article{padding:24px 0 36px}.r-article h1{font-size:clamp(1.95rem,7.8vw,3rem)}.r-article-section-observed,.r-article-section-limitations{padding:16px}.r-contents{gap:4px 10px}.r-section{padding:30px 0}}
@media(max-width:640px){.r-diagram ol,.r-visual-path{gap:24px}.r-diagram li,.r-visual-node{padding:10px}}
@media(max-width:360px){.r-wrap{width:calc(100% - 28px)}.r-brand-name{font-size:.67rem}.r-metrics div{padding:10px}.r-entry-actions{align-items:stretch}}
.r-progress-evidence figure{margin:18px 0 24px;min-width:0}
.r-progress-evidence img{display:block;width:100%;height:auto;border:1px solid #53696d}
.r-progress-evidence figcaption{font-size:.92rem;color:#c6d0cb;margin-top:8px;overflow-wrap:anywhere}
.r-progress-evidence figcaption .r-boundary{display:block;margin-top:8px}
.r-progress-evidence details{margin:20px 0}
.r-progress-evidence summary{cursor:pointer;color:#eacb91}
""" + LANGUAGE_DROPDOWN_CSS
COPY = {
"ro": {
 "home":"Prezentare", "title":"Cercetare și rezultate experimentale", "label":"ROCSI / Telemetry Attestation Gateway",
 "lead":"Ce-am demonstrat în laborator, ce limite au rezultatele și ce întrebări rămân deschise. O evidență cumulativă a cercetării TAG, separată de prezentarea generală.",
 "boundary":"EXPERIMENTAL · DOAR DATE SINTETICE · A0_SYNTHETIC · FĂRĂ VALIDARE SAU AUTORIZARE OPERAȚIONALĂ",
 "findings":"Rezultate documentate", "demos":"Explorează demonstrațiile", "next":"Direcții deschise",
 "intro":"Rezultatele sunt grupate pe teme, de la cel mai recent la cel mai vechi în fiecare temă. Fiecare constatare are un singur rezumat, limita ei și legături către articol și dovezi.",
 "limit":"Ce înseamnă și ce nu demonstrează", "evidence":"Documentația experimentului",
 "demo_intro":"Scenarii deterministe care explică fluxul decizional. Explorează rezultatele preînregistrate.",
 "record":"Rezultat criptografic preînregistrat", "record_valid":"Verificatorul offline a acceptat o dovadă sintetică.", "record_invalid":"Verificatorul offline a respins o dovadă sintetică.",
 "record_limit":"Aceasta este o consemnare JSON minimizată, neautentificată de browser, nu o dovadă verificată aici. Nu confirmă sursa, prospețimea sau adevărul telemetriei.",
 "mock":"Simulare a fluxului", "claim":"Condiție", "crypto":"Rezultat criptografic simulat",
 "satisfied":"Îndeplinită", "not_satisfied":"Neîndeplinită", "valid":"Acceptat", "invalid":"Respins", "not_checked":"Neverificat",
 "cases":[("below_limit_local_publication","Condiție îndeplinită","Fluxul simulat continuă până la verificare."),("over_limit","Limită depășită","Condiția nu este îndeplinită; nu se verifică o dovadă."),("tampered_proof","Dovadă alterată","Chiar dacă rezultatul condiției este favorabil, verificarea simulată respinge dovada.")],
 "foot":"Cercetare ROCSI. Fără telemetrie reală, comenzi, calcule criptografice în browser sau autorizare operațională.",
 "github":"Repository și documentație", "cta":"Explorează cercetarea",
 "home_progress":("Cercetăm cum pot fi verificate criptografic condițiile fără divulgarea datelor private. Studiem legarea dovezilor de observații semnate sintetic, protecția împotriva reutilizării și prospețimea recepției cu o autoritate temporală simulată.", "În teste separate, investigăm completitudinea, continuitatea, integritatea stării, agregarea și consistența emisiilor și epocilor. Nu toate testele implică dovezi criptografice noi. Rezultatele, limitele și contraexemplele sunt documentate în catalog.")
},
"en": {
 "home":"Overview", "title":"Research and experimental results", "label":"ROCSI / Telemetry Attestation Gateway",
 "lead":"What we have demonstrated in the lab, what the results cannot establish, and what remains open. A cumulative record of TAG research, separate from the general overview.",
 "boundary":"EXPERIMENTAL · SYNTHETIC ONLY · A0_SYNTHETIC · NOT VALIDATION OR PRODUCTION AUTHORIZATION",
 "findings":"Documented findings", "demos":"Explore the demonstrations", "next":"Open research directions",
 "intro":"Findings are grouped by theme, newest first within each theme. Each has one summary, its limitation and links to the article and evidence.",
 "limit":"Meaning and limitations", "evidence":"Experiment documentation",
 "demo_intro":"Deterministic scenarios explain the decision flow. Explore the recorded outcomes.",
 "record":"Recorded cryptographic result", "record_valid":"An offline verifier accepted a synthetic proof.", "record_invalid":"An offline verifier rejected a synthetic proof.",
 "record_limit":"This is a minimized JSON record, not authenticated by the browser, not a proof verified here. It does not establish source identity, freshness or telemetry truth.",
 "mock":"Simulated flow", "claim":"Condition", "crypto":"Simulated cryptographic result",
 "satisfied":"Satisfied", "not_satisfied":"Not satisfied", "valid":"Accepted", "invalid":"Rejected", "not_checked":"Not checked",
 "cases":[("below_limit_local_publication","Condition satisfied","The simulated flow proceeds to verification."),("over_limit","Limit exceeded","The condition is not met; no proof is checked."),("tampered_proof","Tampered proof","Even with a favorable condition outcome, simulated verification rejects the proof.")],
 "foot":"ROCSI research. No real telemetry, commands, browser cryptography or operational authorization.",
 "github":"Repository and documentation", "cta":"Explore the research",
 "home_progress":("We investigate how conditions can be checked cryptographically without revealing private data. We study proof binding to synthetically signed observations, replay protection and reception freshness with a simulated time authority.", "Separate tests investigate completeness, continuity, state integrity, aggregation, and emission and epoch consistency. Not all tests involve new cryptographic proofs. Results, limitations and counterexamples are documented in the catalog.")
}}
ARTICLE_LABELS = {
    "ro": {"open": "Citește articolul", "back": "Înapoi la jurnal",
           "question": "Întrebarea de cercetare", "principle": "Principiul și modelul",
           "method": "Metodă experimentală", "observed": "Observația documentată",
           "formula": "Relație formală sau invariant", "interpretation": "Interpretare",
           "controls": "Controale și contraexemple", "limitations": "Limite",
           "figure": "Schemă conceptuală, nu dovadă experimentală",
           "source": "Proveniență: raportul experimental verificabil"},
    "en": {"open": "Read the article", "back": "Back to research journal",
           "question": "Research question", "principle": "Principle and model",
           "method": "Experimental method", "observed": "Documented observation",
           "formula": "Formal relation or invariant", "interpretation": "Interpretation",
           "controls": "Controls and counterexamples", "limitations": "Limitations",
           "figure": "Conceptual diagram, not experimental evidence",
           "source": "Provenance: inspectable experimental record"},
}

# Categories are thematic, not milestones, dependencies or assurance tiers.
ATLAS_THEMES = {
    "foundations": ("Fundamente criptografice și simulare", "Cryptographic foundations and simulation"),
    "source": ("Legarea de sursă și prospețime", "Source binding and freshness"),
    "coverage": ("Completitudine și continuitate", "Completeness and continuity"),
    "state": ("Integritatea stării", "State integrity"),
    "aggregate": ("Agregare criptografică", "Cryptographic aggregation"),
    "emission": ("Consistența emisiilor și epocilor", "Emission and epoch consistency"),
}
ATLAS_KINDS = ("observed", "control", "limit")
ATLAS_MODES = {
    "genuine": ("Dovadă criptografică reală în experimentul sintetic", "Genuine cryptographic proof in the synthetic experiment"),
    "passive": ("Recepție pasivă; fără dovadă în acest pas", "Passive reception; no proof at this step"),
    "mock": ("Verificator de dovezi simulat; fără ZKP nouă", "Mock proof verifier; no new ZKP"),
    "authenticated_no_zkp": ("Controale de autentificare și consistență; fără ZKP nouă", "Authentication and consistency checks; no new ZKP"),
}
ATLAS_COPY = {
    "ro": {"heading": "Atlasul vizual al cercetării", "intro": "Explorează constatările și mini-articolele grupate după teme de cercetare. Gruparea descrie relații conceptuale, nu maturitatea produsului.",
           "count_one": "constatare", "count_many": "constatări", "back": "Înapoi la atlas",
           "boundary": "Mediu experimental · exclusiv date sintetice",
           "flow": "Modelul investigat", "observed": "Scenariu documentat", "control": "Control / caz negativ", "limit": "Limită / contraexemplu",
           "caption": "Modelul investigat și relațiile conceptuale dintre cazurile documentate."},
    "en": {"heading": "Research visual atlas", "intro": "Explore findings and articles grouped by research theme. The grouping describes conceptual relationships, not product maturity.",
           "count_one": "finding", "count_many": "findings", "back": "Back to atlas",
           "boundary": "Experimental environment · synthetic data only",
           "flow": "Investigated model", "observed": "Documented scenario", "control": "Control / negative case", "limit": "Limitation / counterexample",
           "caption": "Investigated model and conceptual relationships between the documented cases."},
}


# Overview-only styles, appended to the existing inert stylesheet at build time.
OVERVIEW_CSS = """
.public-research-summary{margin:28px 0 24px}
.public-research-summary h3,.public-gcs h3{font-size:clamp(1.3rem,2.4vw,1.8rem);line-height:1.25;color:#f1e4cb;margin:0 0 14px}
.public-research-counts{display:flex;flex-wrap:wrap;gap:12px 30px;margin:0 0 20px}
.public-research-counts div{min-width:0;flex:0 1 190px}
.public-research-counts dt{color:#c8d4d0;font-size:.88rem}
.public-research-counts dd{margin:0;color:#e4c58e;font-size:2rem;font-weight:750;line-height:1.2}
.public-gcs{margin:32px 0 24px;padding:clamp(15px,3vw,26px);border:1px solid #466168;background:#102329}
.public-gcs p{color:#ccd7d0;line-height:1.6;margin:0 0 12px}
.public-gcs figure{margin:20px auto 0;max-width:680px}
.public-gcs-source,.public-gcs-node{min-width:0;overflow-wrap:anywhere;border:1px solid #6c8490;background:#17282c;padding:14px;text-align:center;color:#e5efeb}
.public-gcs-source{max-width:300px;margin:auto}
.public-gcs-source strong,.public-gcs-node strong{display:block;color:#ebd1a4;margin-bottom:5px}
.public-gcs-arrow{text-align:center;color:#a6e0d9;font-size:1.1rem;margin:5px 0}
.public-gcs-branches{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;align-items:start}
.public-gcs-branch{min-width:0}
.public-gcs-branch:last-child .public-gcs-node{border-color:#69aba3;border-style:dashed}
.public-gcs figcaption{font-size:.84rem;color:#c8d4d0;margin-top:14px}
@media(max-width:600px){.public-gcs-branches{grid-template-columns:1fr;gap:16px}.public-research-counts div{flex:1 1 120px}}
/* Overview only: preserve the research catalog's common CSS. */
.public-research-summary{border-top:1px solid #466168;padding-top:24px}
.public-research-counts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;max-width:560px}
.public-research-counts div{border-top:2px solid #d5b67e;padding:12px 16px;background:#14272c}
.public-research-counts dd{font-size:clamp(2rem,4vw,3rem)}
.public-gcs figure{max-width:840px}
.public-gcs-icon{display:block;width:56px;height:46px;color:#9bd3cf;flex:none}
.public-gcs-source,.public-gcs-node{display:flex;align-items:center;gap:14px;text-align:left;padding:16px}
.public-gcs-source strong,.public-gcs-node strong{margin-bottom:4px}
.public-gcs-fork{width:100%;height:44px;display:block;color:#9bd3cf}
.public-gcs-branch>.public-gcs-arrow:first-child{display:none}
.public-gcs-arrow{height:28px;margin:3px 0}
.public-gcs-arrow svg{width:32px;height:28px}
.public-gcs-branch:last-child .public-gcs-node{background:#142c31}
@media(max-width:600px){.public-gcs-fork{display:none}.public-gcs-source{max-width:none}.public-gcs-branches{gap:12px;margin-left:12px;padding:14px 0 0 18px;border-left:1px solid #9bd3cf}.public-gcs-branch{position:relative}.public-gcs-branch::before{content:"";position:absolute;top:24px;left:-18px;width:17px;border-top:1px solid #9bd3cf}.public-gcs-branch::after{content:"";position:absolute;top:21px;left:-7px;width:6px;height:6px;border-top:1px solid #9bd3cf;border-right:1px solid #9bd3cf;transform:rotate(45deg)}.public-gcs-icon{width:42px;height:38px}.public-gcs-node,.public-gcs-source{gap:10px;padding:12px}.public-research-counts div{padding:10px}}
/* Balance the summary and illustrate proposed observation flow only. */
.public-research-balance{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,48px);align-items:center}
.public-research-metrics{min-width:0}
.public-research-balance .public-research-counts{max-width:none;margin-bottom:16px}
.public-research-balance .public-documentation,.public-research-balance .public-progress{margin:0;max-width:none}
.public-progress p{margin:0 0 12px}.public-progress p:last-child{margin-bottom:0}
.public-research-preview{margin:22px 0 0;padding-top:18px;border-top:1px solid #415256}
.public-research-preview h4{margin:0 0 10px;color:#efcc97;font-size:1.05rem}
.public-research-preview ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;list-style:none;padding:0;margin:0}
.public-research-preview li{min-width:0}
.public-research-preview a{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:56px;height:100%;padding:10px 13px;border:1px solid #466168;background:#102329;color:#e5c18a;text-decoration:none;font-size:.95rem;line-height:1.45}
.public-research-preview a:hover{background:#1e3439}
.public-research-preview a:focus-visible{outline:2px solid #f1d4a2;outline-offset:3px}
.public-research-preview p{color:#d5dcd7;font-size:.95rem;margin:10px 0 0}
@media(max-width:750px){.public-research-preview ul{grid-template-columns:1fr;gap:8px}.public-research-preview a{min-height:44px}}

.public-research-counts dt{font-size:.95rem}
.public-gcs figcaption{font-size:.91rem}
.public-gcs-flow{animation:public-gcs-flow 3s linear infinite}
@keyframes public-gcs-flow{to{stroke-dashoffset:-36}}
@keyframes public-gcs-branch-pulse{0%,100%{opacity:.55}50%{opacity:1}}
@media(max-width:750px){.public-research-balance{grid-template-columns:1fr;gap:18px}}
@media(max-width:600px){.public-gcs-branch::before,.public-gcs-branch::after{border-color:#e5c18a;animation:public-gcs-branch-pulse 3s ease-in-out infinite}}
@media(prefers-reduced-motion:reduce){.public-gcs-flow,.public-gcs-branch::before,.public-gcs-branch::after{animation:none!important}}
"""
OVERVIEW_COPY = {
    "ro": {"heading": "De la verificarea unei condiții la integritatea fluxului de telemetrie",
           "findings": "Constatări documentate", "themes": "Teme de cercetare",
           "direction": "Integrarea TAG cu sistemele GCS",
           "proposed": "Arhitectură propusă",
           "intro": "Următorul obiectiv este un companion TAG experimental, complementar software-ului existent de comandă și control (GCS), într-un mediu izolat, exclusiv sintetic.",
           "source": "ArduPilot SITL", "synthetic": "Observații sintetice",
           "gcs": "Software GCS", "gcs_note": "QGroundControl sau Mission Planner · control separat de TAG",
           "tag": "Companion TAG", "receive": "Doar recepție · fără comenzi sau retransmitere de control",
           "proof": "Dovezi exportabile", "verify": "Verificare independentă offline (obiectiv)",
           "caption": "Arhitectură propusă: observațiile sintetice ar urma să fie recepționate separat de GCS și companionul TAG."},
    "en": {"heading": "From checking a condition to telemetry stream integrity",
           "findings": "Documented findings", "themes": "Research themes",
           "direction": "TAG integration with GCS systems",
           "proposed": "Proposed architecture",
           "intro": "The next objective is an experimental TAG companion alongside existing ground control station (GCS) software, in an isolated, synthetic-only environment.",
           "source": "ArduPilot SITL", "synthetic": "Synthetic observations",
           "gcs": "GCS software", "gcs_note": "QGroundControl or Mission Planner · control separate from TAG",
           "tag": "TAG companion", "receive": "Receive-only · no commands or control relay",
           "proof": "Exportable evidence", "verify": "Independent offline verification (objective)",
           "caption": "Proposed architecture: the GCS and TAG companion would receive the synthetic observations separately."},
}


def render_overview_progress(journal: dict, lang: str) -> str:
    """Derived counts and proposed architecture, never a separate evidence registry."""
    c = OVERVIEW_COPY[lang]
    e = escape
    # A small editorial selection; canonical titles and stable URLs only.
    selected_ids = ("synthetic-proof-offline", "sitl-zkp-integrated", "synthetic-source-emission-gap")
    entries = {item["id"]: item for item in journal["entries"]}
    examples = "".join(
        f'<li><a href="/{lang}/research/{slug}/">{e(entries[slug][lang]["title"])}<span aria-hidden="true"> →</span></a></li>'
        for slug in selected_ids if slug in entries
    )
    preview_label = "Câteva exemple din jurnal" if lang == "ro" else "A few examples from the journal"
    preview_note = ("Mini-articole cu diagrame, metode experimentale, controale, rezultate și limite, însoțite de documentația dovezilor."
                    if lang == "ro" else "Articles with diagrams, experimental methods, controls, findings and limitations, with links to the evidence.")
    preview = (f'<div class="public-research-preview"><h4>{e(preview_label)}</h4><ul>{examples}</ul>'
               f'<p>{e(preview_note)}</p></div>') if examples else ""
    findings = len(journal["entries"])
    themes = len({item["article"]["visual"]["theme"] for item in journal["entries"]})
    icons = {
        "source": '<path d="M14 24h36M32 6v36M12 10l40 28M52 10L12 38"/><rect x="24" y="16" width="16" height="16" rx="4"/><circle cx="12" cy="10" r="5"/><circle cx="52" cy="10" r="5"/><circle cx="12" cy="38" r="5"/><circle cx="52" cy="38" r="5"/>',
        "gcs": '<rect x="5" y="5" width="54" height="34" rx="3"/><path d="M13 29l11-12 10 7 12-10M25 39v6m14-6v6M18 45h28"/>',
        "tag": '<path d="M32 4l23 12v23L32 51 9 39V16Z"/><path d="M20 24h24M20 31h24M20 38h14"/>',
        "proof": '<rect x="5" y="6" width="30" height="42" rx="3"/><path d="M12 17h16M12 25h16M12 33h12"/><circle cx="45" cy="32" r="15"/><path d="M39 32l5 5 8-10"/>',
    }
    def node(title, note, cls="public-gcs-node"):
        icon = ('<svg class="public-gcs-icon" viewBox="0 0 64 54" aria-hidden="true" focusable="false" '
                'fill="none" stroke="currentColor" stroke-width="1.8">' + icons[title] + '</svg>')
        return f'<div class="{cls}">{icon}<div><strong>{e(c[title])}</strong>{e(c[note])}</div></div>'
    arrow = ('<div class="public-gcs-arrow" aria-hidden="true"><svg viewBox="0 0 32 28" fill="none" stroke="currentColor" stroke-width="1.5">'
             '<path d="M16 1v23m-6-6 6 6 6-6"/></svg></div>')
    fork = ('<svg class="public-gcs-fork" viewBox="0 0 840 44" preserveAspectRatio="none" aria-hidden="true" '
            'fill="none" stroke="currentColor" stroke-width="1.5"><path d="M420 0v15H210v26m-6-6 6 6 6-6M420 15h210v26m-6-6 6 6 6-6"/><path class="public-gcs-flow" d="M420 0v15H210v26M420 0v15h210v26" stroke="#e5c18a" stroke-dasharray="3 15"/></svg>')
    return (
        f'<section class="public-research-summary" aria-labelledby="public-research-title">'
        f'<h3 id="public-research-title">{e(c["heading"])}</h3>'
        f'<div class="public-research-balance"><div class="public-research-metrics"><dl class="public-research-counts"><div><dt>{e(c["findings"])}</dt><dd id="public-finding-count">{findings}</dd></div>'
        f'<div><dt>{e(c["themes"])}</dt><dd id="public-theme-count">{themes}</dd></div></dl>'
        f'<p class="public-documentation"><a href="/{lang}/research/">{e(COPY[lang]["cta"])}</a></p></div>'
        '<div class="public-progress">' + "".join(f"<p>{e(part)}</p>" for part in COPY[lang]["home_progress"]) + '</div></div>' + preview + '</section>'
        f'<section class="public-gcs" aria-labelledby="public-gcs-title">'
        f'<h3 id="public-gcs-title">{e(c["direction"])}</h3><p><strong>{e(c["proposed"])}</strong></p>'
        f'<p>{e(c["intro"])}</p><figure aria-label="{e(c["direction"], quote=True)}">'
        + node("source", "synthetic", "public-gcs-source") + fork
        + '<div class="public-gcs-branches"><div class="public-gcs-branch">'
        + arrow + node("gcs", "gcs_note")
        + '</div><div class="public-gcs-branch">'
        + arrow + node("tag", "receive") + arrow + node("proof", "verify")
        + f'</div></div><figcaption>{e(c["caption"])}</figcaption></figure></section>'
    )


# Original decorative line art; symbols identify themes/cases, not assurance.
JOURNAL_ICONS = {
    "foundations": '<path d="M12 2l8 4v6c0 5-4 8-8 10-4-2-8-5-8-10V6z"/><path d="m8 12 3 3 5-6"/>',
    "source": '<circle cx="8" cy="8" r="4"/><path d="M12 8h9m-3 0v4m-3-4v3M5 18h14m-7-3v6"/>',
    "coverage": '<path d="M2 12h4l3-6 4 12 3-6h6"/><path d="M3 4v16m18-16v16"/>',
    "state": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 4 16 4 16 0V5M4 12c0 4 16 4 16 0"/>',
    "aggregate": '<path d="M3 3h6v6H3zM15 3h6v6h-6zM9 15h6v6H9zM6 9v3h12V9M12 12v3"/>',
    "emission": '<circle cx="12" cy="4" r="2"/><circle cx="5" cy="20" r="2"/><circle cx="19" cy="20" r="2"/><path d="M12 6v5H5v7m7-7h7v7"/>',
    "observed": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    "control": '<path d="M12 3l9 17H3zM12 9v5m0 3v.1"/>',
    "limit": '<path d="M4 4h16v16H4zM8 16l8-8m-8 0h8v8"/>',
    "question": '<circle cx="12" cy="12" r="9"/><path d="M9 8a3 3 0 1 1 4 3c-1 1-1 2-1 3m0 3v.1"/>',
}


def journal_icon(kind):
    return ('<svg class="r-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" '
            'aria-hidden="true" focusable="false">' + JOURNAL_ICONS[kind] + '</svg>')


def journal_header(lang, suffix, article=False):
    name = "Inițiativa Română pentru Spațiul Cibernetic" if lang == "ro" else "Romanian Cyber Space Initiative"
    target = f"/{lang}/research/" if article else f"/{lang}/"
    label = ARTICLE_LABELS[lang]["back"] if article else COPY[lang]["home"]
    return (f'<header class="r-header"><a class="r-brand" href="/{lang}/">'
            f'<span class="r-brand-tag">TAG</span><img src="/assets/rocsi-mark.svg" width="34" height="34" alt="">'
            f'<span class="r-brand-name">{escape(name)}</span></a><div class="r-header-nav">'
            f'<a href="{target}">{escape(label)}</a>{language_dropdown(lang, suffix, "r-lang")}</div></header>')


def journal_footer(lang, *, sponsorship=False):
    ro = lang == "ro"
    affiliation = ("TAG este o inițiativă de cercetare a Inițiativei Române pentru Spațiul Cibernetic."
                   if ro else "TAG is a research initiative of the Romanian Cyber Space Initiative.")
    detail = ("Descoperă cercetările deschise ROCSI și oportunitățile de colaborare."
              if ro else "Explore ROCSI’s open research and collaboration opportunities.")
    label = "Descoperă ROCSI" if ro else "Explore ROCSI"
    c = COPY[lang]
    return (f'<footer class="r-footer"><div class="r-affiliation"><img src="/assets/rocsi-mark.svg" alt="" width="48" height="48">'
            f'<div><strong>{escape(affiliation)}</strong><p>{escape(detail)}</p></div>'
            f'<a class="r-secondary" href="https://rocsi.eu/{lang}">{escape(label)}</a></div>'
            f'<a href="{REPO}">{escape(c["github"])}</a><p>{escape(c["foot"])}</p>'
            + (sponsor_cta(lang) if sponsorship else "")
            + '<p>EXPERIMENTAL · SYNTHETIC_ONLY · A0_SYNTHETIC · NOT VALIDATION OR PRODUCTION AUTHORIZATION</p></footer>')


def journal_metrics(journal, groups, lang):
    labels = ("Constatări documentate", "Teme de cercetare") if lang == "ro" else ("Documented findings", "Research themes")
    return (f'<dl class="r-metrics"><div><dt>{labels[0]}</dt><dd>{len(journal["entries"])}</dd></div>'
            f'<div><dt>{labels[1]}</dt><dd>{len(groups)}</dd></div></dl>')


def render_visual_diagram(item: dict, lang: str) -> str:
    """Static, semantic HTML; all node text is escaped and data comes from journal."""
    c = ATLAS_COPY[lang]
    article = item["article"]
    stages = "".join(f"<li>{escape(stage)}</li>" for stage in article[lang]["stages"])
    mode = ATLAS_MODES[article["visual"]["mode"]][lang == "en"]
    cases = []
    for path in article["visual"]["paths"]:
        kind = path["kind"]
        nodes = "".join(f'<div class="r-visual-node" role="listitem">{escape(node[lang])}</div>'
                        for node in path["nodes"])
        cases.append(f'<section class="r-visual-case r-visual-case-{kind}"><h3>{journal_icon(kind)}{escape(c[kind])}</h3>'
                     f'<div class="r-visual-path" role="list" aria-label="{escape(c[kind], quote=True)}">{nodes}</div></section>')
    return (f'<figure class="r-diagram" aria-label="{escape(item[lang]["title"], quote=True)}">'
            f'<div class="r-figure-title">{journal_icon(article["visual"]["theme"])}{escape(ATLAS_THEMES[article["visual"]["theme"]][lang == "en"])}</div>'
            f'<p class="r-atlas-boundary">{escape(c["boundary"])} · A0_SYNTHETIC</p>'
            f'<p class="r-atlas-boundary r-atlas-mode">{escape(mode)}</p>'
            f'<h3 class="r-visual-heading">{escape(c["flow"])}</h3><ol>{stages}</ol>'
            + "".join(cases) + f'<figcaption>{escape(c["caption"])}</figcaption></figure>')


def atlas_groups(journal: dict):
    """One grouping, newest finding first within each theme; no parallel registry."""
    groups = {}
    for number, item in reversed(list(enumerate(journal["entries"], 1))):
        groups.setdefault(item["article"]["visual"]["theme"], []).append((number, item))
    return groups


def render_atlas_map(groups: dict, lang: str) -> str:
    c = ATLAS_COPY[lang]
    links = []
    for theme, items in groups.items():
        label = ATLAS_THEMES[theme][lang == "en"]
        count = len(items)
        unit = c["count_one" if count == 1 else "count_many"]
        links.append(f'<a class="r-atlas-group" href="#theme-{theme}">{journal_icon(theme)}<strong>{escape(label)}</strong>'
                     f'<span>{count} {escape(unit)} →</span></a>')
    return (f'<section class="r-section" id="visual-atlas"><h2>{escape(c["heading"])}</h2>'
            f'<p class="r-section-intro">{escape(c["intro"])}</p>'
            f'<nav class="r-atlas-map" aria-label="{escape(c["heading"], quote=True)}">{"".join(links)}</nav></section>')


def render_theme_findings(groups: dict, lang: str) -> str:
    c = COPY[lang]
    e = escape
    sections = []
    for theme, items in groups.items():
        entries = []
        for number, item in items:
            copy = item[lang]
            slug = e(item["id"], quote=True)
            entries.append(f'<article class="r-entry" id="{slug}"><p class="r-kicker">{number:02d} · {e(copy["field"])}</p>'
                           f'<h4>{e(copy["title"])}</h4><p><strong class="r-entry-label">{"Rezultat experimental" if lang == "ro" else "Experimental result"}</strong>{e(copy["result"])}</p>'
                           f'<p class="r-limit"><strong class="r-entry-label">{e(c["limit"])}:</strong> {e(copy["insight"])}</p>'
                           f'<div class="r-entry-actions"><a class="r-primary" href="/{lang}/research/{slug}/">{e(ARTICLE_LABELS[lang]["open"])}</a>'
                           f'<a href="{REPO}/blob/main/{e(item["evidence_path"], quote=True)}">{e(c["evidence"])}</a></div></article>')
        sections.append(f'<section class="r-theme" id="theme-{theme}"><h3>{journal_icon(theme)}{e(ATLAS_THEMES[theme][lang == "en"])}</h3>'
                        f'<div class="r-grid">{"".join(entries)}</div>'
                        f'<a class="r-theme-back" href="#visual-atlas">{e(ATLAS_COPY[lang]["back"])}</a></section>')
    return "".join(sections)


def research_page(journal, scenarios, verifier, lang):
    c=COPY[lang]
    e=escape
    other="en" if lang=="ro" else "ro"
    url=f"{ORIGIN}/{lang}/research/"
    groups = atlas_groups(journal)
    demos=[]
    for case,title,note in c["cases"]:
        data=scenarios["cases"][case]
        claim=c[data["claim"].lower()]
        crypto=c[data["cryptographic"].lower()]
        kind = "observed" if case == "below_limit_local_publication" else "control"
        control_label = (("Control pozitiv" if kind == "observed" else "Control negativ")
                         if lang == "ro" else ("Positive control" if kind == "observed" else "Negative control"))
        demos.append(f'<details class="r-demo"><summary data-kind="{kind}">{journal_icon(kind)}<span><strong>{e(title)}</strong><small>{e(control_label)} · {e(c["mock"])}</small></span></summary><div class="r-demo-body"><p class="r-status">{e(c["mock"])}</p><p>{e(note)}</p><p><strong>{e(c["claim"])}:</strong> {e(claim)}<br><strong>{e(c["crypto"])}:</strong> {e(crypto)}</p></div></details>')
    recorded=c["record_valid" if verifier["cryptographic"]=="VALID" else "record_invalid"]
    question=journal["next_question"][lang]
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(c["title"])} | TAG · ROCSI</title><meta name="robots" content="noindex,nofollow"><meta name="description" content="{e(c["lead"],quote=True)}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="ro" href="{ORIGIN}/ro/research/"><link rel="alternate" hreflang="en" href="{ORIGIN}/en/research/"><link rel="alternate" hreflang="x-default" href="{ORIGIN}/ro/research/"><link rel="icon" href="/assets/favicon.svg">
<meta property="og:title" content="{e(c["title"],quote=True)} | TAG · ROCSI"><meta property="og:description" content="{e(c["lead"],quote=True)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{ORIGIN}/og/{lang}.png"><meta property="og:type" content="website">
<style>{CSS}</style></head><body class="research-page"><div class="r-wrap">
{journal_header(lang, "/research/")}
<main><section class="r-hero"><p class="r-kicker">{e(c["label"])}</p><h1>{e(c["title"])}</h1><p class="r-lead">{e(c["lead"])}</p><p class="r-boundary">{e(c["boundary"])}</p>{journal_metrics(journal, groups, lang)}<nav class="r-nav" aria-label="{e(c["title"],quote=True)}"><a href="#visual-atlas">{e(ATLAS_COPY[lang]["heading"])}</a><a href="#findings">{e(c["findings"])}</a><a href="#demonstrations">{e(c["demos"])}</a><a href="#next">{e(c["next"])}</a></nav></section>
{render_atlas_map(groups, lang)}
<section class="r-section" id="findings"><h2>{e(c["findings"])}</h2><p class="r-section-intro">{e(c["intro"])}</p>{render_theme_findings(groups, lang)}</section>
<section class="r-section" id="demonstrations"><h2>{e(c["demos"])}</h2><p class="r-section-intro">{e(c["demo_intro"])}</p><aside class="r-feature"><h3>{e(c["record"])}</h3><p>{e(recorded)}</p><p>{e(c["record_limit"])}</p></aside>{"".join(demos)}</section>
<section class="r-section" id="next"><h2>{e(c["next"])}</h2><div class="r-questions"><h3>{journal_icon("question")}<span>{e(question["title"])}</span></h3><p>{e(question["description"])}</p></div></section></main>
{journal_footer(lang, sponsorship=True)}</div></body></html>'''


def render_engineering_progress(item: dict, lang: str) -> str:
    """Supplementary material only; never replaces a finding or its provenance."""
    progress = item["article"].get("engineering_progress")
    if progress is None:
        return ""
    e = escape
    local = progress[lang]
    boundary = " · ".join(progress["labels"])
    figures = []
    for figure in progress["figures"]:
        copy = figure[lang]
        figures.append(
            f'<figure><img src="/{e(figure["path"], quote=True)}" '
            f'width="{figure["width"]}" height="{figure["height"]}" loading="lazy" '
            f'alt="{e(copy["alt"], quote=True)}">'
            f'<figcaption>{e(copy["caption"])}<span class="r-boundary">{e(boundary)}'
            f' · {e(local["prototype"])}</span></figcaption></figure>')
    extra = (f'<details><summary>{e(local["more"])}</summary>{"".join(figures[1:])}</details>'
             if len(figures) > 1 else "")
    return (f'<section class="r-article-section r-progress-evidence" id="engineering-progress">'
            f'<p class="r-kicker">{e("Progres ingineresc suplimentar" if lang == "ro" else "Supplementary engineering progress")}</p>'
            f'<h2>{e(local["title"])}</h2><p>{e(local["context"])}</p>'
            f'<p class="r-boundary">{e(boundary)} · {e(local["prototype"])}</p>'
            f'{figures[0]}<p>{e(local["result"])}</p>{extra}<p>{e(local["limitation"])}</p>'
            f'<p><a href="{REPO}/blob/main/{e(progress["evidence_path"], quote=True)}">'
            f'{e(local["source"])}</a></p></section>')


def article_page(item: dict, lang: str) -> str:
    """Static bilingual article from the checked, public-safe journal record."""
    e = escape
    labels = ARTICLE_LABELS[lang]
    copy = item[lang]
    article = item["article"][lang]
    slug = item["id"]
    other = "en" if lang == "ro" else "ro"
    url = f"{ORIGIN}/{lang}/research/{slug}/"
    other_url = f"{ORIGIN}/{other}/research/{slug}/"
    nav_keys = ("observed", "question", "principle", "formula", "diagram", "method", "interpretation", "controls", "limitations")
    contents = "".join(f'<a href="#{key}">{e("Diagramă" if lang == "ro" else "Diagram") if key == "diagram" else e(labels[key])}</a>' for key in nav_keys)
    if "engineering_progress" in item["article"]:
        contents += '<a href="#engineering-progress">' + e("Progres ingineresc" if lang == "ro" else "Engineering progress") + '</a>'
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(copy["title"])} | TAG · ROCSI</title><meta name="robots" content="noindex,nofollow"><meta name="description" content="{e(copy["result"],quote=True)}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="ro" href="{ORIGIN}/ro/research/{slug}/"><link rel="alternate" hreflang="en" href="{ORIGIN}/en/research/{slug}/"><link rel="alternate" hreflang="x-default" href="{ORIGIN}/ro/research/{slug}/"><link rel="icon" href="/assets/favicon.svg">
<meta property="og:title" content="{e(copy["title"],quote=True)} | TAG · ROCSI"><meta property="og:description" content="{e(copy["result"],quote=True)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{ORIGIN}/og/{lang}.png"><meta property="og:type" content="article">
<style>{CSS}</style></head><body class="research-page"><div class="r-wrap">
{journal_header(lang, "/research/" + slug + "/", article=True)}
<main><article class="r-article" id="{slug}"><p class="r-kicker">{e(copy["field"])}</p><h1>{e(copy["title"])}</h1><p class="r-boundary">{e(COPY[lang]["boundary"])}</p>
<div class="r-article-meta">{journal_icon(item["article"]["visual"]["theme"])}{e(ATLAS_THEMES[item["article"]["visual"]["theme"]][lang == "en"])}</div>
<nav class="r-contents" aria-label="{"În acest articol" if lang == "ro" else "In this article"}">{contents}</nav>
<section class="r-article-section r-article-section-observed" id="observed"><h2>{e(labels["observed"])}</h2><p>{e(copy["result"])}</p></section>
<section class="r-article-section" id="question"><h2>{e(labels["question"])}</h2><p>{e(article["question"])}</p></section>
<section class="r-article-section" id="principle"><h2>{e(labels["principle"])}</h2><p>{e(article["principle"])}</p></section>
<section class="r-article-section" id="formula"><h2>{e(labels["formula"])}</h2><pre class="r-equation"><code>{e(item["article"]["formula"])}</code></pre>
<p>{e(article["formula_note"])}</p></section>
<div id="diagram">{render_visual_diagram(item, lang)}</div>
<section class="r-article-section" id="method"><h2>{e(labels["method"])}</h2><p>{e(article["method"])}</p></section>
<section class="r-article-section" id="interpretation"><h2>{e(labels["interpretation"])}</h2><p>{e(article["interpretation"])}</p></section>
<section class="r-article-section" id="controls"><h2>{e(labels["controls"])}</h2><p>{e(article["controls"])}</p></section>
<section class="r-article-section r-article-section-limitations" id="limitations"><h2>{e(labels["limitations"])}</h2><p>{e(copy["insight"])}</p></section>
{render_engineering_progress(item, lang)}
<div class="r-provenance"><a class="r-primary" href="{REPO}/blob/main/{e(item["evidence_path"],quote=True)}">{e(labels["source"])}</a>
<a class="r-secondary" href="/{lang}/research/#theme-{item["article"]["visual"]["theme"]}">{e(labels["back"])}</a></div></article></main>
{journal_footer(lang)}</div></body></html>"""
