---
type: guide
title: Granska klausulankare
description: Svara Ja eller Nej på en klausul i taget så att biblioteket får verifierade exempel.
tags: [grunddata]
---

# Granska klausulankare

**Klausulankare** är en administratörskö där du klassificerar klausuler med Ja eller Nej. Svaren sparas. Ett Ja betyder bara att klausulen matchar den ställda frågan — det blir inte automatiskt ett aktivt ankare.

## Öppna kön

1. Logga in som **administratör**.
2. Öppna **Verktyg** → **Klausulankare**.
3. Välj frågan i listan **Fråga**, till exempel *Är det här en uppsägningsklausul?*.
4. Filtrera på **Dokument** om du bara vill granska ett avtal.

## Skapa en ny fråga

Om rätt fråga inte finns än:

1. Fyll i **nyckel** (kort id, till exempel `termination`), **kategori** (till exempel `uppsägning`) och själva **frågetexten**.
2. Välj **Skapa fråga**.
3. Den nya frågan väljs automatiskt och kön fylls på med klausuler att granska.

## Svara

Varje kort visar en klausul, frågan, kategori, källa och eventuellt en **SSR-likhet**. Likheten är cosine-similarity, inte en sannolikhet.

- **Ja** — klausulen hör till frågan.
- **Nej** — klausulen hör inte till *den här* frågan. Den kan fortfarande höra till en annan fråga.
- **Hoppa över** eller **Osäker** — inget etikett. De räknas inte som nej.

Tangentbord: **J** ja, **N** nej, **S** hoppa över, **U** osäker, **P** föregående, **Z** ångra.

Nästa kort kommer utan omladdning. Om sparandet misslyckas stannar kortet kvar.

Under kortet visas **Föregående** (gå tillbaka ett steg i sessionen) och **Ångra** (tar bort det senaste sparade svaret).

Ovanför kortet ser du hur många klausuler som är **besvarade**, **kvar**, **hoppade över** respektive **osäkra** för den valda frågan.

## Återuppta och ångra

Kön kommer ihåg dina svar. Öppna samma fråga igen för att fortsätta. **Ångra** tar bort det senaste svaret.

## Relaterade guider

- [Använda Verktyg (administratör)](anvanda-verktyg.md)
- [Hantera SSR-ankare](hantera-ssr-ankare.md)
