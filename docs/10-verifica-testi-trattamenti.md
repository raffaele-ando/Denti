# Riscrittura di build/trattamenti.py: rapporto

Ho modificato solo `build/trattamenti.py`. `make.py` compila (19 pagine). `check_copy.py` non segnala nessun difetto nelle pagine `trattamenti/*`: le segnalazioni che restano riguardano studio.html, team.html e i nomi dei clinici generati dal template. `check.py` non trova link rotti. La ricerca dei pattern vietati dà una sola corrispondenza, `spessore` dentro «spesso», nella nota fotografica `hero_media`, che non viene pubblicata. Tutti i prezzi in `prezzi` coincidono con tariffario.txt. Ho usato i nomi delle voci del tariffario («Prima visita o preventivo lavori», «Capsula su impianto», «Ridevitalizzazione», «Pulizia denti, detartrasi professionale», «Overdenture» senza l'aggiunta «su impianti»). Il grassetto resta solo come etichetta a inizio voce nell'elenco delle malocclusioni. Sei h1 su dieci hanno ancora l'accento, sempre su una cifra, un nome proprio o un termine tecnico.

---

## 1. Paura del dentista
**Tolto perché non risulta dalle fonti**
- Tutto il paragrafo «Il corpo reagisce prima che tu possa decidere… un'anestesia che non ha funzionato, un medico che non si è fermato…» (psicologia inventata).
- «Effetto: Reversibile, esci dallo studio autonomo»; «puoi guidare e tornare al lavoro»; «Cinque minuti di ossigeno puro»; «Nel giro di 2–3 minuti arriva una sensazione di leggerezza».
- «Adatta a: Tutti» e «Costo: Su richiesta» nei keyfacts.
- La colonna «Probabilmente non serve se…» contraddiceva la fonte, che dice «SEMPRE, su TUTTI per OGNI INTERVENTO».
- «Nessuna sorpresa: è metà del lavoro.» e «No, ed è il punto.»
- «gestita direttamente senza appoggiarsi a un anestesista esterno», scritto in negativo: ora la frase è in positivo.
- «La sedazione si può concordare già per la prima seduta» (E21).
- «La comunicazione ipnotica riduce l'ansia prima ancora che serva un farmaco».
- «Il ricordo di anestesie che non funzionavano spesso nasce da un'ansia…».
- Il link `../studio.html#virtuale` non esisteva: ora punta a `#tour`.

**Aggiunto dalle fonti**
- Controindicazioni al protossido (protossido.txt): primi 3 mesi di gravidanza, antidepressivi, infezioni polmonari acute, tossicodipendenza, gravi malattie mentali. Ora sono la colonna destra del blocco «fit».
- Usi del protossido: igiene, impronte con riflesso del vomito, curettage, sondaggio delle tasche, pazienti a rischio, disabili per evitare l'anestesia generale.
- Sedazione endovenosa (sedazione.txt): anamnesi nello stesso giorno, nessuna sospensione dei farmaci, colazione leggera, accompagnatore necessario, non indicata nei bambini né negli adulti con gravi disabilità cognitive. La sedazione profonda si fa per legge solo in sala operatoria con l'anestesista.
- Il protossido non viene metabolizzato e si elimina con il respiro. Ansiolisi orale con benzodiazepine, indicata per le procedure brevi.
- Soci AISOD e CIICS.
- Prezzo: la sedazione non è nel tariffario («per le altre tariffe rivolgersi alla segreteria»).

**Dubbi**
- Il diagramma `ansia` in ui.py porta la nota «Rappresentazione qualitativa dell'esperienza riferita dai pazienti». Non ha una fonte e non ho potuto modificarla.

## 2. Implantologia
**Tolto**
- «La TAC si fa qui, nella stessa visita» (E16) e «senza uscire dallo studio».
- Keyfacts «45–90′ per impianto singolo» e «Osteointegrazione 8–12 sett.»; «nell'arco di due o tre mesi».
- «Abbiamo inserito…»: ora il dato è attribuito al Dott. Piccardo, come nella fonte.
- «L'intero percorso resta in studio».
- «non resti mai senza denti» (E19).
- «Nessuna spedizione, nessuna attesa, ritocchi immediati»; «le modifiche si fanno mentre sei sulla poltrona».
- «Gli impianti inseriti in questo studio nei primi anni Duemila sono in gran parte ancora in funzione» (E7).
- «gonfiore per 2–3 giorni».
- «Nella maggior parte dei casi sì» (diabete e anticoagulanti).
- «Il fumo è molto elevato…».
- «A parità di costo su un singolo elemento, l'impianto è quasi sempre la scelta più conservativa». Non regge: un ponte su tre elementi costa più di un impianto.
- «Tre master, l'ultimo in implantologia digitale» (D7): ora elenco i titoli senza contarli.
- «dati della letteratura internazionale»: la fonte dà le percentuali senza attribuirle.
- «1.540 € per un dente singolo completo… 43 € al mese».

**Aggiunto**
- Carico immediato computer-guidato, «Tutto in un giorno», su un dente o sull'arcata. Arcata in composito pressato su fibra di carbonio in 24–48 ore dalle estrazioni. Condizioni: niente infiammazioni o ascessi, ottima igiene, masticazione prudente nei mesi successivi.
- Titanio al 99%, superficie trattata in modo diverso secondo il produttore. Osteointegrazione spiegata con il paragone della frattura.
- Sostituzione dell'impianto non integrato: più lungo o più largo, anche nella stessa seduta.
- Impianti usati come ancoraggio ortodontico; protesi totale su 4 impianti con attacchi a bottone.
- Rialzo del seno con osso sintetico o del paziente; prelievi intraorali; «scelta meno invasiva a parità di risultato».
- Il laboratorio esegue «lavorazioni con il paziente in studio» (fonte: laboratorio.txt).

**Da decidere o verificare**
- **Il perno per impianto (270 €)** è una voce a parte nel tariffario. Il vecchio «1.540 € per dente completo» lo escludeva. Va chiesto allo studio se il perno serve sempre: se sì, il dente completo costa 1.810 €. Il diagramma `prevenzione` e il diagramma `carie` (ui.py) riportano ancora 1.540 €.
- **`caso="riabilitazione"`**: il caso di componenti.py, «Corone in zirconia sugli incisivi… sei sedute in quattro mesi», non è un caso implantare (E3) e ha tempi inventati. È in componenti.py, quindi non l'ho toccato. Va corretto lì, oppure va messo `caso=None` qui.

## 3. Invisalign e ortodonzia
**Tolto**
- «Il trattamento parte da una scansione tridimensionale della bocca». La fonte dice altro: impronta di precisione spedita ad Align, che la scansiona.
- «20–22 ore al giorno… È l'unico vero requisito».
- «Mangi quello che vuoi… le metti in tasca».
- «Quasi nulla» (visibilità).
- «progettato al millesimo»; «il numero esatto di mascherine e la durata già stabiliti».
- «I controlli in studio sono diradati: meno appuntamenti dell'apparecchio fisso».
- «è la parte del trattamento che si sottovaluta più spesso».
- «Nessun anticipo obbligatorio»: l'acconto 0 è solo l'esempio della pagina finanziamenti.
- «Dal 2003 si occupa esclusivamente di ortodonzia»: la fonte dice 2003–2010.
- «da pochi mesi fino a 18–24 mesi».
- «Molti pazienti la descrivono come più tollerabile».
- «la maggior parte dei pazienti che trattiamo ha fra i 25 e i 55 anni» (E5).
- «Sistema originale» con il richiamo implicito al «solo l'originale» (frecciata ai concorrenti).
- «oltre 2 milioni di pazienti»: il dato della fonte è vecchio, oggi Align dichiara molto di più. L'ho tolto invece di pubblicare un numero datato.

**Aggiunto**
- ICE, attacchi linguali (con la FAQ «alcuni movimenti sono più rapidi»), Damon self-ligating, ortodonzia preprotesica, intercettiva e funzionale.
- Le 5 malocclusioni con la descrizione della fonte.
- Radiografie ortodontiche in sede: panoramica pediatrica, teleradiografia, rx del carpo.
- Ortodonzia intercettiva fatta dalla Dott.ssa Tuo con la Dott.ssa Gibelli.
- Il titolo di professoressa a contratto non è stato usato.

**Dubbi**
- Il diagramma `allineatori` (ui.py) dice «circa venti mascherine» e «il ClinCheck la fotografa»: nessuna fonte.
- `caso="ortodonzia"` riporta «diciotto mesi, controlli ogni sei settimane» (E3), sempre in componenti.py.
- Lo step «Contenzione» e la FAQ sugli attachment in composito sono nozioni cliniche generali, non presenti nelle fonti.

## 4. Estetica del sorriso
**Tolto**
- «progettati sulla proporzione del viso», «il colore si fissa prima», «Prova estetica prima della cementazione definitiva» (E27).
- «Estetica anche in chirurgia: gengivectomia» (E26).
- «spesso richiedono una preparazione minima o nulla».
- «l'igiene restituisce due o tre gradazioni».
- «Da uno a tre anni» (durata dello sbiancamento).
- Sensibilità «24–48 ore»: la fonte dice 2–3 giorni.
- «Il colore non risponde allo sbiancamento (tetracicline, denti devitalizzati)». I devitalizzati contraddicevano la fonte, che prevede lo sbiancamento interno.
- «il bianco più chiaro del catalogo è quasi sempre quello sbagliato».
- «Chi salta i primi due passaggi… si ritrova a rifare tutto».
- «Prove e ritocchi cromatici si fanno mentre sei in studio, non a distanza di settimane».
- Il contenuto attribuito al workshop Lumineers («diagnosi, selezione del caso, smile design…»).

**Aggiunto**
- Lumineers: porcellana Cerinate, senza frese né anestesia, nel 90% dei casi nessuna struttura sensibile rimossa, garanzia di 10 anni con certificato, indicazioni.
- Sbiancamento: in studio al 35–38% con LED; a casa all'8–15%, 2–4 ore al giorno per 10–15 giorni; interno per i devitalizzati.
- Igiene prima dello sbiancamento; i restauri non sbiancano e vanno rifatti.
- Irritazione gengivale reversibile.
- La Dott.ssa Pulitanò esegue gli sbiancamenti.

**Da decidere**
- **Chi fa le faccette?** L'attestato Lumineers compare sulla pagina della Dott.ssa Gibelli (REPORT B5, dall'immagine), mentre `clinico` è il Dott. Piccardo. Ho attribuito l'attestato alla Gibelli: va confermato. Forse anche `clinico` va cambiato.
- Il prezzo delle Lumineers non è nel tariffario. Il video «Sbiancamento in 1 ora a 80 €» non coincide con i 275 € del tariffario: non l'ho usato.

## 5. Protesi e corone
**Tolto**
- «Il laboratorio è a pochi metri dalla poltrona».
- «una prova si fa nella stessa seduta, un ritocco cromatico si esegue sul momento e una protesi rotta si ripara in giornata, senza spedizioni» (E17).
- «fresate in pochi minuti».
- «Nessun invio, nessuna settimana di attesa».
- «Prove immediate, riparazioni in giornata» (breve).
- «ancorata su due o quattro impianti» (D12): la fonte dice 4.
- «spesso bastano due impianti»; «Serve una soluzione intermedia in tempi brevi».
- «Chi ha il riflesso del vomito lo nota subito».
- «il manufatto torna in bocca nella stessa giornata».
- «La zirconia moderna è traslucida e viene caratterizzata a mano… averlo in studio conta».
- «Molti anni».
- «l'inferiore è il problema classico».
- «si torna a masticare cibi che…».

**Aggiunto**
- Indicazioni e materiali delle corone (capsule.txt); fasi, provvisoria, scala colori, prova allo specchio con luci diverse.
- Il palato e l'effetto ventosa.
- Protesi totale su 4 impianti con attacchi a bottone.
- Scheletrato in Cr-Co-Mo, 10 volte più sottile, copre il 15% del palato.
- Nylon: ganci color gengiva o trasparenti, ipoallergenico, resistente alle cadute, economico.
- Il Dott. Piccardo è odontotecnico (Gaslini 1992, 60/60; tirocinio 1992–93).
- La corona staccata non va cementata da soli; controlli di solito ogni sei mesi.
- Voci di prezzo aggiunte: provvisoria, protesi parziale con ganci, ribasatura.

**Dubbio**
- Lo scanner intraorale (step 1 e diagramma «Scansione / impronta digitale» in ui.py) compare solo tra le parole chiave SEO del vecchio sito («impronta con scanner intraorale») e nel video sull'odontoiatria digitale. Va confermato che lo studio ce l'ha.

## 6. Otturazioni e devitalizzazioni
**Tolto**
- Keyfacts «1 seduta» e «1–2 sedute» (C37).
- «quasi sempre preferibile a qualunque cosa».
- «il trattamento più temuto e più frainteso».
- «il dolore che i pazienti associano… è quello che avevano prima».
- «Saltare questo passaggio è la causa più frequente di frattura».
- «spesso senza anestesia».
- «il costo si moltiplica».
- «Il dolore al caldo non passa e si allevia col freddo».
- «molari fino a tre o quattro canali».
- «La corona lo cercia», refuso.

**Aggiunto**
- Solo materiale bianco; mordenzatura e adesivo; intarsi per le cavità posteriori estese (C36).
- Le fasi complete della devitalizzazione: localizzatore d'apice, sistemi di ingrandimento, ipoclorito, guttaperca, radiografia di controllo.
- Un dente devitalizzato sente ancora la pressione; ridevitalizzazione con probabilità di successo più basse; sbiancamento interno.
- Formazione del Dott. Parodi Baiardi in conservativa ed endodonzia microscopica.
- Perno moncone e ricostruzione preprotesica nei prezzi.

## 7. Chirurgia orale e parodontologia
**Tolto**
- «Un ottavo incluso nell'osso richiede in genere 20–40 minuti» (E6).
- «La TAC allunga la preparazione e accorcia l'intervento».
- «la prima causa di perdita dei denti negli adulti».
- «quattro pubblicazioni indicizzate»: una delle quattro non ha PMID.
- «Personale formato BLSD» (E33): il BLSD è documentato solo per il Dott. Piccardo. Ora si cita la riunione mensile con esercitazioni.
- «Sì, ed è una delle indicazioni più frequenti».
- «Gonfiore massimo 24–48 ore…»; «niente sforzi il primo giorno».
- «non fra sei mesi».
- «pianificate sulla TAC prima di iniziare» nell'h1.

**Aggiunto**
- Criteri della fonte per i denti del giudizio: inclusione totale senza danni, quindi non si estraggono; inclusione parziale, quindi rischio di carie; rizolisi del secondo molare; non causano affollamento; panoramica consigliata dopo i vent'anni.
- «Tutte le estrazioni, anche le più complesse, in ambulatorio» (h1).
- Innesti attribuiti al Dott. Piccardo, come nella fonte, con l'osso sintetico.
- Laurea del Dott. De Giovanni (2020, lode e dignità di stampa); in studio dal 2024.

## 8. Igiene e prevenzione
**Tolto**
- «Il controllo delle mucose / screening del cancro del cavo orale è compreso nella seduta» (E24, in breve, meta, lead, keyfacts e intro).
- «Un'ora» (D13): ora «almeno 45 minuti».
- «Ogni 3–4 mesi se…» e «sondaggio parodontale» in ogni seduta (E25).
- «200 euro all'anno… costano 130 euro invece di 1.540».
- «costa meno delle cure che evita» (h1-slogan).
- «Il mantenimento igienico non è opzionale…».
- «Nella maggior parte dei casi… chiedilo, non è una richiesta insolita».
- «L'igiene è uno dei trattamenti in cui la sedazione è più richiesta».
- «due o tre gradazioni».
- «Il percorso completo è documentato».

**Aggiunto**
- Protocollo in 7 punti (igiene.txt) con la fluoroprofilassi con ionoforesi.
- Tecnica di Bass modificata; sensibilità temporanea dopo gli ultrasuoni.
- Gengivite reversibile e parodontite irreversibile, con i segni di ciascuna.
- Master perimplantare e corso implantologia del Dott. Grasso.
- Competenze reali della Dott.ssa Pulitanò; autoclavi a 135 °C per 15 minuti.

## 9. Bambini
**Tolto**
- Il protocollo inventato (E22): «La prima volta la dedichiamo interamente…», «le cure cominciano all'appuntamento dopo», «Nessuno strumento nella prima mezz'ora», «Nella prima visita il genitore entra sempre».
- «Sigillature dei solchi» (E23).
- «Mio figlio ha paura perché ho paura io… Succede spesso».
- «È un problema che si paga dieci anni dopo»; «causa numero uno».
- «accessibilità totale con passeggino».
- «Se si blocca, si riprova un'altra volta».

**Aggiunto**
- Occhiali video con cartoni, staff formato in PNL, comunicazione ipnotica, sala operativa allestita per i bambini (C33).
- Curriculum della Dott.ssa Tuo: laurea 2011 con lode, SIOI dal 2012, referente Liguria dal 2015, premio poster 2017.
- Logopedia, fluoroprofilassi utile anche in gravidanza, angolo bimbi con tavolini e tappetini.

**Dubbio**
- Il diagramma `bimbo` (ui.py) ha le etichette «Si guarda / Si conta / Si spiega / Si torna». Ho riscritto gli step con contenuti presenti nelle fonti, che non implicano una «prima visita senza cure». La sequenza resta però un'impaginazione, non un protocollo dichiarato dallo studio.

## 10. Urgenze
**Tolto**
- «Se hai male oggi, chiama adesso».
- «mal di denti oggi» (meta_title).
- «I pazienti già in cura hanno un numero di reperibilità attivo anche fuori orario»: la fonte dice solo «reperibile anche in urgenza».
- «Più presto chiami… più è probabile trovare spazio».
- «Le urgenze si accolgono anche se non ci hai mai visto prima» (E13).
- «Con un dolore in corso resti qui fino alla diagnosi», «nello stesso momento» (E14).
- «Anche in urgenza il preventivo si fa prima di iniziare. Il dolore non è mai una ragione…» (E15).
- «Tutto il personale è formato».
- «turbina, micromotore, aspirazione e siringa aria-acqua»: non era l'attrezzatura della fonte.
- «Il riunito sta in una valigia»; «Se un dente salta via» (registro).
- «chiama, non aspettare lunedì».

**Aggiunto**
- Attrezzatura reale del riunito portatile.
- Il permesso della direzione sanitaria per le case di cura (C34); il supplemento di 150 € come riga di prezzo.
- La corona staccata non va cementata da soli.
- Parcheggio: 3 posti gratuiti su prenotazione, priorità a disabili e famiglie con bimbi piccoli, parcheggi a pagamento in via Maragliano, via Malta e piazza della Vittoria (C8).
- Brignole a 5 minuti a piedi.

**Da decidere**
- **Orari (D1):** ho usato «lunedì–sabato 8:00–20:30», l'intestazione di tutte le pagine originali. La home originale dice 20:00, il JSON-LD dice lun–ven 8:30–20:00 e sab 9:00–18:00. Va confermato con lo studio, compresa la FAQ «il sabato stesso orario».
- Il primo soccorso per il dente espulso è una nozione generale, non dello studio. Il diagramma in ui.py dice «entro 30–60 minuti»; il testo dice «possibilmente entro un'ora».
- Il cellulare 3474268916 compare nell'intestazione delle pagine originali accanto al Direttore Sanitario, ma nessuna fonte dice che è il numero di reperibilità. Non l'ho pubblicato.

---

## Problemi fuori da trattamenti.py (non modificati)
- componenti.py `CASI`: «sei sedute in quattro mesi», «diciotto mesi, controlli ogni sei settimane» (E3). Il caso «riabilitazione» è mostrato sulla pagina implantologia ma non è un caso implantare.
- ui.py, diagrammi:
  - `prevenzione`: 1.540 € senza il perno;
  - `carie`: «estrazione o 1.540 €»;
  - `allineatori`: «circa venti mascherine»;
  - `ansia`: nota «esperienza riferita dai pazienti»;
  - `dente-espulso`: 30–60 minuti.
- pagine_interne.py, template: il titolo FAQ «Le domande che ci fanno più spesso» contiene «spesso»; la sezione prezzo promette «un preventivo scritto con le lavorazioni una per una, i tempi previsti e il totale».
