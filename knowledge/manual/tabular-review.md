---
type: guide
title: Använda Tabular Review
description: Jämför avtal mot SSR-kategorier i en tabell och granska klausuler i originaldokumentet.
tags: [grunddata]
---

# Använda Tabular Review

**Tabular Review** är en egen yta i vänstermenyn. Den syns bara när kunden har modulen påslagen under **Verktyg** → **Kunder**. Tabellen fylls med likhet mot sparade klausulankare — inte med en språkmodell.

Varje rad är ett avtal. Varje kolumn är en kategori (till exempel uppsägningstid eller pris). Cellen visar den **ordagranna klausulen** och ett **similarity**-värde, inte en procentsannolikhet.

## Hantera sparade reviews

1. På listan öppnar du en sparad review genom att klicka på namnet.
2. Varje rad visar hur många avtal och kolumner som ingår samt när reviewn senast uppdaterades.
3. **Ta bort** raderar reviewn. Avtalen i underlaget påverkas inte.

## Skapa en review

1. Öppna **Tabular Review** och välj **Ny review**.
2. Ge reviewn ett namn och spara.
3. Bocka för de avtal som ska ingå.
4. Lägg till kolumner från ett **klausulankarset** (skapas under **Verktyg** → **SSR-ankare**, typ **Klausul**).
5. Justera **scoregränsen** om du vill kräva högre eller lägre likhet.
6. Välj **Fyll tabellen**.
7. Lägg till eller ta bort **kolumner** när som helst: välj kategori från klausulankarset, ange rubrik och **Lägg till kolumn**, eller **Ta bort kolumn** på en befintlig kolumn.
8. Använd **Sök** och **Statusfilter** ovanför tabellen för att hitta rader eller celler med till exempel träff, ingen träff eller osäker.

## Läsa tabellen

- **Träff** visar klausulen och similarity.
- **Ingen träff** betyder att tabellen inte kunde välja en klausul. Det betyder inte automatiskt att kategorin saknas i avtalet. Under statusraden kan en förklaring visas:
  - **Låg likhet** — bästa kandidaten nådde inte scoregränsen.
  - **Inga aktiva ankare** — kolumnens klausulankarset saknar publicerade ankare för etiketten.
  - **Inga kandidater** — inga textenheter hittades att jämföra mot.
  - **Osäker marginal** — två kandidater låg för nära varandra; systemet avstår från val.
- **Osäker** (egen status) visas när likheten är tvetydig på annat sätt än marginalfallet ovan.
- **Negativ träff** används för kolumner som letar efter motexempel.

Klicka på kolumnrubriken eller **Avtal** för att sortera. Samma klick växlar stigande och fallande ordning.

Klicka på en cell för **Review Mode**: resultatet till vänster och dokumentet till höger. Finns ingen exakt markering öppnas sidan eller klausulhänvisningen som finns i källan. Finns flera kandidater med hög likhet öppnar du **Fler kandidater** för att jämföra dem.

## Granska en cell

- **Godkänn match** eller **Avvisa match** sparar en mänsklig kontroll för just den kategorin och den klausulen. Det lägger inte automatiskt till ett SSR-ankare.
- **Flagga** markerar cellen för senare genomgång.
- **Lås** skyddar cellen så att en ny ifyllning inte skriver över den.
- **Anteckning** sparas på cellen. Historiken visar vem som gjorde vad.
