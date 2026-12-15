# Testi e calendario dei video "storie" 16-35 (pubblicazione alle 20:30, ora di Roma).
import json
TAGS = "#gestionaleparrucchieri #softwareparrucchieri #parrucchieri #esteticiste #saloneparrucchiere #glowtech"
CTA = "💬 Commenta NOVA e ti mando la demo gratuita.\n👉 Prova GlowTech gratis 3 giorni: link in bio."
P = [
 ("2026-12-21", 16, "Sono le 23:47 e una cliente ti scrive. Tu dormi. 😴", "Domani prenota da chi le risponde prima. Con GlowTech risponde Nova, anche di notte, e l'appuntamento finisce in agenda.", "#whatsappbusiness #receptionist", "Sono le 23:47: chi risponde alla tua cliente?", "Il salone è chiuso, Nova no"),
 ("2026-12-22", 17, "Hai le mani nel colore e il telefono non smette di vibrare. 📱", "«Rispondo dopo» spesso vuol dire mai. Nova risponde subito su WhatsApp e tu continui a lavorare.", "#colorazione #vitadaparrucchiere", "Mani nel colore, telefono che vibra: risponde Nova", "Mani nel colore? Risponde Nova"),
 ("2026-12-23", 19, "Il telefono squilla e hai la cliente in poltrona. ☎️", "Con GlowTech risponde Nova: prende l'appuntamento a voce e manda la conferma su WhatsApp. Nessun «ti richiamo dopo».", "#segreteria #chiamatepersa", "Chiamata persa in salone? Risponde Nova al telefono", "Nessuna chiamata persa"),
 ("2026-12-24", 31, "Vigilia di Natale, salone chiuso. E la cliente vuole la piega per il 31. 🎄", "Nova risponde, trova l'orario e la mette in agenda. Tu goditi la cena.", "#natale #capodanno", "Vigilia di Natale: Nova prenota la piega di Capodanno", "Salone chiuso? Nova prenota lo stesso"),
 ("2026-12-25", 33, "Sei in vacanza. Il tuo salone no. 🏖️", "Mentre sei via Nova risponde alle clienti, fissa e sposta gli appuntamenti e manda i promemoria. Torni con l'agenda piena.", "#vacanze #agendapiena", "In vacanza dal salone? Nova lavora per te", "Torni con l'agenda piena"),
 ("2026-12-26", 20, "«Quanto costa un colore?» La stessa domanda, ogni santa settimana. 🙃", "Nova legge il tuo listino e risponde con i tuoi prezzi, poi propone l'appuntamento.", "#listinoprezzi #colore", "«Quanto costa un colore?» risponde Nova con il tuo listino", "Quanto costa un colore?"),
 ("2026-12-27", 18, "È domenica e una cliente ti scrive per un balayage. ☀️", "Nova risponde anche di domenica e fissa l'appuntamento. Tu eri a pranzo dai tuoi.", "#balayage #domenica", "Domenica, salone chiuso: Nova prenota il balayage", "Nova lavora anche di domenica"),
 ("2026-12-28", 22, "Hai mai fatto il conto di quanto costa una receptionist? 🧮", "1.500 € al mese fanno 18.000 € all'anno. Nova costa 697 € all'anno e alle 23:47 risponde ancora.", "#receptionist #costisalone", "Receptionist 18.000 € l'anno contro Nova 697 €: il conto", "Hai mai fatto questo conto?"),
 ("2026-12-29", 21, "La cliente disdice alle 8 di mattina: buco in agenda. 🕳️", "Nova non annulla e basta: le propone subito un altro giorno e lo sposta in agenda.", "#disdette #agendaparrucchiere", "Cliente che disdice? Nova sposta l'appuntamento", "Nova non annulla, sposta"),
 ("2026-12-30", 23, "La cliente che non si presenta ti lascia la poltrona vuota. 💺", "Nova manda il promemoria su WhatsApp il giorno prima. Se non può venire, lo sposta subito.", "#noshow #promemoria", "No-show in salone? Il promemoria WhatsApp di Nova", "Basta poltrone vuote"),
 ("2026-12-31", 24, "Una turista ti scrive in inglese alle 21:30. 🌍", "Nova risponde nella sua lingua e mette l'appuntamento in agenda. Tu non devi tradurre niente.", "#turisti #multilingua", "Clienti straniere? Nova risponde nella loro lingua", "Nova parla la lingua delle tue clienti"),
 ("2027-01-01", 26, "Apri WhatsApp alle 7:30 e la giornata parte già in ritardo. ☕", "Con Nova, mentre dormivi, le clienti hanno già avuto risposta e gli appuntamenti sono in agenda.", "#buongiorno #organizzazione", "WhatsApp pieno alle 7:30? Con Nova no", "Tu prendi il caffè"),
 ("2027-01-02", 27, "Colore in posa: 35 minuti con la poltrona accanto vuota. ⏳", "GlowTech conosce i tempi di posa e Nova incastra un taglio veloce nel frattempo.", "#tempodiposa #colorazione", "Tempi di posa: Nova incastra un taglio veloce", "35 minuti che diventano incasso"),
 ("2027-01-03", 25, "Sei in macchina e il salone ha appena chiuso. 🚗", "Chiedi a Hey Nova com'è andata: ti dà i numeri della giornata e ti prepara la promo per riempire i buchi.", "#assistentevocale #intelligenzaartificiale", "Hey Nova: il gestionale per parrucchieri che ti risponde a voce", "Hey Nova, com'è andata oggi?"),
 ("2027-01-04", 28, "Due amiche vogliono prenotare alla stessa ora. 👯‍♀️", "Nova le incastra con due collaboratrici e crea due appuntamenti separati. Zero telefonate.", "#amiche #agendaparrucchiere", "Due clienti alla stessa ora? Nova le incastra", "Due clienti, stessa ora"),
 ("2027-01-05", 29, "La cliente ti manda la foto di un cambio look. 📸", "Nova sa quando fermarsi: la fa contattare da te. Il cambio look lo valuti tu, non un'intelligenza artificiale.", "#cambiolook #biondo", "Foto di un cambio look: Nova passa la parola a te", "Nova sa quando fermarsi"),
 ("2027-01-06", 30, "Smetti di rispondere a WhatsApp con la cliente in poltrona. ✋", "Lei se ne accorge, e chi aspetta la risposta pure. Lascia rispondere Nova.", "#servizioclienti #esperienzacliente", "Rispondi a WhatsApp con la cliente in poltrona? Smetti", "Lascia rispondere Nova"),
 ("2027-01-07", 32, "Ti mandano un vocale di 14 secondi mentre fai una piega. 🎙️", "Nova lo ascolta, capisce cosa vuole la cliente e prenota.", "#vocaliwhatsapp #piega", "Vocali WhatsApp in salone? Nova li ascolta e prenota", "Nova ascolta anche i vocali"),
 ("2027-01-08", 34, "Quante ore all'anno passi a scrivere su WhatsApp? ⌛", "30 messaggi al giorno da 2 minuti sono 288 ore all'anno: sei settimane di lavoro. Nova risponde al posto tuo.", "#tempo #produttivita", "288 ore l'anno su WhatsApp: il conto per un parrucchiere", "Facciamo un conto"),
 ("2027-01-09", 35, "Cose che non farai più con GlowTech. ✅", "Rispondere di sera, richiamare, ricordare appuntamenti, inseguire chi disdice, tradurre per i turisti: le fa Nova, 24 ore su 24.", "#tuttoinuno #softwaresalone", "Cose che un parrucchiere non farà più con Nova", "Cose che non farai più"),
]
SLUG = {s["n"]: s["slug"] for s in __import__("storie_specs").SPECS}
out = []
for day, n, hook, body, extra, yt, tt in P:
    f = f"{n}-{SLUG[n]}"
    out.append(dict(day=day, file=f, url=f"https://raw.githubusercontent.com/supportglowtech1-pixel/glowtech-video-social/main/video/{f}.mp4",
                    text=f"{hook}\n{body}\n\n{CTA}\n\n{TAGS} {extra}", yt=yt + " #shorts", tt=tt))
if __name__ == "__main__":
    json.dump(out, open("storie_posts.json", "w"), ensure_ascii=False, indent=1); print(len(out))
