# Contesto per Claude

Questa repo contiene il Task 3 (WBS e pianificazione) di un progetto d'esame di Software Project Management, Università dell'Insubria, Prof. Luigi Lavazza. Il gruppo è di tre persone, con una parte ciascuno (vedi `README.md`). La consegna è il 3 dicembre 2026.

## Prima di iniziare: controlla di avere il contesto

Prima di lavorare alla parte di qualcuno, verifica di poter leggere il materiale indispensabile:

| Priorità | Cosa | Dove |
|---|---|---|
| Indispensabile | Lezione 08 Planning | `materiale_corso/lezioni/08 - Planning.pdf` |
| Indispensabile | Manuale COCOMO II.2000 (Tabelle 49, 50, 57) | `materiale_corso/manuale_cocomo/` |
| Indispensabile | Task 1 e Task 2 consegnati: risultati, metodi, decisioni | `00_consegnati/` e `comune/DATI_DI_PARTENZA.md` |
| Utile, secondo la parte | Lezioni 10, 06, 02a, 11 | `materiale_corso/lezioni/` |

L'elenco completo con le priorità è in `materiale_corso/README.md`. Le altre lezioni si aprono solo se servono: non caricarle tutte.

**Se un file indispensabile manca o non riesci ad aprirlo, fermati e chiedilo a chi ti sta usando.** Non lavorare a memoria sui concetti del prof: il voto dipende dall'usare i suoi concetti, con i suoi termini.

Quando una scelta del Task 3 può riprendere un metodo o un risultato del Task 1 o del Task 2 (moduli, blocchi opzionali, fasi, milestone, decisioni DEC-01…24), usalo e dillo. La coerenza tra i task conta.

## Poi leggi, in quest'ordine

1. `comune/DATI_DI_PARTENZA.md`: i numeri consegnati nel Task 1 e nel Task 2. Non cambiarli e non inventarne altri.
2. `comune/REGOLE.md`: regole di deck, report e decisioni.
3. `comune/INTERFACCE.md`: i file che le parti si scambiano, con le colonne fisse.
4. `comune/GLOSSARIO.md`: i termini inglesi da usare nel deck.
5. Il README della cartella della persona per cui lavori.

## Regole

- Lavora solo nella cartella della persona che ti sta usando.
- Ogni scelta va motivata con concetti delle lezioni del prof (soprattutto la 08 Planning) o del manuale COCOMO II.2000. Se un concetto non lo trovi nel materiale del corso, dillo invece di inventarlo.
- Nel deck i concetti si usano senza citare i numeri delle slide del prof.
- Il deck e il report sono in inglese. La documentazione interna è in italiano.
- Le slide partono da `comune/template_task3.pptx`.
- I calcoli si fanno con codice e a precisione piena. Nelle slide i numeri sono arrotondati.
- Se un dato dipende da un file di un'altra parte non ancora consegnato, usa un segnaposto visibile come `[[B: durata]]` e non stimarlo da solo.
- Ogni formula ha la legenda di tutti i simboli.
- Prima di dire che un file di scambio è pronto, lancia `python comune/controlli.py` e correggi gli errori.
