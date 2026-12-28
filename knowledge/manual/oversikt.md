---
type: guide
title: Översikt av ytorna
description: Var du hittar adminytorna i Socialism.
tags: [korningar, personas, populationer, budskap, grunddata, jobb, rapporter]
---

# Översikt av ytorna

Socialism är en adminyta (mörk Devbrains-stil) för det dagliga arbetet med personas, populationer och körningar. Du måste [logga in](logga-in.md) innan du kommer in.

## Startsida (dashboard)

När du öppnar appen och är inloggad landar du på **dashboard** (`/`). Där ser du snabbstart, senaste körningar, aktiva bakgrundsjobb, biblioteksstatistik och senaste rapporter. Om inget är skapat ännu visas en **Kom igång**-guide med steg i rätt ordning.

## Admin (det du använder till vardags)

Huvudmenyn ligger som en **vertikal list till vänster**. Vilka länkar som syns styrs av vilka **moduler** kunden har påslagna — till exempel Personas och Körningar för politisk simulering, Kampanjer för Due Diligence, eller **Expertgranskning**. **Experter** och **Expertpaneler** ligger under rubriken **Experter**, precis ovanför Rapporter, Återkoppling och Bakgrundsjobb. Administratör ser Expertgranskning i huvudmenyn även utan att rutan är ikryssad; i bolagsytan visas bara bolagets egna moduler. Från menyn når du bland annat:

1. **Körningar** — skapa, redigera och läsa resultat från simuleringar. En execution-körning (annan sak än simulering) öppnas via direktlänk; se [Inspektera en execution-körning](inspektera-execution-run.md).
2. **Personas** — biblioteket av AI-agenter
3. **Populationer** — grupper av personas
4. **Budskap** — budskapsbibliotek och verkstad
5. **Verktyg** — konfigurationer, kunder, panelkatalog, SSR-ankare, playground, cache, expertminnen och LLM. Bara **administratör** ser den här ytan. Se [Använda Verktyg (administratör)](anvanda-verktyg.md).
6. **Rapporter** — beställda rapporter, uppdelade per modul om kontot har både politik och Due Diligence
7. **Återkoppling** — buggar, idéer och åsikter sparade från hjälpchatten
8. **Jobb** — bakgrundsjobb (generering, simulering, rapporter)

På en liten skärm öppnar du menyn med knappen uppe till höger.

Rapporter beställs från en körnings resultat och listas under **Rapporter**.

## Andra modulytor

Utöver den politiska simuleringen (personas, populationer, budskap, körningar) kan kunden ha fler moduler. Då dyker egna menylänkar upp:

1. **Due Diligence** — bolagsytan med kampanjer, experter och paneler. Se [Använda Due Diligence-ytan](anvanda-due-diligence-ytan.md).
2. **Expertgranskning** — ladda upp underlag, välj panel och följ live-panel samt rapport. Se [Använda expertgranskning](anvanda-expertgranskning.md).
3. **Rättsunderlag** — spara utkast, samla källor och läs PM. Se [Använda rättsunderlag](anvanda-rattsunderlag.md).
4. **Tabular Review** — jämför avtal mot klausulankare i en tabell. Se [Använda Tabular Review](tabular-review.md).

**Profil** (`/profil`) når du från användarmenyn: namn, yrkesroll, profilbild och expertförslag. Se [Profil och organisationsuppgifter](profil-och-organisation.md).

Vilka moduler som syns styrs per kund under **Verktyg** → **Kunder**. Var du landar efter inloggning beror på produkt och moduler — se [Landa på rätt yta efter inloggning](landa-pa-ratt-yta-efter-inloggning.md).

## Relaterade guider

- [Logga in](logga-in.md)
- [Hantera körningar](hantera-korningar.md)
- [Skapa en ny körning](skapa-korning.md)
- [Starta en simulering](starta-simulering.md)
- [Använda hjälpchatten](anvanda-hjalpchatten.md)
- [Använda Verktyg (administratör)](anvanda-verktyg.md)
- [Använda playground](anvanda-playground.md)
- [Hantera embedding-cache](hantera-embedding-cache.md)
- [Visa expertminnen](visa-expertminnen.md)
- [Landa på rätt yta efter inloggning](landa-pa-ratt-yta-efter-inloggning.md)
- [Använda Tabular Review](tabular-review.md)
