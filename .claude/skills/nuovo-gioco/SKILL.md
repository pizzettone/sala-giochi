---
name: nuovo-gioco
description: Da usare SEMPRE quando si chiede di creare, modificare o togliere un gioco. Il gioco si fa in un solo file HTML, si prova e si pubblica subito: dopo un minuto è sul sito e nell'app Android di tutti, senza ricompilare niente.
---

# Nuovo gioco → pubblicato subito

Rispondi in italiano. Se la richiesta è chiara, fai subito il gioco senza domande. L'utente vuole trovarlo già online e nell'app: pubblicare è parte del lavoro, non chiedere conferma. Questo archivio è **pubblico**: niente dati personali nei file o nei commit. Il gioco "Flirt" non va mai aggiunto.

Il file è `giochi/<id>.html` (id minuscolo con trattini, per esempio `corsa-gatti`).

## Il file

- Comincia con `<!DOCTYPE html>`; nell'intestazione: `<title>`, `<meta name="viewport" content="width=device-width,initial-scale=1">`, `<meta name="gioco:categoria" content="...">` con una di: guida, sport, azione, puzzle, strategia, avventura, raccolte, passatempi. L'app lo mette da sola in quella categoria. Le righe `gioco:` stanno all'inizio del file.
- `<meta name="description" content="...">`: una frase breve, compare sotto il titolo nel sito.
- Se serve, `<meta name="gioco:orientamento" content="orizzontale">` (o `verticale`).
- Massimo 16 MB. Tutto dentro il file: grafica disegnata con canvas, SVG o CSS, suoni con WebAudio, nessuna risorsa da internet (al massimo Google Fonts con un font di riserva). Deve funzionare senza rete.
- Comandi touch comodi, più tastiera e mouse. Riempie lo schermo e regge la rotazione. L'audio parte dopo il primo tocco.
- Niente `alert`, `confirm`, `prompt`, `window.open`, download.
- Salvataggi in `localStorage`, chiavi che iniziano con l'id, dentro `try`.
- Tasto Indietro: `window.onIndietro()` restituisce `true` se il gioco lo ha gestito (partita → menu) e `false` nel menu.
- Uscita: `if (parent !== window) parent.postMessage('gioco:esci','*'); else if (window.Contenitore) Contenitore.esci();`
- Vibrazione nell'app: `if (window.Contenitore) Contenitore.vibra(ms)`.

Un gioco vero: menu, regole in breve, punteggio o livelli, difficoltà che cresce, fine partita con Rigioca, record salvato, effetti e suoni curati.

## Prova

Se c'è un browser (Playwright o Chromium), apri il gioco a 390x800, giocaci, guarda le foto e correggi gli errori. Altrimenti controlla almeno la sintassi dello script, per esempio con `node --check`. Se riesci a scattare una bella foto durante la partita, salvala come `copertine/<id>.jpg`, 480x360; senza, il sito e l'app mostrano l'iniziale del gioco.

## Pubblica

1. `python3 strumenti/aggiorna.py`: il gioco nuovo entra da solo in `catalogo.json`, letto dalle righe `gioco:` e `description`. Per cambiare titolo o categoria di un gioco che c'è già, modifica la sua voce in `catalogo.json`. Per toglierlo, cancella il suo file e la copertina: prima chiedi conferma.
2. Commit e **push sul ramo della sessione** (`claude/...`). Non serve una pull request: l'azione `Pubblica` unisce da sola il ramo a `main` e pubblica. Se il ramo ha un altro nome, fai push su `claude/<id>`. Non toccare `.github/`.
3. Controlla che `https://pizzettone.github.io/sala-giochi/catalogo.json` contenga il gioco (circa un minuto). Se l'ambiente non può aprirlo, dillo.

## Rispondi

Breve: cosa fa il gioco, il link `https://pizzettone.github.io/sala-giochi/#<id>`, cosa hai provato e cosa no. Nell'app Sala Giochi compare da solo alla prossima apertura con internet, a tutti quelli che ce l'hanno.
