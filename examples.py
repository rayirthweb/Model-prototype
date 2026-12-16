"""Example texts for the demo app: three short EU-style legal passages for each of the 23 languages.

Every one of the 69 passages deals with a different area of EU law (state aid, fisheries, asylum, energy,
chemicals, banking, ...) and is written directly in its language. They are written for demonstration in the
style of EU legislation and are not extracts from real regulations.
"""

EXAMPLES_BY_LANG = {
    "Bulgarian": [
        "РЕШЕНИЕ относно държавна помощ, предоставена от държава членка на корабостроителница в затруднено положение. Помощта под формата на гаранция по заеми нарушава конкуренцията и е несъвместима с вътрешния пазар; държавата членка я възстановява от получателя.",
        "РЕГЛАМЕНТ относно защитата на географските указания за вина и спиртни напитки. Наименованията за произход се вписват в регистър, а продуктите, които не отговарят на техническата спецификация, не могат да носят защитеното наименование.",
        "РЕГЛАМЕНТ за хармонизиране на някои социални законодателства в областта на автомобилния транспорт. Водачите спазват максимално дневно време за управление и минимални периоди на почивка, които се записват от тахографа.",
    ],
    "Croatian": [
        "DIREKTIVA o zajedničkim postupcima za priznavanje i oduzimanje međunarodne zaštite. Država članica ispituje zahtjev za azil pojedinačno, objektivno i nepristrano, a podnositelju se osigurava pravo na tumača i na obaviještenost o postupku.",
        "DIREKTIVA o promicanju uporabe energije iz obnovljivih izvora. Države članice utvrđuju nacionalne ciljeve udjela obnovljive energije u bruto neposrednoj potrošnji i pojednostavljuju postupke izdavanja dozvola za postrojenja na sunčevu i vjetroenergiju.",
        "UREDBA o zaštitnim mjerama protiv unošenja organizama štetnih za bilje u Uniju. Pošiljke bilja podliježu fitosanitarnim pregledima, a zaražene se pošiljke zadržavaju, obrađuju ili uništavaju.",
    ],
    "Czech": [
        "NAŘÍZENÍ o požadavcích na jadernou bezpečnost jaderných zařízení. Držitel povolení odpovídá za bezpečnost zařízení, provádí pravidelná hodnocení a vnitrostátní dozorný orgán provádí inspekce a může provoz pozastavit.",
        "NAŘÍZENÍ o ochraně před dumpingovým dovozem oceli ze zemí mimo Evropskou unii. Komise zavádí antidumpingové clo, pokud dovoz za nižší než běžné ceny způsobuje újmu výrobnímu odvětví Unie.",
        "SMĚRNICE o odpadních elektrických a elektronických zařízeních. Výrobci zajistí sběr, recyklaci a ekologické zpracování vysloužilých zařízení a financují systém zpětného odběru.",
    ],
    "Danish": [
        "FORORDNING om økologisk produktion og mærkning af økologiske produkter. Landbrugere må ikke anvende kemisk-syntetiske pesticider, og produkterne kontrolleres af godkendte kontrolorganer inden mærkning med EU's økologilogo.",
        "DIREKTIV om sikkerhedsregler og -standarder for passagerskibe i indenlandsk fart. Skibe skal have redningsmidler, brandsikring og stabilitetsdokumentation, og flagstaten kontrollerer overholdelsen ved regelmæssige besigtigelser.",
        "DIREKTIV om forebyggelse af anvendelse af det finansielle system til hvidvask af penge. Kreditinstitutter skal foretage kundekendskabsprocedurer og indberette mistænkelige transaktioner til den finansielle efterretningsenhed.",
    ],
    "Dutch": [
        "VERORDENING betreffende medische hulpmiddelen. De fabrikant moet een conformiteitsbeoordeling laten uitvoeren door een aangemelde instantie en het hulpmiddel van een CE-markering voorzien voordat het in de handel wordt gebracht.",
        "VERORDENING inzake maximumgehalten aan residuen van bestrijdingsmiddelen in en op levensmiddelen en diervoeders van plantaardige en dierlijke oorsprong. Overschrijding van de maximumresidugehalten leidt tot het weren van de partij van de markt.",
        "VERORDENING betreffende de toepassing van de mededingingsregels op kartels en misbruik van een machtspositie. De Commissie kan inspecties verrichten en geldboeten opleggen aan ondernemingen die prijzen afspreken of markten verdelen.",
    ],
    "English": [
        "DIRECTIVE on the control of concentrations between undertakings. A concentration that significantly impedes effective competition in the internal market shall be declared incompatible, unless the parties offer commitments that remove the competition concerns.",
        "DIRECTIVE on credit agreements for consumers. The creditor shall provide pre-contractual information on the annual percentage rate of charge, and the consumer may withdraw from the agreement within fourteen days without giving any reason.",
        "DIRECTIVE on the approximation of laws concerning the manufacture, presentation and sale of tobacco and related products. Packages of cigarettes shall carry combined health warnings covering at least sixty-five per cent of the front and back surfaces.",
    ],
    "Estonian": [
        "DIREKTIIV võrgu- ja infosüsteemide turvalisuse ühtlaselt kõrge taseme tagamise meetmete kohta. Olulisi teenuseid osutavad ettevõtjad võtavad asjakohaseid turvameetmeid ja teatavad oluliste küberintsidentide korral riiklikule asutusele.",
        "MÄÄRUS Euroopa Regionaalarengu Fondi ja Ühtekuuluvusfondi sätete kohta. Liikmesriigid koostavad ühtekuuluvuspoliitika programmid, mille eesmärk on vähendada piirkondade arengu erinevusi ja toetada tööhõivet.",
        "MÄÄRUS loomade kaitse kohta transportimisel. Loomade vedajad peavad järgima maksimaalseid sõiduaegu, tagama loomadele vee ja puhkepausid ning omama vastavat tegevusluba.",
    ],
    "Finnish": [
        "ASETUS puutavaran markkinoille saattamista koskevista velvoitteista metsätalouden osalta. Puutavaran markkinoille saattajan on osoitettava huolellisuusmenettelyllä, että puu on korjattu laillisesti ja että sen alkuperä voidaan jäljittää.",
        "DIREKTIIVI kasvihuonekaasujen päästöoikeuksien kaupan järjestelmästä unionissa. Laitosten haltijoiden on seurattava päästöjään, annettava vuosittain tarkastettu päästöraportti ja palautettava päästöoikeuksia vastaava määrä.",
        "DIREKTIIVI ammattipätevyyksien tunnustamisesta. Jäsenvaltion on tunnustettava toisessa jäsenvaltiossa hankittu ammattipätevyys, jotta lääkärit, hoitajat ja arkkitehdit voivat harjoittaa ammattiaan vapaasti unionissa.",
    ],
    "French": [
        "DÉCISION établissant le programme Erasmus+ pour l'éducation, la formation, la jeunesse et le sport. Le programme finance la mobilité des étudiants et des enseignants ainsi que la coopération entre établissements d'enseignement supérieur.",
        "DIRECTIVE sur le droit d'auteur et les droits voisins dans le marché unique numérique. Les plateformes de partage de contenus en ligne obtiennent l'autorisation des titulaires de droits ou sont responsables des contenus protégés mis à disposition.",
        "DIRECTIVE relative à la qualité des eaux destinées à la consommation humaine. Les États membres surveillent les paramètres microbiologiques et chimiques et informent le public lorsque les valeurs limites sont dépassées.",
    ],
    "German": [
        "RICHTLINIE über das gemeinsame Mehrwertsteuersystem. Bei innergemeinschaftlichen Lieferungen von Gegenständen an Steuerpflichtige in einem anderen Mitgliedstaat ist die Lieferung steuerbefreit, sofern die Gegenstände tatsächlich versandt werden.",
        "VERORDNUNG über die Zulassung genetisch veränderter Lebens- und Futtermittel. Vor dem Inverkehrbringen bewertet die Europäische Behörde für Lebensmittelsicherheit die Risiken, und die Erzeugnisse sind entsprechend zu kennzeichnen.",
        "RICHTLINIE zur Schaffung eines Gemeinschaftskodexes für Humanarzneimittel. Die Zulassung für das Inverkehrbringen setzt den Nachweis von Qualität, Sicherheit und Wirksamkeit voraus, und der Inhaber muss Nebenwirkungen fortlaufend überwachen.",
    ],
    "Greek": [
        "ΚΑΝΟΝΙΣΜΟΣ για τη θέσπιση του ενωσιακού τελωνειακού κώδικα. Τα εμπορεύματα που εισάγονται στο τελωνειακό έδαφος της Ένωσης υποβάλλονται σε τελωνειακή διασάφηση και υπόκεινται σε τελωνειακούς ελέγχους.",
        "ΚΑΝΟΝΙΣΜΟΣ για τις εμπορικές προδιαγραφές του ελαιολάδου. Οι ονομασίες παρθένο και εξαιρετικό παρθένο ελαιόλαδο επιτρέπονται μόνο εφόσον πληρούνται τα κριτήρια ποιότητας και οι οργανοληπτικές ιδιότητες.",
        "ΚΑΝΟΝΙΣΜΟΣ για κοινούς κανόνες στον τομέα της πολιτικής αεροπορίας και την ασφάλεια της αεροπορίας. Οι αερομεταφορείς τηρούν τις απαιτήσεις αξιοπλοΐας και οι πιλότοι κατέχουν κατάλληλες άδειες.",
    ],
    "Hungarian": [
        "IRÁNYELV az épületek energiateljesítményéről. A tagállamok minimumkövetelményeket állapítanak meg az új és a felújított épületekre, és bevezetik az energetikai tanúsítványt az eladáskor és a bérbeadáskor.",
        "RENDELET az uniós védjegyről. A védjegyoltalom megszerzéséhez a megjelölést be kell jegyezni, és a jogosult megtilthatja a megtévesztésig hasonló jelek használatát azonos vagy hasonló áruk esetében.",
        "RENDELET a személyek határátlépésének szabályairól, a Schengeni Határellenőrzési Kódexről. A külső határokon minden személyt ellenőrzés alá kell vonni, a belső határokon pedig főszabályként nem szabad határellenőrzést végezni.",
    ],
    "Italian": [
        "REGOLAMENTO recante disposizioni comuni sul Fondo europeo di sviluppo regionale. Le regioni meno sviluppate ricevono finanziamenti per le infrastrutture, la ricerca e il sostegno alle piccole e medie imprese.",
        "REGOLAMENTO relativo ai requisiti prudenziali per gli enti creditizi e le imprese di investimento. Le banche mantengono fondi propri e una riserva di capitale adeguati a coprire i rischi di credito e di mercato.",
        "DIRETTIVA sulla sicurezza dei giocattoli. I giocattoli immessi sul mercato non devono mettere a rischio la salute dei bambini, e i fabbricanti devono redigere la dichiarazione di conformità e apporre la marcatura CE.",
    ],
    "Latvian": [
        "DIREKTĪVA par elektronisko komunikāciju tīkliem un pakalpojumiem. Operatori nodrošina viesabonēšanas pakalpojumus ar regulētām maksimālajām tarifu robežām, un lietotājiem tiek sniegta pārredzama informācija par cenām.",
        "DIREKTĪVA par atkritumu poligoniem. Atkritumu apglabāšanas vietām nepieciešama atļauja, bioloģiski noārdāmo atkritumu apglabāšana poligonos tiek pakāpeniski samazināta, un operatori nodrošina vides aizsardzību pēc slēgšanas.",
        "DIREKTĪVA par noteiktiem darba laika organizēšanas aspektiem. Darbiniekam nepārtraukti jānodrošina vismaz vienpadsmit stundu dienas atpūta, un vidējais nedēļas darba laiks nedrīkst pārsniegt četrdesmit astoņas stundas.",
    ],
    "Lithuanian": [
        "DIREKTYVA dėl Europos Sąjungos geležinkelių sistemos sąveikos. Geležinkelio pervežimo įmonėms užtikrinama nediskriminacinė prieiga prie infrastruktūros, o bėgių riedmenys turi atitikti techninės sąveikos specifikacijas.",
        "REGLAMENTAS dėl kosmetikos gaminių. Kosmetikos gaminys rinkoje tiekiamas tik tuo atveju, jei atsakingas asmuo užtikrino saugos vertinimą, o kai kurių medžiagų naudojimas draudžiamas ar ribojamas.",
        "REGLAMENTAS dėl tiesioginių išmokų ūkininkams pagal bendrosios žemės ūkio politikos paramos schemas. Valstybės narės skiria bazinę paramą pagal plotą ir papildomas išmokas jauniesiems ūkininkams.",
    ],
    "Maltese": [
        "REGOLAMENT dwar il-konservazzjoni tat-tonn ċanga fil-Mediterran. Il-flotot tas-sajd jitħallew jaqbdu l-ħut skont kwoti annwali, u l-bastimenti jridu jirreġistraw is-sajd tagħhom f'ġurnal elettroniku.",
        "REGOLAMENT dwar il-politika dwar il-viża. Iċ-ċittadini ta' pajjiżi terzi jeħtieġu viża għal żjara ta' mhux aktar minn disgħin jum, u l-applikazzjonijiet jiġu eżaminati mill-konsulati tal-Istati Membri.",
        "DIRETTIVA dwar l-aċċess għall-attività tal-assigurazzjoni u tal-assigurazzjoni mill-ġdid u t-twettiq tagħha. L-impriżi tal-assigurazzjoni jridu jżommu riżorsi proprji biżżejjed biex ikopru r-riskji u jkunu soġġetti għal sorveljanza prudenzjali.",
    ],
    "Polish": [
        "DYREKTYWA ustanawiająca ramy wspólnotowego działania w dziedzinie polityki wodnej. Państwa członkowskie dążą do osiągnięcia dobrego stanu wód powierzchniowych i podziemnych oraz opracowują plany gospodarowania wodami w dorzeczach.",
        "DYREKTYWA w sprawie zamówień publicznych. Instytucje zamawiające ogłaszają przetargi w sposób przejrzysty, a wykonawcy są wybierani na podstawie kryteriów oceny, z zachowaniem zasad równego traktowania i uczciwej konkurencji.",
        "DYREKTYWA w sprawie emisji przemysłowych. Instalacje przemysłowe wymagają pozwolenia zintegrowanego i muszą stosować najlepsze dostępne techniki w celu ograniczenia emisji zanieczyszczeń do powietrza, wody i gleby.",
    ],
    "Portuguese": [
        "REGULAMENTO que define normas de desempenho em matéria de emissões de CO2 dos automóveis novos de passageiros. Os fabricantes devem respeitar um objetivo de emissões médias, sob pena de pagarem uma taxa por excesso de emissões.",
        "DIRETIVA relativa aos serviços de pagamento no mercado interno. Os prestadores de serviços de pagamento informam os utilizadores sobre as comissões e são responsáveis pelas operações de pagamento não autorizadas.",
        "DIRETIVA relativa à proteção dos trabalhadores contra os riscos ligados à exposição ao amianto durante o trabalho. Os empregadores avaliam os riscos, limitam a exposição e asseguram a vigilância da saúde dos trabalhadores.",
    ],
    "Romanian": [
        "REGULAMENT privind sprijinul pentru dezvoltare rurală acordat din Fondul european agricol pentru dezvoltare rurală. Statele membre elaborează programe care finanțează investițiile în exploatații agricole și instalarea tinerilor fermieri.",
        "DIRECTIVĂ privind normele comune pentru piața internă a gazelor naturale. Operatorii de transport și de sistem sunt separați de activitățile de furnizare, iar consumatorii au dreptul de a-și schimba furnizorul.",
        "DIRECTIVĂ privind prevenirea și combaterea traficului de persoane și protejarea victimelor acestuia. Statele membre incriminează traficul de persoane și asigură victimelor asistență, protecție și acces la despăgubiri.",
    ],
    "Slovak": [
        "NARIADENIE o typovom schvaľovaní motorových vozidiel a ich prípojných vozidiel. Výrobca musí preukázať, že nové vozidlo spĺňa požiadavky na bezpečnosť a emisie, a až potom ho môže uviesť na trh.",
        "NARIADENIE o poskytovaní informácií o potravinách spotrebiteľom. Na obale potravín sa uvádza zoznam zložiek, alergény a výživové údaje, a to zreteľne a čitateľne.",
        "SMERNICA o všeobecnej úprave spotrebných daní. Spotrebná daň z alkoholu a alkoholických nápojov sa vyberá pri prepustení do voľného obehu a tovar prepravovaný v režime podmienečného oslobodenia sprevádza elektronický dokument.",
    ],
    "Slovenian": [
        "DIREKTIVA o paketnih potovanjih in povezanih potovalnih aranžmajih. Organizator odgovarja za izvedbo vseh potovalnih storitev, potnik pa lahko pred začetkom potovanja odstopi od pogodbe, če nastopijo izredne okoliščine.",
        "DIREKTIVA o skupnih pravilih notranjega trga z električno energijo. Odjemalci lahko prosto izbirajo dobavitelja, upravljavci prenosnih omrežij pa zagotavljajo nediskriminatoren dostop do omrežja.",
        "DIREKTIVA o zaščiti delavcev pred tveganji zaradi izpostavljenosti kemičnim snovem pri delu. Delodajalec ocenjuje tveganja in zagotavlja preventivne ukrepe, informiranje in usposabljanje delavcev.",
    ],
    "Spanish": [
        "REGLAMENTO sobre la coordinación de los sistemas de seguridad social. Las personas que se desplazan dentro de la Unión conservan sus derechos a las prestaciones de enfermedad, desempleo y jubilación, y los períodos de seguro cumplidos en distintos Estados miembros se acumulan.",
        "REGLAMENTO por el que se establece un régimen de control para garantizar el cumplimiento de las normas de la política pesquera común. Los buques pesqueros llevan un diario de a bordo y los inspectores pueden verificar las capturas en puerto.",
        "REGLAMENTO sobre los gases fluorados de efecto invernadero. Se reduce progresivamente la cantidad de hidrofluorocarburos comercializados y se exigen controles de fugas en los equipos de refrigeración y aire acondicionado.",
    ],
    "Swedish": [
        "FÖRORDNING om registrering, utvärdering, godkännande och begränsning av kemikalier. Tillverkare och importörer ska registrera kemiska ämnen hos den europeiska kemikaliemyndigheten och visa att de kan användas på ett säkert sätt.",
        "DIREKTIV om genomförande av principen om likabehandling av kvinnor och män i arbetslivet. Diskriminering vid anställning, lön och befordran är förbjuden, och arbetstagare som anmäler diskriminering ska skyddas mot repressalier.",
        "DIREKTIV om uttjänta fordon. Tillverkare ska säkerställa att fordon kan tas om hand, återvinnas och återanvändas, och fordonsägare lämnar in uttjänta fordon till auktoriserade bilskrotare.",
    ],
}
