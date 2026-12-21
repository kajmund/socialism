---
okf_version: "0.2"
---

# Användarmanual — Socialism

Guider för dig som använder Socialism i webbläsaren. Teknisk setup och arkitektur finns i `docs/` (för utvecklare).

# Kom igång

* [Logga in](logga-in.md) — Logga in med inloggningslänk till din e-post
* [Landa på rätt yta efter inloggning](landa-pa-ratt-yta-efter-inloggning.md) — Var Standard, SME och enskilda moduler tar dig efter inloggning
* [Hantera användare](hantera-anvandare.md) — Bjud in användare (administratör)
* [Översikt av ytorna](oversikt.md) — Var du hittar huvudfunktionerna i admin
* [Använda startsidan](anvanda-startsidan.md) — Dashboard med snabbstart, jobb och biblioteksstatistik
* [Byta gränssnittsspråk](byta-granssnittssprak.md) — Växla mellan svenska och engelska i menyn
* [Använda hjälpchatten](anvanda-hjalpchatten.md) — Fråga hur appen fungerar i adminytan
* [Hantera återkoppling](hantera-aterkoppling.md) — Granska buggar, idéer och åsikter från hjälpchatten
* [Profil och organisationsuppgifter](profil-och-organisation.md) — Namn, yrkesroll, profilbild och expertförslag

# Körningar

* [Inspektera en execution-körning](inspektera-execution-run.md) — Läs Run, Attempts, evidence och resultat (endast visning)
* [Hantera körningar](hantera-korningar.md) — Söka, filtrera, duplicera och ta bort körningar
* [Skapa en ny körning](skapa-korning.md) — Grunduppgifter, tidslinje och gren
* [Välja plattform och läge för en körning](valja-plattform-och-lage-for-korning.md) — Twitter/Reddit, egna inlägg och guidat vs snabbläge
* [Konfigurera en dag i tidslinjen](konfigurera-dag-i-tidslinjen.md) — Injektioner, ronder och intervjuer per dag
* [Starta en simulering](starta-simulering.md) — Starta en sparad körning och följ jobbet
* [Reaktionsmodell i simuleringen](reaktionsmodell-i-simulering.md) — Vem reagerar, vem får kommentera och när nollställs reglerna
* [Läsa simuleringsresultat](lasa-simuleringsresultat.md) — Flöde, agenter och jämförelser
* [Följa live-flöde vid A/B-simulering](folja-live-flode-vid-ab-simulering.md) — Växla variant A/B medan simuleringen körs
* [Kopiera inlägg och kommentarer från simulering](kopiera-inlagg-och-kommentarer-fran-simulering.md) — Urklipp från flödet
* [Visa agentresonemang i simulering](visa-agentresonemang-i-simulering.md) — Läs resonemang före inlägg och kommentarer
* [Visa agentverktyg i simulering](visa-agentverktyg-i-simulering.md) — Se verktygsanrop före inlägg och kommentarer
* [Inspektera nätverk i simulering](inspektera-natverk-i-simulering.md) — Följare, tystnader och åtgärdsstatistik
* [Intervjua persona i simulering](intervjua-persona-i-simulering.md) — Chatt med persona utifrån flödeskontext efter vald dag
* [Lägga till SSR-ankare från körning](lagg-till-ssr-ankare-fran-korning.md) — Tagga kommentarer från flödet som ankare
* [Förstå lexikal konvergens i simulering](forsta-lexikal-konvergens-i-simulering.md) — Tolka kvalitetsvarningar när många agenter delar samma fraser

# Personas

* [Hantera personas](hantera-personas.md) — Bibliotek, sökning och snabbredigering
* [Skapa och redigera persona](skapa-och-redigera-persona.md) — Kompositör, profil, verktyg och chatt
* [Hantera meddelanden i personachatt](hantera-meddelanden-i-personachatt.md) — Ta bort eller skicka om enskilda meddelanden
* [Generera personavarianter](generera-personavarianter.md) — Fem varianter från en baspersona

# Populationer

* [Hantera populationer](hantera-populationer.md) — Lista, sök och hantera populationer
* [Bygga en population](bygga-population.md) — Recept, fördelningar och generering
* [Visa och redigera population](visa-och-redigera-population.md) — Medlemmar och fingeravtryck
* [Spara en populationspersona i biblioteket](spara-populationspersona-i-biblioteket.md) — Gör auto-genererade medlemmar till bibliotekspersonas

# Budskap

* [Hantera budskap](hantera-budskap.md) — Budskapsbiblioteket
* [Skapa budskap i verkstaden](skapa-budskap-i-verkstaden.md) — Skriv, sammanfatta och generera varianter

# Grunddata och jobb

* [Använda Verktyg (administratör)](anvanda-verktyg.md) — Flikarna under Verktyg och var du går vidare
* [Hantera konfigurationer](hantera-konfigurationer.md) — Prompts och grunddata per konfiguration
* [Hantera kundmoduler](hantera-kundmoduler.md) — Slå på och av produktmoduler per kund
* [Redigera kundens organisationsuppgifter](redigera-kundens-organisationsuppgifter.md) — Organisation, org.nr och adress per kund
* [Rensa en kunds dokument](ta-bort-kundens-dokument.md) — Radera en kunds uppladdade dokument och kunskapen som byggts från dem
* [Redigera panelkatalog](redigera-panelkatalog.md) — Sub-frågor, default-expertprofiler och förslag från underlag
* [Konfigurera panelkatalog för Expertgranskning](konfigurera-panelkatalog-for-expertgranskning.md) — Sub-frågor för expertgranskningens panel
* [Hantera SSR-ankare](hantera-ssr-ankare.md) — Skapa, testa och publicera ton- och stilankare för rapporter
* [Granska klausulankare](granska-klausulankare.md) — Svara Ja eller Nej på klausuler för verifierade exempel
* [Redigera grunddata](redigera-grunddata.md) — Kataloglistor och distriktskartor under en konfiguration
* [Använda playground](anvanda-playground.md) — Kalibrera anchors, jämföra SSR och prova promptvarianter
* [Prova bildreaktion i playground](prova-bildreaktion-i-playground.md) — Testa persona-reaktion och SSR på uppladdad bild
* [Hantera embedding-cache](hantera-embedding-cache.md) — Visa och rensa cachade SSR-ankarembeddings och budskapsbilder
* [Visa expertminnen](visa-expertminnen.md) — Se, redigera och ta bort vad experterna har sparat i långtidsminnet
* [Välja LLM-modell](valja-llm-modell.md) — Skapa LLM-konfigurationer, sätt default och välj default, fast eller Auto per prompt
* [Följa bakgrundsjobb](folja-bakgrundsjobb.md) — Status för generering, simulering, sourcing, rättsunderlag och rapporter
* [Följa Word-granskning i bakgrundsjobb](folja-word-granskning-i-bakgrundsjobb.md) — Status för expertgranskning startad i Word-tillägget
* [Följa research i realtid](folja-research-i-realtid.md) — Frågor, källor och bedömningar i research innan expertgranskning och panel

# Due Diligence (bolag)

* [Använda Due Diligence-ytan](anvanda-due-diligence-ytan.md) — Meny, flöde och skillnad mot politisk simulering
* [Hantera experter](hantera-experter.md) — Sök, öppna och ta bort experter i biblioteket
* [Skapa och redigera expert](skapa-och-redigera-expert.md) — Profil, chatt och vilka verktyg experten får använda
* [Hantera expertpaneler](hantera-expertpaneler.md) — Lista, duplicera och ta bort sparade paneler
* [Komponera en expertpanel](komponera-expertpanel.md) — Välj experter och spara panelen direkt
* [Visa och redigera expertpanel](visa-och-redigera-expertpanel.md) — Medlemmar, generera expert från underlag och ta bort panel
* [Hantera kampanjer](hantera-kampanjer.md) — Sök, öppna och ta bort Due Diligence-kampanjer
* [Köra en Due Diligence-kampanj](kora-dd-kampanj.md) — Skapa kampanj, chatta fram bolag och köra Due Diligence per kandidat
* [Byt namn på en Due Diligence-kampanj](byt-namn-pa-dd-kampanj.md) — Ändra kampanjens titel på fliken Översikt

# SME

* [Använda SME-chatten](anvanda-sme-chatten.md) — Välj företag/klient och chatt, chatta med experter och paneler, diagram och arbetsyta
* [Välja talare i gruppröst](valja-talare-i-gruppröst.md) — Ge ordet till expert som räckt upp handen under panelröst
* [Använda workspace-chatten](anvanda-workspace-chatten.md) — Välj företagets eller klientens workspace, ladda upp dokument och gör research i chatten
* [Visa modellens arbete i workspace](visa-modellens-arbete-i-workspace.md) — Verktygsanrop, mellansteg och källnummer i SME-workspace
* [Arbeta med dokument i workspace](arbeta-med-dokument-i-workspace.md) — Ladda upp flera filer samtidigt, arbeta med dokumentsamlingar och kommentera passager

# Expertgranskning

* [Välja och ladda upp underlag i modulerna](valja-underlag-i-modulerna.md) — Mappar, uppladdning, förhandsvisning och rapporter i dialogen Välj underlag
* [Använda expertgranskning](anvanda-expertgranskning.md) — Ladda upp eller klistra in text, ange granskningsavsikt, välj panel och kör en granskning
* [Förstå och annotera underlag](forsta-och-annotera-underlag.md) — Lägg till egna fakta, frågor, bokmärken och anteckningar i dokumentet
* [Använda expertgranskning i bolagsytan](anvanda-expertgranskning-i-bolagsytan.md) — Samma funktion under Bolag-menyn för DD-only-konton
* [Granska ett dokument i Word](granska-dokument-i-word.md) — Välj panel och omfattning, svara på avsiktsfrågor i Word-tillägget; tillämpa eller avfärda förslag medan granskningen körs
* [Byta språk och inloggning i Word-tillägget](byta-sprak-och-inloggning-i-word-tillagget.md) — Språk i sidopanelen och byta sparad token

# Rättsunderlag

* [Använda rättsunderlag](anvanda-rattsunderlag.md) — Spara utkast, sök källor och läs PM:et

# Tabular Review

* [Förbereda avtal för Tabular Review](forbereda-avtal-for-tabular-review.md) — Ladda upp och indexera avtal så de kan väljas i Dokumenturval
* [Använda Tabular Review](tabular-review.md) — Lista reviews, fyll tabellen, filtrera och granska klausuler i originalet

# Rapporter

* [Hantera rapporter](hantera-rapporter.md) — Lista och öppna beställda rapporter
* [Öppna rapporter per modul](oppna-rapporter-per-modul.md) — Flikar för politik, Due Diligence, expertgranskning och rättsunderlag
* [Beställa en rapport](bestalla-rapport.md) — Sammanfattning eller jämförelse från resultat
* [Läsa simuleringsrapport](lasa-simuleringsrapport.md) — Öppna och läsa HTML-rapporten
* [Läsa Due Diligence-rapport](lasa-due-diligence-rapport.md) — Tolka panelpoäng, källor och nyckeltal i DD-rapporten
* [Läsa expertgranskningsrapport](lasa-expertgranskningsrapport.md) — HTML-rapport och PDF-underlag efter granskning
* [Läsa rättsunderlags-PM](lasa-rattsunderlags-pm.md) — Juridiskt PM, källor och Spinndoktor efter rättsunderlag
* [Spinndoktor — rapportchatt](spinndoktor-rapportchatt.md) — Resonera kring en klar rapport med Spinndoktor

# Taggar

Återanvänd dessa taggar i nya guider: `korningar`, `personas`, `populationer`, `budskap`, `grunddata`, `jobb`, `rapporter`.
