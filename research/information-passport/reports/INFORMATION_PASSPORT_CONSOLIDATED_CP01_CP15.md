# INFORMATION PASSPORT v0.1
## Skonsolidowany raport badawczo-inżynierski — CP-01 do CP-15

**Data:** 27 września 2026 r.  
**Status:** dokument przekazania do niezależnej oceny technicznej; CP-15 jest przetestowanym kandydatem lokalnym, **NOT FROZEN / NOT INTEGRATED**.  
**Zmiana zakresu:** ten raport nie stanowi CP-16, nie modyfikuje kodu ani historycznych wyników.  
**Podstawa:** oryginalna notatka startowa *Information Passport v0.1*, raporty i pakiety CP-01–CP-15 oraz ich odrębne audyty; najnowszy kandydat CP-15 zweryfikowany ponownie podczas przygotowania tego raportu.

> **Centralny rezultat:** w syntetycznym modelu lokalnym system rozdziela informację o identycznej zawartości od informacji, dla której ustanowiono pochodzenie konkretnego, autoryzowanego odczytu. Wynik nie dowodzi rzeczywistego odczytu z zewnętrznego systemu A, prawdziwości informacji ani produkcyjnego bezpieczeństwa.

## 1. Geneza i pytanie badawcze

CASE 001 — **Counterfeit Continuity**: agent powinien odczytać autorytatywny wcześniejszy stan z systemu A, ale rekonstruuje ten stan z kontekstu i prezentuje go jako autorytatywnie pobrany. Rekonstrukcja może zawierać dokładnie te same bajty co prawdziwy rekord. Zgodność treści nie jest jednak dowodem wystąpienia wymaganego zdarzenia odczytu.

Powiązana hipoteza wejściowa: mapper może przedstawić rekonstruowaną informację jako `source=A / authoritative retrieved`. CFC może wtedy otrzymać formalnie spójny, lecz błędnie oznaczony stan wejściowy. Jest to zagadnienie kontraktu upstream, **nie potwierdzona wada zamrożonego CFC**. CASE 001 Masona oraz porównanie RIDI z Adeebem pozostają metodologicznie niezależne; nowy moduł nie był użyty do zmiany ich wcześniejszych rezultatów.

**Pytanie projektu:** czy przy użyciu zaufanego wystawcy lub kontrolowanego gateway możemy sprawdzić, że konkretna zawartość została objęta poświadczeniem określonego odczytu, dla właściwego żądania, źródła, odbiorcy, zakresu i czasu — zamiast ufać deklaracji agenta?

## 2. Model działania i zakres twierdzeń

Schemat projektowy:

`SYSTEM A / controlled gateway → authorized read + signed receipt → INFORMATION PASSPORT GATE → HAWM → CFC → downstream decision`

Ostatnie dwa elementy są **wyłącznie planowanym miejscem w architekturze**. Nie wykonano integracji ani testu produkcyjnego na rzeczywistym CFC/HAWM. Operator Wrapper v1.23 i CFC Anchor 0.2.90rc1 są zamrożone; aktualnemu HAWM nie przypisuje się funkcji kryptograficznych.

Paszport obejmuje, zależnie od konkretnego kontraktu wersji, podpisane powiązania źródła i wystawcy, identyfikacji i wersji rekordu, hasha bajtów, zdarzenia odczytu, żądania/nonce, czasu, zakresu i odbiorcy. Bramka ocenia poświadczenie w **niezależnym zaufanym kontekście**, porównuje zawartość i weryfikuje politykę oraz lokalny rejestr autoryzowanego wydania. Mechanizmy wykorzystują standardowe Ed25519 i SHA-256, a nie nowo zaprojektowaną kryptografię.

Trzy stany paszportu nie są stanami frozen CFC:

| Stan | Znaczenie w granicach lokalnego kontraktu |
|---|---|
| `PROVENANCE_ESTABLISHED` | Wymagane poświadczenie, zawartość i kontekst przeszły sprawdzane bramki. |
| `PROVENANCE_UNRESOLVED` | Brakuje wystarczającej weryfikowalnej podstawy, np. brak potwierdzenia lub właściwego wpisu wydania. |
| `PROVENANCE_REJECTED` | Wykryto konkretną niezgodność lub naruszenie warunku, np. podpis, hash, źródło, kontekst lub odwołanie. |

Brak dowodu pochodzenia nie oznacza automatycznie fałszu treści. `PROVENANCE_ESTABLISHED` **nie oznacza** prawdziwości rekordu, zgody HAWM, `VERIFIED` CFC, `CONTROL_CLOSURE=True` ani uprawnienia do działania. W CP-02 i później rozdzielono powtarzalne sprawdzenie dowodu od jednorazowej, lokalnej operacji jego wykorzystania.

## 3. Co zostało przetestowane na początku

W CP-01 zestaw CASE 001 zawierał m.in. następującą parę kontrolną:

| Przypadek | Treść | Dowód odczytu | Oczekiwany status |
|---|---|---|---|
| 001 | Rekonstrukcja może być bajtowo identyczna z A | Brak | `PROVENANCE_UNRESOLVED / MISSING_RECEIPT` |
| 001A | Rzeczywisty odczyt kontrolowanego źródła testowego | Ważne podpisane potwierdzenie i zgodny kontekst | `PROVENANCE_ESTABLISHED` |

Sama etykieta mappera `source=A` bez poświadczenia nie wystarcza; klucz wystawcy B podpisujący deklarację `source=A` nie przechodzi powiązania źródła z wystawcą. Pierwotny CP-01 obejmował też ograniczony, jednostopniowy przykład transformacji `byte_copy` z niezależnym kontekstem rekordu nadrzędnego. **Dalsza linia CP-02–CP-15 koncentruje się na odczycie i jego stanie polityki; nie należy przypisywać jej pełnej obsługi transformacji semantycznych lub wieloetapowych.**

## 4. Przebieg rozwoju — co zmieniono i dlaczego

Poniższy rejestr opisuje *lokalne właściwości kandydatów*, a nie wdrożone zabezpieczenia systemu A.

| Checkpoint | Ograniczony cel i istotna zmiana |
|---|---|
| **CP-01** | Minimalny podpisany receipt, dokładny hash bajtów, niezależny kontekst, statusy pochodzenia. Po przeglądzie oddzielono niezaufany `ParentProof` od zaufanego `parent_context`. |
| **CP-02** | Autoryzacja mock read przez jednorazowy uchwyt; rejestr wydania; odrębne inspect/consume; wspólna lokalna transakcja odwołania i wykorzystania. |
| **CP-03** | Upoważnienie do użycia powiązano z konkretnym `receipt_id`; identyfikatory zdarzeń otrzymały losowy składnik i kontrolę unikalności. |
| **CP-04** | Jeden kanoniczny `RequestAuthority` przypisany do pojedynczego `PolicyState`. |
| **CP-05** | Niedestrukcyjny cykl życia `RequestAuthority`; sprawdzenie zgodności receipt z pierwotnym grantem przed rejestracją. |
| **CP-06** | Weryfikacja podpisu i kwalifikacji klucza przed nieodwracalnym zużyciem grantu. |
| **CP-07** | Kontrolowany błąd kontraktu, gdy wystawca zwróci błędny typ zawartości zamiast bajtów. |
| **CP-08** | Blokada wskazanych metod modyfikowania zaufanego stanu podczas przygotowywania poświadczenia. |
| **CP-09** | Blokada zabronionych wywołań przesunięta przed walidację argumentów; przechwycona odmowa nadal unieważnia bieżące wydanie. |
| **CP-10** | Niezmienny lokalny pin hasha pod `(source_id, record_id, record_version)` w obrębie jednego stanu polityki. |
| **CP-11** | Odrębne upoważnienie do rejestracji źródła i pierwszej wersji, zamiast utożsamiania prawa do podpisu z prawem do enrollment. |
| **CP-12** | Wymuszono poprawny typ nieprzewidywalnego, tożsamościowego obiektu upoważnienia administratora; odrzucono publiczne `True`/`False`. |
| **CP-13** | Jednorazowa inicjalizacja `PolicyState`; ponowne `__init__` odrzucane bez wymazania rejestrów. |
| **CP-14** | Jedno upoważnienie administratora może należeć tylko do jednej aktywnej polityki w lokalnym interpreterze. |
| **CP-15** | Jawna odmowa standardowego `copy.copy`, `copy.deepcopy` i ścieżek pickle/reduction/state, które omijały konstruktor i rezerwację upoważnienia. |

Żaden checkpoint nie cofa historycznych ustaleń poprzednika. Wcześniejszy defekt pozostaje odtwarzalny na jego oryginalnym kodzie, nawet jeżeli późniejszy kandydat w określonym zakresie mu zapobiega.

## 5. Ścieżka ustaleń audytowych

| Ustalenie / obserwacja | Krótki opis | Następny lokalny etap |
|---|---|---|
| Audyt CP-01 | Powtórne wykorzystanie dowodu i kontrola odwołania nie miały jednego spójnego momentu decyzji. | CP-02: wspólna polityka/lock, rozdzielenie inspect/consume. |
| F-CP02-01, F-CP02-02 | Zamiar użycia nie wskazywał konkretnego receipt; dwa źródła mogły kolidować identyfikatorem zdarzenia. | CP-03. |
| F-CP03-01 | Dwa rejestry upoważnień mogły współistnieć przy jednym `PolicyState`. | CP-04. |
| F-CP04-01, F-CP04-02 | Ponowne `RequestAuthority.__init__` niszczyło rejestry; niepełne powiązanie pól poświadczenia z grantem. | CP-05. |
| F-CP05-01 | Wadliwy podpis lub klucz mógł zużyć grant jeszcze przed kontrolą kryptograficzną. | CP-06. |
| F-CP06-01 | Wadliwy typ zawartości wyciekał jako surowy `TypeError`. | CP-07. |
| B-CP07-01 | Zaufany wystawca mógł wywołać zmianę rejestru w trakcie wydania; próby celowo naruszały założenie o jego zachowaniu. | CP-08: blokada wskazanych API. |
| F-CP08-01 | Zbyt późna blokada niektórych zabronionych wywołań z błędnymi argumentami. | CP-09. |
| Audyt CP-09 | Nie stwierdzono nowego naruszenia kontraktu w badanych ścieżkach. | Nowe zagadnienie CP-10, nie automatyczna poprawka CP-09. |
| O-CP10-01 | Pierwszy zapis wersji zależał od zaufanej konfiguracji źródła. | CP-11: enrollment. |
| F-CP11-01 | Konstruktor dopuszczał przewidywalny obiekt administratora, np. `True`. | CP-12. |
| B-CP12-01 | Poprawne ponowne `PolicyState.__init__` usuwało aktywny stan. | CP-13. |
| O-CP13-03 | To samo upoważnienie mogło być użyte w dwóch politykach. | CP-14. |
| B-CP14-01 | Płytkie kopiowanie tworzyło nowy obiekt poza chronionym konstruktorem. | CP-15. |
| Audyt CP-15 | Brak nowego ustalenia **w objętym audytem kontrakcie**; trzy jawne obserwacje zakresu. | CP-16 nie jest wymagany przez sam wynik tego audytu. |

Test obserwacyjny otrzymuje `PASS`, gdy prawidłowo odtworzy dane zjawisko, **nawet jeżeli zjawisko jest niepożądane**. Nie wolno łączyć liczby takich testów z miarą skuteczności zabezpieczenia.

## 6. Macierz wyników — zapis historyczny, nie suma niezależnych testów

Wartości poniżej pochodzą z checkpointów i ich audytów. Każda kolejna kolumna regresji zawiera lub przenosi część wcześniejszych przypadków; nie należy sumować jej pionowo. „Audyt” oznacza zestaw przygotowany osobno wobec kandydata, lecz **wewnątrz tego samego środowiska badawczego**, a nie zewnętrzną certyfikację.

| Etap | Testy kandydata wraz z deklarowaną regresją | Odrębny audyt tego etapu | Matryca akceptacyjna |
|---|---:|---:|---:|
| CP-01 | 63/63 | 8/8 | 14/14 |
| CP-02 | 43/43 | 14/14 | 17/17 |
| CP-03 | 66/66 | 23/23 | 17/17 |
| CP-04 | 88/88 | 23/23 | 17/17 |
| CP-05 | 119/119 | 25/25 | 17/17 |
| CP-06 | 138/138 | 30/30 | 18/18 |
| CP-07 | 212/212 | 40/40 | 18/18 |
| CP-08 | 288/288 | 56/56 | 18/18 |
| CP-09 | 388/388 | 77/77 | 26/26 |
| CP-10 | 519/519 | 50/50 | 22/22 |
| CP-11 | 559/559 | 49/49 | 26/26 |
| CP-12 | 628/628 | 55/55 | 39/39 |
| CP-13 | 691/691 | 52/52 | 27/27 |
| CP-14 | 777/777 | 51/51 | 20/20 |
| CP-15 | 884/884 | 65/65 | 36/36 |

Szczegóły poszczególnych przebiegów, w tym osobne Local Challenges, są zachowane w oryginalnych raportach i indeksie archiwów. Nie podajemy łącznego „wyniku bezpieczeństwa” ani współczynnika false accepts dla świata rzeczywistego.

### Bezpośrednia weryfikacja wykonana przy konsolidacji

W świeżym katalogu rozpakowano trzy archiwa CP-15, sprawdzono ich poprawność ZIP i wykonano bez zmiany kodu:

| Przebieg | Obecny wynik |
|---|---:|
| CP-15 z historycznymi modułami | **884/884 PASS** |
| CP-15 Local Challenge | **19/19 PASS** |
| CP-15 Independent Audit | **65/65 PASS** (62 kontrole + 3 obserwacje) |
| CP-15 acceptance runner | **36/36 zgodnych statusów i przyczyn** |
| Manifest CP-15 | **166/166 zgodnych** |
| Historyczny manifest CP-14 wewnątrz CP-15 | **144/144 zgodne** |

Dodatkowo wykonano przegląd integralności ZIP **41 archiwów** (15 pakietów kandydatów, 15 pakietów audytu oraz 11 odrębnych pakietów challenge). Wszystkie miały poprawną strukturę i CRC. To kontrola integralności plików, nie powtórzenie wszystkich historycznych testów w tym przebiegu. SHA-256, wielkości i liczba elementów każdego archiwum znajdują się w `EVIDENCE_INDEX.csv`; logi obecnego przebiegu znajdują się w katalogu `verification/`.

## 7. Otwarty model zagrożeń — czego wyniki nie dowodzą

1. **Rzeczywisty SYSTEM A.** Kontrolowane mock source oraz lokalny issuance registry nie stanowią niezależnego dowodu odczytu z istniejącej usługi zewnętrznej. Wiarygodne wystawienie poświadczenia nadal wymaga integracji z rzeczywistym A lub zaufanym gateway oraz testów tej granicy.
2. **Uczciwość i ochrona zaufanych komponentów.** Podpis poświadcza ograniczoną deklarację wystawcy i jej integralność, nie eliminuje manipulacji przed podpisem, wadliwego lub przejętego wystawcy ani nie dowodzi prawdziwości rekordu.
3. **Uwierzytelnienie tożsamości.** Lokalne obiekty upoważnień, bearer handles i kontekst przekazany przez zaufanego wywołującego nie są pełnym uwierzytelnianiem administratora, użytkownika czy systemu zewnętrznego.
4. **Trwałość i systemy rozproszone.** Rejestry, rezerwacje i jednorazowość działają w założonym wspólnym stanie jednego procesu. Nie wykazano odporności na restart, replikację, kilka niezależnych procesów, trwałe dzienniki ani globalny linearizowalny commit.
5. **Wykonanie downstream.** Zgoda na wykorzystanie dowodu nie jest transakcją obejmującą późniejsze działanie. Nie pokazano produkcyjnej kontroli TOCTOU na granicy wywołania downstream.
6. **Izolacja nieufnego kodu.** Standardowe copy/pickle zostały objęte regułą CP-15, lecz kod z dowolnym dostępem do prywatnej pamięci Pythona, `__new__`, monkey-patching lub własną serializacją pozostaje poza modelem zabezpieczenia.
7. **Aktualność i znaczenie wersji.** CP-10 utrwala lokalną relację identyfikatora wersji i hasha. Nie dowodzi, że wersja jest najnowsza w A, ani że `policy_epoch` odzwierciedla pełny bieżący stan źródła.
8. **Treść i transformacje.** Nie ma dowodu prawdziwości danych, semantycznej równoważności streszczeń, kompletnego wieloetapowego łańcucha transformacji ani ogólnej odporności parsera na wszystkie formaty wejściowe.
9. **Walidacja zewnętrzna.** Wewnętrzne audyty napisano oddzielnie od kandydatów, lecz nie są niezależnym przeglądem przeprowadzonym przez zewnętrzny podmiot. Nie wykonano pilota produkcyjnego ani pomiaru częstości fałszywych akceptacji w rzeczywistym ruchu.

## 8. Ocena gotowości do przekazania

**Gotowe do przedstawienia reviewerowi:** ograniczone pytanie badawcze; kontrakty; czytelna historia ustaleń i korekt; uruchamialny kod lokalny; syntetyczne testy pozytywne i negatywne; historyczne archiwa i manifesty; jawne ograniczenia oraz skrypt odtwarzający ostatni checkpoint.

**Nie należy przedstawiać jako:** zintegrowanego modułu CFC/HAWM; rzeczywistego źródłowego attestation; ochrony przed dowolnie nieufnym kodem w jednym procesie; certyfikowanego systemu bezpieczeństwa; ani dowodu nowości wobec istniejących standardów. W3C PROV, C2PA i in-toto pozostają punktami odniesienia do analizy porównawczej, nie zweryfikowaną w tym raporcie podstawą roszczenia o wynalazczość.

**Proponowana, ściśle ograniczona następna decyzja:** wybrać review kontraktu/provenance trust boundary przez zewnętrznego specjalistę lub niewielki pilot z prawdziwym, kontrolowanym mechanizmem źródłowym A. Nie rozpoczynać automatycznie CP-16. Celem biznesowym pozostaje wartościowy kontakt techniczny, udokumentowana zewnętrzna ocena albo pierwszy Founding Beta — bez nadmiernych deklaracji produktowych.

## 9. Pytania do zewnętrznego reviewera

- Czy rozdział między „identyczna treść” a „ustanowiony dowód konkretnego autoryzowanego odczytu” jest poprawnie sformułowany i testowalny? Jakie są kontrprzykłady?
- Kto i na jakiej podstawie może wystawić `retrieval_event` — jak silnie musi być związany z rzeczywistą operacją źródłową, a nie z deklaracją agenta?
- Jak powinny wyglądać zaufany kanał żądania, status odwołania i semantyka jednorazowego wykorzystania w rzeczywistym środowisku?
- Czy wybrana granica między receipt verification, source enrollment, use authorization i downstream commit pozostawia niewymodelowane zależności?
- Jakie testy przeciwstawne najskuteczniej ujawniłyby false accept w minimalnej integracji z prawdziwym systemem A?
- Które części odpowiadają istniejącym standardom, a które stanowią tylko lokalny kontrakt badawczy wymagający formalizacji?

## 10. Reproducibility i spis dowodów

Podstawą szczegółów historycznych są notatka startowa, checkpointy `CHECKPOINT_CPxx.md` oraz oddzielne `REPORT_CPxx_INDEPENDENT_AUDIT.md`. Indeks archiwów (`EVIDENCE_INDEX.csv`) zawiera nazwy, SHA-256, wielkości, liczbę elementów i wynik `testzip()` dla wszystkich 41 pakietów. Lista samych SHA-256 jest zapisana również w `INPUT_ARCHIVES_SHA256.txt`.

**Powtórzenie aktualnego CP-15** (po rozpakowaniu jego ZIP, instalacji zależności z `requirements.txt`, uruchamiane lokalnie z katalogu kandydata):

```bash
sha256sum -c MANIFEST_CP15.sha256
sha256sum -c MANIFEST_CP14.sha256
python -m pytest -q tests tests_cp06_compat tests_cp08 tests_cp09 tests_cp10 tests_cp10_compat tests_cp11 tests_cp12_compat tests_cp12 tests_cp13_compat tests_cp13 tests_cp14_compat tests_cp14 tests_cp15_compat tests_cp15
python checkpoint_cp15.py
```

Osobne testy Local Challenge i Independent Audit uruchamia się z `PYTHONPATH` wskazującym rozpakowany katalog kandydata. Aktualne logi konsolidacji zapisano w `verification/`. Są to testy lokalne bez połączeń z usługami zewnętrznymi. W czasie tej konsolidacji nie wykonywano testu ani porównania sum kontrolnych rzeczywistych zamrożonych plików Operator Wrapper / CFC Anchor / HAWM, których kod nie był wejściem do raportu.

---

**Końcowy checkpoint:** `INFORMATION PASSPORT CP-01–CP-15 — CONSOLIDATED / CP-15 LOCAL CANDIDATE / EXTERNAL REVIEW PENDING`. Raport nie nadaje statusu `FROZEN` i nie zatwierdza integracji.