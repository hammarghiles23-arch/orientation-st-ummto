import os
import json as _j
import streamlit as st





st.set_page_config(page_title="Orientation ST - UMMTO (Edition 2)", page_icon="🎓", layout="centered")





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


def reset_app():
    st.session_state.update({"mode": "accueil", "step": 1, "answers": {}})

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


for k, v in _j.loads('{"Électromécanique": {"l2_s3": [["Analyse 3", 3, "4h30"], ["Ondes et vibrations (OV)", 2, "4h30"], ["Électronique fondamentale 1 (ELN1)", 2, "4h30"], ["Électrotechnique fondamentale 1 (ETH1)", 2, "4h30"], ["Probabilités et statistiques (PST)", 2, "3h00"], ["Programmation Python", 2, "3h00"], ["État de l\'art génie électrique", 1, "1h30"], ["Énergie et environnement", 1, "1h30"]], "l2_s4": [["Résistance des matériaux (RDM)", 3, "3h00"], ["Méthodes numériques (MN)", 2, "4h30"], ["Logique combinatoire et séquentielle (LCS)", 2, "4h30"], ["Mesures électriques (MEE)", 2, "3h00"], ["Hydraulique et pneumatique (HP)", 2, "4h30"], ["Conversion de l\'énergie (SCE)", 2, "1h30"], ["Dessin technique (DT)", 1, "1h30"], ["Communication (TEC)", 1, "1h30"]], "l3_s5": [["Éléments de machines (EDM)", 3, "3h00"], ["Électrotechnique 2 (ETH2)", 3, "4h30"], ["Électronique 2 (ELN2)", 2, "4h30"], ["Maintenance (OMM)", 2, "3h00"], ["GMAO", 2, "3h00"], ["Transferts thermiques (TTH)", 2, "1h30"], ["Capteurs", 1, "1h30"], ["Développement durable (EDD)", 1, "1h30"], ["TP Métrologie & DAO", 1, "3h00"]], "l3_s6": [["Régulation et asservissement (RA)", 3, "3h00"], ["Dynamique des structures (DDS)", 2, "3h00"], ["Machines thermiques (TMTH)", 2, "3h00"], ["Moteur à combustion interne (MCI)", 2, "4h30"], ["Traitement du signal (TDS)", 2, "1h30"], ["Robotique industrielle (RI)", 1, "1h30"], ["Maintenance conditionnelle (OMPC)", 1, "1h30"], ["Fiabilité & Gestion (PPGE)", 2, "3h00"], ["Projet de fin de cycle (PFC)", 3, "Encadré"]], "masters": "**Master Maintenance Industrielle** (FGC - UMMTO)\\n**Master Mécatronique** (FGC - UMMTO)"}, "Génie Civil": {"l2_s3": [["Mathématiques 3 (MATH3)", 3, "4h30"], ["Ondes et vibrations (O&V)", 2, "4h30"], ["Mécanique des fluides (MDF)", 2, "3h00"], ["Mécanique rationnelle (MR)", 2, "3h00"], ["Probabilités et statistiques (PR-ST)", 2, "3h00"], ["TP Informatique 3 (INFO3)", 1, "1h30"], ["TP Dessin technique (DES-TEC)", 1, "1h30"], ["Technologie de base (TDB)", 1, "1h30"], ["Métrologie (METR)", 1, "1h30"], ["Anglais technique (ANG1)", 1, "1h30"]], "masters": "**Master Structure** (FGC - UMMTO)\\n**Master Géotechnique** (FGC - UMMTO)\\n**Master Construction Métallique** (FGC - UMMTO)\\n**Master Constructions Civiles et Industrielles (CCI)** (FGC - UMMTO)\\n**Master Constructions Hydrauliques et Aménagement (CHA)** (FGC - UMMTO)"}, "Génie Mécanique": {"l2_s4": [["Mathématiques 4 (MATHS 4)", 3, "4h30"], ["Résistance des matériaux (RDM)", 3, "4h30"], ["Thermodynamique 2 (Thermo2)", 2, "3h00"], ["Méthodes numériques (MN)", 2, "4h30"], ["Fabrication mécanique (FM)", 2, "3h00"], ["Électricité industrielle (ElecIndus)", 1, "1h30"], ["Dessin assisté par ordinateur (DAO)", 1, "1h30"], ["Science des matériaux (SDM)", 1, "1h30"], ["Communication (TEC)", 1, "1h30"]], "l3_s6": [["Construction mécanique (CM) / Turbomachines / Composites", 3, "4h30"], ["Transferts thermiques (TTH) / Rhéologie", 3, "4h30"], ["Moteurs à combustion interne (MCI) / Machines frigorifiques", 3, "4h30"], ["Dynamique des structures (DDS) / Matériaux", 2, "3h00"], ["Théorie des mécanismes (TMEC) / Énergies renouvelables", 2, "3h00"], ["Systèmes hydrauliques et pneumatiques (SHP)", 1, "1h30"], ["Entretien et maintenance des équipements (EME)", 1, "1h30"], ["Projet de fin de cycle (PFC — CM, Énergétique, Matériaux)", 3, "3h00"]], "masters": "**Master Construction Mécanique (CM)** (FGC - UMMTO)\\n**Master Énergétique (EN)** (FGC - UMMTO)\\n**Master Froid, Climatisation et Conditionnement d\'Air (FCC)** (FGC - UMMTO)\\n**Master Fabrication Mécanique et Productique (FMP)** (FGC - UMMTO)\\n**Master Génie des Matériaux (GDM)** (FGC - UMMTO)"}}').items():
    if k in SPECIALITES_UMMTO: SPECIALITES_UMMTO[k].update(v)
if "mode" not in st.session_state:
    st.session_state.mode = "accueil"
if st.session_state.mode == "accueil":
    if os.path.exists("sponsor_gt.png"):
        c_l, c_m, c_r = st.columns([1, 2, 1])
        with c_m:
            st.image("sponsor_gt.png", use_container_width=True)
    st.markdown("<h1 style='text-align:center;'>🎓 Guide Orientation ST - UMMTO</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:#64748b;'>Faculté des Sciences et des Sciences Appliquées • Université Mouloud Mammeri de Tizi-Ouzou</p>", unsafe_allow_html=True)
    st.write("")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🚀 Commencer mon orientation personnalisée", use_container_width=True):
            st.session_state.mode = "test"
            st.session_state.step = 1
            st.rerun()
    with col2:
        if st.button("📚 Connaître toutes les spécialités L2 ST (Catalogue UMMTO)", use_container_width=True):
            st.session_state.mode = "catalogue"
            st.session_state.cat_spec = None
            st.session_state.cat_rubrique = None
            st.session_state.cat_sem = None
            st.rerun()
    st.markdown("---")
    st.markdown("### 📞 Contact & Club Scientifique")
    st.info("🏛️ **Club Scientifique Geek Tronic — UMMTO** (Campus Hasnaoua, Tizi-Ouzou)\n\n📧 **Email :** club.geektronic.ummto@gmail.com | 📱 **Instagram / Facebook :** @geektronic.ummto")
elif st.session_state.mode == "catalogue":

    if st.session_state.cat_spec is None:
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
if st.session_state.mode == "test":
    step = st.session_state.step
ans = st.session_state.answers
is_new_bac = (ans.get("niveau") == "Nouveau Bachelier (Entrée en L1 ST)")
TOTAL_STEPS = 12
if st.session_state.mode == "test":
    TOTAL_STEPS = 12
    step = st.session_state.get("step", 1)
    ans = st.session_state.setdefault("answers", {})
    if st.session_state.mode == "test":



        step = st.session_state.step



    ans = st.session_state.answers



    is_new_bac = (ans.get("niveau") == "Nouveau Bachelier (Entrée en L1 ST)")



    TOTAL_STEPS = 12



    if st.session_state.mode == "test":

        TOTAL_STEPS = 12

        step = st.session_state.get("step", 1)

        ans = st.session_state.setdefault("answers", {})

elif st.session_state.mode == "test":


    step = st.session_state.step


ans = st.session_state.answers


is_new_bac = (ans.get("niveau") == "Nouveau Bachelier (Entrée en L1 ST)")


TOTAL_STEPS = 12


if st.session_state.mode == "test":
    TOTAL_STEPS = 12
    step = st.session_state.get("step", 1)
    ans = st.session_state.setdefault("answers", {})
    if step <= TOTAL_STEPS:


        st.progress(step / TOTAL_STEPS)


    st.caption(f"Étape {step} / {TOTAL_STEPS}")


    if step == 1:


        st.subheader("1. Quel est votre niveau actuel ?")


    opts = ["-- Choisissez une option --", "Nouveau Bachelier (Entrée en L1 ST)", "Étudiant en 1ère année (L1 ST)"]


    val = ans.get("niveau", opts)


    st.markdown('✅ Rempli' if val != opts else '⚪ À remplir', unsafe_allow_html=True)


    choix = st.selectbox("Sélectionnez :", opts, index=opts.index(val) if val in opts else 0 if val in opts else 0)


    col_p, col_s = st.columns(2)


    with col_p:


        if st.button("🏠 Accueil", use_container_width=True, key="btn_22"):


            reset_app()


            st.rerun()


    with col_s:


        if st.button("Suivant ➡️", use_container_width=True, key="btn_30"):


            if choix == opts:


                st.error("⚠️ Champ obligatoire : Veuillez sélectionner votre niveau.")


            else:


                ans["niveau"] = choix


                st.session_state.step = 2


                st.rerun()


        if step == 2:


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


        val = ans.get("bac", opts)


        st.markdown('✅ Rempli' if val != opts else '⚪ À remplir', unsafe_allow_html=True)


        choix = st.selectbox("Spécialité du Bac :", opts, index=opts.index(val) if val in opts else 0 if val in opts else 0)


        col_p, col_s = st.columns(2)


        with col_p:


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_76"):


                        st.session_state.step = 1


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_84"):


                if choix == opts:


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


        if step == 3:


            st.subheader("3. Vos notes et moyenne générale de L1 ST")


        s_opts = [


        "-- Choisissez --",


        "1 - La moyenne générale (Saisie directe + 4 matières)",


        "2 - Calculer la moyenne générale (Tous les modules du semestre)",


        "Pas encore passé",


        ]


        s1_etat = ans.get("s1_etat", s_opts)


        s2_etat = ans.get("s2_etat", s_opts)


        c1, c2 = st.columns(2)


        with c1:


            st.markdown('📅 Semestre 1 - ✅ Rempli' if s1_etat != s_opts else '📅 Semestre 1 - ⚪ À remplir', unsafe_allow_html=True)


        s1_choix = st.selectbox("Option Semestre 1 :", s_opts, index=s_opts.index(s1_etat) if s1_etat in s_opts else 0)


        ans["s1_etat"] = s1_choix


        if s1_choix == s_opts:


                        ans["mg1"] = st.number_input("Moyenne générale S1 (/20) :", 0.0, 20.0, ans.get("mg1", 10.0), step=0.05)


                        ans["m1"] = st.slider("Mathématiques 1 (Coeff 3)", 0.0, 20.0, ans.get("m1", 10.0), 0.5)


                        ans["p1"] = st.slider("Physique 1 (Coeff 3)", 0.0, 20.0, ans.get("p1", 10.0), 0.5)


                        ans["c1"] = st.slider("Chimie 1 (Coeff 3)", 0.0, 20.0, ans.get("c1", 10.0), 0.5)


                        ans["i1"] = st.slider("Informatique 1 (Coeff 2)", 0.0, 20.0, ans.get("i1", 10.0), 0.5)


        elif s1_choix == s_opts:


                        ans["m1"] = st.number_input("Mathématiques 1 [Coeff 3]", 0.0, 20.0, ans.get("m1", 10.0), 0.25)


                        ans["p1"] = st.number_input("Physique 1 [Coeff 3]", 0.0, 20.0, ans.get("p1", 10.0), 0.25)


                        ans["c1"] = st.number_input("Chimie 1 [Coeff 3]", 0.0, 20.0, ans.get("c1", 10.0), 0.25)


                        ans["i1"] = st.number_input("Informatique 1 [Coeff 2]", 0.0, 20.0, ans.get("i1", 10.0), 0.25)


                        ans["meth1"] = st.number_input("Méthodologie + Français 1 [Coeff 2]", 0.0, 20.0, ans.get("meth1", 10.0), 0.25)


                        ans["mst1"] = st.number_input("Métier 1 + Éthique [Coeff 1]", 0.0, 20.0, ans.get("mst1", 10.0), 0.25)


        mg1_calc = (ans.get("m1", 10.0)*3 + ans.get("p1", 10.0)*3 + ans.get("c1", 10.0)*3 + ans.get("i1", 10.0)*2 + ans.get("meth1", 10.0)*2 + ans.get("mst1", 10.0)*1) / 14.0


        ans["mg1"] = mg1_calc


        st.success(f"📊 Moyenne S1 calculée : {mg1_calc:.2f} / 20")


        with c2:


            st.markdown('📅 Semestre 2 - ✅ Rempli' if s2_etat != s_opts else '📅 Semestre 2 - ⚪ À remplir', unsafe_allow_html=True)


        s2_choix = st.selectbox("Option Semestre 2 :", s_opts, index=s_opts.index(s2_etat) if s2_etat in s_opts else 0)


        ans["s2_etat"] = s2_choix


        if s2_choix == s_opts:


                        ans["mg2"] = st.number_input("Moyenne générale S2 (/20) :", 0.0, 20.0, ans.get("mg2", 10.0), step=0.05)


                        ans["m2"] = st.slider("Mathématiques 2 (Coeff 3)", 0.0, 20.0, ans.get("m2", 10.0), 0.5)


                        ans["p2"] = st.slider("Physique 2 (Coeff 3)", 0.0, 20.0, ans.get("p2", 10.0), 0.5)


                        ans["c2"] = st.slider("Thermodynamique / Chimie 2 (Coeff 3)", 0.0, 20.0, ans.get("c2", 10.0), 0.5)


                        ans["i2"] = st.slider("Informatique 2 (Coeff 2)", 0.0, 20.0, ans.get("i2", 10.0), 0.5)


        elif s2_choix == s_opts:


                        ans["m2"] = st.number_input("Mathématiques 2 [Coeff 3]", 0.0, 20.0, ans.get("m2", 10.0), 0.25)


                        ans["p2"] = st.number_input("Physique 2 [Coeff 3]", 0.0, 20.0, ans.get("p2", 10.0), 0.25)


                        ans["c2"] = st.number_input("Chimie 2 [Coeff 3]", 0.0, 20.0, ans.get("c2", 10.0), 0.25)


                        ans["i2"] = st.number_input("Informatique 2 [Coeff 2]", 0.0, 20.0, ans.get("i2", 10.0), 0.25)


                        ans["meth2"] = st.number_input("Méthodologie + Français 2 [Coeff 2]", 0.0, 20.0, ans.get("meth2", 10.0), 0.25)


                        ans["mst2"] = st.number_input("Métier 2 [Coeff 1]", 0.0, 20.0, ans.get("mst2", 10.0), 0.25)


        mg2_calc = (ans.get("m2", 10.0)*3 + ans.get("p2", 10.0)*3 + ans.get("c2", 10.0)*3 + ans.get("i2", 10.0)*2 + ans.get("meth2", 10.0)*2 + ans.get("mst2", 10.0)*1) / 14.0


        ans["mg2"] = mg2_calc


        st.success(f"📊 Moyenne S2 calculée : {mg2_calc:.2f} / 20")


        col_p, col_s = st.columns(2)


        with col_p:


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_214"):


                        st.session_state.step = 2


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_222"):


                if ans["s1_etat"] == s_opts or ans["s2_etat"] == s_opts:


                    st.error("⚠️ Champ obligatoire : Veuillez renseigner les deux semestres.")


                else:


                    st.session_state.step = 4


                    st.rerun()


        if step == 4:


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


        val = ans.get("stage_fait", opts)


        st.markdown('✅ Rempli' if val != opts else '⚪ À remplir', unsafe_allow_html=True)


        choix = st.selectbox("Votre expérience :", opts, index=opts.index(val) if val in opts else 0 if val in opts else 0)


        col_p, col_s = st.columns(2)


        with col_p:


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_276"):


                        st.session_state.step = 2 if is_new_bac else 3


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_284"):


                if choix == opts:


                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner une option.")


                else:


                    ans["stage_fait"] = choix


                    st.session_state.step = 5


                    st.rerun()


        if step == 5:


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


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_362"):


                        st.session_state.step = 4


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_370"):


                if len(choix) == 0:


                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins un stage.")


                else:


                    ans["stages_souhaites"] = choix


                    st.session_state.step = 6


                    st.rerun()


        if step == 6:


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


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_420"):


                        st.session_state.step = 5


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_428"):


                if len(choix) == 0:


                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins un domaine.")


                else:


                    ans["domaines"] = choix


                    st.session_state.step = 7


                    st.rerun()


        if step == 7:


            st.subheader("7. Quels sont les modules que vous préférez étudier ?")


        val = ans.get("modules_prefs", [])


        st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir (1 à 4 modules)', unsafe_allow_html=True)


        choix = st.multiselect("Sélectionnez vos modules préférés (1 à 4) :", MODULES_PILIERS_OPTS, default=val, max_selections=4)


        col_p, col_s = st.columns(2)


        with col_p:


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_456"):


                        st.session_state.step = 6


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_464"):


                if len(choix) == 0:


                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner entre 1 et 4 modules.")


                else:


                    ans["modules_prefs"] = choix


                    st.session_state.step = 8


                    st.rerun()


        if step == 8:


            st.subheader("8. Quels logiciels préférez-vous utiliser (ou apprendre) ?")


        val = ans.get("logiciels_prefs", [])


        st.markdown('✅ Rempli' if len(val) > 0 else '⚪ À remplir (1 à 4 logiciels)', unsafe_allow_html=True)


        choix = st.multiselect("Sélectionnez vos logiciels préférés (1 à 4) :", LOGICIELS_OPTS, default=val, max_selections=4)


        col_p, col_s = st.columns(2)


        with col_p:


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_492"):


                        st.session_state.step = 7


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_500"):


                if len(choix) == 0:


                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins une option.")


                else:


                    ans["logiciels_prefs"] = choix


                    st.session_state.step = 9


                    st.rerun()


        if step == 9:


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


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_546"):


                        st.session_state.step = 8


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_554"):


                if len(choix) == 0:


                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner au moins un hobby.")


                else:


                    ans["hobbies"] = choix


                    st.session_state.step = 10


                    st.rerun()


        if step == 10:


            st.subheader("10. Logement & Résidence universitaire")


        res_opts = ["-- Choisissez une option --", "Oui (Je loge en résidence universitaire UMMTO)", "Non (Externe - chez mes parents / location)"]


        res_val = ans.get("est_resident", res_opts)


        est_rempli = (res_val == res_opts and ans.get("residence_ummto") in RESIDENCES_UMMTO) or (res_val == res_opts and ans.get("commune_res") in COMMUNES_TIZI)


        st.markdown('✅ Rempli' if est_rempli else '⚪ À remplir', unsafe_allow_html=True)


        res_choix = st.selectbox("Êtes-vous en résidence universitaire ?", res_opts, index=res_opts.index(res_val) if res_val in res_opts else 0)


        ans["est_resident"] = res_choix


        if res_choix == res_opts:


            cites = ["-- Choisissez votre résidence --"] + list(RESIDENCES_UMMTO.keys())


        cur_cite = ans.get("residence_ummto", "")


        cites = ["Hasnaoua 1", "Hasnaoua 2", "Bastos", "Oued Aissi", "Tamda 1", "Tamda 2", "Tamda 3", "Tamda 4", "Tamda 5", "Tamda 6", "Boukhalfa", "Rehahlia", "Autre / Non précisé"]
        if cur_cite not in cites:


            cur_cite = cites


            ans["residence_ummto"] = st.selectbox("Sélectionnez votre résidence universitaire UMMTO :", cites, index=cites.index(cur_cite) if cur_cite in cites else 0)


            if ans.get("residence_ummto", 10.0) in RESIDENCES_UMMTO:


                r_info = RESIDENCES_UMMTO[ans.get("residence_ummto", 10.0)]


                st.info(f"🚌 Trajet estimé : ~{r_info['bastos_km']} km ({fmt_duree(r_info['bastos_min'])}) vers Bastos | ~{r_info['tamda_km']} km ({fmt_duree(r_info['tamda_min'])}) vers Tamda.")


        if res_choix == res_opts:


            communes_list = ["-- Choisissez votre commune --"] + list(COMMUNES_TIZI.keys())


        cur_com = ans.get("commune_res", communes_list)


        if cur_com not in communes_list:


            cur_com = communes_list


            ans["commune_res"] = st.selectbox("Sélectionnez votre commune de résidence :", communes_list, index=communes_list.index(cur_com) if cur_com in communes_list else 0)


        if ans.get("commune_res", 10.0) in COMMUNES_TIZI:


            t_bastos, t_tamda = COMMUNES_TIZI[ans.get("commune_res", 10.0)]


        st.info(f"🚌 Temps de trajet estimé : {fmt_duree(t_bastos)} vers Bastos | {fmt_duree(t_tamda)} vers Tamda.")


        col_p, col_s = st.columns(2)


        with col_p:


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_624"):


                        st.session_state.step = 9


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_632"):


                ok = (ans.get("est_resident") == res_opts and ans.get("residence_ummto") in RESIDENCES_UMMTO) or (ans.get("est_resident") == res_opts and ans.get("commune_res") in COMMUNES_TIZI)


        if not ok:


            st.error("⚠️ Champ obligatoire : Veuillez indiquer votre résidence ou commune.")


        else:


            st.session_state.step = 11


            st.rerun()


        if step == 11:


            st.subheader("11. Quel endroit préférez-vous pour étudier ?")


        lieu_opts = ["-- Choisissez une option --", "📍 Bastos", "📍 Tamda", "🔄 La même chose (Peu importe Bastos ou Tamda)"]


        lieu_val = ans.get("campus_pref", lieu_opts)


        raisons_val = ans.get("campus_raisons", [])


        est_rempli = (lieu_val == lieu_opts) or (lieu_val in [lieu_opts, lieu_opts] and 1 <= len(raisons_val) <= 3)


        st.markdown('✅ Rempli' if est_rempli else '⚪ À remplir', unsafe_allow_html=True)


        lieu_choix = st.selectbox("Campus préféré :", lieu_opts, index=lieu_opts.index(lieu_val) if lieu_val in lieu_opts else 0)


        if lieu_choix != ans.get("campus_pref", ""):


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


            ans["campus_raisons"] = st.multiselect("Pourquoi Bastos ? (1 à 3 raisons) :", raisons_bastos, default=[r for r in raisons_val if r in raisons_bastos], max_selections=3)


        elif lieu_choix == "📍 Tamda":


            raisons_tamda = [


        "🏠 Résidence universitaire sur place",


        "🛣️ Proche de l'axe Est / Azazga",


        "🏢 Campus moderne et spacieux",


        "🧘 Environnement calme pour étudier",


        "👥 Ami(e) proche étudie à Tamda",


        ]


        ans["campus_raisons"] = st.multiselect("Pourquoi Tamda ? (1 à 3 raisons) :", raisons_tamda, default=[r for r in raisons_val if r in raisons_tamda], max_selections=3)


        col_p, col_s = st.columns(2)


        with col_p:


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_710"):


                        st.session_state.step = 10


                        st.rerun()


        with col_s:


            if st.button("Suivant ➡️", use_container_width=True, key="btn_718"):


                if ans.get("campus_pref") == lieu_opts:


                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner une option.")


                elif ans.get("campus_pref") in ["📍 Bastos", "📍 Tamda"] and len(ans.get("campus_raisons", [])) == 0:


                    st.error("⚠️ Champ obligatoire : Veuillez sélectionner 1 à 3 raisons.")


                else:


                    st.session_state.step = 12


                    st.rerun()


        if step == 12:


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


            if st.button("⬅️ Précédent", use_container_width=True, key="btn_760"):


                        st.session_state.step = 11


                        st.rerun()


        with col_s:


            if st.button("🚀 Voir mon classement des 12 spécialités", use_container_width=True, key="btn_768"):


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


        st.caption("📊 Promotion L1 ST UMMTO : ~2 000 à 2 100 inscrits • ~1 600 à 1 700 admis vers les 12 spécialités L2.")


        mgs = []


        if ans.get("s1_etat") != "Pas encore passé" and "mg1" in ans:


            mgs.append(ans.get("mg1", 10.0))


        if ans.get("s2_etat") != "Pas encore passé" and "mg2" in ans:


            mgs.append(ans.get("mg2", 10.0))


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


            raisons.append(f"Bonne moyenne en {m1} ({notes_moy[m1]:.1f}/20).")


        if info["bac_favori"] == ans.get("bac"):


            score += 4.5


        raisons.append(f"Votre Bac ({ans.get('bac')}) vous donne un avantage.")


        if ans.get("stage_fait") in info["stages_faits_compatibles"]:


            score += 3.5


        raisons.append("Continuité avec votre stage ou formation déjà effectués.")


        if any(s in info["stages_compatibles"] for s in ans.get("stages_souhaites", [])):


            score += 5.5


        raisons.append("Correspond aux stages techniques souhaités.")


        if any(d in info["domaines"] for d in ans.get("domaines", [])):


            score += 5.0


        raisons.append("Alignement avec vos domaines d'intérêt.")


        mods_communs = [m for m in ans.get("modules_prefs", []) if m in info["modules_piliers"]]


        if mods_communs:


            score += 4.5 * len(mods_communs)


        raisons.append(f"Intègre vos modules préférés : {', '.join(mods_communs)}.")


        logs_communs = [l for l in ans.get("logiciels_prefs", []) if l in info["logiciels_list"]]


        if logs_communs:


            score += 3.0 * len(logs_communs)


        raisons.append(f"Utilise vos logiciels préférés : {', '.join(logs_communs)}.")


        if any(h in info["hobbies"] for h in ans.get("hobbies", [])):


            score += 2.5


        raisons.append("Correspond à vos hobbies et passions.")


        if any(e in info["env"] for e in ans.get("env", [])):


            score += 2.5


        raisons.append("Adapté à votre environnement de travail idéal.")


        if ans.get("est_resident") == "Oui (Je loge en résidence universitaire UMMTO)":


            cite = ans.get("residence_ummto")


            r_data = RESIDENCES_UMMTO[cite]


            km = r_data["bastos_km"] if info["campus"] == "Bastos" else r_data["tamda_km"]


            mins = r_data["bastos_min"] if info["campus"] == "Bastos" else r_data["tamda_min"]


            if km <= 2.5:


                score += 3.5


                raisons.append(f"🏠 Proximité résidence ({cite}) : ~{km} km ({fmt_duree(mins)}) de {info['campus']}.")


            else:


                raisons.append(f"🚌 Trajet depuis {cite} : ~{km} km ({fmt_duree(mins)}) vers {info['campus']}.")


        elif ans.get("est_resident") == "Non (Externe - chez mes parents / location)":


            com = ans.get("commune_res")


            t_bastos, t_tamda = COMMUNES_TIZI[com]


            mins = t_bastos if info["campus"] == "Bastos" else t_tamda


            if mins <= 40:


                score += 3.0


                raisons.append(f"🚌 Trajet rapide depuis {com} : {fmt_duree(mins)} vers {info['campus']}.")


            elif mins >= 75:


                raisons.append(f"⚠️ Trajet long depuis {com} : {fmt_duree(mins)} vers {info['campus']}.")


            else:


                raisons.append(f"🚌 Trajet depuis {com} : {fmt_duree(mins)} vers {info['campus']}.")


        if campus_souhaite is not None:


            if info["campus"] == campus_souhaite:


                score += 4.0 + (0.75 * (nb_raisons_campus - 1))


                raisons.append(f"Située à {campus_souhaite} ({raisons_campus_txt}).")


        else:


                raisons.append(f"⚠️ Note sur le lieu : vous avez préféré {campus_souhaite}, or cette filière est à {info['campus']}.")


        seuil = info["seuil"]


        if seuil is None:


            score += 6.5


            badge_chance = "🟢 Accès sans condition de classement (UMMTO)"


            raisons.append("Ouverte sans classement minimal à l'UMMTO.")


            badge_chance = "🟢 Accès sans condition de classement (UMMTO)"


            raisons.append("Ouverte sans classement minimal à l'UMMTO.")


        elif moy_gen_annuelle is not None:


            ecart = moy_gen_annuelle - seuil


            if ecart >= 0.50:


                score += 9.5


                badge_chance = f"🟢 Très forte chance d'admission (Seuil estimé : {seuil:.2f}/20)"


            elif ecart >= -0.25:


                score += 4.5


                badge_chance = f"🟡 Zone limite / Admission possible (Seuil estimé : {seuil:.2f}/20)"


            else:


                score -= 7.5


                badge_chance = f"🔴 Moyenne insuffisante (Seuil estimé : {seuil:.2f}/20)"


        else:


            badge_chance = f"📌 Seuil d'accès estimé UMMTO : {seuil:.2f}/20"


    pct = min(98, max(20, int((score / 52.0) * 100)))


    resultats.append((nom, score, pct, badge_chance, raisons, info))


    resultats.sort(key=lambda x: x, reverse=True)


    for rang, (nom, _, pct, badge_chance, raisons, info) in enumerate(resultats, start=1):


        medaille = "🥇" if rang == 1 else ("🥈" if rang == 2 else ("🥉" if rang == 3 else f"#{rang}"))


        with st.container(border=True):


            st.subheader(f"{medaille} {rang}. {nom} ({info['faculte']}) - {pct}%")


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







    import json as _j

    for k, v in _j.loads('{"Électromécanique": {"l2_s3": [["Analyse 3", 3, "4h30"], ["Ondes et vibrations (OV)", 2, "4h30"], ["Électronique fondamentale 1 (ELN1)", 2, "4h30"], ["Électrotechnique fondamentale 1 (ETH1)", 2, "4h30"], ["Probabilités et statistiques (PST)", 2, "3h00"], ["Programmation Python", 2, "3h00"], ["État de l\'art génie électrique", 1, "1h30"], ["Énergie et environnement", 1, "1h30"]], "l2_s4": [["Résistance des matériaux (RDM)", 3, "3h00"], ["Méthodes numériques (MN)", 2, "4h30"], ["Logique combinatoire et séquentielle (LCS)", 2, "4h30"], ["Mesures électriques (MEE)", 2, "3h00"], ["Hydraulique et pneumatique (HP)", 2, "4h30"], ["Conversion de l\'énergie (SCE)", 2, "1h30"], ["Dessin technique (DT)", 1, "1h30"], ["Communication (TEC)", 1, "1h30"]], "l3_s5": [["Éléments de machines (EDM)", 3, "3h00"], ["Électrotechnique 2 (ETH2)", 3, "4h30"], ["Électronique 2 (ELN2)", 2, "4h30"], ["Maintenance (OMM)", 2, "3h00"], ["GMAO", 2, "3h00"], ["Transferts thermiques (TTH)", 2, "1h30"], ["Capteurs", 1, "1h30"], ["Développement durable (EDD)", 1, "1h30"], ["TP Métrologie & DAO", 1, "3h00"]], "l3_s6": [["Régulation et asservissement (RA)", 3, "3h00"], ["Dynamique des structures (DDS)", 2, "3h00"], ["Machines thermiques (TMTH)", 2, "3h00"], ["Moteur à combustion interne (MCI)", 2, "4h30"], ["Traitement du signal (TDS)", 2, "1h30"], ["Robotique industrielle (RI)", 1, "1h30"], ["Maintenance conditionnelle (OMPC)", 1, "1h30"], ["Fiabilité & Gestion (PPGE)", 2, "3h00"], ["Projet de fin de cycle (PFC)", 3, "Encadré"]], "masters": "**Master Maintenance Industrielle** (FGC - UMMTO)\\n**Master Mécatronique** (FGC - UMMTO)"}, "Génie Civil": {"l2_s3": [["Mathématiques 3 (MATH3)", 3, "4h30"], ["Ondes et vibrations (O&V)", 2, "4h30"], ["Mécanique des fluides (MDF)", 2, "3h00"], ["Mécanique rationnelle (MR)", 2, "3h00"], ["Probabilités et statistiques (PR-ST)", 2, "3h00"], ["TP Informatique 3 (INFO3)", 1, "1h30"], ["TP Dessin technique (DES-TEC)", 1, "1h30"], ["Technologie de base (TDB)", 1, "1h30"], ["Métrologie (METR)", 1, "1h30"], ["Anglais technique (ANG1)", 1, "1h30"]], "masters": "**Master Structure** (FGC - UMMTO)\\n**Master Géotechnique** (FGC - UMMTO)\\n**Master Construction Métallique** (FGC - UMMTO)\\n**Master Constructions Civiles et Industrielles (CCI)** (FGC - UMMTO)\\n**Master Constructions Hydrauliques et Aménagement (CHA)** (FGC - UMMTO)"}, "Génie Mécanique": {"l2_s4": [["Mathématiques 4 (MATHS 4)", 3, "4h30"], ["Résistance des matériaux (RDM)", 3, "4h30"], ["Thermodynamique 2 (Thermo2)", 2, "3h00"], ["Méthodes numériques (MN)", 2, "4h30"], ["Fabrication mécanique (FM)", 2, "3h00"], ["Électricité industrielle (ElecIndus)", 1, "1h30"], ["Dessin assisté par ordinateur (DAO)", 1, "1h30"], ["Science des matériaux (SDM)", 1, "1h30"], ["Communication (TEC)", 1, "1h30"]], "l3_s6": [["Construction mécanique (CM) / Turbomachines / Composites", 3, "4h30"], ["Transferts thermiques (TTH) / Rhéologie", 3, "4h30"], ["Moteurs à combustion interne (MCI) / Machines frigorifiques", 3, "4h30"], ["Dynamique des structures (DDS) / Matériaux", 2, "3h00"], ["Théorie des mécanismes (TMEC) / Énergies renouvelables", 2, "3h00"], ["Systèmes hydrauliques et pneumatiques (SHP)", 1, "1h30"], ["Entretien et maintenance des équipements (EME)", 1, "1h30"], ["Projet de fin de cycle (PFC — CM, Énergétique, Matériaux)", 3, "3h00"]], "masters": "**Master Construction Mécanique (CM)** (FGC - UMMTO)\\n**Master Énergétique (EN)** (FGC - UMMTO)\\n**Master Froid, Climatisation et Conditionnement d\'Air (FCC)** (FGC - UMMTO)\\n**Master Fabrication Mécanique et Productique (FMP)** (FGC - UMMTO)\\n**Master Génie des Matériaux (GDM)** (FGC - UMMTO)"}}').items():

        if k in SPECIALITES_UMMTO: SPECIALITES_UMMTO[k].update(v)

