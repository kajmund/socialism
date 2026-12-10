# Manual update log

## 2026-12-10

* Docs automation re-verified overview/report menu copy against current SPA module nav and report modes (`quick` for new politik reports; `full` legacy). No operator copy change this run. Developer docs branch refreshed with SWE/Tabular/GLiNER runbooks plus a pointer to open Tabular Laya C4 verification (#469).

## 2026-12-06

* Docs automation re-verified the 2026-12-03 overview/report menu corrections against current SPA module nav (no operator copy change).

## 2026-12-03

* **Rapporter**: [Hantera rapporter](hantera-rapporter.md) nämner flikarna Expertgranskning och Rättsunderlag (inte bara Politik/DD) och att äldre politiska rader kan heta *Full rapport (äldre)*.
* **Rapporter**: [Öppna rapporter per modul](oppna-rapporter-per-modul.md) beskriver Politik som snabbrapporter; *full* är legacy-etikett.
* **Översikt**: [Översikt av ytorna](oversikt.md) listar moduldrivna poster (Rättsunderlag, Tabular Review, bolagsyta) plus Profil och Användare.

## 2026-11-26

* Same report / overview menu corrections first drafted on the docs automation branch (now carried forward).

## 2026-11-02

* **SME**: Guiden för SME-chatten beskriver tvånivå-val av företag/klient och namngiven chatt (**Ny chatt**), samt **Diagram** i arbetsytan (staplar, ringar och siffror med källreferenser).

## 2026-10-26

* **Expertpaneler**: Guiden för detaljsidan beskriver **Generera expert** och **Ta bort panel**.
* **Tabular Review**: Guiden täcker listan, kolumnhantering och sök/statusfilter.
* **SME / live voice**: **Rensa chat** tar nu bort historiken ordentligt — meddelandena kommer inte tillbaka vid omladdning. Intervjuer och andra experters chattar lämnas orörda.
* **Experter / live voice**: Per expert går det nu att slå på **Rätta STT-fel** (Socialism Live Speech) med egen tidsgräns — en Cerebras-modell ser samtalet och rättar uppenbara felhörningar innan experten svarar.
* **Experter / live voice**: Nytt leverantörsval **OpenAI (röst till röst)** i kompositörens Live voice — experten hör talet direkt som ChatGPT:s röstläge och svarar med en av OpenAI:s röster. Under **Modell** väljer du OpenAI-modell per expert, med den nyaste tal-till-tal-modellen först.
* **SME / live voice**: Nyckelordsbiasen i taligenkänningen är mindre aggressiv, och det du sagt kontrolleras en andra gång när du pratat klart — expertens svar bygger på den rättade texten även när webbläsaren hörde fel i farten.
* **SME / live voice**: Långa upplästa svar avbryts inte längre med "Svaret kunde inte läsas upp" — uppläsningen får ta den tid svaret kräver, och tidsgränsen gäller nu bara tystnad från röstleverantören.

## 2026-10-23

* **Tabular Review**: Ny guide för den opt-in-tabell där avtal jämförs mot klausulankare. Cellen visar ordagrann klausul och similarity. Ingen träff betyder inte att klausulen saknas.
* **Verktyg**: Ny flik **Klausulankare** där administratörer svarar Ja/Nej på klausuler. Svaren sparas. Ett Ja blir inte automatiskt ett aktivt ankare.


## 2026-10-20

* **SME / live voice**: Korta bekräftelser som *mm*, *ja* och *precis* avbryter inte experten. *Stopp*, *nej* och *vänta* tystar uppläsningen direkt. Webbläsarens ekoreducering måste vara på.

## 2026-10-19

* **Kunder**: Ny guide för att rensa en kunds dokument och härledd kunskap.

## 2026-10-18

* **SME**: I live voice fångas det du säger från första stund: tal som yttras medan röstsamtalet kopplar upp tappas inte längre. Kort brus (till exempel en hosta) visar inte längre ett fel i chatten — samtalet fortsätter lyssna.

## 2026-10-12

* **SME / workspace**: Ny guide för **Modellens arbete** — flikikonen i workspace visar verktygsanrop och mellansteg. Numrerade källknappar i chatten öppnar citerade källor i workspace.
## 2026-10-17

* **SME**: När du skickar en fråga skriver experten först en kort rad i chatten (till exempel att hen kollar på det) och skickar den direkt till dig; därefter följer det fullständiga svaret som en fortsättning på den raden. Dröjer svaret skriver experten också en framstegsrad, till exempel att hen fortfarande arbetar med avtalet. Båda ligger kvar; bara det fullständiga svaret sparas.
* **SME**: I live voice hälsar experten inte längre med en allmän fråga när historiken saknas — experten håller tyst och du inleder.

## 2026-10-14

* **SME**: En expert kan visa flera sökträffade dokument som en egen flik med sökrubrik och förhandsvisning av första sidan. Välj ett dokument i samlingen för att öppna det.
* **SME**: Samma fil i samma workspace hoppas över vid uppladdning och får status **Redan inläst**. Innehållet jämförs, inte filnamnet.

## 2026-10-13

* **Underlag**: Uppladdade dokument blir användbara när originaltexten är indexerad. Automatiska fakta- och frågekort skapas inte längre vid ingest. Egna markeringar, kommentarer, bokmärken och anteckningar finns kvar.
* **SME**: PDF öppnas som PDF. Word öppnas som Word, utan konvertering.

## 2026-10-12

* **SME**: **Lägg till underlag** tar emot många Word- och PDF-filer i samma ruta. Varje fil visar uppladdning och ingest. Du kan lämna rutan och komma tillbaka. När en fil är sökbar kan du öppna den. En fil som misslyckades kan du försöka med igen.
* **SME**: När en relationskarta har många samband står de också i en lista vid grafen. Välj en uppgift eller ett samband så visas de kopplingarna, och de övriga tonas ner.
## 2026-10-18

* **SME / dokument**: Rutan **Läs in dokument** tar emot flera filer samtidigt. Varje fil får en egen rad med uppladdnings- och bearbetningsstatus som går stegvis fram till **Klar**, och arbetet fortsätter i bakgrunden om du lämnar rutan.
* **SME / dokumentsamling**: Experten kan samla utvalda dokument i en **Dokumentsamling** som visas med miniatyrer och avgränsar vilka dokument du arbetar med. Samlingen får en egen flik i dokumentraden.
* **SME / dokumentkommentarer**: Markera en passage i ett dokument och kommentera den i kommentarslisten till höger. Korten visar vem som skrev vad, egna kommentarer kan ändras och trådar svaras på med **Svara**.

## 2026-10-11

* **SME**: När du tar bort en kommentar försvinner också markeringen den hör till, även när en expert har skrivit den.
* **SME**: Du kan ta bort en kommentar vid en markering, även när en expert har skrivit den.
* **SME**: Du kan lämna en kommentar på någon annans markering utan att ändra den. En expert kan skriva en kommentar tillsammans med sin markering. Den visas i expertens namn vid passagen.
* **SME**: En markering kan ha en kommentar. Kommentarerna visas i en ruta till höger om dokumentet, i höjd med passagen. Ikonen till vänster om sidbläddringen i PDF-huvudet visar eller döljer rutan.
* **SME**: Du kan markera flera passager i samma dokument. Den föregående ligger kvar när du markerar nästa.
* **SME**: Säger en expert att en passage är markerad syns den markeringen i dokumentet, även när flera experter svarar i samma grupp.
* **SME**: När flera experter i en grupp markerar i samma avtal syns varje experts passager, i den expertens färg och med expertens namn.
* **SME**: En markering i dokumentet följer stycket du drar över. Din markering är gul och visar ditt namn. Varje expert har en egen färg och sitt namn vid sin markering. Experterna ser vem som har markerat vilken passage.
* **SME**: I PDF-visaren bläddrar du mellan sidorna genom att scrolla. Sidnumret följer den sida som syns.
* **SME**: En relationskarta som ligger framme kan experter och expertpaneler läsa, både i text och i röst. Där syns händelser, villkor, konsekvenser och om ett samband är en tolkning.
* **SME**: I en öppen chatt ligger **Rensa chatt**, **Minnen**, **Välj verktyg** och **Intervju** i menyn till höger om namnet. Chatten är smalare.
* **SME**: Rutan för dokument som går att öppna är en tabell med namn, typ och när posten skapades. Underlag, dokument, relationer och jämförelser ligger i samma tabell.
* **SME**: Menyn längst till höger öppnas vid klick. Rutan för dokument som går att öppna är stor och visar uppgifterna för underlag, skapade dokument och relationer.
* **SME**: **Lägg till underlag**, **Starta research**, **Evidens** och kunskapsområdet ligger i menyn längst till höger. Workspacenamnet står bredvid menyn.
* **SME**: **Evidens** sitter till vänster om dokument som går att öppna och öppnar sökningen i en ruta. Jämförelse, dokument och relationer finns bara som flikar, utan en rad ovanför.
* **SME**: Öppna underlag ligger som flikar ovanför dokumentet, och stäng-krysset syns på varje flik. Knappen till vänster om **Workspace** öppnar listan över dokument som går att öppna. Jämförelse, dokument och relationer öppnas som flikar på samma sätt.
* **SME**: I en öppen expertpanel öppnar gruppikonen bredvid namnet redigering. Där går det att ändra namn, lägga till en expert, ta bort en expert, generera en expert och ta bort expertpanelen.
* **SME**: Expertpanelerna ligger tillsammans med experterna till vänster i chatten. Ett meddelande i panelen ligger kvar där och kopieras inte till experternas egna chattar. Experten minns ändå det som sades.
* **SME**: När ett skapat dokument ligger framme är det den texten experterna läser, även om andra avtalsflikar är öppna. De ska inte säga att dokumentet saknas i vyn. Ett tidigare svar om att det saknas gäller inte när dokumentet ligger framme. De svarar på det som just sades och upprepar inte en genomgång som redan getts.
* **SME**: Ett dokument som redan ligger framme i arbetsytan kan alla experter läsa, utan att var och en öppnar det.
* **SME**: Om du pratar medan en expert svarar i gruppens röstsamtal avbryts uppläsningen, på samma sätt som med en enskild expert. Ett kort ja eller mm avbryter inte.
* **SME**: Skriv `@` i en enskild chatt eller i en grupp för att peka ut ett underlag eller ett dokument som skapats i arbetsytan. Listan visar båda, och experterna läser det dokument du pekar ut.
* **SME**: Ett skrivet meddelande i gruppen använder samma expert som röstsamtalet. Experten kan läsa och öppna dokumenten i arbetsytan på samma sätt.
* **SME**: Experterna i en grupp ser avtalet som är öppet i arbetsytan, både när du skriver och när du pratar. Ber du gruppen öppna ett avtal öppnas det en gång i arbetsytan. Ber du dem öppna ett dokument som skapats i arbetsytan öppnas det som en egen flik i dokumentvyn, och texten går att läsa där. Ett sådant dokument syns för experterna även om det inte är en uppladdad fil. Det läses och öppnas på samma sätt som övriga dokument. Det som ligger framme kan de läsa. Samma sak gäller en enskild expert, både när du skriver och när du pratar.
* **SME**: Gruppikonen längst till vänster i huvudet öppnar expertpanelerna i en ruta. Listan är samma experter som i chatten, även när du lägger till medlemmar. **Starta gruppchatt** öppnar panelens konversation. Telefonikonen i skrivfältet startar röstsamtalet. Det du säger skrivs ut och ligger kvar. Ett felhört namn, till exempel Claes i stället för Klas, ger ändå rätt expert ordet. Experterna hör gruppens samtal. I röstsamtalet svarar den som ligger närmast det du sa. Den som har en egen poäng räcker upp handen, flera kan göra det samtidigt, och handen ligger kvar medan personen har ordet. Den tas ner när repliken är slut. De som inte har sagt något behåller handen. Den som svarar lägger till sin poäng om det som just sades och nämner inte handen. Om du pratar medan en expert svarar avbryts repliken, utom ett kort ja eller mm. Det du säger skickas först när du har pratat klart. Ett skrivet inlägg besvaras utifrån det som redan sagts i gruppen. En pågående replik avbryts inte.

## 2026-10-10

* **Expertchatten / röst**: Experten kan starta research i samma svar när
  frågan kräver en ny undersökning. Ett extra bekräftande svar behövs inte.
* **SME**: **Rensa chatt** tar bort meddelandena i den öppna expertchatten
  eller expertpanelen. Samma text försvinner även i expertens andra
  arbetsytor. Röstmeddelanden där, minnen, dokument och företagets
  expertintervju ligger kvar.
* **SME**: Administratörer öppnar kunskapsgrafen med grafikonen till
  vänster om research-ikonen. Där går det att läsa noder och kopplingar
  i kunskap och minne.

## 2026-10-09

* **SME**: Skriv `@` i meddelandefältet för att hänvisa till ett underlag.
  Listan fyller i dokumentnamnet.
* **Experter**: Chatten, röstsamtalet och SME-chatten är in-character.
  Intervju finns kvar som ett eget läge. Under demografi kan du sätta kön.

## 2026-10-08

* **SME / dokumentutkast**: Ett färdigt utkast öppnas i arbetsytan när
  jobbet blir klart. Från **Bakgrundsjobb** går det också att välja
  **Öppna utkast**. Utkastet utgår från samtalet och uppdraget, inte
  bara från uppladdade filer som råkar ligga i arbetsytan.
* **SME / Live Speech**: Röstknappen använder nu samma expertchatt, historik,
  verktyg och modellval som textchatten. Experten pratar först och tar upp
  det ni senast pratade om. Preliminär transkription visas medan du talar.
  Korta *mm* avbryter inte svaret. En längre fråga kan få en kort
  lyssnarsignal, och ett långsamt uppslag kan få ett talat lägesbesked som
  inte sparas. Text under samtalet avbryter uppläsningen men lämnar
  röstläget kvar. Du kan pausa mikrofonen, avbryta uppläsningen eller säga
  stopp för att avbryta svaret.
* **Experter / röstfunktion**: Socialism Live Speech kan väljas separat från
  Gemini och ElevenLabs. Vald ElevenLabs-röst används för uppläsningen i
  workspace-chatten.
* **Live Speech / v4 Turbo**: Uppläsningen kan använda känslo- och
  framförandetaggar utan att taggarna visas eller sparas i chatten.

## 2026-10-04

* **Workspace-chatten / dokumentmarkeringar**: Egna markeringar i PDF- och textdokument är lokala utkast tills en fråga skickas. Frågan låser passagen och dokumentversionen; verifierad källhänvisning och fråga sparas tillsammans. En senare markering gäller nästa fråga. Klick i dokumentet tar bort utkastet, och en omladdning av webbsidan tar bort en ännu oanvänd markering. Originalet och dokumentets frågor och svar ändras inte.
* **PDF-markeringar under röstsamtal**: Ett yttrande väntar på att dess markering har verifierats och sparats. En senare markering byter inte vilket avsnitt yttrandet gäller.
* **PDF-markeringar**: Giltiga markeringar av flera rader och delar av ord avvisas inte på grund av skillnader i hur mellanrum läses. Markeringen kontrolleras mot originalets tecken på de valda positionerna.
* **PDF med flera kolumner**: Egna markeringar verifieras mot originalets text på de markerade positionerna. Giltiga markeringar inom en kolumn kan sparas utan att andra kolumners text stör kontrollen.
* **PDF-markeringar och felmeddelanden**: Markerad text följer dokumentets läsordning med mellanrum mellan orden. Verifieringsfel för en markering skiljs från en ändrad källa, och tidigare fel försvinner efter en lyckad åtgärd.
* **PDF-markeringar**: Ett vanligt klick i dokumentet tar bort den aktiva markeringen. Dra över texten för att markera ett nytt avsnitt.
* **Dokumentvisning**: En PDF kan öppnas även när hänvisningen gäller hela dokumentet. Citat följer läsordningen på sidan och måste kunna lokaliseras entydigt innan en markering bekräftas; dokumentet ligger kvar vid markeringsfel. En ny evidenssökning kan ge markeringspositioner till ett äldre citat.
* **Underlag**: **Försök igen** återupptar en misslyckad bearbetning av samma uppladdade original, till exempel efter en serveromstart.

* **SME**: Expertchatten har en sparad arbetsyta för text och live voice. Där kan användaren ladda upp källor, öppna dokumentankare, jämföra uppgifter, visa relationsgrafer och skapa dokumentutkast med versionshistorik och Word/PDF-export. Bakgrundsjobb fortsätter efter avslutat röstsamtal. Rösttjänsten kräver ElevenLabs-konfiguration.
* **Workspace-chatten**: Företagets workspace är standard. Klienter kan få egna workspaces med separata konversationer och dokument. Filikonen laddar upp avtal och andra underlag; researchikonen öppnar frågedialogen med ett uttryckligt dokumentval. Status och citerade originalpassager visas i chatten.

## 2026-10-03

* **Research**: Giltiga färdiga resultat kan återanvändas för samma fråga och sammanhang. Närliggande frågor kontrolleras mot tidigare svar innan ny research behövs. Källor och bedömning visas från det tidigare underlaget.
* **Expertchatten / SME**: När experten behöver ett verktyg säger eller skriver hen först en kort egen mening om att hen tar reda på det. Uppslaget fortsätter i bakgrunden. Resultatet vävs in i nästa svar, eller kommer som ett nytt meddelande om du väntar.
* **Expertchatten / SME**: Ett färdigt röstvarv syns i chatten. Experten får minnet av varvet en gång, även om samma varv sparas igen.
* **Expertchatten / SME**: Chatten behåller de senaste 40 meddelandena. Ett nytt meddelande tar bort det äldsta.
* **Expertchatten / SME**: Experten slår upp tidigare fryst research med verktyget **Slå upp tidigare research** när frågan behöver den. Uppslagningen sker inte längre automatiskt före varje svar. Nya minnen från chatten skrivs efter att svaret har kommit tillbaka.

## 2026-09-21

* **LLM**: Under **Verktyg** → **LLM** skapar du namngivna konfigurationer (modell, temperatur, roll och capabilities). En av dem är default. Under **Konfigurationer** kan varje prompt använda default, en fast konfiguration eller Auto. Auto klassificerar uppgiften och matchar mot roll och capabilities.
* **Research**: Huvudfrågor kan få tydligt märkta härledda sammanställningar från besvarade underfrågor. Besvarade frågor visas inte längre samtidigt som väntande på historiska beroenden.

* **Research**: Källor i inspektören grupperas per dokument. Kortet visar hur många frågor och analyser som använder källan och hur många analysfel den har. Du kan fälla ut de frågespecifika posterna.
* **Experter / SME**: En ny expert sparas på den kund kontot tillhör, även för administratör. Administratör utan kundkoppling sparar som tidigare i Bolag demo. Listan under **Experter** och SME-chatten visar samma kunds experter.
* **Expertchatten / SME**: En expert kan nu använda **Fråga en annan expert** när en fråga ligger utanför den egna kompetensen. En kunnig kollega svarar i sin egen chatt, den första experten återger svaret direkt och båda experternas minnen uppdateras med frågan och svaret.

## 2026-09-20

* **Research**: Juridisk research kombinerar nu frågespecifik sökning med lagen.nu:s hänvisningsgraf, väljer fler unika och relevanta rättsfall och hämtar relevanta avsnitt ur förarbeten. Evidensbedömningen skiljer tydligare mellan direkt stöd, motbevis, uteblivet efterfrågat utfall och perifer omnämning.
* **Research**: Samma underliggande källa visas bara en gång för bedömningsmodellen även när flera researchfrågor har hittat den. Bedömningen omfattar nu även uppföljningsfrågor, och rättsfallssökning prioriterar domskäl med exakt lagrum framför parternas yrkanden och orelaterade paragrafträffar.
* **Research**: Dokumentkällor och exakta källavsnitt lagras nu kanoniskt. Om flera researchbehov hittar samma passage skapas en gemensam källa med flera behovskopplingar, inte flera källkopior. Olika relevanta avsnitt ur samma dokument behålls separat.
* **Research**: Nya researchkörningar blandar inte längre in äldre grafkällor automatiskt. Juridiska rättsfall hämtas med längre dokumentfönster, avgränsas till domskäl och domslut och måste behandla det efterfrågade lagrummet; förarbetesträffar filtreras på samma exakta lagrum.
* **Expertchatten / SME**: Telefonikonen till höger om textfältet öppnar en samtalsvy med expertbild, status, samtalstid, mikrofon, högtalare och lägg på. En kort ringsignal spelas innan experten svarar med sitt namn och en mörk manlig röst. Experten får kontext om användaren, bolaget och en LLM-sammanfattning av sina minnen från de senaste fyra timmarna, och kan använda samma valda verktyg som i textchatten. Research kräver uttrycklig bekräftelse. Ljud och fullständigt transkript sparas inte, men relevanta fakta från färdiga samtalsvarv kan skrivas till expertminnet i bakgrunden. I SME visas ikonen för enskilda experter, inte expertpaneler.

## 2026-09-19

* **Research**: Juridisk research via lagen.nu söker nu även svenska domstolsavgöranden. Frågor om hur ett namngivet lagrum har tillämpats använder hänvisningsgrafen för att hitta relevanta avgöranden. Lagtext, rättsfall och förarbeten behandlas som separata källtyper.
* **Research**: Uppladdat kund- och ärendematerial används inte längre som researchkälla. Materialet kan fortfarande läsas och struktureras som underlag, men aktiveras inte som evidens innan det finns regler för ursprung och tillit.
* **Research**: Research utan kopplat ärende (till exempel från SME-chatten) söker inte längre i ärendespecifik kunskap. Tidigare visades felet `case_knowledge requires case_id`.
* **Research**: Ett misslyckat expertresearch-jobb kan återupptas från jobblistan eller researchvyn. Den fortsätter från redan sparade frågor och evidens, till exempel efter en serveromstart.
* **Research**: En avslutad expertresearch kan köras om från jobblistan eller researchvyn. Det skapar ett nytt jobb med samma fråga, till exempel när den första körningen sökte i fel källa.
* **SME**: Bakgrundsjobb och **Min profil** öppnas i modaler ovanpå chatten i stället för separata sidor. Research-ikonen visar pågående och avslutade research-jobb i en dropdown och öppnar vald körning i modal.
* **Experter / SME**: Expertprofiler kan ha profilbild som sparas i molnet. Klicka på bilden till vänster om namnet i redigeraren för att ladda upp eller ta bort. Bilden syns i SME-listan och chatthuvudet när den finns.
* **SME**: Den runda expertikonen i listan och i chatthuvudet öppnar expertens profilfält i en modal ovanpå chatten.
* **Moduler**: Vänstermenyn, sidåtkomsten och rapportflikarna följer nu samma kontobehörigheter. Egna menyval uppdateras direkt när kundmoduler sparas. Rapporter, Återkoppling och Jobb kräver inte längre Politik.

## 2026-09-18

* **Underlag**: Uppladdade filer läses nu automatiskt som ett bakgrundsjobb. Bredvid PDF:en visas neutral dokumentkunskap med fakta och frågor och svar. Klick på en post går till källtexten. Markerad text kan sparas manuellt som fakta, fråga och svar, bokmärke eller anteckning. OCR ingår inte ännu; PDF:er utan textlager markeras tydligt.
* **Underlag**: PDF-förhandsgranskningen ligger kvar stabilt medan dokumentkunskap byggs. Om en automatisk Q&A-batch tar för lång tid behålls dokumenttexten och lyckade poster, och vyn visar att resultatet är delvis klart.
* **Expertgranskning**: Under research visas en beständig livevy med generella frågor, ansvariga experter, beroenden, källor, bedömningar och kunskapsluckor. Vyn kan lämnas och öppnas igen utan att historiken försvinner. En obesvarad fråga stoppar inte längre oberoende researchgrenar, och expertgranskningen fortsätter med tillgänglig fryst evidens.
* **Expertchatten**: Frågor matchas semantiskt mot kundens tidigare generella researchfrågor. Finns relevant fryst evidens kan experten använda den utan att starta ny research; annars måste experten fortfarande be om bekräftelse innan ett bakgrundsjobb skapas.
* **Expertminnen**: En expert som har ställt eller ansvarat för en besvarad researchfråga får en separat minnesnotering märkt **Researchsvar**. Källorna ligger kvar i det gemensamma kunskapslagret och kopieras inte in i expertens minne.

## 2026-09-17

* **SME**: **Alla** visar både experter och expertpaneler. **Grupper** visar bara paneler. **Olästa** samlar olästa trådar av båda typerna.
* **SME**: Portföljikonen öppnar samma **Bakgrundsjobb**-lista som övriga längre jobb, så du kan följa research som en expert har startat.
* **Experter**: Verktygsvalet har en grupp **Research** med **Starta research**. Att ändra ett annat verktyg tar inte bort researchverktyget.
* **Expertgranskning**: Webbgranskningen samlar och fryser researchunderlag innan expertpanelen startar. Under **Live-panel** kan du öppna researchkörningen och läsa plan, källor och kvarvarande luckor. Panelen gör inga egna live-sökningar. Word-tillägget startar fortfarande ingen research.
* **SME**: Chatten använder samma Devbrains-design och chattkomponent som expertchatten. **Alla** visar experter och expertpaneler, **Grupper** visar expertpaneler och **Olästa** samlar nya expertsvar.
* **SME**: Ett expertsvar fortsätter att tas fram när du byter konversation. Nya svar markeras med en gul punkt centrerad i chatkortets högra kant.
* **SME**: **Minnen** i expertens chatthuvud öppnar expertchattens minneslogg för läsning, redigering och rensning.
* **SME**: Initialerna längst upp till höger öppnar användarmenyn. Administratörer kan öppna **Verktyg** i en stor modal; **Logga ut** ligger längst ned.
* **SME**: Expertchatten visar förslag på följdfrågor och erbjuder bilduppladdning när den aktiva modellen har stöd för bilder.
* **SME**: Verktygsikonen i expertens chatthuvud öppnar samma verktygsval som expertchatten och sparar ändringarna direkt.
* **SME**: Expertsvar går genom en gemensam livekanal och routas till rätt konversation. Valda expertverktyg används även när du byter chatt under svaret.
* **SME**: Experterna i en grupp hör alltid till samma kund som gruppen och visas därför även under **Alla**.
* **Kunder**: Under **Verktyg** → **Kunder** kan administratören välja en GUI-produkt separat från kundens moduler.

## 2026-09-15

* **Expertminnen**: En bild från expertchatten följer med minnet och visas i loggen under **Verktyg** och i chatten.
* **Expertminnen**: **Rensa alla** tar bort minnen för det filter du valt under **Verktyg**, eller alla minnen för den öppnade experten i chatten.
* **Expertminnen**: Under **Verktyg** → **Minnen** och i expertchatten kan du redigera eller ta bort sparade minnen. Nya minnen skrivs på samma språk som källan.
* **Expertminnen**: Under **Verktyg** → **Minnen** kan du läsa långtidsminnen per kund och expert. I expertchatten öppnar **Minnen** samma logg, och en liten rad visar om något just sparades.

## 2026-09-14

* **Personachatt / körningsintervju**: Bildbifogning gäller bara modeller med vision — **DeepSeek Flash** och **Qwen**. **DeepSeek V4 Pro** och GPT OSS är text-only (bildknappen döljs). Qwen: PNG/JPEG.
* **LLM under Verktyg**: DeepSeek-profiler är **Flash** och **V4 Pro**. Max tokens upp till 393 216. Reasoning effort för DeepSeek: `none` / `low` / `high` / `max`.

## 2026-09-13

* **LLM under Verktyg**: Ny sida för att välja aktiv chat-modell (DeepSeek / Cerebras GPT OSS / Cerebras Qwen), justera temperatur och reasoning effort, samt köra en probe med latency- och tokenstatistik.

## 2026-09-13

* **Expertgranskning i Word**: Avsiktsfrågorna hör till dokumentet. En senare granskning av en markering återanvänder samma svar. **Ändra granskningsavsikt** tar fram frågorna på nytt om mål eller perspektiv har ändrats. Rapporten visar rollen **Moderator** utan tillägg som "(Jag)".
* **Playground**: Prompt-iteration kör mot den konfigurerade chat-modellen, inte en hårdkodad DeepSeek-väg.
* **Expertgranskning i Word**: Varje kommentar i marginalen gäller en sakfråga och är kort. Längre expertresonemang finns bakom **Varför?**. Påståenden från dokumentet eller motparten märks som deras, inte som dina, och råden vänds till den roll du angett.
* **Expertgranskning i Word**: Kommentarer och råd vänds till den roll du angett i avsiktsfrågorna, till exempel föreningen du företräder eller om du är kandidat eller rekryterare. Experterna kan fortfarande peka på svagheter i din position, men de ger inte råd som om du stod på andra sidan. Har du inte angett någon sida skrivs texterna neutralt.
* **Expertgranskning i Word**: Avsiktsfrågorna styr vad som granskas, även om dokumentet är skrivet ur en annan parts synvinkel. **Granska** sitter i frågeformuläret och blir aktiv när alla obligatoriska svar är ifyllda. Passar inget av alternativen kan du välja **Annat / Inget av ovanstående** och skriva själv.
* **Expertgranskning i Word**: Förslag dyker upp i sidopanelen allteftersom en mindre del är färdig, inte först när ett helt kapitel är klart. Du kan tillämpa eller avfärda dem medan resten fortfarande granskas.

## 2026-09-12

* **Expertgranskning i Word**: Moderatorn tar fram högst två frågor per del och fäster varje fråga vid ett stycke. Om det är tydligt vilka experter som ska svara går frågan dit direkt; annars räcker de upp handen som tidigare.
* **Expertgranskning i Word**: Kommentarerna i marginalen är korta. En längre motivering finns bakom **Varför?** i sidopanelen. Klicka på ett förslag så hoppar Word till rätt stycke. Om stycket saknas eller är otydligt hoppar tillägget inte, och kortet visar det. Bara kommentarer som spelar roll för dokumentet och din granskningsavsikt visas.
* **Expertgranskning i Word**: Om en granskning misslyckas och du öppnar tillägget igen visas det riktiga felmeddelandet, inte bara ordet `failed`. Om avsiktsfrågorna inte kan läsas visas samma tydliga feltext som när frågorna är ogiltiga.
* **Expertgranskning i Word**: Innan granskningen startar får du några korta frågor utifrån det dokument som just lästs. Svaren styr analysen. **Övrigt till experterna** är en separat valfri tilläggsinstruktion och fylls inte i från frågesvaren.
* **Expertgranskning i Word**: Förslag från en färdig del av dokumentet visas medan resten fortfarande granskas. Du kan tillämpa eller avfärda dem direkt. En kompakt rad visar hur många delar som är klara.
* **Navigering**: Klick på **Due Diligence** behåller de andra menyvalen (politisk simulering, Expertgranskning, Rättsunderlag med mera) när kontot har flera moduler. En inloggning som bara har Due Diligence ser fortfarande bara den menyn.
* **Underlag**: Uppladdade filer sparas utan textextraktion. Word konverteras till PDF. Texten läses när experter körs eller föreslås. Expertgranskningsrapporten har flikarna Rapport och PDF i stället för att visa originaltexten i HTML. I **Välj underlag** kan du ta bort en fil direkt från fillistan, med bekräftelse.
* **Expertgranskning**: Under **Konfiguration** finns **Granskningsavsikt**. Där skriver du extra information till experterna, till exempel vilken part du företräder. Avsikten styr vad som ska analyseras. Samma fält finns i Word-tillägget.
* **Expertgranskning i Word**: Du kan granska hela dokumentet eller den aktuella markeringen. Markering gäller hela stycken. Experterna får fortfarande hela dokumentet som underlag, men förslag skapas bara för de valda styckena.
* **Expertgranskning i Word**: Kommentarer och omskrivningar är förslag i sidopanelen. Du tillämpar eller avfärdar varje förslag. Inget skrivs i dokumentet förrän du väljer Tillämpa. En ny granskning kan startas först när alla förslag är beslutade.

## 2026-09-11

* **Expertgranskning i Word**: Kommentarer fästs bara om tillägget kan peka ut rätt stycke säkert. Om dokumentet har ändrats visar sidopanelen hur många resultat som inte kunde placeras. Samma sammanfattning syns om du öppnar tillägget igen efter att jobbet är klart.
* **Execution**: Fryst underlag gör inte en expert kompetent. Saknas rätt sakkompetens på panelen lämnas frågan obesvarad. En kompetent expert som avstår är inte samma sak.
* **Expertgranskning i Word**: Varje kommentar fästs vid det stycke som bär observationen. Kommentarerna använder dokumentets partsnamn och antar inte att du är kund eller leverantör.

## 2026-09-10

* **Expertgranskning**: Experterna räcker bara upp handen när frågan ligger inom deras faktiska kompetens. Utanför området skapar de inte researchfrågor, och om ingen relevant expert finns stoppas den sakliga diskussionen — frågan lämnas obesvarad. Noll händer är ett giltigt svar.
* **Execution**: Du kan öppna en execution-körning via direktlänk och läsa varje historiskt attempt — input, konfiguration, researchplan, fryst evidence och resultat. Inget redigeras. Ett misslyckat attempt visar ändå det som hann sparas. Klick på `[E1]` i ett påstående hoppar till rätt evidence-kort.

## 2026-09-10

* **Expertgranskning i Word**: Samma observation från flera experter blir en kommentar som visar vilka som stödjer den. Faktisk oenighet, till exempel olika råd om en räntesats, syns fortfarande.

## 2026-09-09

* **Expertgranskning**: I **Live-panel** anger experterna först vilka underlag som behövs. Moderatorn slår ihop det till en researchplan innan någon räcker upp handen. Tom plan är normalt — då går panelen vidare som vanligt.
* **Expertgranskning i Word**: Sidopanelen följer Words ljusa utseende, med Devbrains-huvudet som märke. På fliken **Start** är ikonen Devbrains-huvudet i stället för en färgad ruta.
* **Bolagsytan**: Rubriken för en modul visas bara om bolaget har den modulen påslagen. Administratör ser fortfarande Expertgranskning och Rättsunderlag i huvudmenyn.
* **Expertgranskning i Word**: En moderator filtrerar först bort trivialt innehåll (till exempel kontaktuppgifter) och formulerar granskningsfrågor. Experterna räcker upp handen för frågor, inte för godtyckliga stycken, och kan avstå helt.
* **Rättsunderlag**: Ytan fungerar som Expertgranskning. Du ser en lista över körningar, sparar utkast under **Konfiguration** och läser källor eller PM under **Resultat**.
* **Personas**: I kompositören kan du välja samma verktyg som för experter (bolagssök och webbsök). De används i intervju och in-character-chatt.
* **Personas / Experter**: I arbetslägets intervju och in-character kan du fälla in profillagren (demografi, kompetens med mera) så chatten får mer plats.
* **Expertpaneler**: Du kan byta namn på en sparad panel från detaljsidan med **Ändra namn**.
* **Expertgranskning i Word**: Experterna får hela dokumentet som underlag och kommenterar bara stycken där de räcker upp handen. Klausulnummer används internt och syns inte i kommentaren. Omskrivning föreslås bara när minst två experter är överens om samma formulering.

## 2026-09-07

* **Manual**: Nya guider för plattform och läge på körning, panelkatalog för Expertgranskning och expertgranskning i bolagsytan. **Bakgrundsjobb** nämner även Due Diligence-sourcing och Rättsunderlag.
* **Expertgranskning i Word**: När flera experter är överens om samma formulering kan tillägget föreslå en omskrivning som spårad ändring. Du godkänner eller avvisar den i Word, precis som andra ändringar.
* **Expertgranskning i Word**: Nytt tillägg i Word på datorn. Du väljer en expertpanel, klickar **Granska** och ser kommentarer dyka upp i dokumentet. **Granska** igen löser förra körningens kommentarer och startar en ny. Om du stänger panelen mitt i en körning och öppnar den igen fortsätter samma jobb.

## 2026-09-06

* **Rättsunderlag**: Ny yta i vänstermenyn. Du ställer en rättsfråga och får ett juridiskt PM med lagtext, praxis och förarbeten. Resultatet sparas som personligt underlag och syns i **Välj underlag** i Expertgranskning.
* **Underlag**: I **Välj underlag** syns kundens moduler med **underlag** (personliga filer) och **rapporter** (sparade rapporter från varje modul). Du kan förhandsgranska rapporter och använda dem som underlag, dra filer mellan mappar och ta bort underlag.

## 2026-09-05

* **Underlag**: I **Välj underlag** kan du skapa mappar, gå in i dem och ladda upp filer där. Mapparna är personliga, precis som filerna.

## 2026-09-04

* **Expertgranskning**: Modulen har lista över körningar, utkast som kan sparas och öppnas igen, samt körningssida med flikarna **Konfiguration** och **Resultat** (live-panel och rapport). Jobb och toasts länkar till den specifika körningen.

* **Populationer**: Expertpaneler visas inte längre i populationslistan eller när du väljer population till en körning. De ligger bara under **Expertpaneler**.
* **Navigering**: **Experter** och **Expertpaneler** ligger under en egen rubrik **Experter** i vänstermenyn, direkt ovanför **Rapporter**, **Återkoppling** och **Bakgrundsjobb**.
* **Experter**: **Föreslå experter** ligger under **Experter**. Du väljer underlag med samma **Välj underlag** som i Expertgranskning och lägger till de föreslagna profilerna i expertbiblioteket.

## 2026-09-03

* **Expertpaneler**: Modulmärkning (**Används i**) är borttagen. En panel kan användas i både Due Diligence och Expertgranskning.
* **Expertgranskning**: Du kan välja bland alla sparade expertpaneler, inte bara de som är märkta för Expertgranskning.
* **Expertgranskning / Due Diligence**: I live-panelen visas nästa delfråga först när moderatorn har ställt den. Experterna går inte vidare till delfråga 2 av sig själva.
* **Expertgranskning / Due Diligence**: I live-panelen visas experternas turer formaterade (listor, fetstil, länkar), inte som rå markdown-text.
* **Expertgranskning**: Du kan ladda upp ett eget underlag (txt, md, PDF eller Word) i stället för att bara klistra in text. Filerna är personliga. I rapporten visas dokumentet formaterat.

## 2026-09-02

* **Expertgranskning**: Ny yta i vänstermenyn. Klistra in en text, välj en märkt expertpanel och kör en granskning. Rapporten öppnas med Spinndoktor. Administratör ser länken alltid.

## 2026-09-01

* **Verktyg**: Prompttexter i konfigurationer gäller direkt per kund och språk. **Aktivera** styr bara SSR-temperatur, ankare och grunddata — inte LLM-promptarna.
* **Hjälpchatten**: Assistenten använder prompttexterna för den organisation du är inloggad som (administratör/användare respektive bolag).
* **Inloggning**: Efter inloggning landar du direkt i appen. Moduler väljs i vänstermenyn, inte på en separat **Välj modul**-sida.
* **Due Diligence (bolag)**: Under **Kandidater** kan du fälla ut ett bolag och ladda upp **årsredovisningar** (PDF eller bild). Filerna går att ladda ner och ta bort.
* **Rapporter**: Färdiga rapporter sparas i kundens fillager per modul, samma ställe som årsredovisningarna.
* **Socialism**: Produktnamnet i gränssnittet är **Socialism** (inte Opinionssimulator). På inloggningen står **Agentdriven socialism.**
* **Due Diligence**: Förkortningen **DD** är utbytt mot **Due Diligence** i gränssnittet (menyer, knappar, jobbtyper och rapporter).
* **Jobb**: Avslutade bakgrundsjobb kan arkiveras (enskilt eller alla på en gång) så listan blir ren. Resultatet ligger kvar. Visa arkiverade och återställ om du behöver historiken igen.
* **Navigering**: Huvudmenyn ligger vertikalt till vänster. Modulernas länkar (politisk simulering respektive Due Diligence) syns där när modulen är påslagen för kunden.

## 2026-08-31

* **Användare**: Sidan **Användare** ligger i huvudmenyn (inte under **Verktyg**). Där skapas också **bolag** innan man bjuder in användare.
* **Verktyg**: Under **Panelkatalog** → **Sub-frågor** raderar **Ta bort** frågan om den inte används i en körning/rapport. Ta bort körningen först om den blockeras.
* **Inloggning**: Inloggning sker med **e-postlänk** (magic link). Statiska lösenordskontona `admin`/`user`/`bolag` är borttagna. En administratör bjuder in nya användare under **Användare**.
* **Inloggning**: Vilken yta du landar på styrs av kundens tilldelade moduler under **Verktyg** → **Kunder**. Två eller fler moduler ger sidan **Välj modul**. Inga tilldelade moduler visas som ett fel på inloggningen.
* **Verktyg**: Default-expertprofiler i panelkatalogen kan delas mellan moduler (samma profil, flera moduler). Sub-frågor är fortfarande unika per modul.

## 2026-08-30

* **Verktyg**: Under **Kunder** slår administratören på och av produktmoduler per kund. Rapportflikar och bolag-menyn följer kundens moduler.
* **Verktyg**: Under **Panelkatalog** redigerar administratören sub-frågor och default-expertprofiler för expertpanelen. Inaktiverade rader används inte i nya körningar. Ordningen måste vara unik — två rader kan inte dela samma nummer.
* **Due Diligence (bolag)**: Relaterade bolag från Allabolag visas inte i kandidatuppgifter, panelunderlag eller rapport. Experterna motiverar poängen med fakta, inte bara siffran. När de räcker upp handen säger de också varför frågan är deras kärnkompetens. Finns nyckeltal i grunddata märks poängen **Grunddata** — inte en slumpmässig webbträff.
* **Due Diligence (bolag)**: Under Research → Koncern visas bolagen som en sökbar lista i strukturordning med KPI-sammanfattning och detaljer till höger (styrelse och understruktur). Den tidigare koncernkartan är borttagen.
* **Due Diligence (bolag)**: Under Research → Personer visas personerna i en lista med sök och filter. Välj en person för att se dossiern till höger (uppdrag i/utanför koncernen och sociala träffar). **Utred valda** och **Utred alla** ligger uppe till höger, samma plats som koncernknapparna.
* **Due Diligence (bolag)**: Omresearch kräver **Rensa research** först. Du kan inte kartlägga koncernen om, och inte utreda personer igen när alla valda redan är utredda, förrän dossiern är rensad. **Kartlägg fler** fungerar fortfarande när det finns kvarvarande bolag.
* **Due Diligence (bolag)**: Resultat har två flikar: **Live-panel** (utfrågningen) och **Rapport**. En ny körning tar bort den gamla rapporten från körningen och visar liveflödet; den färdiga rapporten ligger kvar under Rapporter. Spinndoktor öppnar den aktuella rapporten i fullbredd. Tiden på rapporten är hur lång genereringen tog, inte tiden sedan första utkastet.
* **Due Diligence (bolag)**: Övriga räkenskapsposter under ett kandidatbolag visas som en tabell per år.
* **Due Diligence (bolag)**: Översikten visar bara kampanjens namn. Sökbriefen syns inte där.
* **Due Diligence (bolag)**: Körningar är uppdelade som i politikmodulen: sök och filter på listan, konfiguration med expertpanel och start, research i egen flik.
* **Due Diligence (bolag)**: Utred person söker efter personen på LinkedIn, Facebook, Instagram, X och TikTok i stället för en allmän webbsökning.
* **Due Diligence (bolag)**: Utred person hämtar uppdragen från Allabolags befattningssidor. Tidigare sökte jobbet bolagsnamn, så personer med flera bolag kunde felaktigt hamna under Inte hittat.
* **Due Diligence (bolag)**: Personens uppdrag listar alla bolag från Allabolag, även de som redan finns i koncernen. Taket är 25 bolag per person.
* **Due Diligence (bolag)**: Körningen har en Research-flik med Koncern och Personer. Personutredningen visar lista och dossier sida vid sida. Revisorer får en not om att den långa listan beror på revisorsrollen.

## 2026-08-29

* **Due Diligence (bolag)**: Research hämtar hela koncernträdet från Allabolag (även Academic Work och utländska bolag) och slår upp nyckeltal per svenskt bolag. Kartan ritar upp till 25 bolag per omgång, med moderbolaget till vänster. Finns fler kvar kan du kartlägga nästa omgång. Personerna i styrelserna samlas som en sidoeffekt. Relaterade bolag utanför koncernen tas inte med.
* **Due Diligence (bolag)**: Kandidatlistan är hopfälld. Fäll ut ett bolag för att se uppgifterna. Räkenskaperna visas som staplar per år, likadant som i Due Diligence-rapporten.
* **Due Diligence (bolag)**: På experten öppnar du verktygsvalen med skiftnyckeln i topbaren.

## 2026-08-28

* **Due Diligence (bolag)**: Expertchatten avbryts inte längre om ett bolagsuppslag saknar organisationsnummer eller misslyckas — experten får felet och kan fortsätta.
* **Due Diligence (bolag)**: Experter googlar inte omsättning, resultat eller anställda om de redan finns i kandidatens grunddata. Finansiell hälsa märks då **Grunddata** i stället för **Webb**.
* **Due Diligence (bolag)**: Spinndoktor i live-panelen skriver bara sin egen replik — inte påhittade expertnamn, roller eller poäng. Experterna räcker upp handen per delfråga.
* **Due Diligence (bolag)**: På experten väljer du vilka verktyg den får använda i chatt och i expertpanelen (bolagssök och webbsök). Standard är alla.
* **Due Diligence (bolag)**: Om ett organisationsnummer inte finns hos Allabolag fortsätter bolagssökchatten — den avbryts inte.
* **Due Diligence (bolag)**: Bolagssökchatten kraschar inte längre när assistenten läcker verktygs-XML eller lämnar ett tomt svar efter sökningen.
* **Due Diligence (bolag)**: En expertpanel sparas direkt när du valt experter — inget bakgrundsjobb.
* **Due Diligence (bolag)**: Due Diligence-rapporten märker inte längre poäng med **OKF-manual**. Källbrickorna är **Webb**, **Grunddata** eller **Modellbedömning**.
* **Due Diligence (bolag)**: Due Diligence-rapporten visar räkenskaper som staplar per år, så omsättning, resultat och andra nyckeltal kan jämföras mellan åren.
* **Due Diligence (bolag)**: Fliken **Körningar** listar en körning per kandidat. Du öppnar **Resultat**, går till **Konfiguration** eller tar bort körningen, likadant som i politikmodulen.
* **Rapporter**: Har kontot både politik och Due Diligence delas rapportlistan upp i flikar. Har kontot bara en modul visas bara den modulens rapporter.
* **Due Diligence (bolag)**: Kandidatbolag visar F-skatt, moms, styrelse, koncern, varumärken, SNI, händelser och flera års räkenskaper, inklusive föreslagen utdelning och övriga nyckeltal, när uppgifterna finns i bolagsregistret.
* **Due Diligence (bolag)**: I bolagssöket kan du avmarkera enskilda träffar eller **Avmarkera alla**. Chatten går att skrolla när träfflistan syns.
* **Due Diligence (bolag)**: Experter, expertchatten och Spinndoktor kan slå upp bolagsuppgifter (omsättning, resultat, anställda) när de bedömer ett målbolag.
* **Due Diligence (bolag)**: Experter i chatt och panel har samma webbsök och Wikipedia som politik-personas kan få i en körning, utöver bolagsuppslag.
* **Due Diligence (bolag)**: Bolagssök i kampanjen är en chatt. Du beskriver vilka bolag du söker, väljer bland träffarna och lägger dem i kampanjen. Sökbriefen visas i översikten och kan inte ändras där.
* **Due Diligence (bolag)**: Kampanjer kan tas bort från listan efter bekräftelse.
* **Due Diligence (bolag)**: I en kampanj sker bolagssök i en modal. Du väljer kandidater bland träffarna och lägger dem i kampanjen. Sökkriterierna visas i översikten och kan inte ändras där. Kampanjen är uppdelad i flikarna Översikt, Kandidater och Expertpanel.
* **Due Diligence (bolag)**: Menyn täcker hela Due Diligence-flödet — Experter, Expertpaneler, Kampanjer, Rapporter, Återkoppling och Jobb. Rapporter och jobb visar bara bolagets egna poster.

## 2026-08-27

* **Rapporter**: Spinndoktorn tar mer initiativ — hämtar underlag med sina verktyg och lägger kort på rutnätet i stället för att fråga tillbaka.
* **Körningar**: Resultatet av en körning visas med flödet till vänster och aktiviteterna till höger. Du kan välja **Flöde**, **Aktivitet** eller **Båda**. Samma växling finns i live-vyn medan simuleringen körs. Populationen ovanför flödet är ihopfälld och kan öppnas; injektorer likaså.

## 2026-08-26

* **Körningar**: I live-flödet syns den som gillade eller ogillade en kommentar med namn och initialer, och den öppnade kommentaren säger *Gillat av …*.
* **Körningar**: Live-flödet sorterar händelser per dag efter klockslaget (senaste överst). Klockan följer händelseordningen, så ett inlägg gillas inte före det skapats.
* **Rapporter**: En klar rapport öppnas direkt i Spinndoktor. På rapporten finns **Full bredd** så den kan fylla ut ytan.

## 2026-08-24

* **Körningar**: Live-flödet under en pågående simulering visar namn från populationen (inte agentnummer), nyaste händelsen överst och gillade inlägg ihopfällda. Efter körningen öppnas samma flöde med radiosymbolen till vänster om **Beställ rapport** på försökskortet.
* **Körningar**: I live-flödet är gillade kommentarer ihopfällda och kan öppnas. Kommentarer och inlägg visar samma gilla-, ogilla- och dela-tummar som i det färdiga flödet. Följ-händelser slår upp namnet på den som följdes.
* **Körningar**: Live-flödet visar inte längre att agenter skapades i simuleringen.
* **Körningar**: Gilla/ogilla/dela i live-flödet nämner vems inlägg eller kommentar det gäller, t.ex. *Cecilia Lindholm gillade Rickard Bergmans inlägg*. Klicka på ordet **inlägg** eller **kommentar** för att läsa texten.
* **Körningar**: När någon skriver en kommentar står det vems inlägg den hör till, t.ex. *Viveca Abrahamsson skrev en kommentar på Rickard Bergmans inlägg*. Kommentarer på det injicerade inlägget nämner avsändaren, t.ex. *Socialdemokraternas inlägg*.

## 2026-08-22

* **Populationer:** Maxstorlek i population builder och API höjd från 40 till 100 medlemmar (standard 12 oförändrat).
* **Körningar**: Antal reaktionsronder per dag ställs in med stegare (1–12) i stället för fem fasta prickar. Standard för nya dagar är fortfarande 3.

## 2026-08-21

* **Körningar**: En **tyst dag** avslutar nu den gated reaktionsperioden för föregående budskag — hela populationen kan reagera fritt igen tills nästa injektion. Passiv-uteslutning och kommentarsspärr (för agenter utan tidigare engagemang) gäller inte längre genom tysta tickar.
* **Körningar**: Agenter som engagerat sig minst en gång under en simulering **behåller** rätten att kommentera resten av körningen — äldre trådar tystnar inte längre bara för att ett nytt budskag injiceras. Agenter som aldrig reagerat saknar fortfarande kommentarsverktyget tills de engagerar sig.
* **Personas**: Bibliotekslistan döljer population-genererade personas tills du väljer **Spara till bibliotek** (population eller profil). Namnkatalogen för stub-generering har utökats.

## 2026-08-20

* **Rapporter**: I Spinndoktor fyller rutnätet hela sidan. Chatten och rapportpanelen ligger flytande ovanpå och kan döljas var för sig. Rapportens sidhuvud (titel, status, ta bort) visas inte. Växlingen är vanliga knappar — **Spinndoktor** i rapportens sidhuvud, **Rapport** i chattrutan. Varje widget har kopiera och stäng. Rutnätet sparas per rapport; **Rensa rutnät** tömmer det.
* **Rapporter / Flöde (Fas 1b)**: **Ämnesstatus per inlägg** — medborgarinlägg klassas som *på ämne* eller *ämnesglidit* utifrån testbudskapets nyckelord; kommentarer ärver föräldra-inläggets status. Ton/stil bygger på alla reaktioner *på ämne* (inkl. egna inlägg om budskapet, inte bara kommentarer på injektionen). Rapportavsnittet **Ämnesdrift** visar staplar från verkliga per-inlägg-räkningar; citat har tagg *På ämne* / *Ämnesglidit*. I **Flöde** syns samma status som kantmarkering och pill i klassificeringspanelen.

* **Rapporter**: Ton och mottagande bygger på **reaktioner på ämne** (kommentarer på injektionen, på-ämne medborgarinlägg och svar i sådana trådar), inte ämnesglidit. Ny förklaring högst upp i rapporten. Negativ ton kan beskrivas som missnöjd/uppgiven i stället för kritisk när stilen dominerar.

## 2026-08-19

* **Rapporter**: Spinndoktor (fas 4-prototyp) — chatt till vänster, panorérbart rutnät med grafer, anteckningar och rapportklipp; referenspanel för HTML-rapporten; SCB och webbsök i chatten.
* **Inloggning**: Appen kräver inloggning. Två roller — administratör (`admin`) ser **Verktyg** och konfiguration; användare (`user`) gör inte det. Ingen registrering.

## 2026-08-16

* **Populationer**: Ton kommer bara från grunddata. Den hårdkodade skrivsättslistan som tidigare skrev över röst är borttagen. Standardlistorna för **Ton** och **Förtroende** är mer balanserade (orörda listor i befintliga konfigurationer uppdateras).
* **Rapporter**: Spinndoktor kan anropa verktyg för testbudskap, körningsfakta, sök i flödet, intervjuer och enskilda medborgare.
* **Konfigurationer**: Redigeraren följer mockupen — kompakt sidhuvud (namn, språk, aktiv), sökbar lista för promptfält och vänstermeny för känslighet/rapportgränser.
* **Körningar**: SSR-ankare läggs till från flödet (sköld och stjärna på kommentarer). Den gamla listan under resultatet är borttagen.
* **Körningar**: Öppna resultat följer mockupen — tillbaka-länk, försökskort, variantflikar, översiktsrad och jämför-knapp.
* **Körningar**: Listan följer mockupen — ingress, sök/filter/sortering, A/B-märken och kortlayout.
* **Admin**: Ny mockup — Rutnät/Lista på Körningar, Konfigurationer, Ankarset, Populationer, Budskap, Jobb, Rapporter, Feedback och Personas.
* **Konfigurationer**: Flikar uppdelade i Innehåll & ton, Känslighet & rapportgränser, Ankare och Grunddata.
* **SSR-ankare**: Etikettordlista (delade etiketter per typ/språk), flik Ankarpool och flik Flaggade.
* **Körningar**: I resultat kan fel SSR-klassificering flaggas; granskas under Flaggade i ankarset.

## 2026-08-14

* **Rapporter**: Verdict-kalibrering är dold på rapportsidan.

## 2026-08-13

* **Personas**: I kompositörens chatt och intervju föreslår assistenten tre knappar efter varje svar (följdfrågor i intervju, vardagsrepliker i in-character) och som start när tråden är tom.
* **Personas**: Den svarta live-promptlisten under chatten i arbetsläge är borttagen så profil och chatt får mer plats.
* **Rapporter**: Spinndoktor (fas 1) — chatt kopplad till en klar rapport med växling Rapport/Spinndoktor i sidhuvudet, valfri rapportcanvas som scrollar till avsnitt, historik per rapport.

## 2026-08-11

* **Hjälp**: Assistenten får tonetiketter från aktiv konfiguration (grunddata-katalog och SSR ton/stil) och kan lista dem i chatten.
* **Körningar**: Reaktionsmodellens stratifierade urval tar hänsyn till både distrikt och lutning när alla medlemmar har känd lutning; annars distrikt-only.
* **Populationer**: Fingeravtryck visar faktisk sammansättning (medlemmar), inte slider-mål. Recept är fryst snapshot; **Redigera recept** är borttaget — skapa ny population för annan fördelning.
* **SSR-ankare**: Publicering kräver minst åtta kalibreringsrader och macro-träff ≥55 % (eller explicit bekräftelse vid varning). Pool- eller korpusändring markerar kalibrering som inaktuell. Snabbrapport varnar om otestade/inaktuella ankare.
* **SSR-ankare**: Från klara körningar kan kommentarer och intervjusvar taggas som pool-ankare (ton/stil) i det aktiva konfigurationens bibliotek — gäller direkt för nya rapporter.
* **Navigering**: Toppmenyn följer devbrains.se — halvtransparent svart list med logotypen. Navigationslänkarna ligger i en rad på desktop; på liten skärm samlas de under en menyknapp.
* **Rapporter**: Full rapport (LLM-narrativ) är borttagen — bara snabbrapporten finns kvar.
* **Rapporter**: SSR-sampling för ton/stil är stratifierad per agent (max 2 texter/agent, 16 totalt) — inte längre top-by-likes. Tekniskt stycke och `report.ssr.json` loggar sampling-metod.
* **Playground**: Under Anchor-kalibrering kan reaktioner laddas från en klar körning med samma urval som rapport-SSR; valfritt klipp till 200 tecken och aktiv konfigurations SSR-temperatur vid rating.
* **Rapporter**: Slutsats-trösklar (mottagande, A/B-skillnad, rekommendation 0–100) ligger i aktiv konfiguration (`report_thresholds`) och sparas i `report.ssr.json` per rapport.
* **Konfigurationer**: Rapporttrösklar kan redigeras under fliken SSR-ankare (operatörsfält + ihopfällt avancerat). Ändringar gäller nya rapporter.
* **Konfigurationer**: Målgruppssammanfattning (takeaway-stycken) har egna trösklar under avancerat — separata från slutsats och rekommendation; kön-jämförelse delar «Tydlig skillnad».
* **Rapporter**: På rapportsidan kan operatören bedöma om slutsatsrekommendationen stämmer med hela rapporten (verdict-kalibrering).
* **Rapporter**: Stildiagrammet heter nu **Andel reaktioner per budskapsstil** och visar procent av de klassade reaktionerna — tidigare rubrik ("Genomsnittliga likes per budskapsstil") beskrev inte vad som mättes. `0 %` betyder att stilen saknas i underlaget, inte att den fick noll gehör.
* **Rapporter**: Engagemangsringen och antalet medborgare i rubriken använder samma nämnare, och underrubriken visar hur många institutionella konton som räknats bort.

## 2026-08-10

* **Återkoppling**: Ny menyflik där buggar, idéer och åsikter från hjälpchatten samlas; status kan sättas till pågår, klar eller arkiverad.
* **Hjälp**: Assistenten kan spara och läsa återkoppling (inte ändra status).
* **Hjälp**: SCB-statistik (inkl. kommunfördelning) är alltid tillgänglig i hjälpchatten; kryssrutan för populationsvikter är borttagen.
* **Budskap**: Verkstaden stödjer endast text, endast bild och bild + text; bilder cachas med SHA256 och vision-caption som delas mellan inlägg.
* **Budskap**: Miniatyrer vid val av cachad bild i verkstaden.
* **Cache**: Guide utökad med bild-cache — miniatyrer, enskild borttagning och koppling till budskap.
* **Hjälp**: Ny guide för in-app hjälpchatten (Hjälp-knappen i adminytan). Assistenten kan slå upp offentlig demografisk statistik från SCB.
* **Rapporter**: Snabbrapporten har tydligare rekommendationsblock, färre fotnoter och enklare språk utan tekniska förkortningar i operatörstexten.
* **Körningar**: Ny guide för reaktionsmodellen — stratifierat urval per rond, passiv vs engagerad, kommentarsregler och nollställning vid nytt budskag.
* **Populationer**: Personas i en population kan visas som rutnät eller lista.

## 2026-08-09

* **Rapporter**: Ny menyflik **Rapporter** med lista över alla beställda rapporter; guide för att hantera listan.
* **Rapporter**: Rapporter kan tas bort från listan och rapportsidan.
* **Rapporter**: Flera rapporter kan markeras och tas bort samtidigt.
* **Personas**: Biblioteket kan filtreras och sorteras på demografiska fält (kön, distrikt, yrke, utbildning, livssituation; sortering även på ålder).

## 2026-08-07

* **Playground**: Ny guide för att kalibrera anchors, jämföra SSR mot nyckelord och iterera prompter från konfigurationer.
* **Playground**: Temperatur (softmax) dokumenterad för anchor-kalibrering och SSR vs nyckelord.
* **Konfigurationer**: SSR-temperatur under Rapport i promptinställningar (styr skarpa rapporter).
* **Verktyg**: Konfigurationer, playground och embedding-cache samlade under menyn Verktyg; guide för att rensa cache.
* **Playground**: Flik för att testa agentverktyg (webbsök / SymPy) utan full simulering.
* **Körningar**: Agentverktyg väljs granulärt (DuckDuckGo / Wikipedia / SymPy) med eget wizardsteg och Välj alla.
* **Rapporter**: Snabbrapporten har tydligare rekommendationsblock, färre fotnoter och enklare språk utan tekniska förkortningar i operatörstexten.

## 2026-08-06

* **Jobs**: Clarified that Bakgrundsjobb updates live when status changes (no polling wording).
* **Configurations / grunddata**: Grunddata is per configuration (Promptinställningar + Grunddata tabs); removed standalone Konfiguration nav; active config drives both prompts and catalog lists.


## 2026-08-05

* **Initialization**: Created OKF manual bundle with seed guides for overview, create run, and start simulation.
* **Backfill**: Added 16 guides covering runs list, tick config, results, reports, personas, populations, messages, grunddata, jobs, and simulator demo.
* **Removal**: Dropped the paper demo simulator guide (`anvanda-simulatorn.md`) and related overview/index links after `/simulator` was removed from the product.
* **Configurations**: Added guide for managing saved prompt configurations (`hantera-konfigurationer.md`) and linked it from the index and overview.
* **Configurations**: Updated guide for multi-field prompt sets (persona/chat/messages/OASIS/report) and activating the config used by backend.
