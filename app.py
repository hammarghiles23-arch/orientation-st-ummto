import streamlit as st
import os

st.set_page_config(
    page_title="Orientation ST - UMMTO",
    page_icon="🎓",
    layout="centered"
)

st.markdown("""
<style>
.stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background-color: #F7F5EE !important;
    color: #0F0F0F !important;
}
h1, h2, h3, h4, p, span, label, div, .stMarkdown {
    color: #0F0F0F !important;
}
.stButton > button, [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #EFECE3 !important;
    color: #0F0F0F !important;
    border: 1.5px solid #9E9B90 !important;
    border-radius: 6px !important;
    font-weight: 700 !important;
}
.stButton > button:hover {
    background-color: #E4E0D3 !important;
    border-color: #0F0F0F !important;
}
.footer-gt {
    margin-top: 40px;
    padding: 16px;
    background-color: #EFECE3;
    border: 1.5px solid #9E9B90;
    border-radius: 8px;
    text-align: center;
}
.footer-gt a {
    color: #0F0F0F !important;
    text-decoration: none;
    font-weight: 700;
    margin: 0 10px;
    display: inline-block;
}
.footer-gt a:hover {
    text-decoration: underline;
}
</style>
""", unsafe_allow_html=True)

RESIDENCES_UMMTO = {
    "Tamda (Homme / Femme)": {"bastos_min": 30, "tamda_min": 0},
    "Bastos (Femme uniquement)": {"bastos_min": 0, "tamda_min": 30},
    "Hasnaoua (Homme / Femme)": {"bastos_min": 8, "tamda_min": 32},
    "Rehahlia - Oued Aïssi (Homme / Femme)": {"bastos_min": 18, "tamda_min": 16},
    "Oued Aïssi (Homme / Femme)": {"bastos_min": 20, "tamda_min": 15},
    "M'Douha (Femme uniquement)": {"bastos_min": 15, "tamda_min": 38},
    "Boukhalfa (Homme uniquement)": {"bastos_min": 20, "tamda_min": 45},
}

COMMUNES_TIZI = {
    "Tizi Ouzou": (0, 20), "Ouaguenoun": (40, 10), "Draa Ben Khedda": (40, 60),
    "Beni Aissi": (40, 55), "Tirmitine": (40, 60), "Tizi Rached": (45, 25),
    "Beni Zmenzer": (45, 65), "Irdjen": (45, 50), "Sidi Namane": (45, 65),
    "Tadmait": (45, 65), "Ait Aissa Mimoun": (50, 25), "Boudjima": (50, 30),
    "Makouda": (50, 45), "Beni Douala": (50, 65), "Maatkas": (50, 70),
    "Souk El Thenine": (50, 70), "Freha": (55, 25), "Larbaa Nath Irathen": (55, 65),
    "Timizart": (60, 30), "Mekla": (60, 35), "Ait Mahmoud": (60, 75),
    "Ait Oumalou": (60, 70), "Ait Yahia Moussa": (60, 80), "Azazga": (65, 35),
    "Aghribs": (65, 40), "Mizrana": (65, 60), "Ait Aggouacha": (65, 75),
    "Ouadhia": (65, 85), "Tizi N'Tleta": (65, 85), "Ait Khellili": (70, 45),
    "Ain Zaouia": (70, 90), "Beni Yenni": (70, 90), "Draa El Mizan": (70, 90),
    "Tizi Gheniff": (70, 90), "Souamaa": (75, 45), "Agouni Gueghrane": (75, 95),
    "Ait Bouaddou": (75, 95), "Ait Toudert": (75, 95), "Boghni": (75, 95),
    "Frikat": (75, 95), "Mechtras": (75, 95), "M'Kira": (75, 95),
    "Yakouren": (80, 50), "Iflissen": (80, 75), "Ait Boumahdi": (80, 100),
    "Assi Youcef": (80, 100), "Bounouh": (80, 100), "Ouacif": (80, 100),
    "Ifigha": (85, 55), "Tigzirt": (85, 80), "Abi Youcef": (85, 105),
    "Ain El Hammam": (85, 105), "Ait Yahia": (85, 105), "Yatafen": (85, 105),
    "Akerrou": (90, 75), "Bouzeguene": (95, 65), "Akbil": (95, 115),
    "Iboudraren": (95, 115), "Imsouhel": (95, 115), "Idjeur": (100, 70),
    "Illoula Oumalou": (100, 70), "Azeffoun": (100, 85), "Iferhounene": (100, 120),
    "Ath Zikki": (110, 80), "Illilten": (110, 130), "Ait Chafaa": (115, 100),
    "Zekri": (120, 90),
}

def fmt_duree(minutes):
    if minutes == 0:
        return "0 min (Sur place)"
    if minutes < 60:
        return f"~{minutes} min"
    return f"~{minutes // 60} h {minutes % 60:02d}"

SPECIALITES_UMMTO = {
    "Automatique": {
        "faculte": "FGEI", "seuil": 10.41, "campus": "Bastos",
        "campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
        "matieres": ("Maths", "Informatique"), "bac_favori": "Mathématiques",
        "modules_piliers": ["Systèmes asservis et régulation", "Automates Programmables Industriels (API) et Robotique"],
        "domaines": ["Robotique, capteurs et automatisation industrielle", "Programmation, informatique industrielle et simulation numérique"],
        "hobbies": ["💻 Jeux vidéo, codage, robotique & montages Arduino"],
        "env": ["En usine / Site industriel (Production, maintenance, automatisation)", "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)"],
        "l2_s3": [("Mathématiques 3", 3, "3h00"), ("Électronique fondamentale 1", 2, "4h30"), ("Électrotechnique fondamentale 1", 2, "4h30"), ("Informatique 3", 2, "3h00")],
        "l2_s4": [("Logique combinatoire et séquentielle", 3, "4h30"), ("Théorie du signal", 3, "3h00"), ("Mesures électriques et capteurs", 2, "4h30"), ("Méthodes numériques", 2, "3h00")],
        "l3_s5": [("Systèmes asservis linéaires", 3, "4h30"), ("Automates Programmables Industriels (API)", 3, "4h30"), ("Capteurs et instrumentation", 2, "3h00")],
        "l3_s6": [("Systèmes échantillonnés", 3, "4h30"), ("Robotique industrielle", 3, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
        "masters": "• **Master Automatique et Systèmes** (FGEI)\n• **Master Informatique Industrielle et Robotique**\n• **Master Automatique et Informatique Industrielle**",
        "stages_tizi": "• **Usine Mahindra / SAIDA (Oued Aissi)**\n• **Novo Nordisk (Oued Aissi)**",
        "clubs_ummto": "• **GeekTronic Club** & **Club Scientifique d'Informatique (CSI)**",
        "logiciels": "MATLAB/Simulink, TIA Portal, LabVIEW, Proteus",
    },
    "Télécommunications": {
        "faculte": "FGEI", "seuil": 10.23, "campus": "Bastos",
        "campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
        "matieres": ("Maths", "Informatique"), "bac_favori": "Mathématiques",
        "modules_piliers": ["Théorie du signal et communications numériques", "Antennes, hyperfréquences et fibre optique"],
        "domaines": ["Électronique embarquée, réseaux et télécommunications", "Programmation, informatique industrielle et simulation numérique"],
        "hobbies": ["💻 Jeux vidéo, codage, robotique & montages Arduino"],
        "env": ["Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)", "Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)"],
        "l2_s3": [("Mathématiques 3", 3, "3h00"), ("Électronique fondamentale 1", 2, "4h30"), ("Probabilités et statistiques", 2, "3h00"), ("Informatique 3", 2, "3h00")],
        "l2_s4": [("Théorie du signal", 3, "3h00"), ("Ondes électromagnétiques", 3, "3h00"), ("Lignes de transmission", 2, "3h00"), ("Réseaux informatiques", 2, "3h00")],
        "l3_s5": [("Communications analogiques et numériques", 3, "4h30"), ("Antennes et hyperfréquences", 3, "4h30"), ("Théorie de l'information", 2, "3h00")],
        "l3_s6": [("Communications optiques (Fibre)", 3, "3h00"), ("Réseaux mobiles (4G/5G)", 3, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
        "masters": "• **Master Télécommunications et Réseaux** (FGEI)\n• **Master Systèmes de Télécommunications** (FGEI)",
        "stages_tizi": "• **Algérie Télécom (Tizi Ouzou)**\n• **Mobilis / Djezzy / Ooredoo (Directions régionales)**",
        "clubs_ummto": "• **GeekTronic Club** & **Club Scientifique d'Informatique (CSI)**",
        "logiciels": "MATLAB/Simulink, Cisco Packet Tracer, CST Studio, Python",
    },
    "Électronique": {
        "faculte": "FGEI", "seuil": 10.15, "campus": "Bastos",
        "campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
        "matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique (Génie Électrique)",
        "modules_piliers": ["Électronique analogique et numérique", "Microcontrôleurs et systèmes embarqués"],
        "domaines": ["Électronique embarquée, réseaux et télécommunications", "Robotique, capteurs et automatisation industrielle"],
        "hobbies": ["💻 Jeux vidéo, codage, robotique & montages Arduino", "🔧 Bricolage, réparation d'appareils & mécanique"],
        "env": ["En laboratoire / Atelier (Mesures, chimie, prototypage électronique)", "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)"],
        "l2_s3": [("Mathématiques 3", 3, "3h00"), ("Électronique fondamentale 1", 3, "4h30"), ("Électrotechnique fondamentale 1", 2, "4h30"), ("Informatique 3", 2, "3h00")],
        "l2_s4": [("Électronique fondamentale 2", 3, "4h30"), ("Logique combinatoire et séquentielle", 3, "4h30"), ("Théorie du signal", 2, "3h00"), ("Mesures électriques", 2, "4h30")],
        "l3_s5": [("Microprocesseurs et microcontrôleurs", 3, "4h30"), ("Électronique des impulsions", 3, "4h30"), ("Systèmes asservis", 2, "3h00")],
        "l3_s6": [("Systèmes embarqués et FPGA", 3, "4h30"), ("Instrumentation électronique", 3, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
        "masters": "• **Master Électronique des Systèmes Embarqués** (FGEI)\n• **Master Instrumentation** (FGEI)\n• **Master Microélectronique**",
        "stages_tizi": "• **ENIEM (Oued Aissi)**\n• **Electro-Industries (Azazga)**",
        "clubs_ummto": "• **GeekTronic Club**",
        "logiciels": "Proteus, KiCad, Arduino IDE, MPLAB, MATLAB",
    },
    "Électrotechnique": {
        "faculte": "FGEI", "seuil": 10.10, "campus": "Bastos",
        "campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
        "matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique (Génie Électrique)",
        "modules_piliers": ["Machines électriques et transformateurs", "Réseaux électriques et énergies renouvelables"],
        "domaines": ["Énergie électrique, haute tension et énergies renouvelables", "Robotique, capteurs et automatisation industrielle"],
        "hobbies": ["🔧 Bricolage, réparation d'appareils & mécanique"],
        "env": ["En usine / Site industriel (Production, maintenance, automatisation)", "Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)"],
Utilisez le code avec précaution.
"l2_s3": [("Mathématiques 3", 3, "3h00"), ("Électrotechnique fondamentale 1", 3, "4h30"), ("Électronique fondamentale 1", 2, "4h30"), ("Informatique 3", 2, "3h00")],
"l2_s4": [("Électrotechnique fondamentale 2", 3, "4h30"), ("Mesures électriques et magnétiques", 2, "4h30"), ("Logique combinatoire", 2, "3h00"), ("Méthodes numériques", 2, "3h00")],
"l3_s5": [("Machines électriques", 3, "4h30"), ("Réseaux électriques", 3, "4h30"), ("Électronique de puissance", 3, "4h30")],
"l3_s6": [("Commande des machines électriques", 3, "4h30"), ("Énergies renouvelables", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Réseaux Électriques (FGEI)\n• Master Machines Électriques\n• Master Énergies Renouvelables en Électrotechnique",
"stages_tizi": "• Sonelgaz (Tizi Ouzou)\n• Electro-Industries (Azazga)\n• ENIEM (Oued Aissi)",
"clubs_ummto": "• GeekTronic Club & Club Énergies Renouvelables",
"logiciels": "MATLAB/Simulink, AutoCAD Electrical, PVsyst, ETAP",
},
"Génie Mécanique": {
"faculte": "FGC", "seuil": 10.05, "campus": "Tamda",
"campus_detail": "📍 Campus Tamda (Pôle Universitaire)",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique (Génie Mécanique)",
"modules_piliers": ["Résistance des matériaux (RDM) et mécanique des fluides", "Conception mécanique (CAO/DAO) et fabrication"],
"domaines": ["Conception mécanique, moteurs, machines et fabrication", "Énergie électrique, haute tension et énergies renouvelables"],
"hobbies": ["🔧 Bricolage, réparation d'appareils & mécanique", "🎨 Dessin, design, architecture & modélisation 3D"],
"env": ["En usine / Site industriel (Production, maintenance, automatisation)", "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)"],
"l2_s3": [("Mathématiques 3", 3, "3h00"), ("Mécanique rationnelle", 3, "4h30"), ("Résistance des matériaux 1", 3, "4h30"), ("Dessin technique / CAO", 2, "3h00")],
"l2_s4": [("Mécanique des fluides", 3, "4h30"), ("Thermodynamique appliquée", 3, "4h30"), ("Résistance des matériaux 2", 2, "3h00"), ("Science des matériaux", 2, "3h00")],
"l3_s5": [("Construction mécanique", 3, "4h30"), ("Fabrication mécanique", 3, "4h30"), ("Transfert thermique", 2, "3h00")],
"l3_s6": [("Maintenance industrielle", 3, "3h00"), ("Éléments finis et simulation", 3, "4h30"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Construction Mécanique (FGC)\n• Master Énergétique (FGC)\n• Master Fabrication Mécanique et Productique",
"stages_tizi": "• ENIEM (Oued Aissi)\n• Electro-Industries (Azazga)\n• IRG / Laiterie Draa Ben Khedda",
"clubs_ummto": "• Club Mécanique & Innovation (Tamda)",
"logiciels": "SolidWorks, AutoCAD, ANSYS, CATIA",
},
"Génie Civil": {
"faculte": "FGC", "seuil": 10.20, "campus": "Tamda",
"campus_detail": "📍 Campus Tamda (Pôle Universitaire)",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique (Génie Civil)",
"modules_piliers": ["Béton armé et calcul des structures", "Géotechnique, topographie et ouvrages d'art"],
"domaines": ["Bâtiment, travaux publics, ponts et structures", "Eau, barrages, environnement et hydraulique"],
"hobbies": ["🎨 Dessin, design, architecture & modélisation 3D"],
"env": ["Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)", "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)"],
"l2_s3": [("Mathématiques 3", 3, "3h00"), ("Résistance des matériaux 1", 3, "4h30"), ("Mécanique des fluides", 2, "3h00"), ("Dessin de bâtiment", 2, "3h00")],
"l2_s4": [("Résistance des matériaux 2", 3, "4h30"), ("Géologie et mécanique des sols", 3, "4h30"), ("Matériaux de construction", 2, "4h30"), ("Topographie", 2, "3h00")],
"l3_s5": [("Béton armé 1", 3, "4h30"), ("Calcul des structures", 3, "4h30"), ("Fondations et ouvrages de soutènement", 2, "3h00")],
"l3_s6": [("Béton armé 2", 3, "4h30"), ("Construction métallique", 3, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Structures (FGC)\n• Master Géotechnique (FGC)\n• Master Voies et Ouvrages d'Art (VOA)",
"stages_tizi": "• Direction des Travaux Publics (DTP Tizi Ouzou)\n• CTC Centre (Contrôle Technique de Construction)\n• Bureaux d'études BTP (Tizi Ouzou)",
"clubs_ummto": "• Club Génie Civil UMMTO (Tamda)",
"logiciels": "AutoCAD, Autodesk Robot, ETABS, Covadis",
},
"Génie des Procédés": {
"faculte": "FGC", "seuil": 10.00, "campus": "Tamda",
"campus_detail": "📍 Campus Tamda (Pôle Universitaire)",
"matieres": ("Chimie", "Physique"), "bac_favori": "Sciences Expérimentales",
"modules_piliers": ["Thermodynamique chimique et cinétique", "Opérations unitaires, chimie pharmaceutique et environnement"],
"domaines": ["Chimie industrielle, pharmacie, agroalimentaire et environnement", "Eau, barrages, environnement et hydraulique"],
"hobbies": ["🧪 Expériences scientifiques, nature & écologie"],
"env": ["En laboratoire / Atelier (Mesures, chimie, prototypage électronique)", "En usine / Site industriel (Production, maintenance, automatisation)"],
"l2_s3": [("Chimie minérale et organique", 3, "4h30"), ("Thermodynamique chimique", 3, "4h30"), ("Mathématiques 3", 2, "3h00"), ("Mécanique des fluides", 2, "3h00")],
"l2_s4": [("Cinétique chimique et catalyse", 3, "4h30"), ("Transfert de matière et de chaleur", 3, "4h30"), ("Chimie analytique", 2, "4h30"), ("Méthodes numériques", 2, "3h00")],
"l3_s5": [("Réacteurs chimiques", 3, "4h30"), ("Opérations unitaires", 3, "4h30"), ("Génie de l'environnement", 2, "3h00")],
"l3_s6": [("Procédés pharmaceutiques et alimentaires", 3, "3h00"), ("Contrôle qualité et sécurité industrielle", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Génie Chimique (FGC)\n• Master Génie Pharmaceutique (FGC)\n• Master Génie de l'Environnement",
"stages_tizi": "• Novo Nordisk (Oued Aissi)\n• Biopharm / Laboratoires pharmaceutiques\n• Laiterie DBK / Cevital (Béjaïa)",
"clubs_ummto": "• Club Génie des Procédés & Environnement (Tamda)",
"logiciels": "Aspen HYSYS, ChemDraw, MATLAB",
},
"Hydraulique": {
"faculte": "FGC", "seuil": 10.00, "campus": "Tamda",
"campus_detail": "📍 Campus Tamda (Pôle Universitaire)",
"matieres": ("Physique", "Chimie"), "bac_favori": "Sciences Expérimentales",
"modules_piliers": ["Hydraulique urbaine et assainissement", "Hydrologie, barrages et traitement des eaux"],
"domaines": ["Eau, barrages, environnement et hydraulique", "Bâtiment, travaux publics, ponts et structures"],
"hobbies": ["🧪 Expériences scientifiques, nature & écologie"],
"env": ["Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)", "En laboratoire / Atelier (Mesures, chimie, prototypage électronique)"],
"l2_s3": [("Mathématiques 3", 3, "3h00"), ("Mécanique des fluides", 3, "4h30"), ("Résistance des matériaux", 2, "3h00"), ("Topographie", 2, "3h00")],
"l2_s4": [("Hydraulique générale", 3, "4h30"), ("Hydrologie", 3, "3h00"), ("Géologie appliquée", 2, "3h00"), ("Chimie des eaux", 2, "4h30")],
"l3_s5": [("Adduction d'eau potable (AEP)", 3, "4h30"), ("Assainissement urbain", 3, "4h30"), ("Ouvrages hydrauliques", 2, "3h00")],
"l3_s6": [("Traitement et épuration des eaux", 3, "4h30"), ("Hydraulique agricole", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Hydraulique Urbaine (FGC)\n• Master Ressources Hydrauliques (FGC)",
"stages_tizi": "• Algérienne des Eaux - ADE (Tizi Ouzou)\n• Barrage de Taksebt (Tizi Ouzou)\n• ONA (Office National de l'Assainissement)",
"clubs_ummto": "• Club Eau & Environnement (Tamda)",
"logiciels": "EPANET, HEC-RAS, AutoCAD, QGIS",
}
}
if "mode" not in st.session_state:
st.session_state.mode = "accueil"
if "step" not in st.session_state:
st.session_state.step = 1
if "answers" not in st.session_state:
st.session_state.answers = {}
if "cal_spec" not in st.session_state:
st.session_state.cal_spec = None
def reset_app():
st.session_state.mode = "accueil"
st.session_state.step = 1
st.session_state.answers = {}
st.session_state.cal_spec = None
if st.session_state.mode == "accueil":
st.title("🎓 Guide Orientation ST - UMMTO")
st.markdown("Aide à l'orientation des étudiants de 1ère année Sciences et Technologies (L1 ST) vers la L2 à l'Université Mouloud Mammeri de Tizi Ouzou.")
st.write("")
if st.button("🚀 Commencer mon orientation personnalisée", use_container_width=True):
st.session_state.mode = "test"
st.session_state.step = 1
st.rerun()
st.write("")
if st.button("📚 Connaître toutes les spécialités L2 ST (Catalogue UMMTO)", use_container_width=True):
st.session_state.mode = "catalogue"
st.session_state.cal_spec = None
st.rerun()
elif st.session_state.mode == "catalogue":
if st.session_state.cal_spec is None:
if st.button("🏠 Accueil"):
reset_app()
st.rerun()
st.title("📚 Catalogue des spécialités L2 ST - UMMTO")
st.info("Clique sur une spécialité pour consulter son campus, son programme (S3 à S6), les masters et les stages à Tizi Ouzou.")
col1, col2 = st.columns(2)
specs = list(SPECIALITES_UMMTO.keys())
for i, sp in enumerate(specs):
target_col = col1 if i % 2 == 0 else col2
with target_col:
campus_tag = SPECIALITES_UMMTO[sp]["campus"]
if st.button(f"🔹 {sp} ({campus_tag})", key=f"cat_{sp}", use_container_width=True):
st.session_state.cal_spec = sp
st.rerun()
else:
sp = st.session_state.cal_spec
info = SPECIALITES_UMMTO[sp]
c_back, c_home = st.columns(2)
with c_back:
if st.button("⬅️ Retour au catalogue", use_container_width=True):
st.session_state.cal_spec = None
st.rerun()
with c_home:
if st.button("🏠 Accueil", use_container_width=True):
reset_app()
st.rerun()
st.title(f"🎓 Spécialité : {sp}")
st.markdown(f"Faculté : {info['faculte']} | {info['campus_detail']} | Moyenne indicative L1 : ~{info['seuil']}/20")
t1, t2, t3 = st.tabs(["📌 Présentation & Masters", "📅 Programme L2 - L3", "🏭 Stages & Clubs UMMTO"])
with t1:
st.markdown("Modules piliers de la formation :")
for mp in info["modules_piliers"]:
st.markdown(f"- {mp}")
st.markdown("Masters accessibles à l'UMMTO après la L3 :")
st.markdown(info["masters"])
with t2:
st.markdown("📘 Modules L2 - Semestre 3 (S3) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l2_s3"]])
st.markdown("📘 Modules L2 - Semestre 4 (S4) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l2_s4"]])
st.markdown("📗 Modules L3 - Semestre 5 (S5) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l3_s5"]])
st.markdown("📗 Modules L3 - Semestre 6 (S6) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l3_s6"]])
with t3:
st.markdown("🏭 Entreprises d'accueil à Tizi Ouzou :")
st.markdown(info["stages_tizi"])
st.markdown("🏆 Clubs scientifiques UMMTO conseillés :")
st.markdown(info["clubs_ummto"])
st.info(f"💻 Logiciels à maîtriser : {info['logiciels']}")
elif st.session_state.mode == "test":
total_steps = 10
step = st.session_state.step
if step <= total_steps:
if st.button("🏠 Annuler et revenir à l'accueil"):
reset_app()
st.rerun()
st.progress(step / total_steps)
st.caption(f"Étape {step} sur {total_steps}")
if step == 1:
st.subheader("1️⃣ Quelle est ta série du Baccalauréat ?")
bac = st.radio("Choisis ta filière au lycée :", [
"Sciences Expérimentales", "Mathématiques",
"Technique Mathématique (Génie Électrique)",
"Technique Mathématique (Génie Mécanique)",
"Technique Mathématique (Génie Civil)",
"Technique Mathématique (Génie des Procédés)"
])
if st.button("Suivant ➡️", use_container_width=True):
st.session_state.answers["bac"] = bac
st.session_state.step = 2
st.rerun()
elif step == 2:
st.subheader("2️⃣ Quelle est ta situation pédagogique en L1 ST ?")
situation = st.radio("Statut de passage en L2 :", [
"Admis(e) session normale (60 crédits / Moyenne >= 10)",
"Passage avec dettes (30 à 59 crédits validés)",
"En attente des résultats de rattrapage"
])
moyenne = st.slider("Ta moyenne annuelle estimée en L1 ST (/20) :", 8.0, 18.0, 10.5, 0.05)
c1, c2 = st.columns(2)
with c1:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 1
st.rerun()
with c2:
if st.button("Suivant ➡️", use_container_width=True):
st.session_state.answers["situation"] = situation
st.session_state.answers["moyenne"] = moyenne
st.session_state.step = 3
st.rerun()
elif step == 3:
st.subheader("3️⃣ Quelles sont tes 2 matières préférées en L1 ?")
matieres = st.multiselect("Sélectionne jusqu'à 2 matières où tu es le plus à l'aise :", ["Maths", "Physique", "Chimie", "Informatique"], default=["Maths", "Physique"], max_selections=2)
c1, c2 = st.columns(2)
with c1:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 2
st.rerun()
with c2:
if st.button("Suivant ➡️", use_container_width=True, disabled=len(matieres) == 0):
st.session_state.answers["matieres"] = matieres
st.session_state.step = 4
st.rerun()
elif step == 4:
st.subheader("4️⃣ Quel domaine technique t'attire le plus ?")
domaine = st.radio("Choisis le domaine qui te passionne :", [
"Robotique, capteurs et automatisation industrielle",
"Électronique embarquée, réseaux et télécommunications",
"Énergie électrique, haute tension et énergies renouvelables",
"Programmation, informatique industrielle et simulation numérique",
"Conception mécanique, moteurs, machines et fabrication",
"Bâtiment, travaux publics, ponts et structures",
"Chimie industrielle, pharmacie, agroalimentaire et environnement",
"Eau, barrages, environnement et hydraulique"
])
c1, c2 = st.columns(2)
with c1:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 3
st.rerun()
with c2:
if st.button("Suivant ➡️", use_container_width=True):
st.session_state.answers["domaine"] = domaine
st.session_state.step = 5
st.rerun()
elif step == 5:
st.subheader("5️⃣ Dans quel environnement préfères-tu travailler plus tard ?")
env = st.radio("Ton cadre de travail idéal :", [
"Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)",
"En usine / Site industriel (Production, maintenance, automatisation)",
"Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)",
"En laboratoire / Atelier (Mesures, chimie, prototypage électronique)"
])
c1, c2 = st.columns(2)
with c1:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 4
st.rerun()
with c2:
if st.button("Suivant ➡️", use_container_width=True):
st.session_state.answers["env"] = env
st.session_state.step = 6
st.rerun()
elif step == 6:
st.subheader("6️⃣ Quels sont tes loisirs ou activités préférées ?")
hobby = st.radio("Ce que tu aimes faire en dehors des cours :", [
"💻 Jeux vidéo, codage, robotique & montages Arduino",
"🔧 Bricolage, réparation d'appareils & mécanique",
"🎨 Dessin, design, architecture & modélisation 3D",
"🧪 Expériences scientifiques, nature & écologie"
])
c1, c2 = st.columns(2)
with c1:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 5
st.rerun()
with c2:
if st.button("Suivant ➡️", use_container_width=True):
st.session_state.answers["hobby"] = hobby
st.session_state.step = 7
st.rerun()
elif step == 7:
st.subheader("7️⃣ Quel est ton objectif principal après la Licence ?")
objectif = st.radio("Ton projet professionnel :", [
"Continuer en Master à l'UMMTO puis travailler en Algérie",
"Viser un Master / École d'ingénieur à l'étranger",
"Créer ma propre startup ou bureau d'études",
"Intégrer rapidement une grande entreprise nationale (Sonelgaz, Algérie Télécom, Cevital...)"
])
c1, c2 = st.columns(2)
with c1:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 6
st.rerun()
with c2:
if st.button("Suivant ➡️", use_container_width=True):
st.session_state.answers["objectif"] = objectif
st.session_state.step = 8
st.rerun()
elif step == 8:
st.subheader("8️⃣ Quelle importance accordes-tu à la proximité du campus ?")
imp_trajet = st.radio("Le choix entre le Campus Bastos (Hasnaoua 2) et le Campus Tamda :", [
"Peu importe, je choisis uniquement selon la spécialité",
"C'est un critère important pour éviter la fatigue du transport",
"Je préfère impérativement le campus le plus proche de chez moi"
])
c1, c2 = st.columns(2)
with c1:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 7
st.rerun()
with c2:
if st.button("Suivant ➡️", use_container_width=True):
st.session_state.answers["imp_trajet"] = imp_trajet
st.session_state.step = 9
st.rerun()
elif step == 9:
st.subheader("9️⃣ Es-tu prêt(e) à utiliser des logiciels techniques avancés ?")
niveau_info = st.radio("Ton aisance avec l'outil informatique :", [
"Oui, j'adore programmer et simuler sur PC",
"Oui, si on m'apprend progressivement en TP",
"Je préfère le travail pratique sur le terrain ou en laboratoire"
])
c1, c2 = st.columns(2)
with c1:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 8
st.rerun()
with c2:
if st.button("Suivant ➡️", use_container_width=True):
st.session_state.answers["niveau_info"] = niveau_info
st.session_state.step = 10
st.rerun()
elif step == 10:
st.subheader("🔟 Où habites-tu pendant l'année universitaire ?")
type_logement = st.radio("Mode d'hébergement :", [
"En résidence universitaire (Cité UMMTO)",
"Chez mes parents / Location (Commune de Tizi Ouzou)"
])
if type_logement == "En résidence universitaire (Cité UMMTO)":
lieu = st.selectbox("Choisis ta résidence universitaire :", list(RESIDENCES_UMMTO.keys()))
else:
lieu = st.selectbox("Choisis ta commune de résidence :", sorted(list(COMMUNES_TIZI.keys())))
c1, c2 = st.columns(2)
with c1:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 9
st.rerun()
with c2:
if st.button("🎯 Voir mes résultats d'orientation", use_container_width=True):
st.session_state.answers["type_logement"] = type_logement
st.session_state.answers["lieu"] = lieu
st.session_state.step = 11
st.rerun()
else:
ans = st.session_state.answers
scores = {}
if ans["type_logement"] == "En résidence universitaire (Cité UMMTO)":
res_info = RESIDENCES_UMMTO[ans["lieu"]]
t_bastos, t_tamda = res_info["bastos_min"], res_info["tamda_min"]
else:
t_bastos, t_tamda = COMMUNES_TIZI[ans["lieu"]]
for sp, data in SPECIALITES_UMMTO.items():
sc = 0
if ans["domaine"] in data["domaines"]:
sc += 40
for m in ans["matieres"]:
if m in data["matieres"]:
sc += 15
if data["bac_favori"] in ans["bac"]:
sc += 15
if ans["env"] in data["env"]:
sc += 12
if ans["hobby"] in data["hobbies"]:
sc += 10
if ans["imp_trajet"] != "Peu importe, je choisis uniquement selon la spécialité":
bonus_max = 15 if "impérativement" in ans["imp_trajet"] else 8
if data["campus"] == "Bastos" and t_bastos < t_tamda:
sc += bonus_max
elif data["campus"] == "Tamda" and t_tamda < t_bastos:
sc += bonus_max
if ans["moyenne"] >= data["seuil"]:
sc += 5
scores[sp] = min(sc, 100)
classement = sorted(scores.items(), key=lambda x: x[1], reverse=True)
top1, score1 = classement[0]
top2, score2 = classement[1]
top3, score3 = classement[2]
st.title("🎯 Tes Résultats d'Orientation L2 ST")
st.success(f"🥇 1er Choix recommandé : {top1} — Compatibilité : {score1}%")
st.info(f"🥈 2ème Choix : {top2} ({score2}%) | 🥉 3ème Choix : {top3} ({score3}%)")
st.markdown(f"⏱️ Temps de trajet estimé depuis {ans['lieu']} :\n- Vers Campus Bastos (FGEI) : {fmt_duree(t_bastos)}\n- Vers Campus Tamda (FGC) : {fmt_duree(t_tamda)}")
st.markdown("---")
info = SPECIALITES_UMMTO[top1]
st.subheader(f"📋 Fiche complète de ton 1er choix : {top1}")
st.markdown(f"Faculté : {info['faculte']} | {info['campus_detail']} | Seuil indicatif L1 : {info['seuil']}/20")
t1, t2, t3 = st.tabs(["📌 Présentation & Masters", "📅 Programme L2 - L3", "🏭 Stages & Clubs UMMTO"])
with t1:
st.markdown("Modules piliers :")
for mp in info["modules_piliers"]:
st.markdown(f"- {mp}")
st.markdown("Masters accessibles à l'UMMTO :")
st.markdown(info["masters"])
with t2:
st.markdown("📘 Modules L2 - Semestre 3 (S3) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l2_s3"]])
st.markdown("📘 Modules L2 - Semestre 4 (S4) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l2_s4"]])
st.markdown("📗 Modules L3 - Semestre 5 (S5) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l3_s5"]])
st.markdown("📗 Modules L3 - Semestre 6 (S6) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l3_s6"]])
with t3:
st.markdown("🏭 Entreprises d'accueil à Tizi Ouzou :")
st.markdown(info["stages_tizi"])
st.markdown("🏆 Clubs scientifiques UMMTO conseillés :")
st.markdown(info["clubs_ummto"])
st.info(f"💻 Logiciels à maîtriser : {info['logiciels']}")
st.write("")
c_acc, c_rec = st.columns(2)
with c_acc:
if st.button("🏠 Accueil", key="accueil_bottom", use_container_width=True):
reset_app()
st.rerun()
with c_rec:
if st.button("🔄 Recommencer un nouveau test", use_container_width=True):
st.session_state.answers = {}
st.session_state.step = 1
st.rerun()
st.markdown("---")
if os.path.exists("sponsor_gt.png"):
c_left, c_img, c_right = st.columns([1, 2, 1])
with c_img:
st.image("sponsor_gt.png", use_container_width=True)
st.markdown("""
Développé par le Club Geek Tronic — UMMTO
📸 Instagram (@geektroniclub.ummto)
✉️ geektroniclub.ummto@gmail.com
📘 Club Geek Tronic UMMTO

""", unsafe_allow_html=True)
