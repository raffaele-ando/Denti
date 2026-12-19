# -*- coding: utf-8 -*-
"""Contenuti del sito Piccardo.

Tutti i dati clinici, i prezzi, i curricula e le recensioni provengono
dall'export del sito esistente e dalla scheda Google dello studio.
Nessun dato è stato inventato: dove un'informazione manca è marcata TODO.
"""

# ============================================================ dati d'impresa
STUDIO = {
    "brand": "Piccardo",
    "ragione_sociale": "Ambulatorio Dentistico Dr. Piccardo U. S.r.l.",
    "claim": "Studio odontoiatrico · Genova",
    "dir_san": "Dott. Uberto Piccardo",
    "autorizzazione": "Presidio Sanitario di Assistenza Specialistica Odontoiatrica. Autorizzazione Comune di Genova 830/2017",
    "via": "Via Maragliano 5",
    "cap": "16121",
    "citta": "Genova",
    "regione": "Liguria",
    "paese": "IT",
    "lat": 44.404043,
    "lng": 8.940488,
    "tel_display": "010 5959492",
    "tel": "+390105959492",
    "whatsapp": "393474268916",
    "whatsapp_display": "347 426 8916",
    "whatsapp_msg": "Buongiorno, avrei bisogno del vostro aiuto per il seguente motivo:",
    "email": "dentistagenovapiccardo@gmail.com",  # dal piè di pagina del sito originale
    "piva": "02569190990",
    "rea": "GE495972",
    "capitale": "20.000 € i.v.",
    "sede_legale": "Via Maragliano 5-1, 16121 Genova",
    "albo_ds": "O.M. Genova n. 738",
    "orari_testo": "Lunedì – Sabato · 8:00 – 20:30",
    "sito": "https://www.dentista-genova-dottpiccardo.it",
    "booking": "http://www.miodottore.it/strutture/ambulatorio-dentistico-dr-u-piccardo-srl?utm_source=widget-clinic-50939&utm_medium=link&widget=1&fid=50939&saasonly=true",
    "gmaps": "https://www.google.com/maps/place/Dott.+U.+Piccardo+,+Dentista+Implantologia+Genova/@44.404043,8.9382993,17z",
    "recensioni_url": "https://www.google.com/maps/place/Dott.+U.+Piccardo+,+Dentista+Implantologia+Genova/@44.404043,8.9382993,17z/data=!4m7!3m6!1s0x12d343c3d1f9069b:0x930c52f023ce72d9!8m2!3d44.404043!4d8.940488!9m1!1b1",
    # ATTENZIONE: "voto" proviene dall'estratto della scheda Google fornito a
    # inizio progetto e NON è stato verificato in autonomia. Prima della
    # pubblicazione va riletto direttamente su Google Maps: la media cambia a
    # ogni nuova recensione. Il numero di recensioni è invece documentato.
    # I titoli del sito non poggiano più sulla media, ma sul numero.
    "voto": "5,0",
    "voto_verificato": False,
    "n_recensioni": 310,
    "voto_fb": "4,9",
    "social": {
        "instagram": "https://www.instagram.com/studio_dentistico_piccardo/",
        "facebook": "https://www.facebook.com/dentistagenova",
        "youtube": "https://www.youtube.com/@UbertoPiccardodentista",
        "linkedin": "https://www.linkedin.com/in/dentistagenova/",
        "x": "https://x.com/dentista_genova",
    },
}

ORARI = [
    ("Lunedì", "8:00 – 20:30", False),
    ("Martedì", "8:00 – 20:30", False),
    ("Mercoledì", "8:00 – 20:30", False),
    ("Giovedì", "8:00 – 20:30", False),
    ("Venerdì", "8:00 – 20:30", False),
    ("Sabato", "8:00 – 20:30", False),
    ("Domenica", "Chiuso", True),
]

# ================================================================ navigazione
MEGA = [
    ("Ho paura del dentista", [
        ("paura-del-dentista", "Paura del dentista", "Sedazione cosciente inalatoria ed endovenosa"),
        ("urgenze", "Urgenze e dolore", "Reperibilità per i pazienti dello studio"),
    ]),
    ("Mi manca un dente", [
        ("implantologia", "Implantologia", "Oltre 4.000 impianti dal 1999"),
        ("protesi-e-corone", "Protesi e corone", "Corone, ponti, protesi mobili, riparazioni"),
        ("chirurgia-orale", "Chirurgia orale", "Giudizio, estrazioni, parodontologia"),
    ]),
    ("Voglio un sorriso migliore", [
        ("invisalign-ortodonzia", "Invisalign e ortodonzia", "Da 125 €/mese, tasso 0"),
        ("estetica-del-sorriso", "Estetica del sorriso", "Faccette Lumineers e sbiancamento"),
    ]),
    ("Prevenzione e famiglia", [
        ("igiene-e-prevenzione", "Igiene e prevenzione", "Seduta di almeno 45 minuti"),
        ("cure-conservative", "Otturazioni e devitalizzazioni", "Otturazioni e cure canalari"),
        ("bambini", "Bambini", "Odontoiatria infantile e ortodonzia intercettiva"),
    ]),
]

# ================================================================= tariffario
TARIFFARIO = [
    ("Visite e diagnosi", [
        ("Prima visita e piano di cura", "Visita completa, diagnosi e preventivo scritto", "110,00"),
        ("Visita di controllo", "", "110,00"),
    ]),
    ("Prevenzione ed estetica", [
        ("Igiene orale professionale", "Detartrasi, air-flow e lucidatura", "100,00"),
        ("Sbiancamento dei denti", "", "275,00"),
    ]),
    ("Conservativa", [
        ("Otturazione media", "", "130,00"),
        ("Otturazione estesa", "", "160,00"),
        ("Otturazione estetica su denti anteriori", "", "160,00"),
        ("Ricostruzione preprotesica", "", "220,00"),
    ]),
    ("Endodonzia", [
        ("Devitalizzazione, 1 canale", "", "160,00"),
        ("Devitalizzazione, 2 canali", "", "210,00"),
        ("Devitalizzazione, 3 canali", "", "310,00"),
        ("Ritrattamento canalare", "", "380,00"),
        ("Apicectomia", "", "350,00"),
        ("Perno moncone", "", "270,00"),
    ]),
    ("Chirurgia", [
        ("Estrazione semplice", "", "110,00"),
        ("Estrazione complessa", "", "160,00"),
        ("Estrazione ottavo incluso mucoso", "Dente del giudizio", "270,00"),
        ("Estrazione ottavo incluso osseo", "Dente del giudizio", "400,00"),
        ("Intervento parodontale", "", "350,00"),
        ("Allungamento di corona clinica", "", "250,00"),
        ("Innesto di osso", "In base all'estensione", "500,00 – 1.500,00"),
    ]),
    ("Implantologia", [
        ("Impianto dentale", "", "770,00"),
        ("Impianto post-estrattivo", "", "900,00"),
        ("Perno per impianto", "", "270,00"),
        ("Corona su impianto", "", "770,00"),
    ]),
    ("Protesi fissa", [
        ("Corona in zirconia", "Realizzata nel laboratorio interno", "770,00"),
        ("Corona in ceramica con attacco", "", "1.100,00"),
        ("Corona provvisoria in resina", "", "120,00"),
        ("Corona provvisoria in resina armata", "", "220,00"),
    ]),
    ("Protesi mobile", [
        ("Protesi totale per arcata", "", "1.650,00"),
        ("Protesi parziale con ganci o attacchi", "Per arcata", "1.870,00"),
        ("Scheletrato per arcata", "", "1.870,00"),
        ("Overdenture su impianti", "", "2.200,00"),
        ("Ribasatura per arcata", "", "440,00"),
        ("Riparazione protesi o aggiunta di un dente", "", "160,00"),
    ]),
    ("Altro", [
        ("Bite", "", "330,00"),
    ]),
]

CONVENZIONI = [
    "FASI", "FASI Open", "FASDAC", "FASIE", "FISDE", "FASCHIM", "PrimaDent",
    "Sigma Dental", "Help Card", "Pronto Care", "UniCralBox", "Assirete",
    "Caspie", "Medicina Privata", "Fondo Salute", "Miglior Salute",
    "CoopSalute", "Pubblica Assistenza La Lanterna ONLUS", "CRAL RINA",
]

# ================================================================ recensioni
# Testi pubblici dalla scheda Google dello studio. <b> evidenzia il passaggio
# che porta l'informazione decisiva per il lettore.
RECENSIONI = [
    dict(nome="Fabio Burlando", quando="2 anni fa", tema="paura", guide=True,
         testo="58 primavere sulle spalle e prima estrazione di dente del giudizio: prima anestesia come non sentirla, seconda un leggero fastidio di 5 secondi. Non ho sentito niente!"),
    dict(nome="Antonella Grazia Rodà", quando="1 anno fa", tema="competenza",
         testo="Studio dentistico di altissimo livello. Il dottor Piccardo si distingue per la professionalità e per la capacità di mettere a proprio agio i pazienti, trasmettendo sicurezza e tranquillità. Il trattamento è stato impeccabile, con risultati che hanno superato le mie aspettative."),
    dict(nome="Ciurlo Alessandro", quando="1 anno fa", tema="prezzi", guide=True,
         testo="Mi ha risolto in poco tempo e in modo economico un problema che si trascinava da tempo, dopo aver consultato diversi altri pareri che prevedevano preventivi troppo onerosi, soluzioni invasive e percorsi di cura molto lunghi."),
    dict(nome="Eri V", quando="2 anni fa", tema="estetica",
         testo="Tra capsule e gummy smile il mio sorriso non era dei più belli. La Dott.ssa Gibelli ha allineato i denti con Invisalign, poi il Dott. Leonida la gengivectomia laser. Ora quando sorrido i miei familiari mi dicono che i denti sembrano veri. Sono molto esigente: non mi è mai piaciuto l'effetto dei denti finti."),
    dict(nome="Giancarlo Podda", quando="6 anni fa", tema="sicurezza", guide=True,
         testo="L'igiene è uno dei punti di forza, da fare invidia a molte sale operatorie, direi quasi maniacale. Essendo un soggetto allergico ho guardato alla gestione dell'emergenza: lo studio è dotato di defibrillatore e carrello attrezzatissimo, e posso confermarlo essendo un professionista del settore."),
    dict(nome="Serena Gaggero", quando="8 anni fa", tema="prezzi",
         testo="Ho fatto ortodonzia con Invisalign, un intervento di implantologia e i trattamenti di igiene semestrali. Chiarezza nei preventivi e nessuna sorpresa in corso d'opera. Lo consiglio vivamente."),
    dict(nome="Tina Mamola", quando="8 anni fa", tema="paura",
         testo="Ho un passato, fin da bambina, colmo di sedute dai dentisti, molti dei quali mi hanno lasciato un vero trauma. Oggi vado tranquilla dal Dr. Piccardo e per me questo è già un enorme successo. Sto eseguendo lavori complessi ma non ho mai avvertito né dolore né timore."),
    dict(nome="Marco Penso", quando="7 anni fa", tema="tecnologia",
         testo="Mi è stato fatto un impianto con una tecnologia digitale: scansione tridimensionale della bocca, elaborazione al computer e stampa in pochi minuti. Messo in bocca calzava come un guanto."),
    dict(nome="Mariachiara Allasia", quando="8 anni fa", tema="ambiente", guide=True,
         testo="L'ambiente è ordinato, pulito e soprattutto tranquillizzante: cosa non da poco, per uno studio dentistico. Apprezzabilissima l'attenzione alla salute generale, ad esempio il controllo delle mucose per la prevenzione del cancro orale."),
    dict(nome="Maria Angela Bruzzone", quando="6 anni fa", tema="implantologia",
         testo="Premesso che ho la soglia del dolore molto bassa, ho fatto otto impianti e mi sono trovato benissimo, super coccolato dal dott. Piccardo e da tutto lo staff. Grazie, mi avete cambiato la vita."),
    dict(nome="Renato Dini", quando="14 anni fa", tema="prezzi",
         testo="Consiglio a tutti il dott. Piccardo: onesto, ricevuta fiscale sempre, anche se non richiesta, e del valore effettivo del pagamento, altamente professionale e gentile."),
    dict(nome="Cristina Bazzurro", quando="6 anni fa", tema="bambini",
         testo="Molto bravi e gentili, grande pulizia e soprattutto pazienti. Grazie a loro il mio bimbo vive l'appuntamento dal dentista senza più paura e con grande serenità."),
    dict(nome="Roberta Lungarini", quando="2 anni fa", tema="paura",
         testo="La mia atavica paura del dentista si è ridimensionata grazie alla capacità di mettere totalmente a proprio agio il paziente. Struttura curata nel dettaglio e grande competenza di tutta l'équipe."),
    dict(nome="Andrea Carratù", quando="6 anni fa", tema="tecnologia",
         testo="Prezzi onestissimi ma, cosa più importante, grande professionalità. I raggi si fanno lì, al momento, evitando il fastidio di andare in giro. Anche con i bambini sono straordinari."),
    dict(nome="Alberto Zotti", quando="4 anni fa", tema="disponibilita", guide=True,
         testo="Davvero cortesi e molto professionali: mi hanno ricevuto il sabato mattina con meno di 24 ore di preavviso."),
    dict(nome="Andrea Lacopo", quando="12 anni fa", tema="competenza", guide=True,
         testo="Professionisti che hanno in dono quel tocco di umanità che accorcia la distanza tra medico e paziente: con l'operatore si instaura un rapporto empatico da cui deriva agio e fiducia."),
    dict(nome="Danilo Gazza", quando="12 anni fa", tema="ortodonzia",
         testo="Cliente da 10 anni così come tutti i miei familiari. Terapia con Invisalign, risultato eccezionale e interventi non invasivi."),
    dict(nome="Michela Zavaglia", quando="7 anni fa", tema="ortodonzia",
         testo="Mi sono affidata a loro per Invisalign: appena avevo un problema l'hanno subito risolto. Persone gentili, disponibili, affidabili."),
]

TEMI_RECENSIONI = [
    ("Avanguardia", 18), ("Ambiente", 13), ("Prezzi", 13), ("Competenza", 12),
    ("Cordialità", 9), ("Pulizia", 7), ("Igiene", 7), ("Onestà", 6), ("Invisalign", 5),
]

# ====================================================================== team
TEAM = [
    dict(
        slug="uberto-piccardo", nome="Dott. Uberto Piccardo",
        ruolo="Direttore Sanitario · Chirurgo orale, implantologo, protesista, sedazionista",
        albo="Odontoiatra dal 1997",
        sintesi="Fondatore dello studio. Cinque master universitari di II livello, oltre 4.000 impianti osteointegrati e la sedazione cosciente praticata con una formazione universitaria dedicata.",
        cv=[
            ("1992", "Diploma di Odontotecnico, Istituto P. Gaslini: 60/60"),
            ("1992-93", "Tirocinio in un laboratorio odontotecnico di Genova"),
            ("1997", "Laurea in Odontoiatria e Protesi Dentaria, Università di Genova: 108/110. Abilitazione nella seconda sessione"),
            ("1998", "Inizio della libera professione a Genova"),
            ("2000-05", "Direttore sanitario di un ambulatorio dentistico"),
            ("2001-08", "Attività in forma associata anche a Rossiglione e San Quirico (GE)"),
            ("2002", "Corso di Chirurgia Anatomica applicata all'Implantologia, Université Claude Bernard, Lione"),
            ("2003", "Perfezionamento universitario «Ultime acquisizioni ed approfondimenti in implantoprotesi», Università di Genova"),
            ("2004", "Perfezionamento universitario in Implantoprotesi, Università di Genova"),
            ("2013", "Esecutore BLSD, Basic Life Support Defibrillation, Genova (rinnovato a Padova nel 2015)"),
            ("2013-14", "Master universitario di II livello in Implantoprotesi, Università di Genova: 110/110"),
            ("2014-15", "Master universitario di II livello in Sedazione ed emergenze in odontoiatria, Università di Padova"),
            ("2015", "Sedazionista presso la Clinica Odontoiatrica Universitaria di Padova"),
            ("2015-16", "Master universitario di II livello in Chirurgia orale e d'urgenza, Università di Pisa"),
            ("2016", "Chirurgo orale presso la Clinica Odontoiatrica di Pisa"),
            ("2017", "Diploma di Ipnologo. Corso di Ipnosi Clinica e Comunicazione Ipnotica, CIICS Torino"),
            ("2018-19", "Master universitario di II livello in Direzione e Management delle Aziende Sanitarie, Università LUM Jean Monnet"),
            ("2021-22", "Master universitario di II livello in Implantologia Digitale, Università di Padova"),
        ],
        pubblicazioni=[
            "U. Piccardo, M. M. Rossini, <i>Carico immediato intraforaminale: tecnica per una realizzazione rapida della protesi provvisoria</i>. Implant Journal 2004; 03, p. 5.",
            "P. Cortella, R. Garrone, U. Piccardo, M. M. Rossini, <i>Teeth in a Day: Placement of Implants with Immediate Load into Fresh Extraction Sites Using Flapless Surgery</i>. Academy of Osseointegration, Program Guide 2004, p. 58.",
        ],
        societa=["A.I.N.O.S., Anestesia Narcodontostomatologica", "A.I.S.O.D., Sedazionisti Odontoiatri", "A.I.O., Associazione Italiana Odontoiatri", "C.I.I.C.S., Ipnosi Clinica Sperimentale"],
        tratta=["implantologia", "chirurgia-orale", "protesi-e-corone", "paura-del-dentista"],
    ),
    dict(
        slug="francesca-gibelli", nome="Dott.ssa Francesca Gibelli",
        ruolo="Ortodonzista · Specialista in Ortognatodonzia · Perfezionata Invisalign",
        albo="Specialista dal 2010",
        sintesi="Specializzata in Ortognatodonzia all'Università di Milano (70/70), con un perfezionamento universitario in tecnica Invisalign. Si occupa di ortodonzia dal 2003.",
        cv=[
            ("1998-2003", "Laurea in Odontoiatria e Protesi Dentaria, Università di Genova: 110/110 e lode, tesi sperimentale in ortodonzia"),
            ("2003", "Abilitazione all'esercizio della professione"),
            ("2003-07", "Medico frequentatore presso la U.O. Ortodonzia dell'Ospedale San Martino"),
            ("2003-04", "Corso annuale di Ortognatodonzia generale. Prof. A. Silvestrini Biavati"),
            ("2003-10", "Libera professione a Genova e Milano, esclusivamente ortodonzia"),
            ("2007-10", "Professore a contratto, Corso di Laurea in Odontoiatria: <i>moderne tecniche ortodontiche nei casi clinici complessi</i>"),
            ("2010", "Specializzazione in Ortognatodonzia, Università di Milano: 70/70, Dir. Prof. G. Farronato"),
            ("2014-15", "Perfezionamento universitario in tecnica Invisalign"),
        ],
        pubblicazioni=[], societa=[],
        tratta=["invisalign-ortodonzia", "estetica-del-sorriso"],
    ),
    dict(
        slug="emanuele-degiovanni", nome="Dott. Emanuele De Giovanni",
        ruolo="Parodontologo e chirurgo orale",
        albo="Odontoiatra dal 2020",
        sintesi="Quattro pubblicazioni scientifiche indicizzate, specializzando in Chirurgia bucco-maxillo-facciale, medico frequentatore alla Maxillo-Facciale del Policlinico San Martino.",
        cv=[
            ("2013", "Laurea in Scienze Motorie, Sport e Salute, Università di Genova"),
            ("2020", "Laurea in Odontoiatria e Protesi Dentaria, Università di Genova: 110/110 con lode e dignità di stampa"),
            ("2020", "Abilitazione alla professione: 60/60"),
            ("2021", "Assegnista di ricerca in Malattie Odontostomatologiche, Università di Genova (DISC)"),
            ("2021", "Tutor didattico, tirocinio clinico. Corso di Laurea in Odontoiatria, Università di Genova"),
            ("2023 →", "Medico frequentatore, U.O. Chirurgia Maxillo-Facciale, Policlinico San Martino"),
            ("2023", "Corso di Chirurgia parodontale e mucogengivale. Prof. G. Zucchelli"),
            ("2024 →", "Specializzando in Chirurgia bucco-maxillo-facciale, Università FACOP, San Paolo (Brasile)"),
            ("2024 →", "Chirurgo orale e implantologo presso lo studio"),
        ],
        pubblicazioni=[
            "Pesce P, Menini M, Santori G, De Giovanni E, Bagnasco F, Canullo L. <i>Photo and plasma activation of dental implant titanium surfaces. A systematic review with meta-analysis of pre-clinical studies.</i> J Clin Med. 2020;9(9):2817.",
            "Menini M, De Giovanni E, Bagnasco F, Delucchi F, Pera F, Baldi D, Pesce P. <i>Salivary micro-RNA and oral squamous cell carcinoma: a systematic review.</i> J Pers Med. 2021;11(2):101.",
            "Delucchi F, De Giovanni E, Pesce P, Bagnasco F, Pera F, Baldi D, Menini M. <i>Framework materials for full-arch implant-supported rehabilitations: a systematic review of clinical studies.</i> Materials. 2021;14:3251.",
            "Pesce P, Del Fabbro M, Menini M, De Giovanni E, Annunziata M, Khijmatgar S, Canullo L. <i>Effects of abutment materials on peri-implant soft tissue health and stability: a network meta-analysis.</i> J Prosthodont Res. 2023.",
        ],
        societa=[],
        tratta=["chirurgia-orale", "implantologia"],
    ),
    dict(
        slug="federico-parodi", nome="Dott. Federico Parodi Baiardi",
        ruolo="Conservativa, endodonzia e protesi",
        albo="Odontoiatra dal 2005",
        sintesi="Laureato in Odontoiatria a Genova nel 2005, si occupa di conservativa ed endodonzia, con formazione in endodonzia al microscopio.",
        cv=[
            ("2005", "Laurea in Odontoiatria e Protesi Dentaria, Università di Genova, e abilitazione alla professione"),
            ("2005-13", "Odontoiatra al Reparto Universitario di Implantoprotesi dell'Ospedale San Martino di Genova"),
            ("2005-13", "Professore a contratto nei corsi di laurea in Odontoiatria (CLOPD) e in Igiene Dentale (CLID)"),
            ("2005-13", "Corsi di conservativa (Mangani, Cerutti, Vanini) e di endodonzia (Marcoli, Malagnino, Cassai, Castellucci, Gorni), con attenzione all'endodonzia microscopica"),
        ],
        pubblicazioni=[], societa=[],
        tratta=["cure-conservative", "protesi-e-corone"],
    ),
    dict(
        slug="ludovica-tuo", nome="Dott.ssa Ludovica Tuo",
        ruolo="Pedodonzia e odontoiatria infantile",
        albo="Albo OMCeO Genova n. 1649",
        sintesi="Si occupa di odontoiatria infantile e, con la Dott.ssa Gibelli, di ortodonzia intercettiva. Con i bambini usa tecniche di PNL e, quando serve, la sedazione con protossido d'azoto.",
        cv=[
            ("2011", "Laurea in Odontoiatria e Protesi Dentaria, Università di Genova: 110/110 e lode"),
            ("2012", "Abilitazione alla professione: 58/60. Iscrizione all'albo OMCeO di Genova, n. 1649"),
            ("2012", "Socia della S.I.O.I., Società Italiana di Odontoiatria Infantile; referente regionale per la Liguria dal 2015"),
            ("2012-14", "Socia della S.I.E., Società Italiana di Endodonzia"),
            ("2017", "Premio «Miglior Poster Scientifico 2017» al IV Congresso Nazionale delle Sezioni Regionali S.I.O.I."),
            ("2017-18", "Master di I livello in Posturologia Clinica, Università di Pisa"),
            ("2018", "Relatrice all'evento formativo BioService, Genova: «La bocca, i denti e tutto il resto del paziente»"),
        ],
        pubblicazioni=[], societa=["S.I.O.I., Società Italiana di Odontoiatria Infantile"],
        tratta=["bambini"],
    ),
    dict(
        slug="gianluca-grasso", nome="Dott. Gianluca Grasso",
        ruolo="Igienista dentale", albo="Laurea in Igiene Dentale",
        sintesi="Igienista dentale laureato a Genova nel 2013, con un master universitario in mantenimento perimplantare.",
        cv=[
            ("2013", "Laurea in Igiene Dentale, Università di Genova: 108/110"),
            ("2014", "Master in Igiene Dentale, Centro MeG Educational, Melegnano"),
            ("2016", "Corso di Patologia Orale, Centro MeG Educational"),
            ("2017", "Corso di implantologia e protesi implantare per igienisti dentali, Studio Prof. Simion, Milano"),
            ("2019", "Master universitario a indirizzo perimplantare, Istituto Stomatologico Toscano"),
            ("2019", "Corso di cariologia, Prof. Sammarco"),
        ],
        pubblicazioni=[], societa=[], tratta=["igiene-e-prevenzione"],
    ),
    dict(
        slug="carmela-pulitano", nome="Dott.ssa Carmela Pulitanò",
        ruolo="Igienista dentale", albo="Laurea in Igiene Dentale",
        sintesi="Detartrasi con gli ultrasuoni, trattamento delle parodontopatie con curette e scaler, sbiancamento alla poltrona e domiciliare.",
        cv=[], pubblicazioni=[], societa=[], tratta=["igiene-e-prevenzione"],
    ),
    dict(
        slug="carlotta-fabiano", nome="Carlotta Fabiano",
        ruolo="Segreteria e amministrazione", albo="",
        sintesi="Diplomata ANDI. Prende gli appuntamenti, segue le pratiche delle convenzioni e dei finanziamenti e aiuta nel recupero delle spese mediche.",
        cv=[], pubblicazioni=[], societa=[], tratta=[],
    ),
    dict(
        slug="erika-carbone", nome="Erika Carbone",
        ruolo="Assistente alla poltrona", albo="", sintesi="Assistente alla poltrona e addetta alla sterilizzazione.",
        cv=[], pubblicazioni=[], societa=[], tratta=[],
    ),
    dict(
        slug="virginia", nome="Virginia La Paglia",
        ruolo="Assistente alla poltrona", albo="", sintesi="Assistente alla poltrona e addetta alla sterilizzazione.",
        cv=[], pubblicazioni=[], societa=[], tratta=[],
    ),
]

TEAM_BY_SLUG = {m["slug"]: m for m in TEAM}
