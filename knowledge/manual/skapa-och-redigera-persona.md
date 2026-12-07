---
type: guide
title: Skapa och redigera persona
description: Så skapar du en ny persona och redigerar profil, verktyg, chatt och intervju.
tags: [personas]
---

# Skapa och redigera persona

I **persona-kompositören** bygger du en agents profil och testar den genom chatt eller intervju.

## Skapa ny persona

1. Välj **+ Ny persona** från biblioteket.
2. Välj startpunkt:
   - **Tom** — börja med blank profil.
   - **Från beskrivning** — skriv en fritextbeskrivning och generera tre kandidater.
   - **Från demografi** — fyll i strukturerade fält och generera tre kandidater.
3. Välj en **kandidat** och gå vidare till redigeraren.

## Redigera profil

1. I **Arbetsläge** redigerar du profilen i lager: demografi, värderingar, röst, politik och vardagsdetalj.
2. Fältet **Anekdot** (vardagsdetalj) är en kort vardagssituation som ger personan röst i simuleringar. Tomt fält fylls ofta automatiskt när personan skapas via en population; du kan skriva om det här.
3. Lås enskilda fält om du vill behålla dem vid regenerering.
4. Växla till **Presentationsläge** för en skrivskyddad presentation av profilen.
5. Välj **Spara persona** när du är nöjd.

## Välj verktyg

Öppna skiftnyckeln i topbaren och kryssa i vad personen får använda i **Intervju** och **In-character**:

- **Bolag** — sök bolag, slå upp ett bolag, validera organisationsnummer.
- **Sök** — webbsökning (DuckDuckGo) och Wikipedia.

**Alla verktyg** markerar eller avmarkerar allt. En persona utan verktyg svarar bara utifrån sin profil. Ändringen gäller efter **Spara persona**.

## Chatt och intervju

1. I chattpanelen växlar du mellan **In-character** (agenten svarar som sig själv) och **Intervju** (du ställer frågor).
2. **Fäll in profil** döljer demografi och övriga lager så chatten får mer plats. **Visa profil** tar fram dem igen.
3. Skriv meddelanden och skicka — persona måste vara sparad. Valda verktyg används i båda lägena.
4. När aktiv chat-modell stödjer vision (DeepSeek Flash, DeepSeek V4 Pro eller Qwen) visas knappen **Bild**. Du kan bifoga en bild tillsammans med eller i stället för text. Med GPT OSS visas ingen bildknapp. För Qwen gäller PNG och JPEG.
5. Efter varje svar (och när chatten är tom) föreslår assistenten **tre knappar** — följdfrågor i intervju, vardagsrepliker i in-character. Klicka för att skicka.
6. **Rensa** tar bort chatthistoriken efter bekräftelse.
7. **Regenerera svar** ger ett nytt svar på senaste meddelandet (inklusive eventuell bifogad bild).

## Övriga åtgärder

- **Duplicera** skapar en kopia.
- **Varianter ×5** genererar fem varianter baserade på demografin (se [Generera personavarianter](generera-personavarianter.md)).
- **Ta bort** raderar personan (endast befintliga).

## Relaterade guider

- [Hantera personas](hantera-personas.md)
- [Generera personavarianter](generera-personavarianter.md)
- [Redigera grunddata](redigera-grunddata.md)
