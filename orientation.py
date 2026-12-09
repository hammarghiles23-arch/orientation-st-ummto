import streamlit as st

st.set_page_config(page_title="Orientation ST - UMMTO", page_icon="🎓", layout="centered")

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

RESIDENCES_UMMTO = {
    "Tamda (Homme / Femme)": {"bastos_km": 11.0, "tamda_km": 0.0, "bastos_min": 30, "tamda_min": 0},
    "Bastos (Femme uniquement)": {"bastos_km": 0.0, "tamda_km": 11.0, "bastos_min": 0, "tamda_min": 30},
    "Hasnaoua (Homme / Femme)": {"bastos_km": 0.8, "tamda_km": 11.5, "bastos_min": 8, "tamda_min": 32},
    "Rehahlia (Homme / Femme)": {"bastos_km": 1.5, "tamda_km": 12.0, "bastos_min": 10, "tamda_min": 35},
    "M'Douha (Femme uniquement)": {"bastos_km": 2.5, "tamda_km": 13.0, "bastos_min": 15, "tamda_min": 38},
    "Boukhalfa (Homme uniquement)": {"bastos_km": 4.0, "tamda_km": 14.5, "bastos_min": 20, "tamda_min": 45},
    "Oued Aissi (Homme / Femme)": {"bastos_km": 6.5, "tamda_km": 5.5, "bastos_min": 20, "tamda_min": 15},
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
    h = minutes // 60
    m = minutes % 60
    return f"~{h} h {m:02d}"

SPECIALITES_UMMTO = {
    "Automatique": {
        "faculte": "FGEI", "seuil": 10.41, "campus": "Bastos",
        "campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
        "matieres": ("Maths", "Informatique"), "bac_favori": "Mathématiques",
        "modules_piliers": ["Systèmes asservis et régulation", "Automates Programmables Industriels (API) et Robotique"],
        "logiciels_list": ["MATLAB / Simulink", "TIA Portal (Siemens)", "LabVIEW", "Proteus / KiCad", "Python"],
        "stages_faits_compatibles": ["Programmation informatique (Python, C, C++, MATLAB)", "Électronique / diagnostic de cartes électroniques / Arduino / Robotique"],
        "stages_compatibles": ["Automatisme industriel, programmation d'automates (API) & robotique", "Diagnostic et réparation des cartes électroniques & systèmes embarqués"],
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
        "logiciels_list": ["MATLAB / Simulink", "Cisco Packet Tracer / GNS3", "CST Studio", "Python"],
        "stages_faits_compatibles": ["Réseaux informatiques / fibre optique / télécoms / réparation PC", "Programmation informatique (Python, C, C++, MATLAB)"],
        "stages_compatibles": ["Réseaux informatiques, fibre optique & télécommunications", "Diagnostic et réparation des cartes électroniques & systèmes embarqués"],
        "domaines": ["Électronique embarquée, réseaux et télécommunications", "Programmation, informatique industrielle et simulation numérique"],
        "hobbies": ["💻 Jeux vidéo, codage, robotique & montages Arduino"],
        "env": ["Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)", "Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)"],
        "l2_s3": [("Mathématiques 3", 3, "3h00"), ("Électronique fondamentale 1", 2, "4h30"), ("Probabilités et statistiques", 2, "3h00"), ("Informatique 3", 2, "3h00")],
        "l2_s4": [("Théorie du signal", 3, "3h00"), ("Ondes électromagnétiques", 3, "3h00"), ("Lignes de transmission", 2, "3h00"), ("Réseaux informatiques", 2, "3h00")],
        "l3_s5": [("Communications analogiques et numériques", 3, "4h30"), ("Antennes et hyperfréquences", 3, "4h30"), ("Théorie de l'information", 2, "3h00")],
        "l3_s6": [("Communications optiques (Fibre)", 3, "3h00"), ("Réseaux mobiles (4G/5G)", 3, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
        "masters": "• **Master Télécommunications et Réseaux** (FGEI)\n• **Master Systèmes de Télécommunications** (FGEI)",
        "stages_tizi": "• **Algérie Télécom Tizi-Ouzou**\n• **Mobilis / Djezzy / Ooredoo**",
        "clubs_ummto": "• **Club Scientifique des Télécommunications (CST)**",
        "logiciels": "MATLAB, Cisco Packet Tracer, CST Studio, GNS3",
    },
    "Génie Biomédical": {
        "faculte": "FGEI", "seuil": 9.96, "campus": "Tamda",
        "campus_detail": "📍 Pôle Universitaire de Tamda",
        "matieres": ("Physique", "Chimie"), "bac_favori": "Sciences Expérimentales",
        "modules_piliers": ["Instrumentation et imagerie biomédicale", "Électronique analogique et numérique"],
        "logiciels_list": ["MATLAB / Simulink", "LabVIEW", "Proteus / KiCad", "ImageJ / OriginPro"],
        "stages_faits_compatibles": ["Électronique / diagnostic de cartes électroniques / Arduino / Robotique", "Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire"],
        "stages_compatibles": ["Diagnostic et réparation des cartes électroniques & systèmes embarqués", "Laboratoire de génie chimique, pharmacie & contrôle qualité industriel"],
        "domaines": ["Technologies médicales, imagerie et santé (Biomédical)"],
        "hobbies": ["🔬 Expériences scientifiques, biologie, santé & chimie"],
        "env": ["En laboratoire / Centre de recherche (Analyses, essais, R&D)"],
        "l2_s3": [("Anatomie et physiologie", 3, "3h00"), ("Électronique fondamentale 1", 2, "4h30"), ("Mathématiques 3", 3, "3h00"), ("Chimie et biochimie", 2, "3h00")],
        "l2_s4": [("Physique des rayonnements", 3, "3h00"), ("Capteurs biomédicaux", 3, "4h30"), ("Logique combinatoire", 2, "3h00"), ("Biomatériaux", 2, "3h00")],
        "l3_s5": [("Instrumentation biomédicale", 3, "4h30"), ("Imagerie médicale (IRM/Radio)", 3, "3h00"), ("Signaux biomédicaux", 2, "3h00")],

"l3_s6": [("Maintenance hospitalière", 3, "3h00"), ("Biomécanique", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Instrumentation Biomédicale (FGEI)\n• Master Imagerie Médicale",
"stages_tizi": "• CHU Nedir Mohamed Tizi-Ouzou\n• Novo Nordisk (Oued Aissi)",
"clubs_ummto": "• Club Scientifique d'Électronique (CSE)",
"logiciels": "MATLAB, LabVIEW, Proteus, ImageJ",
},
"Électronique": {
"faculte": "FGEI", "seuil": 9.86, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
"matieres": ("Physique", "Informatique"), "bac_favori": "Technique Mathématique — Génie Électrique",
"modules_piliers": ["Électronique analogique et numérique", "Microcontrôleurs et systèmes embarqués"],
"logiciels_list": ["Proteus / KiCad", "Arduino / STM32 IDE", "MATLAB / Simulink", "LabVIEW"],
"stages_faits_compatibles": ["Électronique / diagnostic de cartes électroniques / Arduino / Robotique", "Programmation informatique (Python, C, C++, MATLAB)"],
"stages_compatibles": ["Diagnostic et réparation des cartes électroniques & systèmes embarqués", "Automatisme industriel, programmation d'automates (API) & robotique"],
"domaines": ["Électronique embarquée, réseaux et télécommunications", "Programmation, informatique industrielle et simulation numérique"],
"hobbies": ["💻 Jeux vidéo, codage, robotique & montages Arduino", "🔧 Bricolage, réparation d'appareils, mécanique auto/moto"],
"env": ["En laboratoire / Centre de recherche (Analyses, essais, R&D)", "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)"],
"l2_s3": [("Électronique fondamentale 1", 3, "4h30"), ("Mathématiques 3", 3, "3h00"), ("Ondes et vibrations", 2, "4h30"), ("Informatique 3", 2, "3h00")],
"l2_s4": [("Électronique fondamentale 2", 3, "4h30"), ("Logique combinatoire", 3, "4h30"), ("Physique des semi-conducteurs", 2, "3h00"), ("Mesures électroniques", 2, "4h30")],
"l3_s5": [("Microprocesseurs et microcontrôleurs", 3, "4h30"), ("Fonctions de l'électronique", 3, "4h30"), ("Traitement numérique du signal", 2, "3h00")],
"l3_s6": [("Systèmes embarqués et FPGA", 3, "4h30"), ("Conception PCB", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Systèmes Embarqués (FGEI)\n• Master Microélectronique (FGEI)",
"stages_tizi": "• Ateliers diagnostic électronique auto (Oued Aissi)\n• CHU Nedir Mohamed",
"clubs_ummto": "• Club Scientifique d'Électronique (CSE) & GeekTronic",
"logiciels": "Proteus, Arduino/STM32, KiCad",
},
"Électromécanique": {
"faculte": "FGC", "seuil": 9.45, "campus": "Tamda",
"campus_detail": "📍 Pôle de Tamda (Cours & TD) • TP à Oued Aissi & Bastos",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Mécanique",
"modules_piliers": ["Électrotechnique et machines électriques", "Éléments de machines et maintenance industrielle", "Automates Programmables Industriels (API) et Robotique"],
"logiciels_list": ["SolidWorks / CATIA", "TIA Portal (Siemens)", "MATLAB / Simulink", "Python", "AutoCAD"],
"stages_faits_compatibles": ["Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)", "Électricité bâtiment / installation panneaux solaires / froid & climatisation", "Usine de production / gestion de stock / contrôle qualité"],
"stages_compatibles": ["Électricité industrielle & haute tension", "Maintenance mécanique, moteurs thermiques & assemblage automobile", "Automatisme industriel, programmation d'automates (API) & robotique"],
"domaines": ["Machines, moteurs, thermique et énergie", "Électricité, réseaux haute tension et énergies renouvelables", "Robotique, capteurs et automatisation industrielle"],
"hobbies": ["🔧 Bricolage, réparation d'appareils, mécanique auto/moto", "⚡ Installations électriques, panneaux solaires & domotique"],
"env": ["En usine / Site industriel (Production, maintenance, automatisation)"],
"l2_s3": [("Analyse 3", 3, "3h00"), ("Ondes et vibrations (OV)", 2, "4h30"), ("Électronique fondamentale 1 (ELN1)", 2, "4h30"), ("Électrotechnique fondamentale 1 (ETH1)", 2, "4h30"), ("Probabilités et statistiques", 2, "3h00"), ("Programmation Python", 2, "2h15"), ("EAGE", 1, "1h30"), ("Énergie et environnement", 1, "1h30")],
"l2_s4": [("Résistance des matériaux (RDM)", 3, "3h00"), ("Hydraulique et pneumatique", 2, "4h30"), ("Mesures électriques", 2, "4h30"), ("Logique combinatoire", 2, "4h30"), ("Méthodes numériques", 2, "3h00"), ("Dessin technique", 2, "3h00"), ("Sécurité électrique", 1, "3h00")],
"l3_s5": [("Éléments de machines (EDM)", 3, "4h30"), ("Électronique fondamentale 2 (ELN2)", 3, "4h30"), ("Électrotechnique fondamentale 2 (ETH2)", 3, "4h30"), ("Organisation de la maintenance (OMM)", 2, "3h00"), ("GMAO", 2, "3h00"), ("Métrologie et DAO", 2, "TP Oued Aissi"), ("Capteurs", 1, "1h30"), ("Transferts thermiques", 1, "1h30"), ("EDD", 1, "1h30")],
"l3_s6": [("Automates Programmables (API)", 3, "4h30"), ("Diagnostic et fiabilité", 3, "3h00"), ("Commandes des machines", 2, "4h30"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Maintenance Industrielle (FGC)\n• Master Mécatronique (FGC)",
"stages_tizi": "• Usine Mahindra / SAIDA (Oued Aissi)\n• ENIEM (Oued Aissi)\n• Electro-Industries (Azazga)",
"clubs_ummto": "• Mecavision UMMTO & GeekTronic Club",
"logiciels": "SolidWorks, TIA Portal, MATLAB/Simulink, Python, AutoCAD",
},
"Électrotechnique": {
"faculte": "FGEI", "seuil": 9.40, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Électrique",
"modules_piliers": ["Électrotechnique et machines électriques", "Production et réseaux électriques"],
"logiciels_list": ["MATLAB / Simulink", "PVsyst / ETAP", "AutoCAD"],
"stages_faits_compatibles": ["Électricité bâtiment / installation panneaux solaires / froid & climatisation"],
"stages_compatibles": ["Électricité industrielle & haute tension", "Électricité bâtiment & installations solaires photovoltaïques"],
"domaines": ["Électricité, réseaux haute tension et énergies renouvelables"],
"hobbies": ["⚡ Installations électriques, panneaux solaires & domotique"],
"env": ["En usine / Site industriel (Production, maintenance, automatisation)", "Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)"],
"l2_s3": [("Électrotechnique fondamentale 1", 3, "4h30"), ("Électronique fondamentale 1", 2, "4h30"), ("Ondes et vibrations", 2, "4h30"), ("Mathématiques 3", 3, "3h00"), ("Informatique 3", 2, "3h00")],
"l2_s4": [("Électrotechnique fondamentale 2", 3, "4h30"), ("Électronique de puissance 1", 3, "4h30"), ("Mesures électriques", 2, "4h30"), ("Champs électromagnétiques", 2, "3h00")],
"l3_s5": [("Machines électriques", 3, "4h30"), ("Production et transport d'énergie", 3, "3h00"), ("Électronique de puissance 2", 2, "4h30")],
"l3_s6": [("Réseaux électriques et protection", 3, "4h30"), ("Installations photovoltaïques", 3, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Énergies Renouvelables en Électrotechnique (FGEI)\n• Master Réseaux Électriques (FGEI)",
"stages_tizi": "• Sonelgaz Tizi-Ouzou\n• Electro-Industries (Azazga)",
"clubs_ummto": "• GeekTronic Club & AFE",
"logiciels": "MATLAB/Simulink, PVsyst, AutoCAD, ETAP",
},
"Génie Mécanique — Construction Mécanique": {
"faculte": "FGC", "seuil": 8.20, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Halls E & C) • Ateliers Oued Aissi",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Mécanique",
"modules_piliers": ["Résistance des matériaux (RDM)", "Conception et fabrication assistées par ordinateur (CAO / CFAO)"],
"logiciels_list": ["SolidWorks / CATIA", "ANSYS (Mechanical / Fluent)", "AutoCAD"],
"stages_faits_compatibles": ["Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)", "Usine de production / gestion de stock / contrôle qualité"],
"stages_compatibles": ["Conception mécanique (CAO/SolidWorks) & fabrication mécanique", "Maintenance mécanique, moteurs thermiques & assemblage automobile"],
"domaines": ["Machines, moteurs, thermique et énergie"],
"hobbies": ["🎨 Dessin, architecture, maquettes & design 3D", "🔧 Bricolage, réparation d'appareils, mécanique auto/moto"],
"env": ["Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)", "En usine / Site industriel (Production, maintenance, automatisation)"],
"l2_s3": [("Résistance des matériaux 1", 3, "3h00"), ("Mécanique rationnelle", 3, "3h00"), ("Mathématiques 3", 3, "3h00"), ("Dessin industriel & CAO", 2, "3h00")],
"l2_s4": [("Résistance des matériaux (RDM)", 3, "4h30"), ("Méthodes numériques", 3, "4h30"), ("Mathématiques 4", 3, "3h00"), ("Thermodynamique 2", 2, "3h00"), ("Fabrication mécanique", 2, "3h00"), ("Science des matériaux", 1, "1h30"), ("Électricité industrielle", 1, "1h30"), ("DAO", 1, "1h30"), ("TEC", 1, "1h30")],
"l3_s5": [("Construction mécanique 1", 3, "4h30"), ("Vibrations mécaniques", 3, "3h00"), ("Milieux continus", 2, "3h00"), ("CFAO", 2, "3h00")],
"l3_s6": [("Construction mécanique (CM)", 3, "4h30"), ("Transferts thermiques", 3, "4h30"), ("Dynamique des structures", 2, "3h00"), ("Moteurs à combustion interne", 2, "3h00"), ("Théorie des mécanismes", 2, "3h00"), ("PFC", 4, "3h00"), ("SHP", 1, "1h30"), ("Matériaux non métalliques", 1, "1h30"), ("EME", 1, "1h30")],
"masters": "• Master Construction Mécanique (CM) (FGC)\n• Master Fabrication Mécanique et Productique (FMP) (FGC)",
"stages_tizi": "• Usine Mahindra / SAIDA (Oued Aissi)\n• ENIEM (Oued Aissi)\n• Electro-Industries (Azazga)",
"clubs_ummto": "• Mecavision UMMTO & AFE",
"logiciels": "SolidWorks, CATIA, ANSYS Mechanical, AutoCAD",
},
"Génie Mécanique — Énergétique": {
"faculte": "FGC", "seuil": 8.01, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Halls E & C)",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Mécanique",
"modules_piliers": ["Thermodynamique et transferts thermiques", "Mécanique des fluides et hydraulique"],
"logiciels_list": ["ANSYS (Mechanical / Fluent)", "SolidWorks / CATIA", "MATLAB / Simulink"],
"stages_faits_compatibles": ["Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)", "Électricité bâtiment / installation panneaux solaires / froid & climatisation"],
"stages_compatibles": ["Maintenance mécanique, moteurs thermiques & assemblage automobile", "Électricité bâtiment & installations solaires photovoltaïques"],
"domaines": ["Machines, moteurs, thermique et énergie"],
"hobbies": ["🔧 Bricolage, réparation d'appareils, mécanique auto/moto", "⚡ Installations électriques, panneaux solaires & domotique"],
"env": ["Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)", "En usine / Site industriel (Production, maintenance, automatisation)"],
"l2_s3": [("Thermodynamique 1", 3, "4h30"), ("Mécanique des fluides 1", 3, "4h30"), ("Mathématiques 3", 3, "3h00"), ("RDM 1", 2, "3h00")],
"l2_s4": [("RDM", 3, "4h30"), ("Méthodes numériques", 3, "4h30"), ("Mathématiques 4", 3, "3h00"), ("Thermodynamique 2", 2, "3h00"), ("Fabrication mécanique", 2, "3h00"), ("Science des matériaux", 1, "1h30"), ("Électricité industrielle", 1, "1h30"), ("DAO", 1, "1h30"), ("TEC", 1, "1h30")],
"l3_s5": [("Turbomachines 1", 3, "4h30"), ("Transferts thermiques 1", 3, "4h30"), ("Dynamique des gaz", 2, "3h00"), ("Combustion", 2, "3h00")],
"l3_s6": [("Machines frigorifiques (MFPC)", 3, "4h30"), ("Turbomachines 2", 3, "4h30"), ("Moteurs MCI", 3, "4h30"), ("Transferts thermiques 2", 2, "3h00"), ("Régulation et automatisme", 2, "3h00"), ("PFC", 4, "3h00"), ("Énergies renouvelables", 1, "1h30"), ("Cryogénie", 1, "1h30"), ("EME", 1, "1h30")],
"masters": "• Master Énergétique (EN) (FGC)\n• Master Énergies Renouvelables en Mécanique (ERM) (FGC)",
"stages_tizi": "• ENIEM (Oued Aissi)\n• Usine Mahindra / SAIDA (Oued Aissi)",
"clubs_ummto": "• Mecavision UMMTO & Éco-Action",
"logiciels": "ANSYS Fluent, SolidWorks, MATLAB",
},
"Travaux Publics": ((1.3, 1.5, 0.7, 0.9), [("travaux", 25), ("publics", 25), ("route", 22), ("pont", 22), ("infrastructure", 20), ("civil", 18), ("fgc", 14)], [("physique", 15), ("math", 14)], [("autocad", 18), ("covadis", 22), ("piste", 22), ("robot structural", 18), ("sig", 16)], [("cosider", 22), ("travaux", 22), ("route", 20), ("chantier", 20), ("tp", 18)], [("construct", 15), ("dessin", 15), ("terrain", 15)], [("chantier", 16), ("terrain", 16)], "tamda"),
            "Travaux Publics": ((1.3, 1.5, 0.7, 0.9), [("travaux", 25), ("publics", 25), ("route", 22), ("pont", 22), ("infrastructure", 20), ("civil", 18), ("fgc", 14)], [("physique", 15), ("math", 14)], [("autocad", 18), ("covadis", 22), ("piste", 22), ("robot structural", 18), ("sig", 16)], [("cosider", 22), ("travaux", 22), ("route", 20), ("chantier", 20), ("tp", 18)], [("construct", 15), ("dessin", 15), ("terrain", 15)], [("chantier", 16), ("terrain", 16)], "tamda"),
            "Génie Civil": {
"faculte": "FGC", "seuil": 7.69, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Civil",
"modules_piliers": ["Résistance des matériaux (RDM)", "Béton armé et géotechnique"],
"logiciels_list": ["AutoCAD", "Robot Structural Analysis / ETABS", "Plaxis"],
"stages_faits_compatibles": ["Chantier BTP / maçonnerie / topographie / dessin AutoCAD"],
"stages_compatibles": ["Suivi de chantier BTP, génie civil & topographie"],
"domaines": ["Bâtiment, ponts, routes et travaux publics"],
"hobbies": ["🎨 Dessin, architecture, maquettes & design 3D"],
"env": ["Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)", "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)"],
"l2_s3": [("RDM 1", 3, "3h00"), ("Topographie", 3, "4h30"), ("Matériaux de construction", 2, "3h00"), ("Dessin d'architecture", 2, "3h00"), ("Mathématiques 3", 3, "3h00")],
"l2_s4": [("RDM 2", 3, "3h00"), ("Milieux continus", 3, "3h00"), ("Mécanique des fluides", 2, "3h00"), ("Géologie", 2, "3h00"), ("Méthodes numériques", 2, "3h00")],
"l3_s5": [("Béton armé 1", 3, "4h30"), ("Mécanique des sols", 3, "4h30"), ("Calcul des structures", 3, "3h00"), ("Construction métallique", 2, "3h00")],
"l3_s6": [("Béton armé 2", 3, "3h00"), ("Fondations et soutènements", 3, "3h00"), ("Organisation de chantiers", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Structures (FGC)\n• Master Géotechnique (FGC)",
"stages_tizi": "• LTPC Tizi-Ouzou\n• CTC Tizi-Ouzou\n• OPGI / DEP Tizi-Ouzou",
"clubs_ummto": "• Clubs Génie Civil & Architecture (FGC)",
"logiciels": "AutoCAD, Robot Structural Analysis, ETABS, Plaxis",
},
"Génie Mécanique — Génie des Matériaux": {
"faculte": "FGC", "seuil": 7.14, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Halls E & C)",
"matieres": ("Chimie", "Physique"), "bac_favori": "Sciences Expérimentales",
"modules_piliers": ["Science des matériaux et métallurgie", "Polymères et matériaux composites"],
"logiciels_list": ["ImageJ / OriginPro", "MATLAB / Simulink", "SolidWorks / CATIA"],
"stages_faits_compatibles": ["Métallurgie / plasturgie / laboratoire d'essais matériaux", "Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire"],
"stages_compatibles": ["Essais de matériaux, métallurgie & plasturgie", "Laboratoire de génie chimique, pharmacie & contrôle qualité industriel"],
"domaines": ["Métallurgie, polymères et science des matériaux"],
"hobbies": ["🔬 Expériences scientifiques, biologie, santé & chimie"],
"env": ["En laboratoire / Centre de recherche (Analyses, essais, R&D)"],
"l2_s3": [("Cristallographie", 3, "3h00"), ("Chimie du solide", 3, "3h00"), ("RDM 1", 2, "3h00"), ("Mathématiques 3", 3, "3h00")],
"l2_s4": [("RDM", 3, "4h30"), ("Méthodes numériques", 3, "4h30"), ("Mathématiques 4", 3, "3h00"), ("Thermodynamique 2", 2, "3h00"), ("Fabrication mécanique", 2, "3h00"), ("SDM", 1, "1h30"), ("Électricité industrielle", 1, "1h30"), ("DAO", 1, "1h30"), ("TEC", 1, "1h30")],
"l3_s5": [("Traitements thermiques", 3, "4h30"), ("Caractérisation physico-chimique", 3, "4h30"), ("Endommagement et rupture", 2, "3h00")],
"l3_s6": [("Matériaux composites", 3, "4h30"), ("Polymères et composites", 3, "4h30"), ("Dégradation et protection", 2, "3h00"), ("Rhéologie", 2, "3h00"), ("PFC", 4, "3h00"), ("Corrosion", 1, "1h30"), ("Biomatériaux", 1, "1h30"), ("Bois et Mousses", 1, "1h30"), ("IME", 1, "1h30"), ("EME", 1, "1h30")],
"masters": "• Master Génie des Matériaux (GDM) (FGC)",
"stages_tizi": "• Plasturgie et câblerie (Oued Aissi)\n• LTPC Tizi-Ouzou",
"clubs_ummto": "• Club Scientifique de Génie Mécanique (FGC)",
"logiciels": "OriginPro, MATLAB, ImageJ, SolidWorks",
},
"Hydraulique": {
"faculte": "FGC", "seuil": 6.99, "campus": "Tamda",
"campus_detail": "📍 Pôle Universitaire de Tamda",
"matieres": ("Physique", "Chimie"), "bac_favori": "Sciences Expérimentales",
"modules_piliers": ["Mécanique des fluides et hydraulique", "Alimentation en Eau Potable (AEP) et barrages"],
"logiciels_list": ["EPANET / HEC-RAS", "AutoCAD", "Covadis / Piste"],
"stages_faits_compatibles": ["Station de pompage / plomberie industrielle / hydraulique", "Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire"],
"stages_compatibles": ["Traitement des eaux, stations d'épuration & ouvrages hydrauliques", "Laboratoire de génie chimique, pharmacie & contrôle qualité industriel"],
"domaines": ["Eau, barrages et hydraulique urbaine"],
"hobbies": ["🌍 Nature, environnement, eau & grands ouvrages", "🔬 Expériences scientifiques, biologie, santé & chimie"],
"env": ["Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)", "En laboratoire / Centre de recherche (Analyses, essais, R&D)"],
"l2_s3": [("Mécanique des fluides 1", 3, "4h30"), ("Hydrologie générale", 3, "3h00"), ("Chimie des eaux", 2, "3h00"), ("Topographie", 2, "3h00")],
"l2_s4": [("Hydraulique à surface libre", 3, "4h30"), ("RDM", 2, "3h00"), ("Hydrogéologie", 2, "3h00"), ("Méthodes numériques", 2, "3h00")],
"l3_s5": [("Alimentation en Eau Potable (AEP)", 3, "4h30"), ("Assainissement urbain", 3, "3h00"), ("Ouvrages hydrauliques", 3, "3h00")],
"l3_s6": [("Traitement et épuration des eaux", 3, "4h30"), ("Stations de pompage", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Hydraulique Urbaine (FGC)\n• Master Ressources en Eau et Environnement",
"stages_tizi": "• Barrage de Taksebt\n• ADE & ONA Tizi-Ouzou",
"clubs_ummto": "• Éco-Action / Éco Club UMMTO",
"logiciels": "EPANET, AutoCAD, Covadis, HEC-RAS",
},
"Travaux Publics": {
"faculte": "FGC", "seuil": None, "campus": "Tamda",
"campus_detail": "📍 Pôle Universitaire de Tamda",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Civil",
"modules_piliers": ["Topographie, tracés routiers et ouvrages d'art", "Béton armé et géotechnique", "Résistance des matériaux (RDM)"],
"logiciels_list": ["AutoCAD", "Covadis / Piste", "Robot Structural Analysis / ETABS", "Plaxis"],
"stages_faits_compatibles": ["Chantier BTP / maçonnerie / topographie / dessin AutoCAD"],
"stages_compatibles": ["Suivi de chantier BTP, génie civil & topographie"],
"domaines": ["Bâtiment, ponts, routes et travaux publics"],
"hobbies": ["🎨 Dessin, architecture, maquettes & design 3D", "🌍 Nature, environnement, eau & grands ouvrages"],
"env": ["Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)"],
"l2_s3": [("Topographie appliquée", 3, "4h30"), ("RDM", 3, "3h00"), ("Géologie", 2, "3h00"), ("Mathématiques 3", 3, "3h00")],
"l2_s4": [("Mécanique des sols", 3, "4h30"), ("Matériaux routiers", 2, "3h00"), ("Dessin d'ouvrages d'art", 2, "3h00"), ("Hydraulique générale", 2, "3h00")],
"l3_s5": [("Tracés routiers et chaussées", 3, "4h30"), ("Ouvrages d'art (Ponts)", 3, "3h00"), ("Béton armé", 3, "3h00")],
"l3_s6": [("Géotechnique routière", 3, "3h00"), ("Voies ferrées", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Voies et Ouvrages d'Art (FGC)\n• Master Géotechnique",
"stages_tizi": "• Direction des Travaux Publics (DTP) Tizi-Ouzou\n• LTPC Tizi-Ouzou",
"clubs_ummto": "• Clubs Génie Civil & TP (FGC)",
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
if "cat_spec" not in st.session_state:
    st.session_state.cat_spec = None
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
if st.session_state.mode == "accueil":
    st.title("🎓 Guide Orientation ST - UMMTO")
    st.write("")
    if st.button("🚀 Commencer mon orientation personnalisée", use_container_width=True):
        st.session_state.mode = "test"
        st.session_state.step = 1
        st.rerun()
    st.write("")
    if st.button("📚 Connaître toutes les spécialités L2 ST (Catalogue UMMTO)", use_container_width=True):
        st.session_state.mode = "catalogue"
        st.rerun()

    import base64, glob, os
    matches = glob.glob(r"D:\HP\Documents\sponsor_gt*")
    if matches:
        logo_path = matches[0]
        ext = os.path.splitext(logo_path)[1].lower().lstrip(".")
        mime = "jpeg" if ext in ("jpg", "jpeg") else (ext or "png")
        b64 = base64.b64encode(open(logo_path, "rb").read()).decode()
        st.markdown(f"""
        <style>
        @keyframes balayageGT {{
            0%   {{ clip-path: inset(0 100% 0 0); opacity: 0.2; }}
            30%  {{ clip-path: inset(0 0% 0 0);   opacity: 1; }}
            65%  {{ clip-path: inset(0 0% 0 0);   opacity: 1; }}
            95%  {{ clip-path: inset(0 0 0 100%); opacity: 0.2; }}
            100% {{ clip-path: inset(0 100% 0 0); opacity: 0; }}
        }}
        @keyframes clignoteIcon {{
            0%, 100% {{ opacity: 1; transform: scale(1); }}
            50%      {{ opacity: 0.22; transform: scale(0.88); }}
        }}
        .sponsor-section {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            margin-top: 32px;
        }}
        .sponsor-label {{
            font-size: 0.85rem;
            letter-spacing: 2px;
            text-transform: uppercase;
            color: #6b7280;
            margin-bottom: 14px;
            font-weight: 600;
        }}
        .sponsor-row {{
            display: flex;
            flex-direction: row;
            align-items: center;
            justify-content: center;
            gap: 26px;
            flex-wrap: wrap;
        }}
        .sponsor-logo {{
            width: 145px;
            height: 145px;
            object-fit: contain;
            border-radius: 22px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.18);
            animation: balayageGT 5.5s ease-in-out infinite;
        }}
        .contact-list {{
            display: flex;
            flex-direction: column;
            gap: 13px;
        }}
        .contact-item {{
            display: flex;
            align-items: center;
            gap: 10px;
            text-decoration: none !important;
            color: inherit !important;
            font-size: 0.96rem;
            font-weight: 500;
        }}
        .contact-item:hover .contact-text {{
            text-decoration: underline;
            color: #2563eb;
        }}
        .contact-icon {{
            width: 24px;
            height: 24px;
            flex-shrink: 0;
            animation: clignoteIcon 1.8s ease-in-out infinite;
        }}
        .icon-d2 {{ animation-delay: 0.4s; }}
        .icon-d3 {{ animation-delay: 0.8s; }}
        .contact-text {{
            white-space: nowrap;
        }}
        </style>
        <div class="sponsor-section">
            <div class="sponsor-label">CLUB GEEK TRONIC</div>
            <div class="sponsor-row">
                <img class="sponsor-logo" src="data:image/{mime};base64,{b64}" alt="CLUB GEEK TRONIC"/>
                <div class="contact-list">
                    <a class="contact-item" href="https://www.instagram.com/geektroniclub.ummto?hvrq=MXF6Z2x1dWE0emhyOA==" target="_blank">
                        <svg class="contact-icon" viewBox="0 0 24 24" fill="none">
                            <rect x="2" y="2" width="20" height="20" rx="5" stroke="#E1306C" stroke-width="2.2"/>
                            <circle cx="12" cy="12" r="4.5" stroke="#E1306C" stroke-width="2.2"/>
                            <circle cx="17.5" cy="6.5" r="1.3" fill="#E1306C"/>
                        </svg>
                        <span class="contact-text">@geektroniclub.ummto</span>
                    </a>
                    <a class="contact-item" href="mailto:geektroniclub.ummto@gmail.com">
                        <svg class="contact-icon icon-d2" viewBox="0 0 24 24" fill="none">
                            <rect x="2" y="4" width="20" height="16" rx="3" stroke="#EA4335" stroke-width="2.2"/>
                            <path d="M3 6l9 7 9-7" stroke="#EA4335" stroke-width="2.2" stroke-linecap="round"/>
                        </svg>
                        <span class="contact-text">geektroniclub.ummto@gmail.com</span>
                    </a>
                    <a class="contact-item" href="https://www.facebook.com/GeekTroniclub" target="_blank">
                        <svg class="contact-icon icon-d3" viewBox="0 0 24 24" fill="none">
                            <rect x="2" y="2" width="20" height="20" rx="5" fill="#1877F2"/>
                            <path d="M15.5 12.5h-2.2V20h-3.1v-7.5H8.5V9.8h1.7V8.1c0-2.1 1.2-3.4 3.5-3.4h2.1v2.6h-1.3c-1 0-1.2.4-1.2 1.1v1.4h2.5l-.3 2.7z" fill="#FFFFFF"/>
                        </svg>
                        <span class="contact-text">Club Geek Tronic UMMTO</span>
                    </a>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

RESIDENCES_UMMTO = {
    "Tamda (Homme / Femme)": {"bastos_km": 11.0, "tamda_km": 0.0, "bastos_min": 30, "tamda_min": 0},
    "Bastos (Femme uniquement)": {"bastos_km": 0.0, "tamda_km": 11.0, "bastos_min": 0, "tamda_min": 30},
    "Hasnaoua (Homme / Femme)": {"bastos_km": 0.8, "tamda_km": 11.5, "bastos_min": 8, "tamda_min": 32},
    "Rehahlia (Homme / Femme)": {"bastos_km": 1.5, "tamda_km": 12.0, "bastos_min": 10, "tamda_min": 35},
    "M'Douha (Femme uniquement)": {"bastos_km": 2.5, "tamda_km": 13.0, "bastos_min": 15, "tamda_min": 38},
    "Boukhalfa (Homme uniquement)": {"bastos_km": 4.0, "tamda_km": 14.5, "bastos_min": 20, "tamda_min": 45},
    "Oued Aissi (Homme / Femme)": {"bastos_km": 6.5, "tamda_km": 5.5, "bastos_min": 20, "tamda_min": 15},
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
    h = minutes // 60
    m = minutes % 60
    return f"~{h} h {m:02d}"

SPECIALITES_UMMTO = {
    "Automatique": {
        "faculte": "FGEI", "seuil": 10.41, "campus": "Bastos",
        "campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
        "matieres": ("Maths", "Informatique"), "bac_favori": "Mathématiques",
        "modules_piliers": ["Systèmes asservis et régulation", "Automates Programmables Industriels (API) et Robotique"],
        "logiciels_list": ["MATLAB / Simulink", "TIA Portal (Siemens)", "LabVIEW", "Proteus / KiCad", "Python"],
        "stages_faits_compatibles": ["Programmation informatique (Python, C, C++, MATLAB)", "Électronique / diagnostic de cartes électroniques / Arduino / Robotique"],
        "stages_compatibles": ["Automatisme industriel, programmation d'automates (API) & robotique", "Diagnostic et réparation des cartes électroniques & systèmes embarqués"],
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
        "logiciels_list": ["MATLAB / Simulink", "Cisco Packet Tracer / GNS3", "CST Studio", "Python"],
        "stages_faits_compatibles": ["Réseaux informatiques / fibre optique / télécoms / réparation PC", "Programmation informatique (Python, C, C++, MATLAB)"],
        "stages_compatibles": ["Réseaux informatiques, fibre optique & télécommunications", "Diagnostic et réparation des cartes électroniques & systèmes embarqués"],
        "domaines": ["Électronique embarquée, réseaux et télécommunications", "Programmation, informatique industrielle et simulation numérique"],
        "hobbies": ["💻 Jeux vidéo, codage, robotique & montages Arduino"],
        "env": ["Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)", "Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)"],
        "l2_s3": [("Mathématiques 3", 3, "3h00"), ("Électronique fondamentale 1", 2, "4h30"), ("Probabilités et statistiques", 2, "3h00"), ("Informatique 3", 2, "3h00")],
        "l2_s4": [("Théorie du signal", 3, "3h00"), ("Ondes électromagnétiques", 3, "3h00"), ("Lignes de transmission", 2, "3h00"), ("Réseaux informatiques", 2, "3h00")],
        "l3_s5": [("Communications analogiques et numériques", 3, "4h30"), ("Antennes et hyperfréquences", 3, "4h30"), ("Théorie de l'information", 2, "3h00")],
        "l3_s6": [("Communications optiques (Fibre)", 3, "3h00"), ("Réseaux mobiles (4G/5G)", 3, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
        "masters": "• **Master Télécommunications et Réseaux** (FGEI)\n• **Master Systèmes de Télécommunications** (FGEI)",
        "stages_tizi": "• **Algérie Télécom Tizi-Ouzou**\n• **Mobilis / Djezzy / Ooredoo**",
        "clubs_ummto": "• **Club Scientifique des Télécommunications (CST)**",
        "logiciels": "MATLAB, Cisco Packet Tracer, CST Studio, GNS3",
    },
    "Génie Biomédical": {
        "faculte": "FGEI", "seuil": 9.96, "campus": "Tamda",
        "campus_detail": "📍 Pôle Universitaire de Tamda",
        "matieres": ("Physique", "Chimie"), "bac_favori": "Sciences Expérimentales",
        "modules_piliers": ["Instrumentation et imagerie biomédicale", "Électronique analogique et numérique"],
        "logiciels_list": ["MATLAB / Simulink", "LabVIEW", "Proteus / KiCad", "ImageJ / OriginPro"],
        "stages_faits_compatibles": ["Électronique / diagnostic de cartes électroniques / Arduino / Robotique", "Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire"],
        "stages_compatibles": ["Diagnostic et réparation des cartes électroniques & systèmes embarqués", "Laboratoire de génie chimique, pharmacie & contrôle qualité industriel"],
        "domaines": ["Technologies médicales, imagerie et santé (Biomédical)"],
        "hobbies": ["🔬 Expériences scientifiques, biologie, santé & chimie"],
        "env": ["En laboratoire / Centre de recherche (Analyses, essais, R&D)"],
        "l2_s3": [("Anatomie et physiologie", 3, "3h00"), ("Électronique fondamentale 1", 2, "4h30"), ("Mathématiques 3", 3, "3h00"), ("Chimie et biochimie", 2, "3h00")],
        "l2_s4": [("Physique des rayonnements", 3, "3h00"), ("Capteurs biomédicaux", 3, "4h30"), ("Logique combinatoire", 2, "3h00"), ("Biomatériaux", 2, "3h00")],
        "l3_s5": [("Instrumentation biomédicale", 3, "4h30"), ("Imagerie médicale (IRM/Radio)", 3, "3h00"), ("Signaux biomédicaux", 2, "3h00")],

"l3_s6": [("Maintenance hospitalière", 3, "3h00"), ("Biomécanique", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Instrumentation Biomédicale (FGEI)\n• Master Imagerie Médicale",
"stages_tizi": "• CHU Nedir Mohamed Tizi-Ouzou\n• Novo Nordisk (Oued Aissi)",
"clubs_ummto": "• Club Scientifique d'Électronique (CSE)",
"logiciels": "MATLAB, LabVIEW, Proteus, ImageJ",
},
"Électronique": {
"faculte": "FGEI", "seuil": 9.86, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
"matieres": ("Physique", "Informatique"), "bac_favori": "Technique Mathématique — Génie Électrique",
"modules_piliers": ["Électronique analogique et numérique", "Microcontrôleurs et systèmes embarqués"],
"logiciels_list": ["Proteus / KiCad", "Arduino / STM32 IDE", "MATLAB / Simulink", "LabVIEW"],
"stages_faits_compatibles": ["Électronique / diagnostic de cartes électroniques / Arduino / Robotique", "Programmation informatique (Python, C, C++, MATLAB)"],
"stages_compatibles": ["Diagnostic et réparation des cartes électroniques & systèmes embarqués", "Automatisme industriel, programmation d'automates (API) & robotique"],
"domaines": ["Électronique embarquée, réseaux et télécommunications", "Programmation, informatique industrielle et simulation numérique"],
"hobbies": ["💻 Jeux vidéo, codage, robotique & montages Arduino", "🔧 Bricolage, réparation d'appareils, mécanique auto/moto"],
"env": ["En laboratoire / Centre de recherche (Analyses, essais, R&D)", "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)"],
"l2_s3": [("Électronique fondamentale 1", 3, "4h30"), ("Mathématiques 3", 3, "3h00"), ("Ondes et vibrations", 2, "4h30"), ("Informatique 3", 2, "3h00")],
"l2_s4": [("Électronique fondamentale 2", 3, "4h30"), ("Logique combinatoire", 3, "4h30"), ("Physique des semi-conducteurs", 2, "3h00"), ("Mesures électroniques", 2, "4h30")],
"l3_s5": [("Microprocesseurs et microcontrôleurs", 3, "4h30"), ("Fonctions de l'électronique", 3, "4h30"), ("Traitement numérique du signal", 2, "3h00")],
"l3_s6": [("Systèmes embarqués et FPGA", 3, "4h30"), ("Conception PCB", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Systèmes Embarqués (FGEI)\n• Master Microélectronique (FGEI)",
"stages_tizi": "• Ateliers diagnostic électronique auto (Oued Aissi)\n• CHU Nedir Mohamed",
"clubs_ummto": "• Club Scientifique d'Électronique (CSE) & GeekTronic",
"logiciels": "Proteus, Arduino/STM32, KiCad",
},
"Électromécanique": {
"faculte": "FGC", "seuil": 9.45, "campus": "Tamda",
"campus_detail": "📍 Pôle de Tamda (Cours & TD) • TP à Oued Aissi & Bastos",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Mécanique",
"modules_piliers": ["Électrotechnique et machines électriques", "Éléments de machines et maintenance industrielle", "Automates Programmables Industriels (API) et Robotique"],
"logiciels_list": ["SolidWorks / CATIA", "TIA Portal (Siemens)", "MATLAB / Simulink", "Python", "AutoCAD"],
"stages_faits_compatibles": ["Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)", "Électricité bâtiment / installation panneaux solaires / froid & climatisation", "Usine de production / gestion de stock / contrôle qualité"],
"stages_compatibles": ["Électricité industrielle & haute tension", "Maintenance mécanique, moteurs thermiques & assemblage automobile", "Automatisme industriel, programmation d'automates (API) & robotique"],
"domaines": ["Machines, moteurs, thermique et énergie", "Électricité, réseaux haute tension et énergies renouvelables", "Robotique, capteurs et automatisation industrielle"],
"hobbies": ["🔧 Bricolage, réparation d'appareils, mécanique auto/moto", "⚡ Installations électriques, panneaux solaires & domotique"],
"env": ["En usine / Site industriel (Production, maintenance, automatisation)"],
"l2_s3": [("Analyse 3", 3, "3h00"), ("Ondes et vibrations (OV)", 2, "4h30"), ("Électronique fondamentale 1 (ELN1)", 2, "4h30"), ("Électrotechnique fondamentale 1 (ETH1)", 2, "4h30"), ("Probabilités et statistiques", 2, "3h00"), ("Programmation Python", 2, "2h15"), ("EAGE", 1, "1h30"), ("Énergie et environnement", 1, "1h30")],
"l2_s4": [("Résistance des matériaux (RDM)", 3, "3h00"), ("Hydraulique et pneumatique", 2, "4h30"), ("Mesures électriques", 2, "4h30"), ("Logique combinatoire", 2, "4h30"), ("Méthodes numériques", 2, "3h00"), ("Dessin technique", 2, "3h00"), ("Sécurité électrique", 1, "3h00")],
"l3_s5": [("Éléments de machines (EDM)", 3, "4h30"), ("Électronique fondamentale 2 (ELN2)", 3, "4h30"), ("Électrotechnique fondamentale 2 (ETH2)", 3, "4h30"), ("Organisation de la maintenance (OMM)", 2, "3h00"), ("GMAO", 2, "3h00"), ("Métrologie et DAO", 2, "TP Oued Aissi"), ("Capteurs", 1, "1h30"), ("Transferts thermiques", 1, "1h30"), ("EDD", 1, "1h30")],
"l3_s6": [("Automates Programmables (API)", 3, "4h30"), ("Diagnostic et fiabilité", 3, "3h00"), ("Commandes des machines", 2, "4h30"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Maintenance Industrielle (FGC)\n• Master Mécatronique (FGC)",
"stages_tizi": "• Usine Mahindra / SAIDA (Oued Aissi)\n• ENIEM (Oued Aissi)\n• Electro-Industries (Azazga)",
"clubs_ummto": "• Mecavision UMMTO & GeekTronic Club",
"logiciels": "SolidWorks, TIA Portal, MATLAB/Simulink, Python, AutoCAD",
},
"Électrotechnique": {
"faculte": "FGEI", "seuil": 9.40, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Électrique",
"modules_piliers": ["Électrotechnique et machines électriques", "Production et réseaux électriques"],
"logiciels_list": ["MATLAB / Simulink", "PVsyst / ETAP", "AutoCAD"],
"stages_faits_compatibles": ["Électricité bâtiment / installation panneaux solaires / froid & climatisation"],
"stages_compatibles": ["Électricité industrielle & haute tension", "Électricité bâtiment & installations solaires photovoltaïques"],
"domaines": ["Électricité, réseaux haute tension et énergies renouvelables"],
"hobbies": ["⚡ Installations électriques, panneaux solaires & domotique"],
"env": ["En usine / Site industriel (Production, maintenance, automatisation)", "Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)"],
"l2_s3": [("Électrotechnique fondamentale 1", 3, "4h30"), ("Électronique fondamentale 1", 2, "4h30"), ("Ondes et vibrations", 2, "4h30"), ("Mathématiques 3", 3, "3h00"), ("Informatique 3", 2, "3h00")],
"l2_s4": [("Électrotechnique fondamentale 2", 3, "4h30"), ("Électronique de puissance 1", 3, "4h30"), ("Mesures électriques", 2, "4h30"), ("Champs électromagnétiques", 2, "3h00")],
"l3_s5": [("Machines électriques", 3, "4h30"), ("Production et transport d'énergie", 3, "3h00"), ("Électronique de puissance 2", 2, "4h30")],
"l3_s6": [("Réseaux électriques et protection", 3, "4h30"), ("Installations photovoltaïques", 3, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Énergies Renouvelables en Électrotechnique (FGEI)\n• Master Réseaux Électriques (FGEI)",
"stages_tizi": "• Sonelgaz Tizi-Ouzou\n• Electro-Industries (Azazga)",
"clubs_ummto": "• GeekTronic Club & AFE",
"logiciels": "MATLAB/Simulink, PVsyst, AutoCAD, ETAP",
},
"Génie Mécanique — Construction Mécanique": {
"faculte": "FGC", "seuil": 8.20, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Halls E & C) • Ateliers Oued Aissi",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Mécanique",
"modules_piliers": ["Résistance des matériaux (RDM)", "Conception et fabrication assistées par ordinateur (CAO / CFAO)"],
"logiciels_list": ["SolidWorks / CATIA", "ANSYS (Mechanical / Fluent)", "AutoCAD"],
"stages_faits_compatibles": ["Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)", "Usine de production / gestion de stock / contrôle qualité"],
"stages_compatibles": ["Conception mécanique (CAO/SolidWorks) & fabrication mécanique", "Maintenance mécanique, moteurs thermiques & assemblage automobile"],
"domaines": ["Machines, moteurs, thermique et énergie"],
"hobbies": ["🎨 Dessin, architecture, maquettes & design 3D", "🔧 Bricolage, réparation d'appareils, mécanique auto/moto"],
"env": ["Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)", "En usine / Site industriel (Production, maintenance, automatisation)"],
"l2_s3": [("Résistance des matériaux 1", 3, "3h00"), ("Mécanique rationnelle", 3, "3h00"), ("Mathématiques 3", 3, "3h00"), ("Dessin industriel & CAO", 2, "3h00")],
"l2_s4": [("Résistance des matériaux (RDM)", 3, "4h30"), ("Méthodes numériques", 3, "4h30"), ("Mathématiques 4", 3, "3h00"), ("Thermodynamique 2", 2, "3h00"), ("Fabrication mécanique", 2, "3h00"), ("Science des matériaux", 1, "1h30"), ("Électricité industrielle", 1, "1h30"), ("DAO", 1, "1h30"), ("TEC", 1, "1h30")],
"l3_s5": [("Construction mécanique 1", 3, "4h30"), ("Vibrations mécaniques", 3, "3h00"), ("Milieux continus", 2, "3h00"), ("CFAO", 2, "3h00")],
"l3_s6": [("Construction mécanique (CM)", 3, "4h30"), ("Transferts thermiques", 3, "4h30"), ("Dynamique des structures", 2, "3h00"), ("Moteurs à combustion interne", 2, "3h00"), ("Théorie des mécanismes", 2, "3h00"), ("PFC", 4, "3h00"), ("SHP", 1, "1h30"), ("Matériaux non métalliques", 1, "1h30"), ("EME", 1, "1h30")],
"masters": "• Master Construction Mécanique (CM) (FGC)\n• Master Fabrication Mécanique et Productique (FMP) (FGC)",
"stages_tizi": "• Usine Mahindra / SAIDA (Oued Aissi)\n• ENIEM (Oued Aissi)\n• Electro-Industries (Azazga)",
"clubs_ummto": "• Mecavision UMMTO & AFE",
"logiciels": "SolidWorks, CATIA, ANSYS Mechanical, AutoCAD",
},
"Génie Mécanique — Énergétique": {
"faculte": "FGC", "seuil": 8.01, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Halls E & C)",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Mécanique",
"modules_piliers": ["Thermodynamique et transferts thermiques", "Mécanique des fluides et hydraulique"],
"logiciels_list": ["ANSYS (Mechanical / Fluent)", "SolidWorks / CATIA", "MATLAB / Simulink"],
"stages_faits_compatibles": ["Atelier mécanique / maintenance auto / soudure / CAO (SolidWorks)", "Électricité bâtiment / installation panneaux solaires / froid & climatisation"],
"stages_compatibles": ["Maintenance mécanique, moteurs thermiques & assemblage automobile", "Électricité bâtiment & installations solaires photovoltaïques"],
"domaines": ["Machines, moteurs, thermique et énergie"],
"hobbies": ["🔧 Bricolage, réparation d'appareils, mécanique auto/moto", "⚡ Installations électriques, panneaux solaires & domotique"],
"env": ["Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)", "En usine / Site industriel (Production, maintenance, automatisation)"],
"l2_s3": [("Thermodynamique 1", 3, "4h30"), ("Mécanique des fluides 1", 3, "4h30"), ("Mathématiques 3", 3, "3h00"), ("RDM 1", 2, "3h00")],
"l2_s4": [("RDM", 3, "4h30"), ("Méthodes numériques", 3, "4h30"), ("Mathématiques 4", 3, "3h00"), ("Thermodynamique 2", 2, "3h00"), ("Fabrication mécanique", 2, "3h00"), ("Science des matériaux", 1, "1h30"), ("Électricité industrielle", 1, "1h30"), ("DAO", 1, "1h30"), ("TEC", 1, "1h30")],
"l3_s5": [("Turbomachines 1", 3, "4h30"), ("Transferts thermiques 1", 3, "4h30"), ("Dynamique des gaz", 2, "3h00"), ("Combustion", 2, "3h00")],
"l3_s6": [("Machines frigorifiques (MFPC)", 3, "4h30"), ("Turbomachines 2", 3, "4h30"), ("Moteurs MCI", 3, "4h30"), ("Transferts thermiques 2", 2, "3h00"), ("Régulation et automatisme", 2, "3h00"), ("PFC", 4, "3h00"), ("Énergies renouvelables", 1, "1h30"), ("Cryogénie", 1, "1h30"), ("EME", 1, "1h30")],
"masters": "• Master Énergétique (EN) (FGC)\n• Master Énergies Renouvelables en Mécanique (ERM) (FGC)",
"stages_tizi": "• ENIEM (Oued Aissi)\n• Usine Mahindra / SAIDA (Oued Aissi)",
"clubs_ummto": "• Mecavision UMMTO & Éco-Action",
"logiciels": "ANSYS Fluent, SolidWorks, MATLAB",
},
"Travaux Publics": ((1.3, 1.5, 0.7, 0.9), [("travaux", 25), ("publics", 25), ("route", 22), ("pont", 22), ("infrastructure", 20), ("civil", 18), ("fgc", 14)], [("physique", 15), ("math", 14)], [("autocad", 18), ("covadis", 22), ("piste", 22), ("robot structural", 18), ("sig", 16)], [("cosider", 22), ("travaux", 22), ("route", 20), ("chantier", 20), ("tp", 18)], [("construct", 15), ("dessin", 15), ("terrain", 15)], [("chantier", 16), ("terrain", 16)], "tamda"),
            "Travaux Publics": ((1.3, 1.5, 0.7, 0.9), [("travaux", 25), ("publics", 25), ("route", 22), ("pont", 22), ("infrastructure", 20), ("civil", 18), ("fgc", 14)], [("physique", 15), ("math", 14)], [("autocad", 18), ("covadis", 22), ("piste", 22), ("robot structural", 18), ("sig", 16)], [("cosider", 22), ("travaux", 22), ("route", 20), ("chantier", 20), ("tp", 18)], [("construct", 15), ("dessin", 15), ("terrain", 15)], [("chantier", 16), ("terrain", 16)], "tamda"),
            "Génie Civil": {
"faculte": "FGC", "seuil": 7.69, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Hasnaoua 2)",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Civil",
"modules_piliers": ["Résistance des matériaux (RDM)", "Béton armé et géotechnique"],
"logiciels_list": ["AutoCAD", "Robot Structural Analysis / ETABS", "Plaxis"],
"stages_faits_compatibles": ["Chantier BTP / maçonnerie / topographie / dessin AutoCAD"],
"stages_compatibles": ["Suivi de chantier BTP, génie civil & topographie"],
"domaines": ["Bâtiment, ponts, routes et travaux publics"],
"hobbies": ["🎨 Dessin, architecture, maquettes & design 3D"],
"env": ["Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)", "Sur ordinateur / Bureau d'études (Conception 3D, simulation, programmation)"],
"l2_s3": [("RDM 1", 3, "3h00"), ("Topographie", 3, "4h30"), ("Matériaux de construction", 2, "3h00"), ("Dessin d'architecture", 2, "3h00"), ("Mathématiques 3", 3, "3h00")],
"l2_s4": [("RDM 2", 3, "3h00"), ("Milieux continus", 3, "3h00"), ("Mécanique des fluides", 2, "3h00"), ("Géologie", 2, "3h00"), ("Méthodes numériques", 2, "3h00")],
"l3_s5": [("Béton armé 1", 3, "4h30"), ("Mécanique des sols", 3, "4h30"), ("Calcul des structures", 3, "3h00"), ("Construction métallique", 2, "3h00")],
"l3_s6": [("Béton armé 2", 3, "3h00"), ("Fondations et soutènements", 3, "3h00"), ("Organisation de chantiers", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Structures (FGC)\n• Master Géotechnique (FGC)",
"stages_tizi": "• LTPC Tizi-Ouzou\n• CTC Tizi-Ouzou\n• OPGI / DEP Tizi-Ouzou",
"clubs_ummto": "• Clubs Génie Civil & Architecture (FGC)",
"logiciels": "AutoCAD, Robot Structural Analysis, ETABS, Plaxis",
},
"Génie Mécanique — Génie des Matériaux": {
"faculte": "FGC", "seuil": 7.14, "campus": "Bastos",
"campus_detail": "📍 Campus Bastos (Halls E & C)",
"matieres": ("Chimie", "Physique"), "bac_favori": "Sciences Expérimentales",
"modules_piliers": ["Science des matériaux et métallurgie", "Polymères et matériaux composites"],
"logiciels_list": ["ImageJ / OriginPro", "MATLAB / Simulink", "SolidWorks / CATIA"],
"stages_faits_compatibles": ["Métallurgie / plasturgie / laboratoire d'essais matériaux", "Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire"],
"stages_compatibles": ["Essais de matériaux, métallurgie & plasturgie", "Laboratoire de génie chimique, pharmacie & contrôle qualité industriel"],
"domaines": ["Métallurgie, polymères et science des matériaux"],
"hobbies": ["🔬 Expériences scientifiques, biologie, santé & chimie"],
"env": ["En laboratoire / Centre de recherche (Analyses, essais, R&D)"],
"l2_s3": [("Cristallographie", 3, "3h00"), ("Chimie du solide", 3, "3h00"), ("RDM 1", 2, "3h00"), ("Mathématiques 3", 3, "3h00")],
"l2_s4": [("RDM", 3, "4h30"), ("Méthodes numériques", 3, "4h30"), ("Mathématiques 4", 3, "3h00"), ("Thermodynamique 2", 2, "3h00"), ("Fabrication mécanique", 2, "3h00"), ("SDM", 1, "1h30"), ("Électricité industrielle", 1, "1h30"), ("DAO", 1, "1h30"), ("TEC", 1, "1h30")],
"l3_s5": [("Traitements thermiques", 3, "4h30"), ("Caractérisation physico-chimique", 3, "4h30"), ("Endommagement et rupture", 2, "3h00")],
"l3_s6": [("Matériaux composites", 3, "4h30"), ("Polymères et composites", 3, "4h30"), ("Dégradation et protection", 2, "3h00"), ("Rhéologie", 2, "3h00"), ("PFC", 4, "3h00"), ("Corrosion", 1, "1h30"), ("Biomatériaux", 1, "1h30"), ("Bois et Mousses", 1, "1h30"), ("IME", 1, "1h30"), ("EME", 1, "1h30")],
"masters": "• Master Génie des Matériaux (GDM) (FGC)",
"stages_tizi": "• Plasturgie et câblerie (Oued Aissi)\n• LTPC Tizi-Ouzou",
"clubs_ummto": "• Club Scientifique de Génie Mécanique (FGC)",
"logiciels": "OriginPro, MATLAB, ImageJ, SolidWorks",
},
"Hydraulique": {
"faculte": "FGC", "seuil": 6.99, "campus": "Tamda",
"campus_detail": "📍 Pôle Universitaire de Tamda",
"matieres": ("Physique", "Chimie"), "bac_favori": "Sciences Expérimentales",
"modules_piliers": ["Mécanique des fluides et hydraulique", "Alimentation en Eau Potable (AEP) et barrages"],
"logiciels_list": ["EPANET / HEC-RAS", "AutoCAD", "Covadis / Piste"],
"stages_faits_compatibles": ["Station de pompage / plomberie industrielle / hydraulique", "Laboratoire de chimie / analyse de l'eau / pharmacie / agroalimentaire"],
"stages_compatibles": ["Traitement des eaux, stations d'épuration & ouvrages hydrauliques", "Laboratoire de génie chimique, pharmacie & contrôle qualité industriel"],
"domaines": ["Eau, barrages et hydraulique urbaine"],
"hobbies": ["🌍 Nature, environnement, eau & grands ouvrages", "🔬 Expériences scientifiques, biologie, santé & chimie"],
"env": ["Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)", "En laboratoire / Centre de recherche (Analyses, essais, R&D)"],
"l2_s3": [("Mécanique des fluides 1", 3, "4h30"), ("Hydrologie générale", 3, "3h00"), ("Chimie des eaux", 2, "3h00"), ("Topographie", 2, "3h00")],
"l2_s4": [("Hydraulique à surface libre", 3, "4h30"), ("RDM", 2, "3h00"), ("Hydrogéologie", 2, "3h00"), ("Méthodes numériques", 2, "3h00")],
"l3_s5": [("Alimentation en Eau Potable (AEP)", 3, "4h30"), ("Assainissement urbain", 3, "3h00"), ("Ouvrages hydrauliques", 3, "3h00")],
"l3_s6": [("Traitement et épuration des eaux", 3, "4h30"), ("Stations de pompage", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Hydraulique Urbaine (FGC)\n• Master Ressources en Eau et Environnement",
"stages_tizi": "• Barrage de Taksebt\n• ADE & ONA Tizi-Ouzou",
"clubs_ummto": "• Éco-Action / Éco Club UMMTO",
"logiciels": "EPANET, AutoCAD, Covadis, HEC-RAS",
},
"Travaux Publics": {
"faculte": "FGC", "seuil": None, "campus": "Tamda",
"campus_detail": "📍 Pôle Universitaire de Tamda",
"matieres": ("Physique", "Maths"), "bac_favori": "Technique Mathématique — Génie Civil",
"modules_piliers": ["Topographie, tracés routiers et ouvrages d'art", "Béton armé et géotechnique", "Résistance des matériaux (RDM)"],
"logiciels_list": ["AutoCAD", "Covadis / Piste", "Robot Structural Analysis / ETABS", "Plaxis"],
"stages_faits_compatibles": ["Chantier BTP / maçonnerie / topographie / dessin AutoCAD"],
"stages_compatibles": ["Suivi de chantier BTP, génie civil & topographie"],
"domaines": ["Bâtiment, ponts, routes et travaux publics"],
"hobbies": ["🎨 Dessin, architecture, maquettes & design 3D", "🌍 Nature, environnement, eau & grands ouvrages"],
"env": ["Sur le terrain / Chantier (Suivi de travaux, installations électriques/solaires, barrages)"],
"l2_s3": [("Topographie appliquée", 3, "4h30"), ("RDM", 3, "3h00"), ("Géologie", 2, "3h00"), ("Mathématiques 3", 3, "3h00")],
"l2_s4": [("Mécanique des sols", 3, "4h30"), ("Matériaux routiers", 2, "3h00"), ("Dessin d'ouvrages d'art", 2, "3h00"), ("Hydraulique générale", 2, "3h00")],
"l3_s5": [("Tracés routiers et chaussées", 3, "4h30"), ("Ouvrages d'art (Ponts)", 3, "3h00"), ("Béton armé", 3, "3h00")],
"l3_s6": [("Géotechnique routière", 3, "3h00"), ("Voies ferrées", 2, "3h00"), ("Projet de fin de cycle", 4, "Encadré")],
"masters": "• Master Voies et Ouvrages d'Art (FGC)\n• Master Géotechnique",
"stages_tizi": "• Direction des Travaux Publics (DTP) Tizi-Ouzou\n• LTPC Tizi-Ouzou",
"clubs_ummto": "• Clubs Génie Civil & TP (FGC)",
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
if "cat_spec" not in st.session_state:
    st.session_state.cat_spec = None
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
if st.session_state.mode == "catalogue":
    if st.session_state.get("cat_spec") is None:
        if st.button("🏠 Accueil"):
            reset_app()
            st.rerun()
        st.header("📚 Spécialités L2 ST - UMMTO")
        st.caption("📊 Promotion L1 ST : ~2 000 à 2 100 inscrits • ~1 600 à 1 700 admis vers les 12 spécialités L2.")
        st.subheader("🏗️ Faculté de Génie de la Construction (FGC)")
        for spec, d in SPECIALITES_UMMTO.items():
            if d["faculte"] == "FGC":
                seuil_txt = f"Seuil estimé : {d['seuil']:.2f}/20" if d["seuil"] else "Sans condition"
                if st.button(f"🔹 {spec} - ({seuil_txt})", key=f"cat_{spec}", use_container_width=True):
                    st.session_state.cat_spec = spec
                    st.session_state.cat_rubrique = None
                    st.session_state.cat_sem = None
                    st.rerun()
        st.subheader("⚡ Faculté du Génie Électrique et d'Informatique (FGEI)")
        for spec, d in SPECIALITES_UMMTO.items():
            if d["faculte"] == "FGEI":
                seuil_txt = f"Seuil estimé : {d['seuil']:.2f}/20" if d["seuil"] else "Sans condition"
                if st.button(f"🔸 {spec} - ({seuil_txt})", key=f"cat_{spec}", use_container_width=True):
                    st.session_state.cat_spec = spec
                    st.session_state.cat_rubrique = None
                    st.session_state.cat_sem = None
                    st.rerun()
    else:
        spec = st.session_state.get("cat_spec")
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
        if st.session_state.cat_rubrique == "L2":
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
elif st.session_state.mode == "test":
    step = st.session_state.step
    ans = st.session_state.answers
    is_new_bac = (ans.get("niveau") == "Nouveau Bachelier (Entrée en L1 ST)")
    TOTAL_STEPS = 12
    if step <= TOTAL_STEPS:
        st.progress(step / TOTAL_STEPS)
        st.caption(f"Étape {step} / {TOTAL_STEPS}")
        if step == 1:
            st.subheader("1. Quel est votre niveau actuel ?")
            opts = ["-- Choisissez une option --", "Nouveau Bachelier (Entrée en L1 ST)", "Étudiant en 1ère année (L1 ST)"]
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
                            st.error("⚠️ Champ obligatoire : Veuillez sélectionner votre niveau.")
                        else:
                            ans["niveau"] = choix
                            st.session_state.step = 2
                            st.rerun()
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
                                        st.error("⚠️ Champ obligatoire : Veuillez sélectionner votre spécialité du Bac.")
                                    else:
                                        ans["bac"] = choix
                                        if is_new_bac:
                                            ans["s1_etat"] = "Pas encore passé"
                                            ans["s2_etat"] = "Pas encore passé"
                                            st.session_state.step = 4
                                        else:
                                            st.session_state.step = 3
                                            st.rerun()
        elif step == 3:
            st.header("3. Vos notes et moyenne générale de L1 ST")
            s_opts = [
                "-- Choisissez --",
                "Je connais ma moyenne du semestre (4 notes clés)",
                "Je ne connais pas ma moyenne (saisir tous les modules)",
                "Pas encore passé"
            ]
            c_s1, c_s2 = st.columns(2)

            with c_s1:
                s1_ok = ans.get("s1_etat") in s_opts[1:]
                b1_bg, b1_fg, b1_txt = ("#dcfce7", "#166534", "✅ Rempli") if s1_ok else ("#f3e8ff", "#6b21a8", "🟣 À remplir")
                st.markdown(f'<div style="font-size:1.3rem;font-weight:700;margin:8px 0;">📅 Semestre 1 <span style="background:{b1_bg};color:{b1_fg};font-size:0.8rem;padding:3px 10px;border-radius:999px;font-weight:600;vertical-align:middle;margin-left:6px;">{b1_txt}</span></div>', unsafe_allow_html=True)
                idx1 = s_opts.index(ans["s1_etat"]) if ans.get("s1_etat") in s_opts else 0
                s1_choix = st.selectbox("Option Semestre 1 :", s_opts, index=idx1, key="sel_s1")
                ans["s1_etat"] = s1_choix

                if s1_choix == s_opts[1]:
                    ans["mg1"] = st.number_input("Moyenne générale S1 (/20) :", 0.0, 20.0, float(ans.get("mg1", 10.0)), 0.01, key="mg1_in")
                    ans["m1"] = st.slider("Mathématiques 1 (Coeff 3)", 0.0, 20.0, float(ans.get("m1", 10.0)), 0.25, key="m1_sl")
                    ans["p1"] = st.slider("Physique 1 (Coeff 3)", 0.0, 20.0, float(ans.get("p1", 10.0)), 0.25, key="p1_sl")
                    ans["c1"] = st.slider("Chimie 1 (Coeff 3)", 0.0, 20.0, float(ans.get("c1", 10.0)), 0.25, key="c1_sl")
                    ans["i1"] = st.slider("Informatique 1 (Coeff 2)", 0.0, 20.0, float(ans.get("i1", 10.0)), 0.25, key="i1_sl")

                elif s1_choix == s_opts[2]:
                    ans["m1"] = st.number_input("Mathématiques 1 [Coeff 3]", 0.0, 20.0, float(ans.get("m1", 10.0)), 0.25, key="m1_num")
                    ans["p1"] = st.number_input("Physique 1 [Coeff 3]", 0.0, 20.0, float(ans.get("p1", 10.0)), 0.25, key="p1_num")
                    ans["c1"] = st.number_input("Chimie 1 [Coeff 3]", 0.0, 20.0, float(ans.get("c1", 10.0)), 0.25, key="c1_num")
                    ans["i1"] = st.number_input("Informatique 1 [Coeff 2]", 0.0, 20.0, float(ans.get("i1", 10.0)), 0.25, key="i1_num")
                    ans["meth1"] = st.number_input("Méthodologie + Français 1 [Coeff 2]", 0.0, 20.0, float(ans.get("meth1", 10.0)), 0.25, key="meth1_num")
                    ans["mst1"] = st.number_input("Métier 1 + Éthique [Coeff 1]", 0.0, 20.0, float(ans.get("mst1", 10.0)), 0.25, key="mst1_num")
                    mg1_calc = (ans["m1"]*3 + ans["p1"]*3 + ans["c1"]*3 + ans["i1"]*2 + ans["meth1"]*2 + ans["mst1"]*1) / 14.0
                    ans["mg1"] = mg1_calc
                    st.success(f"📊 Moyenne S1 calculée : {mg1_calc:.2f} / 20")

                elif s1_choix == s_opts[3]:
                    ans.pop("mg1", None)

            with c_s2:
                s2_ok = ans.get("s2_etat") in s_opts[1:]
                b2_bg, b2_fg, b2_txt = ("#dcfce7", "#166534", "✅ Rempli") if s2_ok else ("#f3e8ff", "#6b21a8", "🟣 À remplir")
                st.markdown(f'<div style="font-size:1.3rem;font-weight:700;margin:8px 0;">📅 Semestre 2 <span style="background:{b2_bg};color:{b2_fg};font-size:0.8rem;padding:3px 10px;border-radius:999px;font-weight:600;vertical-align:middle;margin-left:6px;">{b2_txt}</span></div>', unsafe_allow_html=True)
                idx2 = s_opts.index(ans["s2_etat"]) if ans.get("s2_etat") in s_opts else 0
                s2_choix = st.selectbox("Option Semestre 2 :", s_opts, index=idx2, key="sel_s2")
                ans["s2_etat"] = s2_choix

                if s2_choix == s_opts[1]:
                    ans["mg2"] = st.number_input("Moyenne générale S2 (/20) :", 0.0, 20.0, float(ans.get("mg2", 10.0)), 0.01, key="mg2_in")
                    ans["m2"] = st.slider("Mathématiques 2 (Coeff 3)", 0.0, 20.0, float(ans.get("m2", 10.0)), 0.25, key="m2_sl")
                    ans["p2"] = st.slider("Physique 2 (Coeff 3)", 0.0, 20.0, float(ans.get("p2", 10.0)), 0.25, key="p2_sl")
                    ans["c2"] = st.slider("Thermodynamique / Chimie 2 (Coeff 3)", 0.0, 20.0, float(ans.get("c2", 10.0)), 0.25, key="c2_sl")
                    ans["i2"] = st.slider("Informatique 2 (Coeff 2)", 0.0, 20.0, float(ans.get("i2", 10.0)), 0.25, key="i2_sl")

                elif s2_choix == s_opts[2]:
                    ans["m2"] = st.number_input("Mathématiques 2 [Coeff 3]", 0.0, 20.0, float(ans.get("m2", 10.0)), 0.25, key="m2_num")
                    ans["p2"] = st.number_input("Physique 2 [Coeff 3]", 0.0, 20.0, float(ans.get("p2", 10.0)), 0.25, key="p2_num")
                    ans["c2"] = st.number_input("Thermodynamique / Chimie 2 [Coeff 3]", 0.0, 20.0, float(ans.get("c2", 10.0)), 0.25, key="c2_num")
                    ans["i2"] = st.number_input("Informatique 2 [Coeff 2]", 0.0, 20.0, float(ans.get("i2", 10.0)), 0.25, key="i2_num")
                    ans["meth2"] = st.number_input("Méthodologie + Français 2 [Coeff 2]", 0.0, 20.0, float(ans.get("meth2", 10.0)), 0.25, key="meth2_num")
                    ans["mst2"] = st.number_input("Métier 2 [Coeff 1]", 0.0, 20.0, float(ans.get("mst2", 10.0)), 0.25, key="mst2_num")
                    mg2_calc = (ans["m2"]*3 + ans["p2"]*3 + ans["c2"]*3 + ans["i2"]*2 + ans["meth2"]*2 + ans["mst2"]*1) / 14.0
                    ans["mg2"] = mg2_calc
                    st.success(f"📊 Moyenne S2 calculée : {mg2_calc:.2f} / 20")

                elif s2_choix == s_opts[3]:
                    ans.pop("mg2", None)

            st.write("")
            col_p, col_s = st.columns(2)
            with col_p:
                if st.button("⬅️ Précédent", use_container_width=True, key="prev_3"):
                    st.session_state.step = 2
                    st.rerun()
            with col_s:
                if st.button("Suivant ➡️", use_container_width=True, key="next_3"):
                    st.session_state.step = 4
                    st.rerun()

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
                                                                                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner une option.")
                                                                                else:
                                                                                    ans["stage_fait"] = choix
                                                                                    st.session_state.step = 5
                                                                                    st.rerun()
        elif step == 5:
                                                                                st.subheader("5. Quel type de stage technique aimeriez-vous effectuer durant vos études ?")
                                                                                with st.expander("🏢 Guide des Stages à Tizi-Ouzou (Entreprises disponibles)"):
                                                                                    st.markdown("""
                                                                                    * Usine Mahindra / SAIDA (Oued Aissi) : Assemblage automobile, maintenance mécanique.
                                                                                    * ENIEM (Oued Aissi) : Froid et climatisation, maintenance électromécanique.
                                                                                    * Electro-Industries (Azazga) : Transformateurs, moteurs électriques, usinage.
                                                                                    * Sonelgaz (Tizi-Ouzou) : Réseaux électriques haute/moyenne tension.
                                                                                    * Novo Nordisk (Oued Aissi) : Industrie pharmaceutique, instrumentation.
                                                                                    * Algérie Télécom / Mobilis / Djezzy (Tizi-Ouzou) : Fibre optique, réseaux mobiles.
                                                                                    * CHU Nedir Mohamed (Tizi-Ouzou) : Maintenance biomédicale et imagerie.
                                                                                    * Barrage de Taksebt / ADE / ONA : Hydraulique urbaine, stations d'épuration.
                                                                                    * LTPC / CTC / OPGI (Tizi-Ouzou) : Géotechnique, essais béton, chantiers BTP.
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
                                                                                    st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir', unsafe_allow_html=True)
                                                                                    choix = st.multiselect("Sélectionnez le(s) stage(s) :", stages_opts, default=val)
                                                                                    col_p, col_s = st.columns(2)
                                                                                    with col_p:
                                                                                        if st.button("⬅️ Précédent", use_container_width=True):
                                                                                            st.session_state.step = 4
                                                                                            st.rerun()
                                                                                        with col_s:
                                                                                            if st.button("Suivant ➡️", use_container_width=True):
                                                                                                if len(choix) == 0:
                                                                                                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins un stage.")
                                                                                                else:
                                                                                                    ans["stages_souhaites"] = choix
                                                                                                    st.session_state.step = 6
                                                                                                    st.rerun()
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
                                                                                                                st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins un domaine.")
                                                                                                            else:
                                                                                                                ans["domaines"] = choix
                                                                                                                st.session_state.step = 7
                                                                                                                st.rerun()
        elif step == 7:
                                                                                                            st.subheader("7. Quels sont les modules que vous préférez étudier ?")
                                                                                                            val = ans.get("modules_prefs", [])
                                                                                                            st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir (1 à 4 modules)', unsafe_allow_html=True)
                                                                                                            choix = st.multiselect("Sélectionnez vos modules préférés (1 à 4) :", MODULES_PILIERS_OPTS, default=val, max_selections=4)
                                                                                                            col_p, col_s = st.columns(2)
                                                                                                            with col_p:
                                                                                                                if st.button("⬅️ Précédent", use_container_width=True):
                                                                                                                    st.session_state.step = 6
                                                                                                                    st.rerun()
                                                                                                                with col_s:
                                                                                                                    if st.button("Suivant ➡️", use_container_width=True):
                                                                                                                        if len(choix) == 0:
                                                                                                                            st.error("⚠️ Champ obligatoire : Veuillez sélectionner entre 1 et 4 modules.")
                                                                                                                        else:
                                                                                                                            ans["modules_prefs"] = choix
                                                                                                                            st.session_state.step = 8
                                                                                                                            st.rerun()
        elif step == 8:
                                                                                                                        st.subheader("8. Quels logiciels préférez-vous utiliser (ou apprendre) ?")
                                                                                                                        val = ans.get("logiciels_prefs", [])
                                                                                                                        st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir (1 à 4 logiciels)', unsafe_allow_html=True)
                                                                                                                        choix = st.multiselect("Sélectionnez vos logiciels préférés (1 à 4) :", LOGICIELS_OPTS, default=val, max_selections=4)
                                                                                                                        col_p, col_s = st.columns(2)
                                                                                                                        with col_p:
                                                                                                                            if st.button("⬅️ Précédent", use_container_width=True):
                                                                                                                                st.session_state.step = 7
                                                                                                                                st.rerun()
                                                                                                                            with col_s:
                                                                                                                                if st.button("Suivant ➡️", use_container_width=True):
                                                                                                                                    if len(choix) == 0:
                                                                                                                                        st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins une option.")
                                                                                                                                    else:
                                                                                                                                        ans["logiciels_prefs"] = choix
                                                                                                                                        st.session_state.step = 9
                                                                                                                                        st.rerun()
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
                                                                                                                                    ans["club_interet"] = st.checkbox("🏛️ Je souhaite rejoindre un club scientifique à l'UMMTO", value=ans.get("club_interet", True))
                                                                                                                                    col_p, col_s = st.columns(2)
                                                                                                                                    with col_p:
                                                                                                                                        if st.button("⬅️ Précédent", use_container_width=True):
                                                                                                                                            st.session_state.step = 8
                                                                                                                                            st.rerun()
                                                                                                                                        with col_s:
                                                                                                                                            if st.button("Suivant ➡️", use_container_width=True):
                                                                                                                                                if len(choix) == 0:
                                                                                                                                                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins un hobby.")
                                                                                                                                                else:
                                                                                                                                                    ans["hobbies"] = choix
                                                                                                                                                    st.session_state.step = 10
                                                                                                                                                    st.rerun()
        elif step == 10:
            st.header("10. Logement & Résidence universitaire")
            res_opts = [
                "-- Choisissez --",
                "Oui (Je loge en résidence universitaire UMMTO)",
                "Non (J'habite chez moi / en famille / location)"
            ]
            res_ok = (ans.get("est_resident") == res_opts[1] and bool(ans.get("residence_ummto"))) or (ans.get("est_resident") == res_opts[2] and bool(ans.get("commune_res")))
            b_bg, b_fg, b_txt = ("#dcfce7", "#166534", "✅ Rempli") if res_ok else ("#f3e8ff", "#6b21a8", "🟣 À remplir")
            st.markdown(f'<span style="background:{b_bg};color:{b_fg};font-size:0.85rem;padding:4px 12px;border-radius:999px;font-weight:600;">{b_txt}</span>', unsafe_allow_html=True)

            idx_r = res_opts.index(ans["est_resident"]) if ans.get("est_resident") in res_opts else 0
            res_choix = st.selectbox("Êtes-vous en résidence universitaire ?", res_opts, index=idx_r, key="sel_res")
            ans["est_resident"] = res_choix

            if res_choix == res_opts[1]:
                cites = ["-- Choisissez votre cité --", "Hasnaoua (Garçons / Filles)", "Oued Aïssi (Garçons / Filles)", "Bastos / Tamda (Filles / Garçons)", "Rehahlia / Boukhalfa", "Autre cité universitaire Tizi Ouzou"]
                idx_c = cites.index(ans["residence_ummto"]) if ans.get("residence_ummto") in cites else 0
                c_val = st.selectbox("Dans quelle cité universitaire résidez-vous ?", cites, index=idx_c, key="sel_cite")
                ans["residence_ummto"] = "" if c_val.startswith("--") else c_val
            elif res_choix == res_opts[2]:
                communes = ["-- Choisissez votre commune / daïra --", "Tizi Ouzou Ville", "Draâ Ben Khedda / Tadmaït", "Azazga / Yakouren", "Larbaâ Nath Irathen / Aïn El Hammam", "Boghni / Draâ El Mizan", "Tigzirt / Ouaguenoun", "Autre commune (Wilaya de Tizi Ouzou)", "Hors Wilaya de Tizi Ouzou"]
                idx_cm = communes.index(ans["commune_res"]) if ans.get("commune_res") in communes else 0
                cm_val = st.selectbox("Où résidez-vous ?", communes, index=idx_cm, key="sel_com")
                ans["commune_res"] = "" if cm_val.startswith("--") else cm_val

            st.write("")
            col_p, col_s = st.columns(2)
            with col_p:
                if st.button("⬅️ Précédent", use_container_width=True, key="prev_10"):
                    st.session_state.step = 9
                    st.rerun()
            with col_s:
                if st.button("Suivant ➡️", use_container_width=True, key="next_10"):
                    st.session_state.step = 11
                    st.rerun()

        elif step == 11:
            st.header("11. Quel endroit préférez-vous pour étudier ?")
            lieu_opts = [
                "-- Choisissez --",
                "📍 Tamda (Nouveau pôle - Faculté du Génie de la Construction)",
                "📍 Bastos (Faculté de Génie Électrique et d'Informatique)",
                "📍 Hasnaoua (Campus central)",
                "🌐 Peu importe le campus"
            ]
            lieu_ok = ans.get("lieu_pref") in lieu_opts[1:]
            b_bg, b_fg, b_txt = ("#dcfce7", "#166534", "✅ Rempli") if lieu_ok else ("#f3e8ff", "#6b21a8", "🟣 À remplir")
            st.markdown(f'<span style="background:{b_bg};color:{b_fg};font-size:0.85rem;padding:4px 12px;border-radius:999px;font-weight:600;">{b_txt}</span>', unsafe_allow_html=True)

            idx_l = lieu_opts.index(ans["lieu_pref"]) if ans.get("lieu_pref") in lieu_opts else 0
            l_choix = st.selectbox("Campus préféré :", lieu_opts, index=idx_l, key="sel_lieu")
            ans["lieu_pref"] = l_choix

            st.write("")
            col_p, col_s = st.columns(2)
            with col_p:
                if st.button("⬅️ Précédent", use_container_width=True, key="prev_11"):
                    st.session_state.step = 10
                    st.rerun()
            with col_s:
                if st.button("Suivant ➡️", use_container_width=True, key="next_11"):
                    st.session_state.step = 12
                    st.rerun()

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
                                                                                                                                                                                                    choix = st.multiselect("Choisissez votre environnement préféré :", env_opts, default=val)
                                                                                                                                                                                                    col_p, col_s = st.columns(2)
                                                                                                                                                                                                    with col_p:
                                                                                                                                                                                                        if st.button("⬅️ Précédent", use_container_width=True):
                                                                                                                                                                                                            st.session_state.step = 11
                                                                                                                                                                                                            st.rerun()
                                                                                                                                                                                                        with col_s:
                                                                                                                                                                                                            if st.button("🚀 Voir mon classement des 12 spécialités", use_container_width=True):
                                                                                                                                                                                                                if len(choix) == 0:
                                                                                                                                                                                                                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner une option.")
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    ans["env"] = choix
                                                                                                                                                                                                                    st.session_state.step = 13
                                                                                                                                                                                                                    st.rerun()
    if step == 13:
        if st.button("🏠 Accueil", key="accueil_top"):
            reset_app()
            st.rerun()

        st.title("🏆 Votre Classement UMMTO (1 à 12)")

        mgs = [ans[k] for k, e in [("mg1", "s1_etat"), ("mg2", "s2_etat")] if ans.get(e) not in (None, "-- Choisissez --", "Pas encore passé") and k in ans]
        has_notes = len(mgs) > 0
        moy_gen = sum(mgs) / len(mgs) if has_notes else None

        def calc_mat(k1, k2):
            v = [ans[k] for k, e in [(k1, "s1_etat"), (k2, "s2_etat")] if ans.get(e) not in (None, "-- Choisissez --", "Pas encore passé") and k in ans]
            return sum(v) / len(v) if v else None

        m_moy, p_moy, c_moy, i_moy = calc_mat("m1", "m2"), calc_mat("p1", "p2"), calc_mat("c1", "c2"), calc_mat("i1", "i2")

        def as_str(val):
            return (" | ".join(str(x) for x in val) if isinstance(val, (list, tuple, set)) else str(val or "")).lower()

        dom_txt, mod_txt, log_txt = as_str(ans.get("domaines")), as_str(ans.get("modules_prefs")), as_str(ans.get("logiciels_prefs"))
        stg_txt, hob_txt, env_txt, lieu_txt = as_str(ans.get("stages_souhaites")), as_str(ans.get("hobbies")), as_str(ans.get("env")), as_str(ans.get("lieu_pref"))

        rules = {
            "Automatique": ((1.3, 1.3, 0.5, 1.5), [("automat", 25), ("robot", 24), ("fgei", 14), ("électr", 16), ("electr", 16)], [("informatique", 15), ("math", 13), ("physique", 12)], [("matlab", 18), ("python", 16), ("c++", 15), ("arduino", 18), ("plc", 18), ("labview", 16)], [("automat", 20), ("robot", 20), ("industr", 12), ("cevital", 10), ("sonelgaz", 10)], [("robot", 15), ("arduino", 15), ("programm", 14), ("code", 14)], [("industr", 12), ("laboratoire", 12)], "bastos"),
            "Électronique": ((1.3, 1.5, 0.5, 1.4), [("électron", 25), ("electron", 25), ("fgei", 14), ("électr", 18), ("electr", 18), ("embarqu", 18)], [("physique", 15), ("informatique", 13), ("math", 12)], [("arduino", 18), ("proteus", 18), ("matlab", 14), ("c++", 15), ("vhdl", 18), ("kicad", 18)], [("électron", 20), ("electron", 20), ("enie", 18), ("condor", 16), ("brandt", 16)], [("arduino", 15), ("électron", 15), ("electron", 15), ("circuit", 15), ("répar", 14)], [("laboratoire", 12), ("atelier", 12)], "bastos"),
            "Électrotechnique": ((1.2, 1.6, 0.6, 1.0), [("électrotechn", 25), ("electrotechn", 25), ("énergie", 18), ("energie", 18), ("électr", 22), ("electr", 22), ("fgei", 14)], [("physique", 15), ("math", 12)], [("matlab", 16), ("autocad", 15), ("etap", 18), ("caneco", 18), ("simulink", 16)], [("sonelgaz", 20), ("électr", 20), ("electr", 20), ("electro-industries", 20), ("azazga", 18)], [("électr", 15), ("electr", 15), ("énergie", 14), ("solaire", 15)], [("terrain", 12), ("chantier", 12), ("usine", 12)], "bastos"),
            "Télécommunications": ((1.5, 1.3, 0.4, 1.5), [("télécom", 25), ("telecom", 25), ("réseau", 20), ("reseau", 20), ("fgei", 14), ("électr", 12)], [("math", 15), ("informatique", 15), ("physique", 13)], [("matlab", 16), ("python", 16), ("cisco", 18), ("packet", 18), ("wireshark", 18), ("linux", 15)], [("mobilis", 20), ("djezzy", 20), ("ooredoo", 20), ("algérie télécom", 20), ("télécom", 18)], [("réseau", 15), ("informat", 14), ("programm", 13), ("internet", 14)], [("bureau", 12), ("laboratoire", 12)], "bastos"),
            "Génie Biomédical": ((1.1, 1.3, 1.3, 1.2), [("bioméd", 25), ("biomed", 25), ("santé", 22), ("sante", 22), ("médic", 22), ("fgei", 12)], [("chimie", 14), ("physique", 14), ("informatique", 12)], [("matlab", 15), ("python", 14), ("labview", 18), ("proteus", 15)], [("chu", 20), ("hôpital", 20), ("clinique", 18), ("bioméd", 20), ("santé", 18)], [("santé", 15), ("biolog", 15), ("médec", 15)], [("hôpital", 14), ("laboratoire", 12), ("clinique", 14)], "bastos"),
            "Travaux Publics": ((1.3, 1.5, 0.7, 0.9), [("travaux", 25), ("publics", 25), ("route", 22), ("pont", 22), ("infrastructure", 20), ("civil", 18), ("fgc", 14)], [("physique", 15), ("math", 14)], [("autocad", 18), ("covadis", 22), ("piste", 22), ("robot structural", 18), ("sig", 16)], [("cosider", 22), ("travaux", 22), ("route", 20), ("chantier", 20), ("tp", 18)], [("construct", 15), ("dessin", 15), ("terrain", 15)], [("chantier", 16), ("terrain", 16)], "tamda"),
            "Travaux Publics": ((1.3, 1.5, 0.7, 0.9), [("travaux", 25), ("publics", 25), ("route", 22), ("pont", 22), ("infrastructure", 20), ("civil", 18), ("fgc", 14)], [("physique", 15), ("math", 14)], [("autocad", 18), ("covadis", 22), ("piste", 22), ("robot structural", 18), ("sig", 16)], [("cosider", 22), ("travaux", 22), ("route", 20), ("chantier", 20), ("tp", 18)], [("construct", 15), ("dessin", 15), ("terrain", 15)], [("chantier", 16), ("terrain", 16)], "tamda"),
            "Génie Civil": ((1.3, 1.5, 0.7, 0.9), [("civil", 25), ("bâtiment", 22), ("construction", 20), ("travaux", 20), ("fgc", 14)], [("physique", 15), ("math", 14)], [("autocad", 18), ("revit", 18), ("robot structural", 18), ("sap2000", 18), ("archicad", 16)], [("cosider", 20), ("bâtiment", 20), ("travaux", 18), ("chantier", 20), ("génie civil", 20)], [("construct", 15), ("dessin", 15), ("architec", 15), ("maquette", 15)], [("chantier", 14), ("terrain", 12)], "tamda"),
            "Hydraulique": ((1.2, 1.4, 1.0, 0.9), [("hydraul", 25), ("eau", 22), ("barrage", 22), ("environnement", 16), ("fgc", 14)], [("physique", 15), ("math", 12), ("chimie", 12)], [("autocad", 16), ("epanet", 18), ("hec-ras", 18), ("sig", 18), ("qgis", 18)], [("ade", 20), ("ona", 20), ("barrage", 20), ("taksebt", 20), ("hydraul", 20)], [("nature", 14), ("environnement", 15), ("eau", 15)], [("terrain", 14), ("chantier", 12)], "tamda"),
            "Génie Mécanique — Construction Mécanique": ((1.2, 1.6, 0.7, 1.0), [("mécan", 22), ("mecan", 22), ("conception", 20), ("fabrication", 18), ("automobile", 18), ("fgc", 14)], [("physique", 15), ("math", 13)], [("solidworks", 18), ("catia", 18), ("autocad", 16), ("ansys", 16)], [("snvi", 20), ("mécan", 20), ("usinage", 18), ("automobile", 18)], [("mécan", 15), ("voiture", 15), ("auto", 15), ("bricol", 14), ("3d", 15)], [("atelier", 14), ("usine", 12), ("bureau", 12)], "tamda"),
            "Génie Mécanique — Énergétique": ((1.2, 1.5, 1.3, 0.9), [("énergét", 25), ("energet", 25), ("therm", 22), ("renouvelable", 20), ("mécan", 15), ("fgc", 14)], [("physique", 15), ("chimie", 15), ("thermodynamique", 16)], [("ansys", 18), ("fluent", 18), ("matlab", 15), ("solidworks", 14)], [("sonatrach", 20), ("sonelgaz", 16), ("climatisation", 18), ("therm", 18)], [("solaire", 15), ("énergie", 15), ("environnement", 12)], [("usine", 12), ("laboratoire", 12), ("terrain", 12)], "tamda"),
            "Génie Mécanique — Génie des Matériaux": ((1.0, 1.3, 1.5, 0.9), [("matériau", 25), ("materiau", 25), ("métallurg", 22), ("polymère", 20), ("fgc", 12)], [("chimie", 15), ("physique", 14)], [("ansys", 16), ("solidworks", 15), ("origin", 16), ("excel", 12)], [("matériau", 20), ("ciment", 18), ("verre", 18), ("sidérurg", 20)], [("chimie", 14), ("labo", 14), ("recherche", 14)], [("laboratoire", 14), ("usine", 12)], "tamda"),
            "Électromécanique": ((1.1, 1.5, 0.7, 1.1), [("électromécan", 25), ("electromecan", 25), ("maintenance", 22), ("mécan", 15), ("électr", 15), ("fgc", 14)], [("physique", 15), ("math", 12), ("informatique", 12)], [("solidworks", 16), ("autocad", 16), ("matlab", 15), ("arduino", 15)], [("maintenance", 20), ("cevital", 18), ("électromécan", 20), ("industr", 16)], [("bricol", 15), ("mécan", 15), ("électr", 15), ("répar", 15)], [("usine", 14), ("atelier", 14), ("terrain", 12)], "tamda"),
            "Génie des Procédés": ((1.0, 1.1, 1.7, 0.9), [("procédé", 25), ("procede", 25), ("chimie", 24), ("pétrochim", 22), ("agroalimentaire", 20), ("pharmaceut", 20)], [("chimie", 18), ("thermodynamique", 15)], [("aspen", 18), ("hysys", 18), ("matlab", 14), ("excel", 12)], [("sonatrach", 20), ("cevital", 20), ("saidal", 20), ("chimie", 20), ("procédé", 20)], [("chimie", 15), ("labo", 15), ("expérience", 15)], [("laboratoire", 14), ("usine", 12)], "hasnaoua"),
        }

        def kw_pts(txt, pairs):
            return sum(v for kw, v in pairs if kw in txt)

        resultats = []
        for idx_s, (nom, info) in enumerate(SPECIALITES_UMMTO.items()):
            (wm, wp, wc, wi), r_dom, r_mod, r_log, r_stg, r_hob, r_env, camp = rules.get(nom, ((1.2, 1.3, 1.0, 1.0), [], [], [], [], [], [], ""))
            score = 20.0
            if has_notes:
                score += (moy_gen - 10.0) * 1.4
                if m_moy is not None: score += (m_moy - 10.0) * wm
                if p_moy is not None: score += (p_moy - 10.0) * wp
                if c_moy is not None: score += (c_moy - 10.0) * wc
                if i_moy is not None: score += (i_moy - 10.0) * wi
                seuil = info["seuil"]
                if seuil is not None:
                    ecart = moy_gen - seuil
                    score += (ecart * 2.2) if ecart >= 0 else (ecart * 3.0)

            score += kw_pts(dom_txt, r_dom) + kw_pts(mod_txt, r_mod) + kw_pts(log_txt, r_log) + kw_pts(stg_txt, r_stg) + kw_pts(hob_txt, r_hob) + kw_pts(env_txt, r_env)
            if camp and camp in lieu_txt:
                score += 12.0
            elif lieu_txt and "peu importe" not in lieu_txt and "--" not in lieu_txt:
                score -= 4.0

            score -= idx_s * 0.05
            resultats.append([nom, info["faculte"], score])

        resultats.sort(key=lambda x: x[2], reverse=True)
        s_max, s_min = resultats[0][2], resultats[-1][2]
        span = max(1.0, s_max - s_min)
        dernier_pct = 99
        for item in resultats:
            pct = int(round(25 + ((item[2] - s_min) / span) * 70))
            if pct >= dernier_pct:
                pct = max(15, dernier_pct - 1)
            dernier_pct = pct
            item.append(pct)

        for rang, (nom, fac, _, pct) in enumerate(resultats, start=1):
            prefix = f"🥇 {rang}." if rang == 1 else (f"🥈 {rang}." if rang == 2 else (f"🥉 {rang}." if rang == 3 else f"#{rang}."))
            with st.container(border=True):
                c1, c2 = st.columns([4, 1])
                with c1:
                    st.markdown(f"### {prefix} {nom} ({fac})")
                with c2:
                    st.markdown(f"<h3 style='text-align:right; color:#1d4ed8;'>{pct}%</h3>", unsafe_allow_html=True)
                st.progress(pct / 100.0)

        st.write("")
        if st.button("🔄 Refaire le test depuis le début", use_container_width=True):
            reset_app()
            st.rerun()
