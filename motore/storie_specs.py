# Copioni dei video "storie" (16-35). Ogni scena: type, dur, parametri, caps = didascalie.
def C(at, lines, y=1480, size=70, st="w", until=None):
    d = dict(at=at, lines=lines, y=y, size=size, st=st)
    if until is not None: d["until"] = until
    return d

def beats(dur, caps, hit=True): return dict(type="beats", dur=dur, caps=caps, hit=hit)
def cta(lines=None):
    d = dict(type="cta", dur=3.4)
    if lines: d["lines"] = lines
    return d
def chat(dur, msgs, caps, typing=None, **kw):
    d = dict(type="chat", dur=dur, msgs=msgs, caps=caps, typing=typing or [], still=dur - 0.3); d.update(kw); return d

SPECS = [
 dict(n=16, slug="sono-le-23-47", scenes=[
   dict(type="lock", dur=3.0, date="martedì 15 dicembre", time="23:47", **{"from": "Martina"}, msg="Ciao! Hai posto domani per un colore?",
        caps=[C(1.25, ["Il tuo salone", "è chiuso."], 1230, 104)]),
   dict(type="clock", dur=3.6, **{"from": "23:47", "to": "08:30"}, msg="Ciao! Hai posto domani per un colore?",
        caps=[C(0, ["Tu dormi."], 440, 104), C(2.05, ["Alle 8:30 ha prenotato", "da un altro salone."], 1300, 70, "wr")], hit=True),
   chat(7.0, [(0.2, "l", "Ciao! Hai posto domani per un colore?", "23:47"),
              (1.6, "r", "Buonasera Martina! Domani ho posto alle 10:00 o alle 15:30. Quale preferisci?", "23:47"),
              (3.2, "l", "15:30 perfetto", "23:48"),
              (4.4, "r", "Fissato: colore domani alle 15:30. Grazie e a domani!", "23:48")],
        [C(1.7, ["Alle 23:47 qualcuno", "ha risposto."], until=4.9), C(5.15, ["Non eri tu."], 1480, 110, "g")], [(0.75, 1.6), (3.65, 4.4)]),
   dict(type="agenda", dur=3.5, date="Mercoledì 16 dicembre", blocks=[(9, 10, "Piega · Anna"), (11, 12.5, "Balayage · Sara"), (14, 15, "Taglio · Luca")],
        new=[(0.3, 15.5, 16.5, "Colore · Martina", "Prenotato da Nova alle 23:48")], caps=[C(1.1, ["E tu non hai toccato", "il telefono."], 1520)]),
   dict(type="compare", dur=3.8, a=("Receptionist", "1.500 € / mese", "Alle 19:00 va a casa."), b=("Nova", "69 € / mese", "Alle 23:47 risponde ancora."),
        caps=[C(2.3, ["Niente ferie. Niente malattia."], 1360, 54)]),
   cta()]),

 dict(n=17, slug="mani-nel-colore", scenes=[
   beats(2.2, [C(0, ["Hai le mani", "nel colore."], 760, 110), C(0.9, ["E il telefono fa così:"], 1000, 56, "n")]),
   dict(type="stack", dur=4.6, items=[(0.1, "WhatsApp", "Giulia", "Hai posto sabato mattina?"), (0.7, "WhatsApp", "Paola", "Quanto costa una piega?"),
        (1.3, "Telefono", "Chiamata persa", "+39 333 ··· ··12"), (1.9, "WhatsApp", "Sara", "Posso spostare a giovedì?"),
        (2.5, "WhatsApp", "Anna", "Ciao! Quanto viene un colore con piega?")],
        caps=[C(3.3, ["«Rispondo dopo.»", "Forse."], 1500, 70, "wr")]),
   chat(7.0, [(0.2, "l", "Hai posto sabato mattina?", "11:02"),
              (1.6, "r", "Buongiorno Giulia! Sabato ho posto alle 9:30 o alle 11:00. Quale preferisci?", "11:02"),
              (3.2, "l", "9:30!", "11:03"),
              (4.4, "r", "Fissato: sabato alle 9:30. Grazie, a sabato!", "11:03")],
        [C(1.7, ["Intanto Nova", "ha già risposto."], until=4.9), C(5.15, ["Tu continua", "a lavorare."], 1480, 90, "g")], [(0.75, 1.6), (3.65, 4.4)]),
   cta()]),

 dict(n=18, slug="di-domenica", scenes=[
   dict(type="lock", dur=3.0, date="domenica", time="10:12", **{"from": "Federica"}, msg="Buongiorno! Martedì riesci a farmi un balayage?",
        caps=[C(1.25, ["È domenica.", "Il salone è chiuso."], 1230, 90)]),
   chat(7.0, [(0.2, "l", "Buongiorno! Martedì riesci a farmi un balayage?", "10:12"),
              (1.6, "r", "Buongiorno Federica! Martedì ho posto alle 9:00 per il balayage. Ti va bene?", "10:12"),
              (3.2, "l", "Perfetto, grazie!", "10:13"),
              (4.4, "r", "Fissato: balayage martedì alle 9:00. Buona domenica!", "10:13")],
        [C(1.7, ["Nova lavora", "anche di domenica."], until=4.9), C(5.15, ["Tu eri a pranzo", "dai tuoi."], 1480, 90, "g")], [(0.75, 1.6), (3.65, 4.4)]),
   dict(type="agenda", dur=3.5, date="Martedì", blocks=[(12, 13, "Piega · Rita"), (14.5, 16, "Colore · Elisa")],
        new=[(0.3, 9, 11.5, "Balayage · Federica", "Prenotato da Nova domenica alle 10:13")], caps=[C(1.1, ["Lunedì sera l'agenda", "è già piena."], 1520)]),
   cta()]),

 dict(n=19, slug="chiamata-persa", scenes=[
   dict(type="call", dur=9.6, ring=2.4, name="+39 347 ··· ··21", initial="?",
        lines=[(2.8, "c", "Buongiorno, volevo prenotare un taglio per venerdì."),
               (4.6, "n", "Certo! Venerdì ho posto alle 15:00 o alle 17:30. Quale preferisce?"),
               (6.6, "c", "Alle 17:30."),
               (7.6, "n", "Perfetto, l'ho segnata. Le arriva la conferma su WhatsApp.")],
        caps=[C(0.3, ["Squilla. E hai la cliente", "in poltrona."], 1450, 64, until=2.3)], still=9.3),
   beats(2.8, [C(0, ["Nessuna chiamata persa."], 800, 76), C(1.0, ["Nessun «ti richiamo dopo»."], 940, 60, "g")]),
   cta(["Nova risponde al telefono", "e su WhatsApp, 24 ore su 24."])]),

 dict(n=20, slug="quanto-costa-un-colore", scenes=[
   dict(type="stack", dur=4.4, items=[(0.1, "WhatsApp", "Laura", "Quanto costa un colore?"), (0.6, "WhatsApp", "Marta", "Quanto costa un colore?"),
        (1.1, "WhatsApp", "Ilaria", "Ciao, quanto costa un colore?"), (1.6, "WhatsApp", "Sonia", "Quanto costa il colore?"),
        (2.1, "WhatsApp", "Teresa", "Info prezzo colore?")],
        caps=[C(2.9, ["La stessa domanda.", "Ogni. Santa. Settimana."], 1480, 70, "wr")], hit=True),
   chat(7.2, [(0.2, "l", "Ciao, quanto costa un colore?", "18:40"),
              (1.6, "r", "Ciao Laura! Il colore è 40 €, con la piega 59 €. Vuoi che ti fissi un appuntamento?", "18:40"),
              (3.4, "l", "Sì, giovedì pomeriggio?", "18:41"),
              (4.6, "r", "Giovedì alle 16:00 è libero. Te lo segno?", "18:41")],
        [C(1.7, ["Nova legge il tuo listino."], until=5.0), C(5.3, ["E risponde", "con i tuoi prezzi."], 1480, 80, "g")], [(0.75, 1.6), (3.9, 4.6)]),
   cta()]),

 dict(n=21, slug="cliente-che-disdice", scenes=[
   beats(2.6, [C(0, ["Cliente che disdice", "alle 8 di mattina."], 760, 90), C(1.1, ["= un buco in agenda."], 960, 70, "r")]),
   chat(7.0, [(0.2, "l", "Scusami, oggi non riesco a venire", "08:02"),
              (1.6, "r", "Buongiorno Chiara, nessun problema! Vuoi spostarlo? Ho venerdì alle 11:00 o sabato alle 10:00.", "08:02"),
              (3.4, "l", "Venerdì alle 11 va benissimo", "08:03"),
              (4.6, "r", "Fatto: spostato a venerdì alle 11:00. Grazie e a presto!", "08:03")],
        [C(1.7, ["Nova non lo annulla", "e basta."], until=5.0), C(5.3, ["Lo sposta."], 1480, 110, "g")], [(0.75, 1.6), (3.9, 4.6)]),
   dict(type="agenda", dur=3.4, date="Venerdì", blocks=[(9, 10.5, "Colore · Paola"), (14, 15, "Taglio · Gino"), (15.5, 16.5, "Piega · Rosa")],
        new=[(0.3, 11, 12, "Piega · Chiara", "Spostato da Nova alle 08:03")], caps=[C(1.1, ["Cliente non persa."], 1520, 76)]),
   cta()]),

 dict(n=22, slug="hai-fatto-il-conto", scenes=[
   beats(1.8, [C(0, ["Hai mai fatto", "questo conto?"], 900, 110)]),
   dict(type="count", dur=4.6, items=[(0.2, "Receptionist", 0, 18000, "€ / anno", "1.500 € al mese × 12", "w"),
                                      (1.7, "Nova", 0, 697, "€ / anno", "piano annuale GlowTech", "g")],
        caps=[C(3.2, ["E non va in ferie ad agosto."], 1300, 56)]),
   beats(3.4, [C(0, ["Ma la differenza vera", "non sono i soldi."], 760, 80), C(1.4, ["È che alle 23:47", "Nova risponde ancora."], 1000, 80, "g")]),
   cta()]),

 dict(n=23, slug="cliente-che-non-si-presenta", scenes=[
   beats(2.6, [C(0, ["La cliente che", "non si presenta"], 760, 96), C(1.0, ["ti lascia la poltrona vuota."], 960, 62, "r")]),
   chat(6.6, [(0.2, "r", "Ciao Elena! Ti ricordiamo l'appuntamento di domani alle 10:00 per colore e piega.", "18:00", "btn"),
              (2.4, "l", "CONFERMO", "18:12"),
              (3.4, "r", "Perfetto Elena Rossi, ti aspettiamo in salone!", "18:12")],
        [C(0.9, ["Nova manda il promemoria", "il giorno prima."], until=3.9), C(4.2, ["Se non può venire,", "lo sposta subito."], 1480, 76, "wg")], [(2.7, 3.4)]),
   cta()]),

 dict(n=24, slug="cliente-turista", scenes=[
   dict(type="lock", dur=3.0, date="venerdì", time="21:30", **{"from": "Emma"}, msg="Hi! Do you have time for a blow-dry tomorrow?",
        caps=[C(1.25, ["Turista.", "Scrive in inglese."], 1230, 96)]),
   chat(6.8, [(0.2, "l", "Hi! Do you have time for a blow-dry tomorrow?", "21:30"),
              (1.6, "r", "Good evening Emma! Tomorrow I have 10:30 or 16:00 available. Which one works for you?", "21:30"),
              (3.4, "l", "16:00 please!", "21:31"),
              (4.6, "r", "Booked: blow-dry tomorrow at 16:00. See you!", "21:31")],
        [C(1.7, ["Nova risponde", "nella sua lingua."], until=5.0), C(5.3, ["E l'appuntamento", "è in agenda."], 1480, 80, "g")], [(0.75, 1.6), (3.9, 4.6)]),
   beats(2.8, [C(0, ["Inglese, francese, spagnolo,", "tedesco…"], 820, 66), C(1.0, ["Tu non devi tradurre niente."], 1000, 62, "g")]),
   cta(["Nova risponde ai tuoi clienti", "nella loro lingua, 24 ore su 24."])]),

 dict(n=25, slug="hey-nova-in-macchina", scenes=[
   beats(2.2, [C(0, ["Sei in macchina."], 800, 100), C(0.9, ["Il salone ha appena chiuso."], 960, 60, "n")]),
   dict(type="orb", dur=8.6, lines=[(0.4, "u", "Hey Nova, com'è andata oggi?"),
                                    (2.0, "n", "Oggi 14 clienti e 980 € di incasso. Domani hai due buchi, alle 15 e alle 17."),
                                    (4.8, "u", "Prepara una promo per riempirli."),
                                    (6.2, "n", "Fatto. Te la faccio vedere e la mando quando mi dai l'ok.")], still=8.3),
   beats(2.6, [C(0, ["Il gestionale"], 820, 90), C(0.6, ["che ti risponde a voce."], 940, 80, "g")]),
   cta(["Hey Nova: il tuo salone", "ti risponde a voce."])]),

 dict(n=26, slug="whatsapp-alle-7-30", scenes=[
   dict(type="stack", dur=4.4, top=420, items=[(0.3, "WhatsApp", "Giorgia", "Ci sei sabato?"), (0.8, "WhatsApp", "Lucia", "Mi sposti a domani?"),
        (1.3, "WhatsApp", "Anna", "Quanto costa la cheratina?"), (1.8, "WhatsApp", "Silvia", "Hai posto oggi pomeriggio?"),
        (2.3, "WhatsApp", "Roberta", "Buongiorno! Per un taglio?")],
        caps=[C(0, ["Apri WhatsApp alle 7:30."], 260, 60), C(3.1, ["E la giornata parte", "già in ritardo."], 1500, 70, "wr")], hit=True),
   beats(1.5, [C(0, ["Con Nova invece:"], 900, 96, "g")]),
   dict(type="check", dur=5.0, title="Mentre dormivi:", items=[(0.3, "Tutte le clienti hanno risposta"), (0.9, "3 appuntamenti fissati"),
        (1.5, "1 spostamento gestito"), (2.1, "Promemoria di oggi inviati")],
        caps=[C(3.2, ["Tu prendi il caffè."], 1300, 80, "g")]),
   cta()]),

 dict(n=27, slug="colore-in-posa", scenes=[
   beats(2.6, [C(0, ["Colore in posa:", "35 minuti."], 760, 100), C(1.1, ["La poltrona accanto è vuota."], 970, 60, "r")]),
   dict(type="agenda", dur=4.6, date="Giovedì", hours=(14, 18), blocks=[(15, 16.25, "Colore · Lisa", 1, (15.25, 15.85)), (16.5, 17.5, "Piega · Ada", 0)],
        new=[(0.6, 15.3, 15.75, "Taglio · Marco", "Incastrato da Nova", 2)],
        caps=[C(1.6, ["Nova conosce i tempi di posa", "e incastra un taglio veloce."], 1500, 56)]),
   beats(2.6, [C(0, ["35 minuti vuoti"], 800, 90), C(0.8, ["diventano incasso."], 930, 90, "g")]),
   cta()]),

 dict(n=28, slug="due-amiche", scenes=[
   chat(7.2, [(0.2, "l", "Ciao! Siamo in due, sabato alle 10 per una piega?", "19:20"),
              (1.6, "r", "Buonasera! Sabato alle 10:00 vi prendo entrambe, con due collaboratrici. Mi dite nome e cognome di tutte e due?", "19:20"),
              (3.6, "l", "Giulia Neri e Marta Bianchi", "19:21"),
              (4.8, "r", "Fissate: Giulia e Marta, sabato alle 10:00. A sabato!", "19:21")],
        [C(1.7, ["Due clienti,", "stessa ora."], until=5.2), C(5.5, ["Nova le incastra."], 1480, 90, "g")], [(0.75, 1.6), (4.1, 4.8)]),
   dict(type="agenda", dur=3.6, date="Sabato", hours=(9, 13), blocks=[(9, 10, "Taglio · Ugo", 0), (11.5, 12.5, "Colore · Nina", 0)],
        new=[(0.3, 10, 11, "Piega · Giulia", "Nova", 1), (0.6, 10, 11, "Piega · Marta", "Nova", 2)],
        caps=[C(1.3, ["Due appuntamenti separati.", "Zero telefonate."], 1500, 62, "wg")]),
   cta()]),

 dict(n=29, slug="foto-cambio-look", scenes=[
   chat(7.0, [(0.2, "l", "", "20:05", "photo"),
              (1.0, "l", "Si può fare questo biondo?", "20:05"),
              (2.4, "r", "Che bella idea! Per un cambio colore così ti faccio contattare dalla titolare, così lo valutate insieme.", "20:05")],
        [C(0.6, ["Ti manda la foto", "di un cambio look."], until=4.0), C(4.3, ["Nova sa", "quando fermarsi."], 1480, 90, "g")], [(1.5, 2.4)], bottom=1360),
   beats(3.0, [C(0, ["Il cambio look", "lo valuti tu."], 780, 96), C(1.2, ["Non un'intelligenza artificiale."], 980, 56, "g")]),
   cta()]),

 dict(n=30, slug="cliente-in-poltrona", scenes=[
   beats(2.8, [C(0, ["Smetti di rispondere", "a WhatsApp con la", "cliente in poltrona."], 860, 84)]),
   beats(3.6, [C(0, ["Lei se ne accorge."], 720, 84), C(1.3, ["E chi aspetta la risposta", "se ne accorge pure."], 940, 66, "r")], hit=False),
   chat(6.0, [(0.2, "l", "Hai posto domani?", "16:10"),
              (1.4, "r", "Buongiorno! Domani alle 11:00 o alle 17:00. Quale preferisci?", "16:10"),
              (2.8, "l", "11!", "16:11"),
              (3.8, "r", "Fissato, grazie e a domani!", "16:11")],
        [C(4.3, ["Lascia rispondere Nova."], 1480, 80, "g")], [(0.6, 1.4), (3.2, 3.8)]),
   cta()]),

 dict(n=31, slug="vigilia-di-natale", scenes=[
   dict(type="lock", dur=3.0, date="giovedì 24 dicembre", time="22:10", **{"from": "Valentina"}, msg="Hai posto il 31 per una piega? È per la cena!",
        caps=[C(1.25, ["Vigilia di Natale.", "Salone chiuso."], 1230, 92)]),
   chat(7.0, [(0.2, "l", "Hai posto il 31 per una piega? È per la cena!", "22:10"),
              (1.6, "r", "Buonasera Valentina! Il 31 ho posto alle 9:30 o alle 14:00. Quale preferisci?", "22:10"),
              (3.2, "l", "9:30!", "22:11"),
              (4.4, "r", "Fissata: piega il 31 alle 9:30. Buon Natale!", "22:11")],
        [C(1.7, ["Nova lavora", "anche a Natale."], until=4.9), C(5.15, ["Tu goditi la cena."], 1480, 90, "g")], [(0.75, 1.6), (3.65, 4.4)]),
   cta()]),

 dict(n=32, slug="il-vocale", scenes=[
   chat(7.4, [(0.2, "l", "0:14", "13:20", "voice"),
              (2.0, "r", "Ciao Sofia! Ho capito: taglio e piega giovedì pomeriggio. Ti va bene alle 16:00?", "13:21"),
              (3.8, "l", "Perfetto!", "13:21"),
              (5.0, "r", "Fissato: giovedì alle 16:00. Grazie, a giovedì!", "13:21")],
        [C(0.4, ["Ti mandano un vocale", "di 14 secondi."], until=1.8), C(2.1, ["Nova lo ascolta."], 1480, 80, until=5.3), C(5.6, ["E prenota."], 1480, 110, "g")],
        [(0.9, 2.0), (4.3, 5.0)]),
   beats(2.4, [C(0, ["Anche mentre tu"], 820, 80), C(0.5, ["stai facendo una piega."], 940, 80, "g")]),
   cta()]),

 dict(n=33, slug="sei-in-vacanza", scenes=[
   beats(2.6, [C(0, ["Sei in vacanza."], 780, 110), C(0.9, ["Il tuo salone no."], 940, 96, "g")]),
   dict(type="check", dur=5.2, title="Mentre eri via, Nova ha:", items=[(0.3, "Risposto a tutte le clienti"), (0.9, "Fissato gli appuntamenti"),
        (1.5, "Spostato chi aveva un imprevisto"), (2.1, "Mandato i promemoria")],
        caps=[C(3.2, ["Tu torni con", "l'agenda piena."], 1320, 76, "wg")]),
   cta()]),

 dict(n=34, slug="il-conto-del-tempo", scenes=[
   dict(type="count", dur=5.0, top=380, step=330, items=[(0.3, "Minuti al giorno su WhatsApp", 0, 60, "min", "se rispondi a 30 messaggi da 2 minuti", "w"),
        (1.6, "Ore a settimana", 0, 6, "ore", "su 6 giorni di lavoro", "w"),
        (2.9, "Ore all'anno", 0, 288, "ore", "su 48 settimane", "r")],
        caps=[C(0, ["Facciamo un conto."], 290, 56)], hit=True),
   beats(3.2, [C(0, ["Sei settimane di lavoro"], 780, 80), C(0.6, ["passate a scrivere", "su WhatsApp."], 940, 80, "r")]),
   cta(["Nova risponde al posto tuo.", "Tu torni a fare il tuo lavoro."])]),

 dict(n=35, slug="cose-che-non-farai-piu", scenes=[
   beats(2.0, [C(0, ["Cose che", "non farai più:"], 900, 110)]),
   dict(type="check", dur=6.0, top=380, strike=True, items=[(0.2, "Rispondere a WhatsApp di sera"), (0.8, "Richiamare chi non hai sentito"),
        (1.4, "Ricordare gli appuntamenti"), (2.0, "Inseguire chi disdice"), (2.6, "Tradurre per i turisti")],
        caps=[C(3.6, ["Le fa Nova.", "24 ore su 24."], 1300, 86, "wg")]),
   cta()]),
]
