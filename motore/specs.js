// Copioni dei 14 video. Tempi dei messaggi/schede in secondi dall'inizio della parte GlowTech.
const SPECS = [
// 1 ─ Clienti che scrivono di notte
{ slug: '01-clienti-di-notte',
  hook: 'Le clienti ti scrivono\nalle [23:47]?',
  classic: { type: 'chat', name: 'Giulia', sub: 'ultimo accesso alle 23:49', unread: 4, msgs: [
    { at: .4, from: 'c', text: 'Ciao! Domani avete posto per una piega?', time: '23:47' },
    { at: 1.1, from: 'c', text: 'Anche nel pomeriggio va bene', time: '23:48' },
    { at: 3.4, from: 'c', text: '?', time: '09:12' },
    { at: 5.2, from: 'c', text: 'Ok niente, ho trovato da un\'altra parte', time: '10:30' } ] },
  x: ['Rispondi la mattina dopo', 'La cliente intanto va altrove', 'Un appuntamento perso'],
  gt: { type: 'chat', name: 'Giulia', msgs: [
    { at: .5, from: 'c', text: 'Ciao! Domani avete posto per una piega?', time: '23:47' },
    { at: 1.8, from: 'n', who: 'Nova', text: 'Buonasera Giulia! Domani alle 15:00 o alle 17:30: quale preferisci?', time: '23:47' },
    { at: 3.4, from: 'c', text: 'Alle 15 perfetto!', time: '23:48' },
    { at: 4.8, from: 'n', who: 'Nova', text: 'Fatto! Ti aspettiamo domani alle 15:00. Grazie!', time: '23:48' },
    { at: 5.9, from: 'sys', text: '✓ Appuntamento creato in agenda' } ] },
  caps: ['Nova risponde in [5 secondi]', 'anche [di notte]', 'e la mette [in agenda]'],
  cta: { title: 'La receptionist che\n[non dorme mai]' } },

// 2 ─ Costo receptionist
{ slug: '02-receptionist-1500',
  hook: 'Una receptionist\nti costa [1.500 €]\nal mese',
  classic: { type: 'cost', title: 'RECEPTIONIST', total: '1.500 €/mese', rows: [['Stipendio', '1.200 €'], ['Contributi', '300 €'], ['Ferie e malattie', 'chi risponde?'], ['Di notte', 'chiuso']] },
  classicLabel: 'COME SI FA DI SOLITO',
  x: ['Lavora solo 8 ore', 'Si ammala, va in ferie', 'La sera nessuno risponde'],
  gt: { type: 'cost', chips: ['24 ore su 24', '7 giorni su 7', 'Risponde in 5 lingue', 'Mai in ferie'] },
  caps: ['Ecco [Nova]', 'la receptionist [AI] di GlowTech', 'lavora mentre [dormi]'],
  cta: { title: 'Nova lavora per te\na [69 € al mese]' } },

// 3 ─ Clienti che non si presentano
{ slug: '03-clienti-che-non-vengono',
  hook: 'Quanti soldi perdi\ncon chi [non si presenta]?',
  classic: { type: 'agenda', blocks: [[0, 1.5, 1, '10:30 PIEGA<br>rossi'], [2, .5, 1.5, '09:30 COLORE<br>NON VENUTA', '#ffc9c9'], [4, 5, 1, '14:00 TAGLIO<br>verdi'], [1, 6.5, 1, '15:30 NON VENUTA', '#ffc9c9']] },
  x: ['Nessun promemoria', 'Buchi in agenda', 'Sono soldi persi'],
  gt: { type: 'chat', name: 'Sara', msgs: [
    { at: .5, from: 'n', who: 'Promemoria GlowTech', text: 'Ciao Sara! Ti ricordiamo l\'appuntamento di domani alle 10:00.', time: '18:00', buttons: ['CONFERMO', 'NON CONFERMO'], press: 1, pressAt: 2.0 },
    { at: 2.3, from: 'c', text: 'NON CONFERMO', time: '18:04' },
    { at: 3.5, from: 'n', who: 'Nova', text: 'Nessun problema Sara! Vuoi spostarlo o annullarlo?', time: '18:04' },
    { at: 5.0, from: 'c', text: 'Spostiamo a giovedì?', time: '18:05' },
    { at: 6.3, from: 'n', who: 'Nova', text: 'Giovedì alle 10:00 è tuo. A presto!', time: '18:05' },
    { at: 7.2, from: 'sys', text: '✓ Appuntamento spostato' } ] },
  caps: ['Promemoria [automatico]', 'se non può venire...', 'Nova lo [sposta]'],
  cta: { title: 'Mai più\n[buchi in agenda]' } },

// 4 ─ Clienti straniere
{ slug: '04-clienti-straniere',
  hook: 'Una cliente ti scrive\n[in inglese]...',
  classic: { type: 'chat', name: 'Emily', sub: 'online', unread: 2, msgs: [
    { at: .4, from: 'c', text: 'Hi! Do you have time tomorrow for a haircut?', time: '16:02' },
    { at: 4.2, from: 'c', text: 'Hello??', time: '17:30' } ] },
  x: ['Non sai cosa rispondere', 'Traduttore, copia, incolla...', 'E intanto lei aspetta'],
  gt: { type: 'chat', name: 'Emily', msgs: [
    { at: .5, from: 'c', text: 'Hi! Do you have time tomorrow for a haircut?', time: '16:02' },
    { at: 1.9, from: 'n', who: 'Nova', text: 'Hi Emily! Tomorrow at 11:00 or 16:30. Which one works for you?', time: '16:02' },
    { at: 3.4, from: 'c', text: '11 please!', time: '16:03' },
    { at: 4.7, from: 'n', who: 'Nova', text: 'Done! See you tomorrow at 11:00. Thank you!', time: '16:03' },
    { at: 5.8, from: 'sys', text: '✓ Prenotata · inglese' } ] },
  caps: ['Nova capisce la [lingua]', 'e risponde [come lei]', 'anche francese, spagnolo...'],
  cta: { title: 'Il tuo salone parla\n[5 lingue]' } },

// 5 ─ Vocali
{ slug: '05-vocali-whatsapp',
  hook: 'Ti mandano un vocale\nda [2 minuti]?',
  classic: { type: 'chat', name: 'Francesca', sub: 'online', unread: 2, msgs: [
    { at: .4, from: 'c', voice: '2:14', time: '11:20' },
    { at: 3.8, from: 'c', voice: '0:48', time: '11:42' } ] },
  x: ['Devi fermarti ad ascoltare', 'Con le mani nel colore?', 'Rispondi dopo ore'],
  gt: { type: 'chat', name: 'Francesca', msgs: [
    { at: .5, from: 'c', voice: '2:14', time: '11:20', tr: '"...vorrei fare colore e piega sabato mattina, se c\'è posto..."' },
    { at: 2.6, from: 'n', who: 'Nova', text: 'Ciao Francesca! Sabato alle 9:30 colore + piega. Va bene?', time: '11:20' },
    { at: 4.1, from: 'c', text: 'Sì perfetto!', time: '11:21' },
    { at: 5.4, from: 'n', who: 'Nova', text: 'Fatto, ti aspettiamo sabato alle 9:30!', time: '11:21' },
    { at: 6.4, from: 'sys', text: '✓ Colore + piega in agenda' } ] },
  caps: ['Nova [ascolta] i vocali', 'capisce cosa vuole...', 'e [prenota] da sola'],
  cta: { title: 'Lavora tu,\n[risponde Nova]' } },

// 6 ─ Scontrino medio
{ slug: '06-scontrino-medio',
  hook: 'Il tuo scontrino medio\nè [fermo da anni]?',
  classic: { type: 'sheet', title: 'incassi_dicembre.xls', rows: [['Data', 'Cliente', 'Servizio', 'Incasso'], ['02/12', 'Rossi', 'Piega', '25 €'], ['02/12', 'Bianchi', 'Colore + piega', '70 €'], ['03/12', 'Verdi', 'Taglio', '30 €'], ['03/12', 'Russo', 'Piega', '25 €'], ['04/12', 'Conti', 'Colore', '50 €'], ['', '', 'TOTALE', '200 €']] },
  x: ['Solo numeri', 'Nessun consiglio', 'Ogni cliente uguale'],
  gt: { type: 'dash', money: 2340, tips: [['Giulia', 'Fa colore + piega: proponi un [gloss]', '+18 € a scontrino', 3.0], ['Anna', 'Balayage fatto: proponi la [maschera biondi]', '+24 € di prodotto', 5.2]] },
  demo: true,
  caps: ['Nova legge i tuoi [numeri]', 'e ti dice cosa [proporre]', 'a [ogni] cliente'],
  cta: { title: 'Alza lo scontrino\n[senza stress]' } },

// 7 ─ Promo WhatsApp
{ slug: '07-promo-whatsapp',
  hook: 'Mandi le promo\n[una per una]\nsu WhatsApp?',
  classic: { type: 'sheet', title: 'contatti_promo.xls', rows: [['Nome', 'Telefono', 'Inviato?'], ['Maria', '333 ••• 1201', 'sì'], ['Lucia', '347 ••• 5582', 'sì'], ['Paola', '320 ••• 9910', 'no'], ['Chiara', '339 ••• 4471', '...'], ['Elena', '366 ••• 0083', '...'], ['... altri 208', '', '']] },
  x: ['200 messaggi a mano', 'Ore perse ogni settimana', 'Rischi il blocco del numero'],
  gt: { type: 'cards', cards: [
    { at: .4, icon: '✦', label: 'Campagna WhatsApp · scritta da Nova', title: '"Questa settimana il [gloss] è in omaggio con il colore. Prenota il tuo posto!"' },
    { at: 1.8, label: 'Destinatari', title: '214 clienti', chips: [['Template approvato da Meta', 'g'], ['Tasto: Scopri promozione', 'b']], button: 'Invia la campagna', buttonDone: '✓ Inviata', pressAt: 3.6 },
    { at: 4.6, label: 'Risultati', title: 'Consegnati 209 · Letti 171', chips: [['23 prenotazioni', 'g']] } ] },
  demo: true,
  caps: ['Nova [scrive] la promo', 'la mandi con [un tocco]', 'e le clienti [prenotano]'],
  cta: { title: 'Promo che riempiono\n[l\'agenda]' } },

// 8 ─ Social: cosa pubblico
{ slug: '08-cosa-pubblico',
  hook: 'Non sai cosa\n[pubblicare] oggi?',
  classic: { type: 'social', posts: 3, n1: 23, n2: 312, n3: 180, note: 'Ultimo post: 3 settimane fa' },
  classicLabel: 'IL TUO PROFILO OGGI',
  x: ['Pubblichi quando capita', 'Nessuna strategia', 'Follower fermi'],
  gt: { type: 'growth', plan: [['Lun', 'Reel prima/dopo balayage'], ['Mer', 'Carosello: 3 errori sui biondi'], ['Ven', 'Storia: promo del weekend'], ['Dom', 'Recensione di una cliente']] },
  demo: true,
  caps: ['Nova ti fa il [piano social]', 'ti dice [quando] pubblicare', 'e ti porta all\'[obiettivo]'],
  cta: { title: 'Il tuo social manager\n[dentro il gestionale]' } },

// 9 ─ Pubblicità
{ slug: '09-pubblicita-meta',
  hook: 'Spendi in pubblicità\ne non arriva [nessuno]?',
  classic: { type: 'cost', title: 'POST SPONSORIZZATO', total: '3 like', rows: [['Budget', '50 €'], ['Pubblico', 'a caso'], ['Messaggi ricevuti', '0'], ['Prenotazioni', '0']] },
  classicLabel: 'COME VA DI SOLITO',
  x: ['Pubblico sbagliato', 'Testo improvvisato', 'Soldi buttati'],
  gt: { type: 'cards', cards: [
    { at: .4, icon: '◎', label: 'Campagna Meta · preparata da Nova', title: 'Gloss in omaggio con il colore' },
    { at: 1.6, label: 'A chi la mostra', chips: [['Donne 25-55', 'b'], ['entro 8 km dal salone', 'b'], ['interessate a capelli', 'b']] },
    { at: 3.0, label: 'Budget consigliato', title: '5 € al giorno · 7 giorni', lines: ['Resta [in bozza]: la attivi tu'], button: 'Attiva campagna', buttonDone: '✓ Attiva', pressAt: 5.4 } ] },
  caps: ['Nova prepara la [campagna]', 'sceglie il [pubblico giusto]', 'tu la [approvi]'],
  cta: { title: 'Pubblicità fatta\n[come si deve]' } },

// 10 ─ Vetrina online
{ slug: '10-vetrina-online',
  hook: 'Il tuo salone\nnon ha un [sito]?',
  classic: { type: 'social', posts: 2, n1: 12, n2: 198, n3: 240, bio: 'Info e prezzi: chiamare al 0835 ••• •••', note: 'Nessun link, nessun prodotto' },
  classicLabel: 'COME TI TROVANO OGGI',
  x: ['Nessuna vetrina', 'Prezzi solo al telefono', 'Prodotti che non vendi'],
  gt: { type: 'page', slug: 'il-tuo-salone', title: 'Il tuo salone', sub: 'Parrucchiere · prenota online', products: [['Maschera biondi', '24 €'], ['Olio di Argan', '29 €'], ['Shampoo ricci', '18 €'], ['Buono regalo', '50 €']] },
  caps: ['La tua [vetrina online]', 'prenotano e [comprano]', '[gratis] con GlowTech'],
  cta: { title: 'Il tuo salone\n[online in un minuto]' } },

// 11 ─ Buoni regalo (Natale)
{ slug: '11-buoni-regalo-natale',
  hook: 'A Natale ti chiedono\n[buoni regalo]?',
  classic: { type: 'sheet', title: 'buoni_natale.xls', rows: [['Buono', 'Cliente', 'Valore', 'Usato?'], ['#01', 'Rossi', '50 €', 'boh'], ['#02', 'Bianchi', '100 €', 'in parte?'], ['#03', '???', '30 €', ''], ['#04', 'Conti', '80 €', 'sì?']] },
  x: ['Bigliettini di carta', 'Non sai quanto resta', 'Qualcuno lo perde'],
  gt: { type: 'cards', cards: [
    { at: .4, icon: '🎁', label: 'Buono regalo · per Martina', title: 'Valore [100 €] · scade il 31/03', qr: true },
    { at: 3.2, label: 'Utilizzi', chips: [['Usati 40 €', 'b'], ['Restano 60 €', 'g']] },
    { at: 4.6, label: 'Anche', title: 'Pacchetti sposa e abbonamenti pieghe', lines: ['La seduta si scala [da sola]'] } ] },
  caps: ['Buoni regalo con [QR]', 'inviati su [WhatsApp]', 'e sai sempre [quanto resta]'],
  cta: { title: 'Vendi più buoni\n[questo Natale]' } },

// 12 ─ Hey Nova
{ slug: '12-hey-nova',
  hook: 'E se il gestionale\nti rispondesse [a voce]?',
  classic: { type: 'agenda' },
  x: ['10 clic per un dato', 'Menu infiniti', 'Lo guardi solo la sera'],
  gt: { type: 'orb', lines: [['tu', 'Hey Nova, com\'è andata oggi?', .8], ['nova', 'Oggi 1.120 € con 14 clienti. Domani alle 11 hai un buco: mando una promo alle clienti della piega?', 2.4], ['tu', 'Sì, mandala!', 5.6]] },
  demo: true,
  caps: ['Ti presento [Hey Nova]', 'le parli, [lei agisce]', 'agenda, numeri, promo'],
  cta: { title: 'Il tuo salone\n[a portata di voce]' } },

// 13 ─ Tempi di posa
{ slug: '13-tempi-di-posa',
  hook: 'Mentre il colore è\nin posa, tu [aspetti]?',
  classic: { type: 'agenda', blocks: [[0, 1, 2, '10:00 COLORE<br>(posa)<br>...'], [1, 2, 1, '11:00 PIEGA'], [3, 4, 1, '13:00 TAGLIO']] },
  x: ['45 minuti fermi', 'Agenda a blocchi', 'Clienti rifiutati'],
  gt: { type: 'agenda', chips: ['+15 € in 15 minuti'] },
  caps: ['Nova conosce i [tempi di posa]', 'e incastra un [taglio]', 'mentre il colore [lavora]'],
  cta: { title: 'Ogni minuto\n[vale di più]' } },

// 14 ─ Tutto in uno
{ slug: '14-tutto-in-uno',
  hook: '[5 app diverse]\nper gestire il salone?',
  classic: { type: 'apps', apps: [['📒', 'Agenda', '#c9a46a'], ['💬', 'WhatsApp', '#25d366'], ['📊', 'Excel', '#1f7a46'], ['📷', 'Instagram', '#c13584'], ['🧮', 'Calcolatrice', '#777'], ['🗒️', 'Bigliettini', '#e0b84a']] },
  classicLabel: 'COME LAVORI OGGI',
  x: ['Niente parla con niente', 'Dati sparsi ovunque', 'Perdi tempo ogni giorno'],
  gt: { type: 'cards', cards: [
    { at: .3, icon: '◷', label: 'Agenda', title: 'Prenota Nova, anche di notte', side: '✓' },
    { at: .9, icon: '✉', label: 'WhatsApp AI', title: 'Risposte, promemoria, vocali', side: '✓' },
    { at: 1.5, icon: '✦', label: 'Marketing e Social', title: 'Promo, piano social, inserzioni', side: '✓' },
    { at: 2.1, icon: '€', label: 'Incassi e consigli', title: 'Scontrino medio che sale', side: '✓' },
    { at: 2.7, icon: '▣', label: 'Magazzino e vetrina', title: 'Prodotti venduti anche online', side: '✓' } ] },
  caps: ['Tutto in [un solo posto]', 'con [Nova] dentro', 'pensato da un [parrucchiere]'],
  cta: { title: 'Un gestionale,\n[zero pensieri]' } },

// 15 ─ Quanti soldi ti fa fare (montaggio veloce delle funzioni)
{ slug: '15-quanti-soldi-ti-fa-fare', mode: 'montage',
  hook: 'Quanti soldi\nti fa [perdere]\nil tuo gestionale?',
  hookSub: 'ogni mese · te lo dimostro in [15 secondi] 👇',
  lost: 2520,
  bridge: 'Ecco cosa fa\n[GlowTech]',
  features: [
    { icon: '💬', title: 'Risponde su\n[WhatsApp] H24', line: 'Le clienti prenotano anche alle [23:47]', euro: 480 },
    { icon: '✅', title: 'Promemoria\ncon [CONFERMO]', line: 'Meno clienti che [non si presentano]', euro: 360 },
    { icon: '⏱️', title: 'Incastra nei\n[tempi di posa]', line: 'Un taglio mentre il colore [lavora]', euro: 300 },
    { icon: '📈', title: 'Alza lo\n[scontrino]', line: 'Nova ti dice cosa [proporre] a ogni cliente', euro: 420 },
    { icon: '📣', title: 'Promo WhatsApp\nin [1 tocco]', line: 'Riempie i [giorni vuoti]', euro: 350 },
    { icon: '📞', title: 'Risponde al\n[telefono]', line: 'Nova Voice, anche [mentre tagli]', euro: 290 },
    { icon: '🌍', title: 'Parla\n[5 lingue]', line: 'Turiste e clienti [straniere]', euro: 140 },
    { icon: '🛍️', title: 'Vetrina\n[online]', line: 'Vendi prodotti anche a [salone chiuso]', euro: 180 },
  ],
  totalLabel: 'Con GlowTech recuperi fino a',
  price: '69 €',
  totalChips: ['Si ripaga in meno di 1 giorno'],
  note: 'stima su un salone medio · dati di esempio',
  cta: { title: 'Quanto stai\n[perdendo] tu?' } },
];

