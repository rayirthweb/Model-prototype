"""Example texts for the demo app: three short EU-style legal passages per language (23 languages).

Topics: (1) import duties on fresh fruit and vegetables, (2) air passenger compensation, (3) personal data
protection. The texts are written for demonstration and are not extracts from real regulations.
"""

EXAMPLES_BY_LANG = {
    "Bulgarian": [
        "РЕГЛАМЕНТ за определяне на подробни правила за прилагане на вносните мита върху пресни плодове и зеленчуци с произход от трети държави. Вносителите представят лиценз на митническите органи на държавата членка, през която стоките влизат.",
        "РЕГЛАМЕНТ относно обезщетението и помощта за пътниците при отказан достъп до борда, отмяна или голямо закъснение на полети. Въздушният превозвач изплаща обезщетение и при необходимост предоставя храна, напитки и настаняване.",
        "РЕГЛАМЕНТ относно защитата на физическите лица във връзка с обработването на лични данни. Администраторите информират субектите на данни за целите на обработването и уведомяват надзорния орган за всяко нарушение на сигурността на личните данни в срок от 72 часа.",
    ],
    "Croatian": [
        "UREDBA o utvrđivanju detaljnih pravila za primjenu uvoznih carina na svježe voće i povrće podrijetlom iz trećih zemalja. Uvoznici carinskim tijelima države članice ulaska podnose dozvolu.",
        "UREDBA o naknadi i pomoći zrakoplovnim putnicima u slučaju uskraćivanja ukrcaja, otkazivanja ili dugog kašnjenja letova. Zračni prijevoznik isplaćuje naknadu i, prema potrebi, osigurava obroke, osvježenje i smještaj.",
        "UREDBA o zaštiti pojedinaca u vezi s obradom osobnih podataka. Voditelji obrade obavješćuju ispitanike o svrhama obrade i svaku povredu osobnih podataka prijavljuju nadzornom tijelu u roku od 72 sata.",
    ],
    "Czech": [
        "NAŘÍZENÍ, kterým se stanoví prováděcí pravidla pro uplatňování dovozních cel na čerstvé ovoce a zeleninu pocházející ze třetích zemí. Dovozci předloží celním orgánům členského státu vstupu licenci.",
        "NAŘÍZENÍ o náhradě škody a pomoci cestujícím v letecké dopravě v případě odepření nástupu na palubu, zrušení nebo velkého zpoždění letů. Letecký dopravce vyplatí náhradu a v případě potřeby poskytne stravu, občerstvení a ubytování.",
        "NAŘÍZENÍ o ochraně fyzických osob v souvislosti se zpracováním osobních údajů. Správci informují subjekty údajů o účelech zpracování a oznámí každé porušení zabezpečení osobních údajů dozorovému úřadu do 72 hodin.",
    ],
    "Danish": [
        "FORORDNING om gennemførelsesbestemmelser for anvendelsen af importtold på frisk frugt og grøntsager med oprindelse i tredjelande. Importørerne skal forelægge en licens for toldmyndighederne i den medlemsstat, hvor varerne indføres.",
        "FORORDNING om kompensation og assistance til flypassagerer ved nægtet boarding, aflysning eller lang forsinkelse af flyvninger. Luftfartsselskabet skal udbetale kompensation og om nødvendigt tilbyde måltider, forfriskninger og indkvartering.",
        "FORORDNING om beskyttelse af fysiske personer i forbindelse med behandling af personoplysninger. De dataansvarlige skal oplyse de registrerede om formålene med behandlingen og anmelde ethvert brud på persondatasikkerheden til tilsynsmyndigheden inden for 72 timer.",
    ],
    "Dutch": [
        "VERORDENING tot vaststelling van nadere regels voor de toepassing van invoerrechten op verse groenten en fruit van oorsprong uit derde landen. Importeurs leggen een vergunning over aan de douaneautoriteiten van de lidstaat van binnenkomst.",
        "VERORDENING inzake compensatie en bijstand aan luchtreizigers bij instapweigering, annulering of grote vertraging van vluchten. De luchtvaartmaatschappij betaalt een compensatie en biedt zo nodig maaltijden, versnaperingen en onderdak aan.",
        "VERORDENING betreffende de bescherming van natuurlijke personen in verband met de verwerking van persoonsgegevens. Verwerkingsverantwoordelijken informeren betrokkenen over de doeleinden van de verwerking en melden elke inbreuk op persoonsgegevens binnen 72 uur bij de toezichthoudende autoriteit.",
    ],
    "English": [
        "REGULATION laying down detailed rules for the application of import duties on fresh fruit and vegetables originating in third countries. Importers shall present a licence to the customs authorities of the Member State of entry.",
        "REGULATION on compensation and assistance to air passengers in the event of denied boarding, cancellation or long delay of flights. The air carrier shall pay compensation and offer meals, refreshments and accommodation where necessary.",
        "REGULATION on the protection of natural persons with regard to the processing of personal data. Controllers shall inform data subjects of the purposes of processing and shall notify any personal data breach to the supervisory authority within 72 hours.",
    ],
    "Estonian": [
        "MÄÄRUS, millega kehtestatakse kolmandatest riikidest pärit värskete puu- ja köögiviljade impordimaksude kohaldamise üksikasjalikud eeskirjad. Importijad esitavad litsentsi sisenemisliikmesriigi tolliasutustele.",
        "MÄÄRUS reisijate hüvitamise ja abistamise kohta lennule pardale mitteläbilaskmise, lennu tühistamise või pika hilinemise korral. Lennuettevõtja maksab hüvitist ja pakub vajaduse korral einet, karastusjooke ja majutust.",
        "MÄÄRUS füüsiliste isikute kaitse kohta isikuandmete töötlemisel. Vastutavad töötlejad teavitavad andmesubjekte töötlemise eesmärkidest ning teatavad isikuandmetega seotud rikkumisest järelevalveasutusele 72 tunni jooksul.",
    ],
    "Finnish": [
        "ASETUS kolmansista maista peräisin olevien tuoreiden hedelmien ja vihannesten tuontitullien soveltamista koskevista yksityiskohtaisista säännöistä. Tuojien on esitettävä lisenssi saapumisjäsenvaltion tulliviranomaisille.",
        "ASETUS korvauksista ja avusta lentomatkustajille, joilta evätään pääsy koneeseen tai joiden lento peruutetaan tai viivästyy pitkään. Lentoyhtiön on maksettava korvaus ja tarvittaessa tarjottava ateria, virvokkeita ja majoitus.",
        "ASETUS luonnollisten henkilöiden suojelusta henkilötietojen käsittelyssä. Rekisterinpitäjien on tiedotettava rekisteröidyille käsittelyn tarkoituksista ja ilmoitettava henkilötietojen tietoturvaloukkauksesta valvontaviranomaiselle 72 tunnin kuluessa.",
    ],
    "French": [
        "RÈGLEMENT fixant les modalités d'application des droits à l'importation applicables aux fruits et légumes frais originaires de pays tiers. Les importateurs présentent une licence aux autorités douanières de l'État membre d'entrée.",
        "RÈGLEMENT relatif à l'indemnisation et à l'assistance des passagers aériens en cas de refus d'embarquement, d'annulation ou de retard important d'un vol. Le transporteur aérien verse une indemnité et propose, si nécessaire, des repas, des rafraîchissements et un hébergement.",
        "RÈGLEMENT relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel. Les responsables du traitement informent les personnes concernées des finalités du traitement et notifient toute violation de données à l'autorité de contrôle dans un délai de 72 heures.",
    ],
    "German": [
        "VERORDNUNG mit Durchführungsbestimmungen für die Anwendung der Einfuhrzölle auf frisches Obst und Gemüse mit Ursprung in Drittländern. Die Einführer legen den Zollbehörden des Eingangsmitgliedstaats eine Lizenz vor.",
        "VERORDNUNG über Ausgleichs- und Unterstützungsleistungen für Fluggäste bei Nichtbeförderung, Annullierung oder großer Verspätung von Flügen. Das Luftfahrtunternehmen zahlt eine Ausgleichsleistung und bietet erforderlichenfalls Mahlzeiten, Erfrischungen und eine Unterbringung an.",
        "VERORDNUNG zum Schutz natürlicher Personen bei der Verarbeitung personenbezogener Daten. Die Verantwortlichen informieren die betroffenen Personen über die Zwecke der Verarbeitung und melden jede Verletzung des Schutzes personenbezogener Daten binnen 72 Stunden der Aufsichtsbehörde.",
    ],
    "Greek": [
        "ΚΑΝΟΝΙΣΜΟΣ για τη θέσπιση λεπτομερών κανόνων εφαρμογής των εισαγωγικών δασμών στα νωπά φρούτα και λαχανικά καταγωγής τρίτων χωρών. Οι εισαγωγείς προσκομίζουν άδεια στις τελωνειακές αρχές του κράτους μέλους εισόδου.",
        "ΚΑΝΟΝΙΣΜΟΣ σχετικά με την αποζημίωση και την παροχή συνδρομής στους επιβάτες αεροπορικών μεταφορών σε περίπτωση άρνησης επιβίβασης, ακύρωσης ή μεγάλης καθυστέρησης πτήσεων. Ο αερομεταφορέας καταβάλλει αποζημίωση και, όταν απαιτείται, προσφέρει γεύματα, αναψυκτικά και καταλύματα.",
        "ΚΑΝΟΝΙΣΜΟΣ για την προστασία των φυσικών προσώπων έναντι της επεξεργασίας των δεδομένων προσωπικού χαρακτήρα. Οι υπεύθυνοι επεξεργασίας ενημερώνουν τα υποκείμενα των δεδομένων για τους σκοπούς της επεξεργασίας και γνωστοποιούν κάθε παραβίαση δεδομένων προσωπικού χαρακτήρα στην εποπτική αρχή εντός 72 ωρών.",
    ],
    "Hungarian": [
        "RENDELET a harmadik országokból származó friss gyümölcsök és zöldségek behozatali vámjának alkalmazására vonatkozó részletes szabályok megállapításáról. Az importőrök engedélyt mutatnak be a belépési tagállam vámhatóságainak.",
        "RENDELET a légi utasok kártalanításáról és segítségnyújtásról beszállás megtagadása, járattörlés vagy hosszú késés esetén. A légi fuvarozó kártalanítást fizet, és szükség esetén étkezést, frissítőt és szállást biztosít.",
        "RENDELET a természetes személyek védelméről a személyes adatok kezelése tekintetében. Az adatkezelők tájékoztatják az érintetteket az adatkezelés céljairól, és az adatvédelmi incidenst 72 órán belül bejelentik a felügyeleti hatóságnak.",
    ],
    "Italian": [
        "REGOLAMENTO recante modalità di applicazione dei dazi all'importazione di frutta e ortaggi freschi originari di paesi terzi. Gli importatori presentano una licenza alle autorità doganali dello Stato membro di ingresso.",
        "REGOLAMENTO relativo alla compensazione pecuniaria e all'assistenza ai passeggeri del trasporto aereo in caso di negato imbarco, cancellazione del volo o ritardo prolungato. Il vettore aereo versa una compensazione e offre, ove necessario, pasti, bevande e sistemazione.",
        "REGOLAMENTO relativo alla protezione delle persone fisiche con riguardo al trattamento dei dati personali. I titolari del trattamento informano gli interessati delle finalità del trattamento e notificano all'autorità di controllo ogni violazione dei dati personali entro 72 ore.",
    ],
    "Latvian": [
        "REGULA, ar ko paredz sīki izstrādātus noteikumus ievedmuitas nodokļu piemērošanai svaigiem augļiem un dārzeņiem, kuru izcelsme ir trešās valstīs. Importētāji uzrāda licenci ieceļošanas dalībvalsts muitas iestādēm.",
        "REGULA par kompensāciju un palīdzību gaisa pasažieriem, ja viņiem atsaka iekāpšanu, reisu atceļ vai tas ievērojami kavējas. Gaisa pārvadātājs izmaksā kompensāciju un vajadzības gadījumā piedāvā ēdienu, atspirdzinājumus un naktsmītni.",
        "REGULA par fizisku personu aizsardzību attiecībā uz personas datu apstrādi. Pārziņi informē datu subjektus par apstrādes nolūkiem un 72 stundu laikā paziņo uzraudzības iestādei par jebkuru personas datu aizsardzības pārkāpumu.",
    ],
    "Lithuanian": [
        "REGLAMENTAS, kuriuo nustatomos išsamios importo muitų taikymo šviežiems vaisiams ir daržovėms, kilusiems iš trečiųjų šalių, taisyklės. Importuotojai pateikia licenciją atvykimo valstybės narės muitinės institucijoms.",
        "REGLAMENTAS dėl kompensacijos ir pagalbos oro transporto keleiviams, kai jiems atsisakoma leisti lipti į orlaivį, skrydis atšaukiamas arba jis labai vėluoja. Oro vežėjas moka kompensaciją ir prireikus siūlo maistą, gaivinamuosius gėrimus ir apgyvendinimą.",
        "REGLAMENTAS dėl fizinių asmenų apsaugos tvarkant asmens duomenis. Duomenų valdytojai informuoja duomenų subjektus apie tvarkymo tikslus ir apie asmens duomenų saugumo pažeidimą per 72 valandas praneša priežiūros institucijai.",
    ],
    "Maltese": [
        "REGOLAMENT li jistabbilixxi regoli dettaljati għall-applikazzjoni tad-dazji fuq l-importazzjoni ta' frott u ħaxix frisk li joriġina minn pajjiżi terzi. L-importaturi jippreżentaw liċenzja lill-awtoritajiet doganali tal-Istat Membru ta' dħul.",
        "REGOLAMENT dwar kumpens u assistenza lil passiġġieri tal-ajru f'każ ta' ċaħda tal-imbark, ta' kanċellazzjoni jew ta' dewmien twil ta' titjiriet. It-trasportatur tal-ajru jħallas kumpens u, fejn meħtieġ, joffri ikliet, rinfreski u akkomodazzjoni.",
        "REGOLAMENT dwar il-protezzjoni tal-persuni fiżiċi fir-rigward tal-ipproċessar ta' data personali. Il-kontrolluri jinfurmaw lis-suġġetti tad-data dwar l-għanijiet tal-ipproċessar u jgħarrfu lill-awtorità superviżorja dwar kull ksur tad-data personali fi żmien 72 siegħa.",
    ],
    "Polish": [
        "ROZPORZĄDZENIE ustanawiające szczegółowe zasady stosowania ceł przywozowych na świeże owoce i warzywa pochodzące z państw trzecich. Importerzy przedstawiają pozwolenie organom celnym państwa członkowskiego wwozu.",
        "ROZPORZĄDZENIE w sprawie odszkodowania i pomocy dla pasażerów lotniczych w przypadku odmowy przyjęcia na pokład, odwołania lub dużego opóźnienia lotów. Przewoźnik lotniczy wypłaca odszkodowanie i w razie potrzeby zapewnia posiłki, napoje oraz zakwaterowanie.",
        "ROZPORZĄDZENIE w sprawie ochrony osób fizycznych w związku z przetwarzaniem danych osobowych. Administratorzy informują osoby, których dane dotyczą, o celach przetwarzania i zgłaszają każde naruszenie ochrony danych osobowych organowi nadzorczemu w ciągu 72 godzin.",
    ],
    "Portuguese": [
        "REGULAMENTO que estabelece as regras de execução relativas à aplicação dos direitos de importação de frutos e produtos hortícolas frescos originários de países terceiros. Os importadores apresentam uma licença às autoridades aduaneiras do Estado-Membro de entrada.",
        "REGULAMENTO relativo à compensação e à assistência aos passageiros dos transportes aéreos em caso de recusa de embarque, cancelamento ou atraso considerável dos voos. A transportadora aérea paga uma compensação e oferece, se necessário, refeições, bebidas e alojamento.",
        "REGULAMENTO relativo à proteção das pessoas singulares no que diz respeito ao tratamento de dados pessoais. Os responsáveis pelo tratamento informam os titulares dos dados das finalidades do tratamento e notificam a autoridade de controlo de qualquer violação de dados pessoais no prazo de 72 horas.",
    ],
    "Romanian": [
        "REGULAMENT de stabilire a normelor de aplicare a taxelor vamale de import pentru fructele și legumele proaspete originare din țări terțe. Importatorii prezintă o licență autorităților vamale ale statului membru de intrare.",
        "REGULAMENT privind compensarea și asistența pentru pasagerii aerieni în caz de refuz la îmbarcare, de anulare sau de întârziere mare a zborurilor. Transportatorul aerian plătește o compensație și oferă, dacă este necesar, mese, răcoritoare și cazare.",
        "REGULAMENT privind protecția persoanelor fizice în ceea ce privește prelucrarea datelor cu caracter personal. Operatorii informează persoanele vizate cu privire la scopurile prelucrării și notifică autorității de supraveghere orice încălcare a securității datelor în termen de 72 de ore.",
    ],
    "Slovak": [
        "NARIADENIE, ktorým sa ustanovujú podrobné pravidlá uplatňovania dovozných ciel na čerstvé ovocie a zeleninu pochádzajúce z tretích krajín. Dovozcovia predložia licenciu colným orgánom členského štátu vstupu.",
        "NARIADENIE o náhrade škody a pomoci cestujúcim v leteckej doprave v prípade odmietnutia nástupu do lietadla, zrušenia alebo veľkého meškania letov. Letecký dopravca vyplatí náhradu a v prípade potreby poskytne stravu, občerstvenie a ubytovanie.",
        "NARIADENIE o ochrane fyzických osôb pri spracúvaní osobných údajov. Prevádzkovatelia informujú dotknuté osoby o účeloch spracúvania a porušenie ochrany osobných údajov oznámia dozornému orgánu do 72 hodín.",
    ],
    "Slovenian": [
        "UREDBA o določitvi podrobnih pravil za uporabo uvoznih dajatev za sveže sadje in zelenjavo s poreklom iz tretjih držav. Uvozniki predložijo dovoljenje carinskim organom države članice vstopa.",
        "UREDBA o odškodnini in pomoči potnikom v zračnem prometu v primeru zavrnitve vkrcanja, odpovedi ali dolge zamude letov. Letalski prevoznik izplača odškodnino in po potrebi ponudi obroke, osvežitev in nastanitev.",
        "UREDBA o varstvu posameznikov pri obdelavi osebnih podatkov. Upravljavci obvestijo posameznike, na katere se osebni podatki nanašajo, o namenih obdelave in vsako kršitev varstva osebnih podatkov v 72 urah prijavijo nadzornemu organu.",
    ],
    "Spanish": [
        "REGLAMENTO por el que se establecen las disposiciones de aplicación de los derechos de importación de frutas y hortalizas frescas originarias de terceros países. Los importadores presentarán una licencia a las autoridades aduaneras del Estado miembro de entrada.",
        "REGLAMENTO sobre la compensación y asistencia a los pasajeros aéreos en caso de denegación de embarque, cancelación o gran retraso de los vuelos. La compañía aérea abonará una compensación y ofrecerá, cuando sea necesario, comidas, refrigerios y alojamiento.",
        "REGLAMENTO relativo a la protección de las personas físicas en lo que respecta al tratamiento de datos personales. Los responsables informarán a los interesados de los fines del tratamiento y notificarán a la autoridad de control cualquier violación de la seguridad de los datos personales en un plazo de 72 horas.",
    ],
    "Swedish": [
        "FÖRORDNING om tillämpningsföreskrifter för importtullar på färsk frukt och färska grönsaker med ursprung i tredjeland. Importörerna ska uppvisa ett tillstånd för tullmyndigheterna i den medlemsstat där varorna införs.",
        "FÖRORDNING om kompensation och assistans till flygpassagerare vid nekad ombordstigning, inställda flygningar eller stor försening. Flygbolaget ska betala kompensation och vid behov erbjuda måltider, förfriskningar och inkvartering.",
        "FÖRORDNING om skydd för fysiska personer med avseende på behandling av personuppgifter. De personuppgiftsansvariga ska informera de registrerade om ändamålen med behandlingen och anmäla varje personuppgiftsincident till tillsynsmyndigheten inom 72 timmar.",
    ],
}
