import streamlit as st

st.set_page_config(page_title="Orientation ST — UMMTO", page_icon="🎓", layout="centered")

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
.badge-todo {
    background-color: #EFECE3; border: 1.5px solid #9E9B90; border-left: 6px solid #D97706;
    padding: 10px 14px; border-radius: 6px; color: #0F0F0F !important; font-weight: 700; margin-bottom: 8px;
}
.badge-done {
    background-color: #EFECE3; border: 1.5px solid #9E9B90; border-left: 6px solid #15803D;
    padding: 10px 14px; border-radius: 6px; color: #0F0F0F !important; font-weight: 700; margin-bottom: 8px;
}
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# DONNÉES GÉOGRAPHIQUES UMMTO (RÉSIDENCES UNIVERSITAIRES & 67 COMMUNES)
# ==============================================================================
RESIDENCES_UMMTO = {
    "Tamda (Homme / Femme)": {"bastos_km": 11.0, "tamda_km": 0.0, "bastos_min": 30, "tamda_min": 0},
    "Bastos (Femme uniquement)": {"bastos_km": 0.0, "tamda_km": 11.0, "bastos_min": 0, "tamda_min": 30},
    "Hasnaoua (Homme / Femme)": {"bastos_km": 0.8, "tamda_km": 11.5, "bastos_min": 8, "tamda_min": 32},
    "Rehahlia (Homme / Femme)": {"bastos_km": 1.5, "tamda_km": 12.0, "bastos_min": 10, "tamda_min": 35},
    "M'Douha (Femme uniquement)": {"bastos_km": 2.5, "tamda_km": 13.0, "bastos_min": 15, "tamda_min": 38},
    "Boukhalfa (Homme uniquement)": {"bastos_km": 4.0, "tamda_km": 14.5, "bastos_min": 20, "tamda_min": 45},
    "Oued Aïssi (Homme / Femme)": {"bastos_km": 6.5, "tamda_km": 5.5, "bastos_min": 20, "tamda_min": 15},
}

COMMUNES_TIZI = {
    "Tizi Ouzou": (0, 20),
    "Ouaguenoun": (40, 10),
    "Draâ Ben Khedda": (40, 60),
    "Beni Aïssi": (40, 55),
    "Tirmitine": (40, 60),
    "Tizi Rached": (45, 25),
    "Beni Zmenzer": (45, 65),
    "Irdjen": (45, 50),
    "Sidi Namane": (45, 65),
    "Tadmaït": (45, 65),
    "Aït Aïssa Mimoun": (50, 25),
    "Boudjima": (50, 30),
    "Makouda": (50, 45),
    "Beni Douala": (50, 65),
    "Mâatkas": (50, 70),
    "Souk El Thenine": (50, 70),
    "Freha": (55, 25),
    "Larbaâ Nath Irathen": (55, 65),
    "Timizart": (60, 30),
    "Mekla": (60, 35),
    "Aït Mahmoud": (60, 75),
    "Aït Oumalou": (60, 70),
    "Aït Yahia Moussa": (60, 80),
    "Azazga": (65, 35),
    "Aghribs": (65, 40),
    "Mizrana": (65, 60),
    "Aït Aggouacha": (65, 75),
    "Ouadhia": (65, 85),
    "Tizi N'Tleta": (65, 85),
    "Aït Khellili": (70, 45),
    "Aïn Zaouia": (70, 90),
    "Beni Yenni": (70, 90),
    "Draâ El Mizan": (70, 90),
    "Tizi Gheniff": (70, 90),
    "Souamaâ": (75, 45),
    "Agouni Gueghrane": (75, 95),
    "Aït Bouaddou": (75, 95),
    "Aït Toudert": (75, 95),
    "Boghni": (75, 95),
    "Frikat": (75, 95),
    "Mechtras": (75, 95),
    "M'Kira": (75, 95),
    "Yakouren": (80, 50),
    "Iflissen": (80, 75),
    "Aït Boumahdi": (80, 100),
    "Assi Youcef": (80, 100),
    "Bounouh": (80, 100),
    "Ouacif": (80, 100),
    "Ifigha": (85, 55),
    "Tigzirt": (85, 80),
    "Abi Youcef": (85, 105),
    "Aïn El Hammam": (85, 105),
    "Aït Yahia": (85, 105),
    "Yatafen": (85, 105),
    "Akerrou": (90, 75),
    "Bouzeguène": (95, 65),
    "Akbil": (95, 115),
    "Iboudraren": (95, 115),
    "Imsouhel": (95, 115),
    "Idjeur": (100, 70),
    "Illoula Oumalou": (100, 70),
    "Azeffoun": (100, 85),
    "Iferhounène": (100, 120),
    "Ath Zikki": (110, 80),
    "Illilten": (110, 130),
    "Aït Chafâa": (115, 100),
    "Zekri": (120, 90),
}

def fmt_duree(minutes):
    if minutes == 0:
        return "0 min (Sur place)"
    if minutes < 60:
        return f"~{minutes} min"
    h = minutes // 60
    m = minutes % 60
    return f"~{h} h {m:02d}"

# ==============================================================================
# BASE DE DONNÉES OFFICIELLE UMMTO (12 SPÉCIALITÉS L2 ST : FGC & FGEI)
# ==============================================================================
SPECIALITES_UMMTO = {
    "Automatique": {
        "faculte": "FGEI",
        "seuil": 10.41,
        "campus": "Bastos",
        "campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
        "matieres": ("Maths", "Informatique"),
        "bac_favori": "Mathématiques",
        "modules_piliers": [
            "Systèmes asservis et régulation",
            "Automates Programmables Industriels (API) et Robotique",
        ],
        "logiciels_list": [
            "MATLAB / Simulink",
            "TIA Portal (Siemens)",
            "LabVIEW",
            "Proteus / KiCad",
            "Python",
        ],
        "stages_faits_compatibles": [
            "Programmation informatique (Python, C, C++, MATLAB)",
            "Électronique / diagnostic de cartes électroniques / Arduino / Robotique",
        ],
        "stages_compatibles": [
            "Automatisme industriel, programmation d'automates (API) & robotique",
            "Diagnostic et réparation des cartes électroniques & systèmes embarqués",
        ],
        "domaines": [
            "Robotique, capteurs et automatisation industrielle",
            "Programmation, informatique industrielle et simulation numérique",
        ],
        "hobbies": ["💻 Jeux vidéo, codage, robotique & montages Arduino"],
        "env": [
            "En usine / Site industriel (Production, maintenance, automatisation)",
            "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)",
        ],
        "l2_s3": [
            ("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
            ("Électronique fondamentale 1", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
            ("Électrotechnique fondamentale 1", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
            ("Informatique 3", 2, "3h00 (1h30 C + 1h30 TP)"),
        ],
        "l2_s4": [
            ("Logique combinatoire et séquentielle", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
            ("Théorie du signal", 3, "3h00 (1h30 C + 1h30 TD)"),
            ("Mesures électriques et capteurs", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
            ("Méthodes numériques", 2, "3h00 (1h30 C + 1h30 TP)"),
        ],
        "l3_s5": [
            ("Systèmes asservis linéaires (Régulation)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
            ("Automates Programmables Industriels (API)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
            ("Capteurs et instrumentation industrielle", 2, "3h00 (1h30 C + 1h30 TP)"),
        ],
        "l3_s6": [
            ("Systèmes échantillonnés et commande numérique", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
            ("Robotique industrielle", 3, "3h00 (1h30 C + 1h30 TD)"),
            ("Projet de fin de cycle (Mémoire L3)", 4, "Travail encadré"),
        ],
        "masters": "• **Master Automatique et Systèmes** (FGEI — UMMTO)\n• **Master Informatique Industrielle et Robotique**\n• **Master Automatique et Informatique Industrielle**",
        "stages_tizi": "• **Usine Mahindra / SAIDA (Oued Aïssi)** : Lignes automatisées\n• **Câblerie & Agroalimentaire (Oued Aïssi / DBK)** : API Siemens\n• **Novo Nordisk (Oued Aïssi)** : Régulation et instrumentation",
        "clubs_ummto": "• **GeekTronic Club** (robotique & Arduino)\n• **Club Scientifique d'Informatique (CSI — UMMTO)** & **Mathematica UMMTO**",
        "logiciels": "MATLAB/Simulink, TIA Portal (Siemens), LabVIEW, Proteus",
    },
    "Télécommunications": {
        "faculte": "FGEI",
        "seuil": 10.23,
        "campus": "Bastos",
        "campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
        "matieres": ("Maths", "Informatique"),
        "bac_favori": "Mathématiques",
        "modules_piliers": [
            "Théorie du signal et communications numériques",
            "Antennes, hyperfréquences et fibre optique",
        ],
        "logiciels_list": [
            "MATLAB / Simulink",
            "Cisco Packet Tracer / GNS3",
            "CST Studio",
            "Python",
        ],
        "stages_faits_compatibles": [
            "Réseaux informatiques / fibre optique / télécoms / réparation PC",
            "Programmation informatique (Python, C, C++, MATLAB)",
        ],
        "stages_compatibles": [
            "Réseaux informatiques, fibre optique & télécommunications",
            "Diagnostic et réparation des cartes électroniques & systèmes embarqués",
        ],
        "domaines": [
            "Électronique embarquée, réseaux et télécommunications",
            "Programmation, informatique industrielle et simulation numérique",
        ],
        "hobbies": ["💻 Jeux vidéo, codage, robotique & montages Arduino"],
        "env": [
            "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)",
            "Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)",
        ],
        "l2_s3": [
            ("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
            ("Électronique fondamentale 1", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
            ("Probabilités et statistiques", 2, "3h00 (1h30 C + 1h30 TD)"),
            ("Informatique 3", 2, "3h00 (1h30 C + 1h30 TP)"),
        ],
        "l2_s4": [
            ("Théorie du signal", 3, "3h00 (1h30 C + 1h30 TD)"),
            ("Ondes électromagnétiques et propagation", 3, "3h00 (1h30 C + 1h30 TD)"),
            ("Lignes de transmission", 2, "3h00 (1h30 C + 1h30 TP)"),
Utilisez le code avec précaution.
("Réseaux informatiques de base", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l3_s5": [
("Communications analogiques et numériques", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Antennes et hyperfréquences", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Théorie de l'information et codage", 2, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s6": [
("Communications optiques (Fibre optique)", 3, "3h00 (1h30 C + 1h30 TP)"),
("Réseaux mobiles (4G/5G) et satellites", 3, "3h00 (1h30 C + 1h30 TD)"),
("Projet de fin de cycle (Mémoire L3)", 4, "Travail encadré"),
],
"masters": "• Master Télécommunications et Réseaux (FGEI — UMMTO)\n• Master Systèmes de Télécommunications (FGEI — UMMTO)",
"stages_tizi": "• Algérie Télécom — Direction Opérationnelle Tizi-Ouzou (Fibre FTTH)\n• Opérateurs Mobilis / Djezzy / Ooredoo (Tizi-Ouzou)\n• Centres de transmission radio & TV",
"clubs_ummto": "• Club Scientifique des Télécommunications (CST — FGEI)\n• Club Scientifique d'Informatique (CSI — UMMTO)",
"logiciels": "MATLAB, Cisco Packet Tracer, CST Studio, GNS3",
},
"Génie Biomédical": {
"faculte": "FGEI",
"seuil": 9.96,
"campus": "Tamda",
"campus_detail": "📍 Pôle Universitaire de Tamda",
"matieres": ("Physique", "Chimie"),
"bac_favori": "Sciences Expérimentales",
"modules_piliers": [
"Instrumentation et imagerie biomédicale",
"Électronique analogique et numérique",
],
"logiciels_list": [
"MATLAB / Simulink",
"LabVIEW",
"Proteus / KiCad",
"ImageJ / OriginPro",
],
"stages_faits_compatibles": [
"Électronique / diagnostic de cartes électroniques / Arduino / Robotique",
"Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire",
],
"stages_compatibles": [
"Diagnostic et réparation des cartes électroniques & systèmes embarqués",
"Laboratoire de génie chimique, pharmacie & contrôle qualité industriel",
],
"domaines": ["Technologies médicales, imagerie et santé (Biomédical)"],
"hobbies": ["🔬 Expériences scientifiques, biologie, santé & chimie"],
"env": ["En laboratoire / Centre de recherche (Analyses, essais, R&D)"],
"l2_s3": [
("Anatomie et physiologie humaine", 3, "3h00 (1h30 C + 1h30 TD)"),
("Électronique fondamentale 1", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
("Chimie et biochimie", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l2_s4": [
("Physique des rayonnements et imagerie", 3, "3h00 (1h30 C + 1h30 TD)"),
("Capteurs biomédicaux et mesures", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Logique combinatoire et séquentielle", 2, "3h00 (1h30 C + 1h30 TP)"),
("Biomatériaux", 2, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s5": [
("Instrumentation biomédicale (ECG, EEG, Moniteurs)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Imagerie médicale (Radiologie, Échographie, IRM)", 3, "3h00 (1h30 C + 1h30 TD)"),
("Traitement des signaux biomédicaux", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l3_s6": [
("Maintenance hospitalière et sécurité électrique", 3, "3h00 (1h30 C + 1h30 TP)"),
("Biomécanique", 2, "3h00 (1h30 C + 1h30 TD)"),
("Projet de fin de cycle (Mémoire L3)", 4, "Travail encadré"),
],
"masters": "• Master Instrumentation Biomédicale (FGEI — UMMTO)\n• Master Imagerie Médicale",
"stages_tizi": "• CHU Nedir Mohamed de Tizi-Ouzou (Service biomédical & imagerie)\n• EPH et cliniques privées de Tizi-Ouzou\n• Novo Nordisk (Oued Aïssi) : Instrumentation de laboratoire",
"clubs_ummto": "• Club Scientifique d'Électronique (CSE — FGEI)\n• Club de Recherche d'Emploi (CRE — FGEI)",
"logiciels": "MATLAB, LabVIEW, Proteus, ImageJ",
},
"Électronique": {
"faculte": "FGEI",
"seuil": 9.86,
"campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
"matieres": ("Physique", "Informatique"),
"bac_favori": "Technique Mathématique — Génie Électrique",
"modules_piliers": [
"Électronique analogique et numérique",
"Microcontrôleurs et systèmes embarqués",
],
"logiciels_list": [
"Proteus / KiCad",
"Arduino / STM32 IDE",
"MATLAB / Simulink",
"LabVIEW",
],
"stages_faits_compatibles": [
"Électronique / diagnostic de cartes électroniques / Arduino / Robotique",
"Programmation informatique (Python, C, C++, MATLAB)",
],
"stages_compatibles": [
"Diagnostic et réparation des cartes électroniques & systèmes embarqués",
"Automatisme industriel, programmation d'automates (API) & robotique",
],
"domaines": [
"Électronique embarquée, réseaux et télécommunications",
"Programmation, informatique industrielle et simulation numérique",
],
"hobbies": [
"💻 Jeux vidéo, codage, robotique & montages Arduino",
"🔧 Bricolage, réparation d'appareils, mécanique auto/moto",
],
"env": [
"En laboratoire / Centre de recherche (Analyses, essais, R&D)",
"Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)",
],
"l2_s3": [
("Électronique fondamentale 1 (Diodes/Transistors)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
("Ondes et vibrations", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Informatique 3", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l2_s4": [
("Électronique fondamentale 2 (Amplificateurs)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Logique combinatoire et séquentielle", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Physique des semi-conducteurs", 2, "3h00 (1h30 C + 1h30 TD)"),
("Mesures électroniques", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
],
"l3_s5": [
("Microprocesseurs et microcontrôleurs", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Fonctions de l'électronique", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Traitement numérique du signal", 2, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s6": [
("Systèmes embarqués et FPGA (VHDL)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Conception de circuits imprimés (PCB)", 2, "3h00 (1h30 C + 1h30 TP)"),
("Projet de fin de cycle (Mémoire L3)", 4, "Travail encadré"),
],
"masters": "• Master Systèmes Embarqués (FGEI — UMMTO)\n• Master Microélectronique (FGEI — UMMTO)\n• Master Instrumentation Électronique",
"stages_tizi": "• Ateliers de diagnostic électronique auto & cartes (Oued Aïssi)\n• CHU Nedir Mohamed (Tizi-Ouzou) : Maintenance électronique\n• Laboratoires de recherche FGEI (UMMTO)",
"clubs_ummto": "• Club Scientifique d'Électronique (CSE — FGEI)\n• GeekTronic Club (UMMTO)",
"logiciels": "Proteus, Arduino / STM32 IDE, VHDL/Quartus, KiCad",
},
"Électromécanique": {
"faculte": "FGC",
"seuil": 9.45,
"campus": "Tamda",
"campus_detail": "📍 Pôle de Tamda (Cours & TD) • TP à Oued Aïssi & Bastos",
"matieres": ("Physique", "Maths"),
"bac_favori": "Technique Mathématique — Génie Mécanique",
"modules_piliers": [
"Électrotechnique et machines électriques",
"Éléments de machines et maintenance industrielle",
"Automates Programmables Industriels (API) et Robotique",
],
"logiciels_list": [
"SolidWorks / CATIA",
"TIA Portal (Siemens)",
"MATLAB / Simulink",
"Python",
"AutoCAD",
],
"stages_faits_compatibles": [
"Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)",
"Électricité bâtiment / installation panneaux solaires / froid & climatisation",
"Usine de production / gestion de stock / contrôle qualité",
],
"stages_compatibles": [
"Électricité industrielle & haute tension",
"Maintenance mécanique, moteurs thermiques & assemblage automobile",
"Automatisme industriel, programmation d'automates (API) & robotique",
],
"domaines": [
"Machines, moteurs, thermique et énergie",
"Électricité, réseaux haute tension et énergies renouvelables",
"Robotique, capteurs et automatisation industrielle",
],
"hobbies": [
"🔧 Bricolage, réparation d'appareils, mécanique auto/moto",
"⚡ Installations électriques, panneaux solaires & domotique",
],
"env": ["En usine / Site industriel (Production, maintenance, automatisation)"],
"l2_s3": [
("Analyse 3 (Mathématiques 3)", 3, "3h00 (1h30 C + 1h30 TD)"),
("Ondes et vibrations (OV)", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP Bastos)"),
("Électronique fondamentale 1 (ELN1)", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP Bastos)"),
("Électrotechnique fondamentale 1 (ETH1)", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP Bastos)"),
("Probabilités et statistiques (PST)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Programmation Python (Prog Python)", 2, "2h15 (1h30 C + TP/15j)"),
("État de l'art du génie électrique (EAGE)", 1, "1h30 (1h30 C)"),
("Énergie et environnement (EE)", 1, "1h30 (1h30 C)"),
],
"l2_s4": [
("Résistance des matériaux (RDM)", 3, "3h00 (1h30 C + 1h30 TD)"),
("Hydraulique et pneumatique", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Mesures électriques et électroniques", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Logique combinatoire et séquentielle", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Méthodes numériques", 2, "3h00 (1h30 C + 1h30 TP)"),
("Dessin technique", 2, "3h00 (1h30 C + 1h30 TP)"),
("Sécurité électrique", 1, "3h00 (1h30 C + 1h30 TP)"),
],
"l3_s5": [
("Éléments de machines (EDM)", 3, "4h30 (1h30 C + 3h00 TD)"),
("Électronique fondamentale 2 (ELN2)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Bastos)"),
("Électrotechnique fondamentale 2 (ETH2)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Bastos)"),
("Organisation et méthodes de la maintenance (OMM)", 2, "3h00 (1h30 C + 1h30 TD)"),
("GMAO (Gestion de maintenance assistée par ordinateur)", 2, "3h00 (1h30 C + 1h30 TP)"),
("Métrologie et DAO", 2, "TP Hall Oued Aïssi & Salle Info"),
("Capteurs", 1, "1h30 (1h30 C)"),
("Transferts thermiques (TTH)", 1, "1h30 (1h30 C)"),
("Environnement et développement durable (EDD)", 1, "1h30 (1h30 C)"),
],
"l3_s6": [
("Automates Programmables Industriels (API)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Diagnostic et fiabilité des systèmes", 3, "3h00 (1h30 C + 1h30 TD)"),
("Commandes des machines électriques", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Projet de fin de cycle (Mémoire L3)", 4, "Travail encadré"),
],
"masters": "• Master Maintenance Industrielle (FGC — M1 : DDS, STM, MMC, TA, PAP Python, TDS, IAM, MSE, RNREI | M2 : TDD, TLSM, MDR, Automatismes, DV, AA, Reverse Ing, RDCM)\n• Master Mécatronique (FGC — M1 : ELNA, CA, Automatisme, TDS, PAP Python, CM, RNREI | M2 : MDSM, CSD, SE, CFAO, TFEM, Reverse Ing, RDCM)",
"stages_tizi": "• Usine Mahindra / SAIDA (Oued Aïssi) : Maintenance lignes d'assemblage\n• ENIEM (Oued Aïssi) : Maintenance mécanique & électrique\n• Electro-Industries (Azazga) : Moteurs et transformateurs",
"clubs_ummto": "• Mecavision UMMTO & GeekTronic Club (projets mécatroniques)\n• Club de Recherche d'Emploi (CRE) pour préparer son CV et son stage",
"logiciels": "SolidWorks, TIA Portal (Siemens), MATLAB/Simulink, Python, AutoCAD",
},
"Électrotechnique": {
"faculte": "FGEI",
"seuil": 9.40,
"campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
"matieres": ("Physique", "Maths"),
"bac_favori": "Technique Mathématique — Génie Électrique",
"modules_piliers": [
"Électrotechnique et machines électriques",
"Production et réseaux électriques",
],
"logiciels_list": [
"MATLAB / Simulink",
"PVsyst / ETAP",
"AutoCAD",
],
"stages_faits_compatibles": ["Électricité bâtiment / installation panneaux solaires / froid & climatisation"],
"stages_compatibles": [
"Électricité industrielle & haute tension",
"Électricité bâtiment & installations solaires photovoltaïques",
],
"domaines": ["Électricité, réseaux haute tension et énergies renouvelables"],
"hobbies": ["⚡ Installations électriques, panneaux solaires & domotique"],
"env": [
"En usine / Site industriel (Production, maintenance, automatisation)",
"Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)",
],
"l2_s3": [
("Électrotechnique fondamentale 1", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Électronique fondamentale 1", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Ondes et vibrations", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
("Informatique 3", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l2_s4": [
("Électrotechnique fondamentale 2", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Électronique de puissance 1", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Mesures électriques et électroniques", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Champs électromagnétiques", 2, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s5": [
("Machines électriques (Courant continu/Synchrone/Asynchrone)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Production et transport de l'énergie électrique", 3, "3h00 (1h30 C + 1h30 TD)"),
("Électronique de puissance avancée", 2, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
],
"l3_s6": [
("Réseaux électriques et protection", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Installations photovoltaïques et éoliennes", 3, "3h00 (1h30 C + 1h30 TD)"),
("Projet de fin de cycle (Mémoire L3)", 4, "Travail encadré"),
],
"masters": "• Master Énergies Renouvelables en Électrotechnique (FGEI — UMMTO)\n• Master Réseaux Électriques (FGEI — UMMTO)\n• Master Commandes Électriques\n• Master Machines Électriques",
"stages_tizi": "• Sonelgaz — Direction de Distribution Tizi-Ouzou (Postes HT/MT)\n• Electro-Industries (Azazga) : Transformateurs et moteurs\n• Installateurs solaires à Tizi-Ouzou",
"clubs_ummto": "• GeekTronic Club (FGEI) & Association of Future Engineers (AFE)\n• Club de Recherche d'Emploi (CRE — FGEI)",
"logiciels": "MATLAB/Simulink, PVsyst, AutoCAD Electrical, ETAP",
},
"Génie Mécanique — Construction Mécanique": {
"faculte": "FGC",
"seuil": 8.20,
"campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Halls E & C) • Ateliers Oued Aïssi",
"matieres": ("Physique", "Maths"),
"bac_favori": "Technique Mathématique — Génie Mécanique",
"modules_piliers": [
"Résistance des matériaux (RDM)",
"Conception et fabrication assistées par ordinateur (CAO / CFAO)",
],
"logiciels_list": [
"SolidWorks / CATIA",
"ANSYS (Mechanical / Fluent)",
"AutoCAD",
],
"stages_faits_compatibles": [
"Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)",
"Usine de production / gestion de stock / contrôle qualité",
],
"stages_compatibles": [
"Conception mécanique (CAO/SolidWorks) & fabrication mécanique",
"Maintenance mécanique, moteurs thermiques & assemblage automobile",
],
"domaines": ["Machines, moteurs, thermique et énergie"],
"hobbies": [
"🎨 Dessin, architecture, maquettes & design 3D",
"🔧 Bricolage, réparation d'appareils, mécanique auto/moto",
],
"env": [
"Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)",
"En usine / Site industriel (Production, maintenance, automatisation)",
],
"l2_s3": [
("Résistance des matériaux (RDM) 1", 3, "3h00 (1h30 C + 1h30 TD)"),
("Mécanique rationnelle", 3, "3h00 (1h30 C + 1h30 TD)"),
("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
("Dessin industriel & CAO", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l2_s4": [
("Résistance des matériaux (RDM)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Labo RDM)"),
("Méthodes numériques (MN)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Info)"),
("Mathématiques 4 (MATHS 4)", 3, "3h00 (1h30 C + 1h30 TD)"),
("Thermodynamique 2 (Thermo2)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Fabrication mécanique (FM)", 2, "3h00 (1h30 C + 1h30 TP Atelier Oued Aïssi)"),
("Science des matériaux (SDM)", 1, "1h30 (1h30 C)"),
("Électricité industrielle (ElecIndus)", 1, "1h30 (1h30 C)"),
("Dessin assisté par ordinateur (DAO)", 1, "1h30 (1h30 TP Info)"),
("Techniques d'expression et communication", 1, "1h30 (1h30 C)"),
],
"l3_s5": [
("Construction mécanique 1", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Vibrations mécaniques", 3, "3h00 (1h30 C + 1h30 TD)"),
("Mécanique des milieux continus", 2, "3h00 (1h30 C + 1h30 TD)"),
("CFAO", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l3_s6": [
("Construction mécanique (CM)", 3, "4h30 (3h00 C + 1h30 TD)"),
("Transferts thermiques (TTH)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Dynamique des structures (DDS)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Moteurs à combustion interne (MCI)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Théorie des mécanismes (TMEC)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Projet de fin de cycle (PFC)", 4, "3h00 (3h00 TP Salle Dessin)"),
("Systèmes hydrauliques et pneumatiques (SHP)", 1, "1h30 (1h30 C)"),
("Matériaux non métalliques", 1, "1h30 (1h30 C)"),
("Éthique et management des entreprises (EME)", 1, "1h30 (1h30 C)"),
],
"masters": "• Master Construction Mécanique (CM) (FGC — M1 S2 : MEF, CSM, IA App, SMA & Robotique, CAE/CFAO, Optimisation, DDS Av, Éthique)\n• Master Fabrication Mécanique et Productique (FMP) (FGC — M1 S2 : MEF, Optimisation, Éléments Machines-Outils, CDM 2, CFAO-GdP, MOCN, IA App, Éthique)",
"stages_tizi": "• Usine Mahindra / SAIDA (Oued Aïssi) : Assemblage et contrôle dimensionnel\n• ENIEM (Oued Aïssi) : Emboutissage et outillage\n• Electro-Industries (Azazga) : Usinage mécanique",
"clubs_ummto": "• Mecavision UMMTO (ateliers CAO SolidWorks & prototypes)\n• Association of Future Engineers (AFE)",
"logiciels": "SolidWorks, CATIA, ANSYS Mechanical, AutoCAD",
},
"Génie Mécanique — Énergétique": {
"faculte": "FGC",
"seuil": 8.01,
"campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Halls E & C)",
"matieres": ("Physique", "Maths"),
"bac_favori": "Technique Mathématique — Génie Mécanique",
"modules_piliers": [
"Thermodynamique et transferts thermiques",
"Mécanique des fluides et hydraulique",
],
"logiciels_list": [
"ANSYS (Mechanical / Fluent)",
"SolidWorks / CATIA",
"MATLAB / Simulink",
],
"stages_faits_compatibles": [
"Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)",
"Électricité bâtiment / installation panneaux solaires / froid & climatisation",
],
"stages_compatibles": [
"Maintenance mécanique, moteurs thermiques & assemblage automobile",
"Électricité bâtiment & installations solaires photovoltaïques",
],
"domaines": ["Machines, moteurs, thermique et énergie"],
"hobbies": [
"🔧 Bricolage, réparation d'appareils, mécanique auto/moto",
"⚡ Installations électriques, panneaux solaires & domotique",
],
"env": [
"Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)",
"En usine / Site industriel (Production, maintenance, automatisation)",
],
"l2_s3": [
("Thermodynamique 1", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Mécanique des fluides 1", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
("Résistance des matériaux (RDM) 1", 2, "3h00 (1h30 C + 1h30 TD)"),
],
"l2_s4": [
("Résistance des matériaux (RDM)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Labo RDM)"),
("Méthodes numériques (MN)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Info)"),
("Mathématiques 4 (MATHS 4)", 3, "3h00 (1h30 C + 1h30 TD)"),
("Thermodynamique 2 (Thermo2)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Fabrication mécanique (FM)", 2, "3h00 (1h30 C + 1h30 TP Atelier Oued Aïssi)"),
("Science des matériaux (SDM)", 1, "1h30 (1h30 C)"),
("Électricité industrielle (ElecIndus)", 1, "1h30 (1h30 C)"),
("Dessin assisté par ordinateur (DAO)", 1, "1h30 (1h30 TP Info)"),
("Techniques d'expression et communication", 1, "1h30 (1h30 C)"),
],
"l3_s5": [
("Turbomachines 1", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Transferts thermiques 1", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Dynamique des gaz", 2, "3h00 (1h30 C + 1h30 TD)"),
("Combustion", 2, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s6": [
("Machines frigorifiques et pompes à chaleur (MFPC)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Labo MCI)"),
("Turbomachines 2 (TurboMach2)", 3, "4h30 (3h00 C + 1h30 TD)"),
("Moteurs à combustion interne (MCI)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Labo MCI)"),
("Transferts thermiques 2 (TTH2 / TrChal2)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Régulation et automatisme (RA)", 2, "3h00 (3h00 TP Labo ETH)"),
("Projet de fin de cycle (PFC)", 4, "3h00 (3h00 TP)"),
("Énergies renouvelables (ER)", 1, "1h30 (1h30 C)"),
("Cryogénie (Cryog)", 1, "1h30 (1h30 C)"),
("Éthique et management des entreprises (EME)", 1, "1h30 (1h30 C)"),
],
"masters": "• Master Énergétique (EN) (FGC — M1 S2 : MVF, Chauffage & Clim, Turbomachines App, Dynamique des Gaz, Combustion, IA App, Séchage Thermique, Ass & Rég, Éthique)\n• Master Énergies Renouvelables en Mécanique (ERM) (FGC — M1 S2 : TTH App & Phéno Transport, Solaire Thermique, Métrologie Thermique, Rayonnement Solaire, Hydro-Élec & Éolien, Projets ER, IA App, Conversion, Éthique)",
"stages_tizi": "• ENIEM (Oued Aïssi) : Froid et climatisation\n• Usine Mahindra / SAIDA (Oued Aïssi) : Moteurs thermiques\n• Installateurs solaires à Tizi-Ouzou : Photovoltaïque & thermique",
"clubs_ummto": "• Mecavision UMMTO & Club Scientifique de Génie Mécanique (FGC)\n• Éco-Action / Éco Club (énergies propres)",
"logiciels": "ANSYS Fluent (CFD), SolidWorks, TRNSYS, MATLAB",
},
"Génie Civil": {
"faculte": "FGC",
"seuil": 7.69,
"campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
"matieres": ("Physique", "Maths"),
"bac_favori": "Technique Mathématique — Génie Civil",
"modules_piliers": [
"Résistance des matériaux (RDM)",
"Béton armé et géotechnique",
],
"logiciels_list": [
"AutoCAD",
"Robot Structural Analysis / ETABS",
"Plaxis",
],
"stages_faits_compatibles": ["Chantier BTP / maçonnerie / topographie / dessin AutoCAD"],
"stages_compatibles": ["Suivi de chantier BTP, génie civil & topographie"],
"domaines": ["Bâtiment, ponts, routes et travaux publics"],
"hobbies": ["🎨 Dessin, architecture, maquettes & design 3D"],
"env": [
"Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)",
"Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)",
],
"l2_s3": [
("Résistance des matériaux (RDM) 1", 3, "3h00 (1h30 C + 1h30 TD)"),
("Topographie", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Matériaux de construction", 2, "3h00 (1h30 C + 1h30 TP)"),
("Dessin d'architecture et bâtiment", 2, "3h00 (1h30 C + 1h30 TP)"),
("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
],
"l2_s4": [
("Résistance des matériaux (RDM) 2", 3, "3h00 (1h30 C + 1h30 TD)"),
("Mécanique des milieux continus", 3, "3h00 (1h30 C + 1h30 TD)"),
("Mécanique des fluides", 2, "3h00 (1h30 C + 1h30 TD)"),
("Géologie de l'ingénieur", 2, "3h00 (1h30 C + 1h30 TP)"),
("Méthodes numériques", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l3_s5": [
("Béton armé 1", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Mécanique des sols (Géotechnique)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Calcul des structures", 3, "3h00 (1h30 C + 1h30 TD)"),
("Construction métallique 1", 2, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s6": [
("Béton armé 2 & Ouvrages", 3, "3h00 (1h30 C + 1h30 TD)"),
("Fondations et soutènements", 3, "3h00 (1h30 C + 1h30 TD)"),
("Organisation de chantiers et métré", 2, "3h00 (1h30 C + 1h30 TD)"),
("Projet de fin de cycle (Mémoire L3)", 4, "Travail encadré"),
],
"masters": "• Master Structures (FGC — UMMTO)\n• Master Géotechnique (FGC — UMMTO)\n• Master Matériaux en Génie Civil",
"stages_tizi": "• LTPC Tizi-Ouzou : Essais de sols et béton\n• CTC Tizi-Ouzou : Contrôle technique des bâtiments\n• OPGI / DEP & Chantiers BTP Tizi-Ouzou",
"clubs_ummto": "• Clubs Génie Civil & Architecture (FGC — UMMTO) (formations AutoCAD / Robot)\n• Association of Future Engineers (AFE)",
"logiciels": "AutoCAD, Robot Structural Analysis, ETABS, Plaxis",
},
"Génie Mécanique — Génie des Matériaux": {
"faculte": "FGC",
"seuil": 7.14,
"campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Halls E & C)",
"matieres": ("Chimie", "Physique"),
"bac_favori": "Sciences Expérimentales",
"modules_piliers": [
"Science des matériaux et métallurgie",
"Polymères et matériaux composites",
],
"logiciels_list": [
"ImageJ / OriginPro",
"MATLAB / Simulink",
"SolidWorks / CATIA",
],
"stages_faits_compatibles": [
"Métallurgie / plasturgie / laboratoire d'essais matériaux",
"Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire",
],
"stages_compatibles": [
"Essais de matériaux, métallurgie & plasturgie",
"Laboratoire de génie chimique, pharmacie & contrôle qualité industriel",
],
"domaines": ["Métallurgie, polymères et science des matériaux"],
"hobbies": ["🔬 Expériences scientifiques, biologie, santé & chimie"],
"env": ["En laboratoire / Centre de recherche (Analyses, essais, R&D)"],
"l2_s3": [
("Cristallographie et diffraction X", 3, "3h00 (1h30 C + 1h30 TD)"),
("Chimie du solide", 3, "3h00 (1h30 C + 1h30 TD)"),
("Résistance des matériaux (RDM) 1", 2, "3h00 (1h30 C + 1h30 TD)"),
("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
],
"l2_s4": [
("Résistance des matériaux (RDM)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Labo RDM)"),
("Méthodes numériques (MN)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Info)"),
("Mathématiques 4 (MATHS 4)", 3, "3h00 (1h30 C + 1h30 TD)"),
("Thermodynamique 2 (Thermo2)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Fabrication mécanique (FM)", 2, "3h00 (1h30 C + 1h30 TP Atelier Oued Aïssi)"),
("Science des matériaux (SDM)", 1, "1h30 (1h30 C)"),
("Électricité industrielle (ElecIndus)", 1, "1h30 (1h30 C)"),
("Dessin assisté par ordinateur (DAO)", 1, "1h30 (1h30 TP Info)"),
("Techniques d'expression et communication", 1, "1h30 (1h30 C)"),
],
"l3_s5": [
("Traitements thermiques des alliages", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Caractérisation physico-chimique", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Endommagement et rupture", 2, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s6": [
("Matériaux composites", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Labo SDM)"),
("Polymères et composites (PolyComp)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP Labo SDM)"),
("Dégradation et protection des matériaux (DPM)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Rhéologie des matériaux", 2, "3h00 (1h30 C + 1h30 TD)"),
("Projet de fin de cycle (PFC)", 4, "3h00 (3h00 TP)"),
("Corrosion", 1, "1h30 (1h30 TP Labo MCI)"),
("Initiation aux biomatériaux", 1, "1h30 (1h30 C)"),
("Bois et Mousses", 1, "1h30 (1h30 C)"),
("Impact des matériaux sur l'environnement (IME)", 1, "1h30 (1h30 C)"),
("Éthique et management des entreprises (EME)", 1, "1h30 (1h30 C)"),
],
"masters": "• Master Génie des Matériaux (GDM) (FGC — M1 S2 : CMMCMM, MEF 2, Mécanique de la Rupture, Physico-Chimie Polymères, Traitements Thermiques, Diffusion & Trans. Phases, IA App, TP Essais Mec 2, Éthique)",
"stages_tizi": "• Unités de plasturgie et câblerie (Oued Aïssi)\n• LTPC Tizi-Ouzou : Essais mécaniques sur matériaux\n• ENIEM (Oued Aïssi) : Traitement de surface et peinture",
"clubs_ummto": "• Club Scientifique de Génie Mécanique (FGC)\n• Association of Future Engineers (AFE)",
"logiciels": "OriginPro, MATLAB, ImageJ, SolidWorks",
},
"Hydraulique": {
"faculte": "FGC",
"seuil": 6.99,
"campus": "Tamda",
"campus_detail": "📍 Pôle Universitaire de Tamda",
"matieres": ("Physique", "Chimie"),
"bac_favori": "Sciences Expérimentales",
"modules_piliers": [
"Mécanique des fluides et hydraulique",
"Alimentation en Eau Potable (AEP) et barrages",
],
"logiciels_list": [
"EPANET / HEC-RAS",
"AutoCAD",
"Covadis / Piste",
],
"stages_faits_compatibles": [
"Station de pompage / plomberie industrielle / hydraulique",
"Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire",
],
"stages_compatibles": [
"Traitement des eaux, stations d'épuration & ouvrages hydrauliques",
"Laboratoire de génie chimique, pharmacie & contrôle qualité industriel",
],
"domaines": ["Eau, barrages et hydraulique urbaine"],
"hobbies": [
"🌍 Nature, environnement, eau & grands ouvrages",
"🔬 Expériences scientifiques, biologie, santé & chimie",
],
"env": [
"Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)",
"En laboratoire / Centre de recherche (Analyses, essais, R&D)",
],
"l2_s3": [
("Mécanique des fluides 1", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Hydrologie générale", 3, "3h00 (1h30 C + 1h30 TD)"),
("Chimie des eaux", 2, "3h00 (1h30 C + 1h30 TP)"),
("Topographie", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l2_s4": [
("Hydraulique à surface libre", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Résistance des matériaux (RDM)", 2, "3h00 (1h30 C + 1h30 TD)"),
("Hydrogéologie", 2, "3h00 (1h30 C + 1h30 TD)"),
("Méthodes numériques", 2, "3h00 (1h30 C + 1h30 TP)"),
],
"l3_s5": [
("Alimentation en Eau Potable (AEP)", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Assainissement urbain", 3, "3h00 (1h30 C + 1h30 TD)"),
("Ouvrages hydrauliques (Barrages)", 3, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s6": [
("Traitement et épuration des eaux", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Stations de pompage", 2, "3h00 (1h30 C + 1h30 TD)"),
("Projet de fin de cycle (Mémoire L3)", 4, "Travail encadré"),
],
"masters": "• Master Hydraulique Urbaine (FGC — UMMTO)\n• Master Ressources en Eau et Environnement\n• Master Ouvrages Hydrauliques",
"stages_tizi": "• Barrage de Taksebt (Tizi-Ouzou)\n• ADE (Algérienne des Eaux — Tizi-Ouzou)\n• ONA (Stations d'épuration de Tizi-Ouzou & Boukhalfa)",
"clubs_ummto": "• Éco-Action / Éco Club UMMTO (gestion de l'eau & environnement)\n• Club de Recherche d'Emploi (CRE)",
"logiciels": "EPANET, AutoCAD, Covadis, HEC-RAS",
},
"Travaux Publics": {
"faculte": "FGC",
"seuil": None,
"campus": "Tamda",
"campus_detail": "📍 Pôle Universitaire de Tamda",
"matieres": ("Physique", "Maths"),
"bac_favori": "Technique Mathématique — Génie Civil",
"modules_piliers": [
"Topographie, tracés routiers et ouvrages d'art",
"Béton armé et géotechnique",
"Résistance des matériaux (RDM)",
],
"logiciels_list": [
"AutoCAD",
"Covadis / Piste",
"Robot Structural Analysis / ETABS",
"Plaxis",
],
"stages_faits_compatibles": ["Chantier BTP / maçonnerie / topographie / dessin AutoCAD"],
"stages_compatibles": ["Suivi de chantier BTP, génie civil & topographie"],
"domaines": ["Bâtiment, ponts, routes et travaux publics"],
"hobbies": [
"🎨 Dessin, architecture, maquettes & design 3D",
"🌍 Nature, environnement, eau & grands ouvrages",
],
"env": ["Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)"],
"l2_s3": [
("Topographie appliquée", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Résistance des matériaux (RDM)", 3, "3h00 (1h30 C + 1h30 TD)"),
("Géologie", 2, "3h00 (1h30 C + 1h30 TP)"),
("Mathématiques 3", 3, "3h00 (1h30 C + 1h30 TD)"),
],
"l2_s4": [
("Mécanique des sols", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Matériaux routiers", 2, "3h00 (1h30 C + 1h30 TP)"),
("Dessin d'ouvrages d'art", 2, "3h00 (1h30 C + 1h30 TP)"),
("Hydraulique générale", 2, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s5": [
("Tracés routiers et chaussées", 3, "4h30 (1h30 C + 1h30 TD + 1h30 TP)"),
("Ouvrages d'art (Ponts et tunnels)", 3, "3h00 (1h30 C + 1h30 TD)"),
("Béton armé", 3, "3h00 (1h30 C + 1h30 TD)"),
],
"l3_s6": [
("Géotechnique routière et terrassements", 3, "3h00 (1h30 C + 1h30 TD)"),
("Voies ferrées et aérodromes", 2, "3h00 (1h30 C + 1h30 TD)"),
("Projet de fin de cycle (Mémoire L3)", 4, "Travail encadré"),
],
"masters": "• Master Voies et Ouvrages d'Art (FGC — UMMTO)\n• Master Géotechnique",
"stages_tizi": "• Direction des Travaux Publics (DTP) de Tizi-Ouzou\n• LTPC Tizi-Ouzou : Contrôle des enrobés et chaussées\n• Entreprises de réalisation de routes et ponts",
"clubs_ummto": "• Clubs Génie Civil & TP (FGC — UMMTO)\n• Association of Future Engineers (AFE)",
"logiciels": "AutoCAD, Covadis, Piste, Robot Structural Analysis",
},
}
MODULES_PILIERS_OPTS = [
"Résistance des matériaux (RDM)",
"Thermodynamique et transferts thermiques",
"Mécanique des fluides et hydraulique",
"Conception et fabrication assistées par ordinateur (CAO / CFAO)",
"Éléments de machines et maintenance industrielle",
"Science des matériaux et métallurgie",
"Polymères et matériaux composites",
"Électrotechnique et machines électriques",
"Production et réseaux électriques",
"Électronique analogique et numérique",
"Microcontrôleurs et systèmes embarqués",
"Systèmes asservis et régulation",
"Automates Programmables Industriels (API) et Robotique",
"Théorie du signal et communications numériques",
"Antennes, hyperfréquences et fibre optique",
"Instrumentation et imagerie biomédicale",
"Béton armé et géotechnique",
"Topographie, tracés routiers et ouvrages d'art",
"Alimentation en Eau Potable (AEP) et barrages",
]
LOGICIELS_OPTS = [
"Je ne connais pas encore ces logiciels",
"SolidWorks / CATIA",
"AutoCAD",
"ANSYS (Mechanical / Fluent)",
"MATLAB / Simulink",
"Python",
"TIA Portal (Siemens)",
"Proteus / KiCad",
"Arduino / STM32 IDE",
"LabVIEW",
"PVsyst / ETAP",
"Cisco Packet Tracer / GNS3",
"CST Studio",
"Robot Structural Analysis / ETABS",
"Plaxis",
"Covadis / Piste",
"EPANET / HEC-RAS",
"ImageJ / OriginPro",
]
if "mode" not in st.session_state:
st.session_state.mode = "accueil"
if "step" not in st.session_state:
st.session_state.step = 1
if "answers" not in st.session_state:
st.session_state.answers = {}
def reset_app():
st.session_state.mode = "accueil"
st.session_state.step = 1
st.session_state.answers = {}

==============================================================================


1. ÉCRAN D'ACCUEIL (UNIQUEMENT LES 2 GROSSES CASES)


==============================================================================

if st.session_state.mode == "accueil":
st.title("🎓 Guide Orientation ST — UMMTO")
st.write("")
if st.button("🚀 Commencer mon orientation personnalisée", use_container_width=True):
st.session_state.mode = "test"
st.session_state.step = 1
st.rerun()
st.write("")
if st.button("📚 Connaître toutes les spécialités L2 ST (Catalogue UMMTO)", use_container_width=True):
st.session_state.mode = "catalogue"
st.session_state.cat_spec = None
st.session_state.cat_rubrique = None
st.session_state.cat_sem = None
st.rerun()

==============================================================================


2. CATALOGUE DES 12 SPÉCIALITÉS UMMTO (NAVIGATION HIÉRARCHIQUE STRICTE)


==============================================================================

elif st.session_state.mode == "catalogue":
if st.session_state.cat_spec is None:
if st.button("🏠 Accueil"):
reset_app()
st.rerun()
st.header("📚 Spécialités L2 ST — UMMTO")
st.caption("📊 Promotion L1 ST : ~2 000 à 2 100 inscrits • ~1 600 à 1 700 admis vers les 12 spécialités L2.")
st.subheader("🏗️ Faculté de Génie de la Construction (FGC)")
for spec, d in SPECIALITES_UMMTO.items():
if d["faculte"] == "FGC":
seuil_txt = f"Seuil estimé : {d['seuil']:.2f}/20" if d["seuil"] else "Sans condition"
if st.button(f"🔹 {spec} — ({seuil_txt})", key=f"cat_{spec}", use_container_width=True):
st.session_state.cat_spec = spec
st.session_state.cat_rubrique = None
st.session_state.cat_sem = None
st.rerun()
st.subheader("⚡ Faculté du Génie Électrique et d'Informatique (FGEI)")
for spec, d in SPECIALITES_UMMTO.items():
if d["faculte"] == "FGEI":
seuil_txt = f"Seuil estimé : {d['seuil']:.2f}/20" if d["seuil"] else "Sans condition"
if st.button(f"🔸 {spec} — ({seuil_txt})", key=f"cat_{spec}", use_container_width=True):
st.session_state.cat_spec = spec
st.session_state.cat_rubrique = None
st.session_state.cat_sem = None
st.rerun()
else:
spec = st.session_state.cat_spec
data = SPECIALITES_UMMTO[spec]
if st.session_state.cat_sem is not None:
if st.button("⬅️ Retour"):
st.session_state.cat_sem = None
st.rerun()
elif st.session_state.cat_rubrique is not None:
if st.button("⬅️ Retour"):
st.session_state.cat_rubrique = None
st.rerun()
else:
if st.button("⬅️ Retour"):
st.session_state.cat_spec = None
st.rerun()
st.header(f"⚙️ {spec} ({data['faculte']})")
seuil_info = f"Seuil d'accès estimé UMMTO : {data['seuil']:.2f} / 20" if data["seuil"] else "Accès : Sans condition de classement"
st.markdown(f"{data['campus_detail']} | {seuil_info}")
if st.session_state.cat_rubrique is None:
if st.button("📘 Modules L2", use_container_width=True):
st.session_state.cat_rubrique = "L2"
st.session_state.cat_sem = None
st.rerun()
if st.button("📗 Modules L3", use_container_width=True):
st.session_state.cat_rubrique = "L3"
st.session_state.cat_sem = None
st.rerun()
if st.button("🎓 Choix de Master", use_container_width=True):
st.session_state.cat_rubrique = "MASTER"
st.session_state.cat_sem = None
st.rerun()
elif st.session_state.cat_rubrique == "L2":
if st.session_state.cat_sem is None:
if st.button("📅 Semestre 3 (S3)", use_container_width=True):
st.session_state.cat_sem = "l2_s3"
st.rerun()
if st.button("📅 Semestre 4 (S4)", use_container_width=True):
st.session_state.cat_sem = "l2_s4"
st.rerun()
else:
st.subheader("📅 Semestre 3 (S3)" if st.session_state.cat_sem == "l2_s3" else "📅 Semestre 4 (S4)")
st.table([{"Module": m, "Coeff.": c, "Heures / Semaine": h} for m, c, h in data[st.session_state.cat_sem]])
elif st.session_state.cat_rubrique == "L3":
if st.session_state.cat_sem is None:
if st.button("📅 Semestre 5 (S5)", use_container_width=True):
st.session_state.cat_sem = "l3_s5"
st.rerun()
if st.button("📅 Semestre 6 (S6)", use_container_width=True):
st.session_state.cat_sem = "l3_s6"
st.rerun()
else:
st.subheader("📅 Semestre 5 (S5)" if st.session_state.cat_sem == "l3_s5" else "📅 Semestre 6 (S6)")
st.table([{"Module": m, "Coeff.": c, "Heures / Semaine": h} for m, c, h in data[st.session_state.cat_sem]])
elif st.session_state.cat_rubrique == "MASTER":
st.subheader("🎓 Choix de Master officiels à l'UMMTO")
st.markdown(data["masters"])
st.subheader("🏭 Entreprises & Stages à Tizi-Ouzou")
st.markdown(data["stages_tizi"])
st.subheader("🏛️ Clubs scientifiques UMMTO conseillés")
st.markdown(data["clubs_ummto"])
st.info(f"💻 Logiciels recommandés : {data['logiciels']}")

==============================================================================


3. TEST D'ORIENTATION EN 12 ÉTAPES


==============================================================================

elif st.session_state.mode == "test":
step = st.session_state.step
ans = st.session_state.answers
is_new_bac = (ans.get("niveau") == "Nouveau Bachelier (Entrée en L1 ST)")
TOTAL_STEPS = 12
if step <= TOTAL_STEPS:
st.progress(step / TOTAL_STEPS)
st.caption(f"Étape {step} / {TOTAL_STEPS}")
# --- ÉTAPE 1 : NIVEAU ---
if step == 1:
st.subheader("1. Quel est votre niveau actuel ?")
opts = ["-- Choisissez une option --", "Nouveau Bachelier (Entrée en L1 ST)", "Étudiant en 1ʳᵉ année (L1 ST)"]
val = ans.get("niveau", opts[0])
st.markdown('✅ Rempli' if val != opts[0] else '⚪ À remplir', unsafe_allow_html=True)
choix = st.selectbox("Sélectionnez :", opts, index=opts.index(val))
col_p, col_s = st.columns(2)
with col_p:
if st.button("🏠 Accueil", use_container_width=True):
reset_app()
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if choix == opts[0]:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner votre niveau pour continuer.")
else:
ans["niveau"] = choix
st.session_state.step = 2
st.rerun()
# --- ÉTAPE 2 : SPÉCIALITÉ DU BAC ---
elif step == 2:
st.subheader("2. Quelle est votre spécialité du Bac (Lycée) ?")
opts = [
"-- Choisissez votre spécialité --",
"Sciences Expérimentales",
"Mathématiques",
"Technique Mathématique — Génie Mécanique",
"Technique Mathématique — Génie Électrique",
"Technique Mathématique — Génie Civil",
"Technique Mathématique — Génie des Procédés",
]
val = ans.get("bac", opts[0])
st.markdown('✅ Rempli' if val != opts[0] else '⚪ À remplir', unsafe_allow_html=True)
choix = st.selectbox("Spécialité du Bac :", opts, index=opts.index(val))
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 1
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if choix == opts[0]:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner votre spécialité du Bac pour continuer.")
else:
ans["bac"] = choix
if is_new_bac:
ans["s1_etat"] = "Pas encore passé"
ans["s2_etat"] = "Pas encore passé"
st.session_state.step = 4
else:
st.session_state.step = 3
st.rerun()
# --- ÉTAPE 3 : NOTES & MOYENNE GÉNÉRALE L1 ST ---
elif step == 3:
st.subheader("3. Vos notes et moyenne générale de L1 ST")
s_opts = [
"-- Choisissez --",
"1 - La moyenne générale (Saisie directe + 4 matières)",
"2 - Calculer la moyenne générale (Tous les modules du semestre)",
"Pas encore passé",
]
s1_etat = ans.get("s1_etat", s_opts[0])
s2_etat = ans.get("s2_etat", s_opts[0])
c1, c2 = st.columns(2)
with c1:
st.markdown('📅 Semestre 1 — ✅ Rempli' if s1_etat != s_opts[0] else '📅 Semestre 1 — ⚪ À remplir', unsafe_allow_html=True)
s1_choix = st.selectbox("Option Semestre 1 :", s_opts, index=s_opts.index(s1_etat))
ans["s1_etat"] = s1_choix
if s1_choix == s_opts[1]:
ans["mg1"] = st.number_input("Moyenne générale S1 (/20) :", 0.0, 20.0, ans.get("mg1", 10.0), step=0.05)
ans["m1"] = st.slider("Mathématiques 1 (Coeff 3)", 0.0, 20.0, ans.get("m1", 10.0), 0.5)
ans["p1"] = st.slider("Physique 1 (Coeff 3)", 0.0, 20.0, ans.get("p1", 10.0), 0.5)
ans["c1"] = st.slider("Structure de la matière / Chimie 1 (Coeff 3)", 0.0, 20.0, ans.get("c1", 10.0), 0.5)
ans["i1"] = st.slider("Informatique 1 (Coeff 2)", 0.0, 20.0, ans.get("i1", 10.0), 0.5)
elif s1_choix == s_opts[2]:
ans["m1"] = st.number_input("Mathématiques 1 (Analyse 1 + Algèbre 1) [Coeff 3]", 0.0, 20.0, ans.get("m1", 10.0), 0.25)
ans["p1"] = st.number_input("Physique 1 [Coeff 3]", 0.0, 20.0, ans.get("p1", 10.0), 0.25)
ans["c1"] = st.number_input("Structure de la matière (Chimie 1) [Coeff 3]", 0.0, 20.0, ans.get("c1", 10.0), 0.25)
ans["i1"] = st.number_input("Informatique 1 [Coeff 2]", 0.0, 20.0, ans.get("i1", 10.0), 0.25)
ans["meth1"] = st.number_input("Méthodologie de la rédaction + Langue Française 1 [Coeff 2]", 0.0, 20.0, ans.get("meth1", 10.0), 0.25)
ans["mst1"] = st.number_input("Métier 1 + Éthique [Coeff 1]", 0.0, 20.0, ans.get("mst1", 10.0), 0.25)
mg1_calc = (ans["m1"]*3 + ans["p1"]*3 + ans["c1"]*3 + ans["i1"]*2 + ans["meth1"]*2 + ans["mst1"]*1) / 14.0
ans["mg1"] = mg1_calc
st.success(f"📊 Moyenne S1 calculée : {mg1_calc:.2f} / 20")
with c2:
st.markdown('📅 Semestre 2 — ✅ Rempli' if s2_etat != s_opts[0] else '📅 Semestre 2 — ⚪ À remplir', unsafe_allow_html=True)
s2_choix = st.selectbox("Option Semestre 2 :", s_opts, index=s_opts.index(s2_etat))
ans["s2_etat"] = s2_choix
if s2_choix == s_opts[1]:
ans["mg2"] = st.number_input("Moyenne générale S2 (/20) :", 0.0, 20.0, ans.get("mg2", 10.0), step=0.05)
ans["m2"] = st.slider("Mathématiques 2 (Coeff 3)", 0.0, 20.0, ans.get("m2", 10.0), 0.5)
ans["p2"] = st.slider("Physique 2 (Coeff 3)", 0.0, 20.0, ans.get("p2", 10.0), 0.5)
ans["c2"] = st.slider("Thermodynamique / Chimie 2 (Coeff 3)", 0.0, 20.0, ans.get("c2", 10.0), 0.5)
ans["i2"] = st.slider("Informatique 2 (Coeff 2)", 0.0, 20.0, ans.get("i2", 10.0), 0.5)
elif s2_choix == s_opts[2]:
ans["m2"] = st.number_input("Mathématiques 2 (Analyse 2 + Algèbre 2) [Coeff 3]", 0.0, 20.0, ans.get("m2", 10.0), 0.25)
ans["p2"] = st.number_input("Physique 2 [Coeff 3]", 0.0, 20.0, ans.get("p2", 10.0), 0.25)
ans["c2"] = st.number_input("Thermodynamique (Chimie 2) [Coeff 3]", 0.0, 20.0, ans.get("c2", 10.0), 0.25)
ans["i2"] = st.number_input("Informatique 2 [Coeff 2]", 0.0, 20.0, ans.get("i2", 10.0), 0.25)
ans["meth2"] = st.number_input("Méthodologie de la Présentation + Langue Française 2 [Coeff 2]", 0.0, 20.0, ans.get("meth2", 10.0), 0.25)
ans["mst2"] = st.number_input("Métier 2 [Coeff 1]", 0.0, 20.0, ans.get("mst2", 10.0), 0.25)
mg2_calc = (ans["m2"]*3 + ans["p2"]*3 + ans["c2"]*3 + ans["i2"]*2 + ans["meth2"]*2 + ans["mst2"]*1) / 14.0
ans["mg2"] = mg2_calc
st.success(f"📊 Moyenne S2 calculée : {mg2_calc:.2f} / 20")
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 2
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if ans["s1_etat"] == s_opts[0] or ans["s2_etat"] == s_opts[0]:
st.error("⚠️ Champ obligatoire : Veuillez renseigner l'option du Semestre 1 et du Semestre 2 pour continuer.")
else:
st.session_state.step = 4
st.rerun()
# --- ÉTAPE 4 : STAGE OU FORMATION DÉJÀ EFFECTUÉS ---
elif step == 4:
st.subheader("4. Stage ou formation pratique déjà effectués")
opts = [
"-- Choisissez une option --",
"Aucun stage ni formation pour le moment",
"Programmation informatique (Python, C, C++, MATLAB)",
"Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)",
"Électricité bâtiment / installation panneaux solaires / froid & climatisation",
"Électronique / diagnostic de cartes électroniques / Arduino / Robotique",
"Chantier BTP / maçonnerie / topographie / dessin AutoCAD",
"Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire",
"Réseaux informatiques / fibre optique / télécoms / réparation PC",
"Usine de production / gestion de stock / contrôle qualité",
"Station de pompage / plomberie industrielle / hydraulique",
"Métallurgie / plasturgie / laboratoire d'essais matériaux",
]
val = ans.get("stage_fait", opts[0])
st.markdown('✅ Rempli' if val != opts[0] else '⚪ À remplir', unsafe_allow_html=True)
choix = st.selectbox("Votre expérience :", opts, index=opts.index(val))
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 2 if is_new_bac else 3
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if choix == opts[0]:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner une option pour continuer.")
else:
ans["stage_fait"] = choix
st.session_state.step = 5
st.rerun()
# --- ÉTAPE 5 : STAGES TECHNIQUES SOUHAITÉS + GUIDE TIZI-OUZOU ---
elif step == 5:
st.subheader("5. Quel type de stage technique aimeriez-vous effectuer durant vos études ?")
with st.expander("🏢 Guide des Stages à Tizi-Ouzou (Entreprises & Spécialités disponibles)"):
st.markdown("""
* Usine Mahindra / SAIDA (Oued Aïssi) : Assemblage automobile, maintenance mécanique, contrôle qualité.
* ENIEM (Oued Aïssi) : Froid et climatisation, emboutissage, maintenance électromécanique.
* Electro-Industries (Azazga) : Transformateurs, moteurs électriques, bobinage, usinage.
* Sonelgaz (Tizi-Ouzou) : Réseaux électriques haute/moyenne tension, postes sources.
* Novo Nordisk (Oued Aïssi) : Industrie pharmaceutique, instrumentation, contrôle qualité.
* Algérie Télécom / Mobilis / Djezzy (Tizi-Ouzou) : Fibre optique (FTTH), réseaux mobiles.
* CHU Nedir Mohamed (Tizi-Ouzou) : Maintenance biomédicale et équipements d'imagerie.
* Barrage de Taksebt / ADE / ONA : Hydraulique urbaine, stations de pompage et épuration.
* LTPC / CTC / OPGI (Tizi-Ouzou) : Géotechnique, essais béton, suivi de chantiers BTP.
""")
stages_opts = [
"Électricité industrielle & haute tension",
"Électricité bâtiment & installations solaires photovoltaïques",
"Maintenance mécanique, moteurs thermiques & assemblage automobile",
"Conception mécanique (CAO/SolidWorks) & fabrication mécanique",
"Diagnostic et réparation des cartes électroniques & systèmes embarqués",
"Automatisme industriel, programmation d'automates (API) & robotique",
"Suivi de chantier BTP, génie civil & topographie",
"Laboratoire de génie chimique, pharmacie & contrôle qualité industriel",
"Traitement des eaux, stations d'épuration & ouvrages hydrauliques",
"Réseaux informatiques, fibre optique & télécommunications",
"Essais de matériaux, métallurgie & plasturgie",
]
val = ans.get("stages_souhaites", [])
st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir (choisissez 1 ou plusieurs stages)', unsafe_allow_html=True)
choix = st.multiselect("Sélectionnez le(s) stage(s) technique(s) :", stages_opts, default=val)
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 4
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if len(choix) == 0:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins un stage technique pour continuer.")
else:
ans["stages_souhaites"] = choix
st.session_state.step = 6
st.rerun()
# --- ÉTAPE 6 : DOMAINE D'INTÉRÊT PRINCIPAL ---
elif step == 6:
st.subheader("6. Votre domaine d'intérêt principal")
dom_opts = [
"Machines, moteurs, thermique et énergie",
"Électricité, réseaux haute tension et énergies renouvelables",
"Robotique, capteurs et automatisation industrielle",
"Bâtiment, ponts, routes et travaux publics",
"Électronique embarquée, réseaux et télécommunications",
"Technologies médicales, imagerie et santé (Biomédical)",
"Eau, barrages et hydraulique urbaine",
"Métallurgie, polymères et science des matériaux",
"Programmation, informatique industrielle et simulation numérique",
]
val = ans.get("domaines", [])
st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir', unsafe_allow_html=True)
choix = st.multiselect("Choisissez votre ou vos domaine(s) préféré(s) :", dom_opts, default=val)
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 5
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if len(choix) == 0:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins un domaine pour continuer.")
else:
ans["domaines"] = choix
st.session_state.step = 7
st.rerun()
# --- ÉTAPE 7 : MODULES PRÉFÉRÉS (SANS NOMS DE SPÉCIALITÉS) ---
elif step == 7:
st.subheader("7. Quels sont les modules que vous préférez étudier ?")
val = ans.get("modules_prefs", [])
st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir (Minimum 1, Maximum 4)', unsafe_allow_html=True)
choix = st.multiselect("Sélectionnez vos modules préférés (1 à 4) :", MODULES_PILIERS_OPTS, default=val, max_selections=4)
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 6
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if len(choix) == 0:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner entre 1 et 4 modules pour continuer.")
else:
ans["modules_prefs"] = choix
st.session_state.step = 8
st.rerun()
# --- ÉTAPE 8 : LOGICIELS PRÉFÉRÉS (SANS NOMS DE SPÉCIALITÉS) ---
elif step == 8:
st.subheader("8. Quels logiciels préférez-vous utiliser (ou apprendre) ?")
val = ans.get("logiciels_prefs", [])
st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir (Minimum 1, Maximum 4)', unsafe_allow_html=True)
choix = st.multiselect("Sélectionnez vos logiciels préférés (1 à 4) :", LOGICIELS_OPTS, default=val, max_selections=4)
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 7
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if len(choix) == 0:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins une option pour continuer.")
else:
ans["logiciels_prefs"] = choix
st.session_state.step = 9
st.rerun()
# --- ÉTAPE 9 : HOBBIES, PASSIONS & CLUBS UMMTO ---
elif step == 9:
st.subheader("9. Vos hobbies, passions & vie associative à l'UMMTO")
hob_opts = [
"🎨 Dessin, architecture, maquettes & design 3D",
"🔧 Bricolage, réparation d'appareils, mécanique auto/moto",
"💻 Jeux vidéo, codage, robotique & montages Arduino",
"⚡ Installations électriques, panneaux solaires & domotique",
"🔬 Expériences scientifiques, biologie, santé & chimie",
"🌍 Nature, environnement, eau & grands ouvrages",
]
val = ans.get("hobbies", [])
st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir', unsafe_allow_html=True)
choix = st.multiselect("Quels sont vos hobbies ou passions ?", hob_opts, default=val)
ans["club_interet"] = st.checkbox("🏛️ Je souhaite rejoindre un club scientifique à l'UMMTO (GeekTronic, Mecavision, CSE, CST, CSI...)", value=ans.get("club_interet", True))
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 8
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if len(choix) == 0:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins un hobby ou centre d'intérêt.")
else:
ans["hobbies"] = choix
st.session_state.step = 10
st.rerun()
# --- ÉTAPE 10 : LOGEMENT & RÉSIDENCE UNIVERSITAIRE UMMTO ---
elif step == 10:
st.subheader("10. Logement & Résidence universitaire")
res_opts = ["-- Choisissez une option --", "Oui (Je loge en résidence universitaire UMMTO)", "Non (Externe — chez mes parents / location)"]
res_val = ans.get("est_resident", res_opts[0])
est_rempli = False
if res_val == res_opts[1] and ans.get("residence_ummto") in RESIDENCES_UMMTO:
est_rempli = True
elif res_val == res_opts[2] and ans.get("commune_res") in COMMUNES_TIZI:
est_rempli = True
st.markdown('✅ Rempli' if est_rempli else '⚪ À remplir', unsafe_allow_html=True)
res_choix = st.selectbox("Êtes-vous en résidence universitaire ?", res_opts, index=res_opts.index(res_val))
ans["est_resident"] = res_choix
if res_choix == res_opts[1]:
cites = ["-- Choisissez votre résidence --"] + list(RESIDENCES_UMMTO.keys())
cur_cite = ans.get("residence_ummto", cites[0])
if cur_cite not in cites:
cur_cite = cites[0]
ans["residence_ummto"] = st.selectbox("Sélectionnez votre résidence universitaire UMMTO :", cites, index=cites.index(cur_cite))
if ans["residence_ummto"] in RESIDENCES_UMMTO:
r_info = RESIDENCES_UMMTO[ans["residence_ummto"]]
st.info(f"🚌 Trajet estimé : ~{r_info['bastos_km']} km ({fmt_duree(r_info['bastos_min'])}) vers Bastos | ~{r_info['tamda_km']} km ({fmt_duree(r_info['tamda_min'])}) vers Tamda.")
elif res_choix == res_opts[2]:
communes_list = ["-- Choisissez votre commune --"] + list(COMMUNES_TIZI.keys())
cur_com = ans.get("commune_res", communes_list[0])
if cur_com not in communes_list:
cur_com = communes_list[0]
ans["commune_res"] = st.selectbox("Sélectionnez votre commune de résidence (Wilaya de Tizi-Ouzou) :", communes_list, index=communes_list.index(cur_com))
if ans["commune_res"] in COMMUNES_TIZI:
t_bastos, t_tamda = COMMUNES_TIZI[ans["commune_res"]]
st.info(f"🚌 Temps de trajet estimé : {fmt_duree(t_bastos)} vers Bastos | {fmt_duree(t_tamda)} vers Tamda.")
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 9
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
ok = False
if ans.get("est_resident") == res_opts[1] and ans.get("residence_ummto") in RESIDENCES_UMMTO:
ok = True
elif ans.get("est_resident") == res_opts[2] and ans.get("commune_res") in COMMUNES_TIZI:
ok = True
if not ok:
st.error("⚠️ Champ obligatoire : Veuillez indiquer votre résidence universitaire ou votre commune pour continuer.")
else:
st.session_state.step = 11
st.rerun()
# --- ÉTAPE 11 : LIEU D'ÉTUDES PRÉFÉRÉ (BASTOS, TAMDA OU LA MÊME CHOSE) ---
elif step == 11:
st.subheader("11. Quel endroit préférez-vous pour étudier ?")
lieu_opts = ["-- Choisissez une option --", "📍 Bastos", "📍 Tamda", "🔄 La même chose (Peu importe Bastos ou Tamda)"]
lieu_val = ans.get("campus_pref", lieu_opts[0])
raisons_val = ans.get("campus_raisons", [])
est_rempli = (lieu_val == lieu_opts[3]) or (lieu_val in [lieu_opts[1], lieu_opts[2]] and 1 <= len(raisons_val) <= 3)
st.markdown('✅ Rempli' if est_rempli else '⚪ À remplir', unsafe_allow_html=True)
lieu_choix = st.selectbox("Campus préféré :", lieu_opts, index=lieu_opts.index(lieu_val))
if lieu_choix != ans.get("campus_pref"):
ans["campus_pref"] = lieu_choix
ans["campus_raisons"] = []
raisons_val = []
if lieu_choix == "📍 Bastos":
raisons_bastos = [
"⏱️ Éviter les longs trajets",
"🚌 Proche des transports urbains",
"🏙️ Au cœur de la ville",
"☀️ Climat bon par rapport à Tamda",
"👥 Ami(e) proche étudie à Bastos",
]
valid_default = [r for r in raisons_val if r in raisons_bastos]
ans["campus_raisons"] = st.multiselect(
"Pourquoi Bastos ? (Minimum 1, Maximum 3 raisons) :",
raisons_bastos,
default=valid_default,
max_selections=3,
)
elif lieu_choix == "📍 Tamda":
raisons_tamda = [
"🏠 Résidence universitaire sur place",
"🛣️ Proche de l'axe Est / Azazga",
"🏢 Campus moderne et spacieux",
"🧘 Environnement calme pour étudier",
"👥 Ami(e) proche étudie à Tamda",
]
valid_default = [r for r in raisons_val if r in raisons_tamda]
ans["campus_raisons"] = st.multiselect(
"Pourquoi Tamda ? (Minimum 1, Maximum 3 raisons) :",
raisons_tamda,
default=valid_default,
max_selections=3,
)
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 10
st.rerun()
with col_s:
if st.button("Suivant ➡️", use_container_width=True):
if ans.get("campus_pref") == lieu_opts[0]:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner une option pour continuer.")
elif ans.get("campus_pref") in ["📍 Bastos", "📍 Tamda"] and len(ans.get("campus_raisons", [])) == 0:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner entre 1 et 3 raisons.")
else:
st.session_state.step = 12
st.rerun()
# --- ÉTAPE 12 : ENVIRONNEMENT DE TRAVAIL ---
elif step == 12:
st.subheader("12. Votre environnement de travail idéal plus tard")
env_opts = [
"Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)",
"En usine / Site industriel (Production, maintenance, automatisation)",
"Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)",
"En laboratoire / Centre de recherche (Analyses, essais, R&D)",
]
val = ans.get("env", [])
st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir', unsafe_allow_html=True)
choix = st.multiselect("Choisissez votre ou vos environnement(s) préféré(s) :", env_opts, default=val)
col_p, col_s = st.columns(2)
with col_p:
if st.button("⬅️ Précédent", use_container_width=True):
st.session_state.step = 11
st.rerun()
with col_s:
if st.button("🚀 Voir mon classement des 12 spécialités", use_container_width=True):
if len(choix) == 0:
st.error("⚠️ Champ obligatoire : Veuillez sélectionner votre environnement de travail pour voir le classement.")
else:
ans["env"] = choix
st.session_state.step = 13
st.rerun()
# ==========================================================================
# ÉCRAN FINAL : CLASSEMENT PERSONNALISÉ DE 1 À 12 (UMMTO)
# ==========================================================================
elif step == 13:
if st.button("🏠 Accueil", key="accueil_top"):
reset_app()
st.rerun()
st.title("🏆 Votre Classement UMMTO (1 à 12)")
st.caption("📊 Promotion L1 ST UMMTO : ~2 000 à 2 100 inscrits • ~1 600 à 1 700 admis vers les 12 spécialités L2.")
mgs = []
if ans.get("s1_etat") != "Pas encore passé" and "mg1" in ans:
mgs.append(ans["mg1"])
if ans.get("s2_etat") != "Pas encore passé" and "mg2" in ans:
mgs.append(ans["mg2"])
moy_gen_annuelle = sum(mgs) / len(mgs) if mgs else None
if moy_gen_annuelle is not None:
st.info(f"📊 Votre moyenne générale retenue : {moy_gen_annuelle:.2f} / 20")
def calc_matiere(k1, k2):
vals = []
if ans.get("s1_etat") != "Pas encore passé" and k1 in ans:
vals.append(ans[k1])
if ans.get("s2_etat") != "Pas encore passé" and k2 in ans:
vals.append(ans[k2])
return sum(vals) / len(vals) if vals else 11.0
notes_moy = {
"Maths": calc_matiere("m1", "m2"),
"Physique": calc_matiere("p1", "p2"),
"Chimie": calc_matiere("c1", "c2"),
"Informatique": calc_matiere("i1", "i2"),
}
pref_lieu = ans.get("campus_pref", "🔄 La même chose (Peu importe Bastos ou Tamda)")
campus_souhaite = "Bastos" if pref_lieu == "📍 Bastos" else ("Tamda" if pref_lieu == "📍 Tamda" else None)
nb_raisons_campus = len(ans.get("campus_raisons", []))
raisons_campus_txt = ", ".join(ans.get("campus_raisons", []))
resultats = []
for nom, info in SPECIALITES_UMMTO.items():
m1, m2 = info["matieres"]
score = (notes_moy[m1] * 0.35) + (notes_moy[m2] * 0.25)
raisons = []
badge_chance = ""
if notes_moy[m1] >= 11:
raisons.append(f"Bonne moyenne en {m1} ({notes_moy[m1]:.1f}/20), matière dominante de cette filière.")
if info["bac_favori"] == ans.get("bac"):
score += 4.5
raisons.append(f"Votre Bac ({ans.get('bac')}) vous donne une longueur d'avance.")
if ans.get("stage_fait") in info["stages_faits_compatibles"]:
score += 3.5
raisons.append("Continuité directe avec votre stage ou formation déjà effectués.")
if any(s in info["stages_compatibles"] for s in ans.get("stages_souhaites", [])):
score += 5.5
raisons.append("Correspond directement aux stages techniques que vous souhaitez réaliser.")
if any(d in info["domaines"] for d in ans.get("domaines", [])):
score += 5.0
raisons.append("Alignement fort avec vos domaines d'intérêt.")
mods_communs = [m for m in ans.get("modules_prefs", []) if m in info["modules_piliers"]]
if mods_communs:
score += 4.5 * len(mods_communs)
raisons.append(f"Intègre vos modules préférés de la L2 au Master : {', '.join(mods_communs)}.")
logs_communs = [l for l in ans.get("logiciels_prefs", []) if l in info["logiciels_list"]]
if logs_communs:
score += 3.0 * len(logs_communs)
raisons.append(f"Utilise vos logiciels préférés : {', '.join(logs_communs)}.")
if any(h in info["hobbies"] for h in ans.get("hobbies", [])):
score += 2.5
raisons.append("Vos hobbies et passions correspondent directement aux compétences de cette filière.")
if any(e in info["env"] for e in ans.get("env", [])):
score += 2.5
raisons.append("Adapté à votre environnement de travail idéal.")
if ans.get("est_resident") == "Oui (Je loge en résidence universitaire UMMTO)":
cite = ans.get("residence_ummto")
r_data = RESIDENCES_UMMTO[cite]
if info["campus"] == "Bastos":
km, mins = r_data["bastos_km"], r_data["bastos_min"]
else:
km, mins = r_data["tamda_km"], r_data["tamda_min"]
if km <= 2.5:
score += 3.5
raisons.append(f"🏠 Proximité résidence ({cite}) : à seulement ~{km} km ({fmt_duree(mins)}) du campus {info['campus']}.")
else:
raisons.append(f"🚌 Trajet depuis votre résidence ({cite}) : ~{km} km ({fmt_duree(mins)}) en bus universitaire vers {info['campus']}.")
elif ans.get("est_resident") == "Non (Externe — chez mes parents / location)":
com = ans.get("commune_res")
t_bastos, t_tamda = COMMUNES_TIZI[com]
mins = t_bastos if info["campus"] == "Bastos" else t_tamda
if mins <= 40:
score += 3.0
raisons.append(f"🚌 Trajet rapide depuis {com} : {fmt_duree(mins)} vers {info['campus']}.")
elif mins >= 75:
raisons.append(f"⚠️ Trajet long depuis {com} : {fmt_duree(mins)} vers {info['campus']} (demande de résidence universitaire conseillée).")
else:
raisons.append(f"🚌 Trajet depuis {com} : {fmt_duree(mins)} vers {info['campus']}.")
if campus_souhaite is not None:
if info["campus"] == campus_souhaite:
bonus_lieu = 4.0 + (0.75 * (nb_raisons_campus - 1))
score += bonus_lieu
raisons.append(f"Située à {campus_souhaite} ({info['campus_detail']}) — correspond à vos critères : {raisons_campus_txt}.")
else:
raisons.append(f"⚠️ Note sur le lieu : vous avez préféré {campus_souhaite}, or cette filière est basée à {info['campus']} ({info['campus_detail']}).")
seuil = info["seuil"]
if seuil is None:
score += 6.5
badge_chance = "🟢 Accès sans condition de classement (UMMTO)"
raisons.append("Spécialité ouverte sans classement minimal à l'UMMTO : admission garantie.")
elif moy_gen_annuelle is not None:
ecart = moy_gen_annuelle - seuil
if ecart >= 0.50:
score += 9.5
badge_chance = f"🟢 Très forte chance d'admission (Seuil estimé : {seuil:.2f}/20)"
raisons.append(f"Votre moyenne ({moy_gen_annuelle:.2f}/20) dépasse largement le seuil d'accès estimé ({seuil:.2f}/20) à l'UMMTO.")
elif ecart >= -0.25:
score += 4.5
badge_chance = f"🟡 Zone limite / Admission possible (Seuil estimé : {seuil:.2f}/20)"
raisons.append(f"Votre moyenne ({moy_gen_annuelle:.2f}/20) est très proche du seuil d'accès ({seuil:.2f}/20) : mettez-la en 1ᵉʳ vœu avec un plan B.")
else:
score -= 7.5
badge_chance = f"🔴 Moyenne insuffisante (Seuil estimé : {seuil:.2f}/20 | Manque {abs(ecart):.2f} pts)"
raisons.append(f"⚠️ Le seuil estimé à l'UMMTO est de {seuil:.2f}/20 : votre moyenne actuelle ({moy_gen_annuelle:.2f}/20) est en dessous.")
else:
badge_chance = f"📌 Seuil d'accès estimé UMMTO : {seuil:.2f}/20"
pct = min(98, max(20, int((score / 52.0) * 100)))
resultats.append((nom, score, pct, badge_chance, raisons, info))
resultats.sort(key=lambda x: x[1], reverse=True)
for rang, (nom, _, pct, badge_chance, raisons, info) in enumerate(resultats, start=1):
medaille = "🥇" if rang == 1 else ("🥈" if rang == 2 else ("🥉" if rang == 3 else f"#{rang}"))
with st.container(border=True):
st.subheader(f"{medaille} {rang}. {nom} ({info['faculte']}) — {pct}%")
st.caption(f"{info['campus_detail']}  |  {badge_chance}")
t1, t2, t3 = st.tabs(["💡 Pourquoi ce choix ?", "📚 Modules L2/L3 & Masters", "🏭 Stages & Clubs UMMTO"])
with t1:
for r in raisons:
st.markdown(f"✅ {r}" if not r.startswith("⚠️") else r)
with t2:
st.markdown("🎓 Choix de Master officiels à l'UMMTO :")
st.markdown(info["masters"])
st.markdown("📘 Modules L2 — Semestre 3 (S3) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l2_s3"]])
st.markdown("📘 Modules L2 — Semestre 4 (S4) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l2_s4"]])
st.markdown("📗 Modules L3 — Semestre 5 (S5) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l3_s5"]])
st.markdown("📗 Modules L3 — Semestre 6 (S6) :")
st.table([{"Module": m, "Coeff.": c, "Heures/sem": h} for m, c, h in info["l3_s6"]])
with t3:
st.markdown("🏢 Entreprises d'accueil à Tizi-Ouzou :")
st.markdown(info["stages_tizi"])
st.markdown("🏛️ Clubs scientifiques UMMTO conseillés :")
st.markdown(info["clubs_ummto"])
st.info(f"💻 Logiciels à maîtriser : {info['logiciels']}")
st.caption("ℹ️ Note : Les seuils d'accès affichés sont des estimations basées sur les classements précédents de l'UMMTO et peuvent légèrement varier selon les quotas de l'année en cours.")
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

### Étapes rapides sur GitHub :
1. Cliquez sur **Add file** → **Create new file**.
2. Nommez le fichier **`app.py`**.
3. Collez tout le bloc ci-dessus et cliquez sur **Commit changes**.

Dès que c'est enregistré, dites-moi **« C'est fait »** pour ouvrir **Streamlit Cloud** et obtenir votre lien public en un clic !
