# Codex Strict Audit Report (Round 1 — `dispatch-20261130-231600-c0dx`)



OVERALL: FAIL (21 issues)



The working-hours CSV matches all **78 reported hours values across 13 benchmark years**, and the NEA CSV matches all **28 participation rates plus seven population figures**. The audit found incomplete figure coverage, an undisclosed reconstruction of four Goetzmann regression cells, incorrect citation metadata, and claims that go beyond the cited evidence. I counted 21 `FAIL` findings and five `NIT` findings. No files were edited.



**File keys.** Paths are relative to `MarxistArtSociology/`. `P` is [paper/马克思主义新艺术社会论_严谨修订版.md](./paper/马克思主义新艺术社会论_严谨修订版.md), `D` is [docs/02-empirical-data-audit.md](./docs/02-empirical-data-audit.md), and `S` is [scripts/generate_paper_figures.py](./scripts/generate_paper_figures.py). The CSV keys below refer to the exact paths in the table. PDF references use printed page numbers unless marked as PDF pages.



| Item | Status | Evidence / Line Citations | Notes |

|---|---|---|---|

| 1. Huberman & Minns working hours | **FAIL** | `data/01_working_hours_huberman_minns_table3.csv` (`CSV 01`), lines 1–14. `D` 7–13. `P` 79–81, 329. `S` 166–196. Staged `sources/Huberman_Minns_EEH_2007.pdf`, pp. 547–548. | **PASS** for all CSV values and the four country declines of 39.3%, 40.0%, 54.5%, and 55.5%. The weighted series are missing from Fig. 3 and §2.2, and the splice notes misdescribe the 1913 and interwar data. |

| 2. Goetzmann econometrics | **FAIL** | `data/04_goetzmann_2011_econometrics.csv` (`CSV 04`), lines 2–18. `D` 38–48. `P` 5, 175–192, 341–342. `S` 336–387. Staged `sources/Goetzmann_et_al_2011_Art_and_Money_WP.pdf`, pp. 1, 8–19, 25–29, 31, 33–34. | **PASS** for the three descriptive returns, the reported income-share coefficients and stars, the distinction between income share and wealth share or occupation, and the treatment of \(r>g\) as the paper’s interpretation. The legacy index, New York share, and fee claims appear only as removal notes in `D` 3, 47. Regression cell assignments, coverage, and statistical wording fail. |

| 3. 2008 NEA SPPA | **FAIL** | `data/05_nea_2008_sppa_education.csv` (`CSV 05`), lines 1–8. `D` 52–59. `P` 208–212, 348. `S` 393–431. Staged `sources/NEA_2008_SPPA.pdf`, copyright page and Figs. 3-2, 3-11, 3-14, printed pp. 14, 22, 27. | **PASS** for every CSV and audit-document rate, and every rate quoted in §5.1. Fig. 8a omits a series and the overall row. The report number and interpretation also need correction. |

| 4. Alpha Data and MIDiA | **FAIL** | `data/06_streaming_and_label_concentration.csv` (`CSV 06`), lines 2–7. `D` 63–70. `P` 225, 302, 351–352. `S` 433–449. Staged `sources/MIDiA_2024_Recorded_Music_Press_Release.txt`, lines 1–3. | **PASS** for sample scope, artists as the `<100` unit, and removal of the median-wage assertion. MIDiA’s four reported amounts and 29.7% match. The approximately 65% major-group share is a valid residual from rounded amounts. The paper still infers royalty allocation directly from play counts. |

| 5. Conditional wage-hour benchmarks and nickelodeons | **FAIL** | `data/02_conditional_wage_hour_benchmarks.csv` (`CSV 02`), lines 1–4. `D` 17–24. `P` 65–74, 325. `S` 202–235. | **PASS** for arithmetic, the distinction between consumer outlay and \(L_{\text{copy}}\), and removal of `77×` and `$0.002` as evidence. The 1907 claim lacks a traceable citation and mixes a weekly extrapolation with the published estimate. The 1955 price attribution remains unsupported. |

| 6. Institutional chronology | **FAIL** | `data/03_media_institutional_milestones.csv` (`CSV 03`), lines 8–18. `D` 28–34. `P` 169, 247–260, 339–340, 353. `S` 287–332. Staged `sources/CarnegieHall_Jazz_History.pdf`, p. 1. | **PASS** for the 1912/1938 Jazz distinction, the named 1971/1972 games, both Hip-Hop spans in the paper and CSV, and the explicit illustrative framing. Fig. 6 combines distinct years at a single coordinate. The paper also overstates the legal significance of NEA grant eligibility. |

| 7. Methodological framing and footnotes | **FAIL** | `P` 4–5, 17–29, 247, 306–310, 316–353. `D` 3. | **PASS** for the Abstract and Introduction’s stated scope and for the footnote structure. All 38 IDs have one definition and at least one body reference. The Conclusion loses the scope qualification, and several notes have incorrect metadata, missing sources, or claims beyond their sources. |



## FAIL findings and fixes



1. **Working-hours coverage.** `P` 79–81 and `S` 166–196 show four countries only. `D` 9–13 gives endpoints only. Keep the verified CSV and expose its 13 rows and both population-weighted series in a companion table referenced from §2.2, the audit document, and Fig. 3, or plot the two weighted series. If reporting their endpoint changes, the Old World decline is **49.5%** and the New World decline is **39.0%**.



2. **Working-hours splice.** `CSV 01` 6–9, `D` 12, `P` 79, and `S` 182–196. Table 3 identifies **only italicized 1913 entries** as predictions. The six audited 1913 entries are upright. The 1929 and 1938 figures are annual estimates **constructed from Tables 1 and 2 with deductions for days absent**. Identify those steps and the 1950–2000 GGDC total-hours-per-worker splice. Remove the description of the series as having a single consistent measurement basis.



3. **Goetzmann Table 4 cell assignments.** `CSV 04` 5–8, `D` 43–45, `P` 177, 182–185, and `S` 349–359. The rendered working-paper p. 28 places the values as follows. The project uses the right-hand column without disclosing the reassignment.



   | Quantity | Position in staged PDF | Project assignment |

   |---|---:|---:|

   | B(1) GDP SE | 0.5199 | 0.6322 |

   | B(3) GDP control coefficient | 0.6322 | 0.5199 |

   | B(2) Income SE | 0.2849 | 0.1438 |

   | B(4) Income control coefficient | 0.1438 | 0.2849 |



   The layout suggests a typesetting transposition, and the authors’ prose confirms the nonsignificance of B(1) and B(2) without resolving the cell assignments. Obtain a corrected author version or label the reassignment as an editorial reconstruction. Regenerate the affected Fig. 7 intervals from the documented choice. [Yale working paper, p. 28](https://depot.som.yale.edu/icf/papers/fileuploads/2426/original/2011_ICF_WPS_Art_and_Money_-_Goetzmann.pdf#page=28)



4. **Econometric coverage and provenance of statistics.** `CSV 04` 2–18, `P` 180–192, and `S` 340–387 contain selected results. The CSV omits Table 4 Panel A, C(3), and most Panel C controls. Table 5 omissions include the four other no-exogenous maximum-eigenvalue statistics (**5.6616, 8.2750, 7.2465, 9.5352**), the GDP and Income tests with lagged equity capital growth, and the second normalized coefficient (**−0.4045***, SE **0.0653**). Paper Table 2 omits B(5), C(1), and several Table 5 results. Fig. 7 rounds labels and omits model-level \(N\), \(R^2\), maximum-eigenvalue results, normalized coefficients, and descriptive returns. Add an exact companion table for the requested coverage and identify the plotted selections. Table 5 prints neither \(N\) nor the displayed critical values. Source and justify those fields or leave them blank. Table 2 likewise does not print the descriptive \(N=177\) in its return rows.



5. **Cointegration and scope of the results.** `P` 5, 178, 187–188, `D` 46, and `S` 381–386. In the baseline no-trend specification, Top income rejects no cointegration at **1% by Trace** and **5% by maximum eigenvalue**. The Abstract turns failure to reject for GDP and Income into a statement that they do not cointegrate. Report the test-specific levels and scope the conclusions to the specification and sample. The working paper’s post-1945 check finds evidence for aggregate personal income and weaker evidence for Top income. [Yale working paper, pp. 16, 19, 29, 31](https://depot.som.yale.edu/icf/papers/fileuploads/2426/original/2011_ICF_WPS_Art_and_Money_-_Goetzmann.pdf#page=16)



6. **Goetzmann version, variable definitions, and figure locator.** `P` 175–178, 341–342, `D` 39–41, and `S` 386–387. Cite the **April 28, 2010** dated working-paper version alongside the **2011 AER** article. Figure 2 is on **p. 34**, with discussion on p. 15. Figure 1 on p. 33 uses the underlying index base **1765 = 1**. Figure 2 rebases Art and Income to **1908 = 1**. Distinguish the index level from the logged model variable `Art`, and identify `Top income` as a series the authors constructed from the income data. The source describes the auction transactions as **nearly all** in London. [Yale working paper](https://depot.som.yale.edu/icf/papers/fileuploads/2426/original/2011_ICF_WPS_Art_and_Money_-_Goetzmann.pdf), [AER article](https://www.aeaweb.org/articles?id=10.1257/aer.101.3.222)



7. **NEA presentation coverage.** `S` 397–429 explicitly skips `All adults` and never reads `any_benchmark_pct`. `P` 208–212 gives four rates each for only three educational groups, while pointing to Fig. 8a for the underlying statistics. Add the **All adults** row and **Any benchmark activity** series to the figure or an adjacent seven-row table linked from §5.1.



8. **NEA report number.** `CSV 05` 2, `D` 53, and `P` 212, 348 cite **Research Report #51**. The staged PDF’s copyright page, PDF p. 4, identifies it as **Research Report #49**, November 2009. Correct all four occurrences.



9. **NEA inference.** `P` 212 treats education as identical to \(K_{\text{cult}}\) and describes the cross-tabulations as showing a screening effect attributable to the “Brahmin Left.” Describe the observed association by educational attainment. Present education as a possible proxy for one component of cultural capital and mark the proposed mechanism as the paper’s interpretation.



10. **Alpha Data royalty inference.** `P` 225 states that play-count concentration directly reflects royalty-pool allocation. The cited analysis measures streams. Restrict the empirical claim to play-count concentration, or add payout data and specify the applicable platform, rights, and contract rules. The sentence withholding a median-wage conclusion is appropriately qualified. [Parliamentary evidence reproducing the Alpha Data concentration figures](https://committees.parliament.uk/writtenevidence/15416/html)



11. **1907 attendance citation and weekly estimate.** `P` 66, 325 and `D` 22 give the expected broad scale and include women and children. Joseph Medill Patterson’s November 23, 1907 article gives **over two million daily** and **16 million weekly**, based on estimated theater counts and break-even attendance. It also describes children and women among the patrons. Cite Patterson by name, date, and pages 10–11 and 38. If retaining **14–16 million/week**, identify 14 million as the seven-day extrapolation of the rounded daily threshold and 16 million as Patterson’s own estimate. [Contemporaneous article transcription](https://picturegoing.com/?p=5864), [original issue scan](https://babel.hathitrust.org/cgi/pt?id=uiug.30112051318902&seq=262&view=1up)



12. **1955 ticket-price provenance.** `CSV 02` 3, `P` 66, 71, 325, and `S` 205, 233. The wage values **$1.88** and **$7.27** are supportable from named government tables. The cited NATO historical volume did not establish a **1955 national average of $0.49–$0.50**. The 1954 Census documents **$0.49 for indoor theaters after admissions taxes**. Cite the wage tables and either identify the 1955 ticket input as an assumed scenario informed by the 1954 figure or use a directly sourced year and recalculate. [1955 wage, Commerce Table 7](https://apps.bea.gov/scb/issues/1956/scb-1956-february.pdf), [1980 wage, BLS Table 23](https://files.eric.ed.gov/fulltext/ED466929.pdf), [1954 Census admissions data](https://upload.wikimedia.org/wikipedia/commons/7/70/1954_Census_of_Business._Selected_Service_Trades._Summary_Statistics_%28IA_1954censusofbusi05unse%29.pdf)



13. **Fig. 6 event placement.** `S` 293–295, 301–314, 330 combines *Computer Space* and *Pong* at **1971**, and NEA and MoMA at **2011**. The underlying records are at `CSV 03` 15–18 and `P` 256. Give all four events their own year coordinates, use MoMA’s **Department of Architecture and Design** for the department label, and annotate the Hip-Hop offsets of **29 and 45 years** if Fig. 6 is to carry the same endpoint comparison as Table 3. [MoMA’s arcade chronology and acquisition history](https://www.moma.org/magazine/articles/798)



14. **NEA grant eligibility.** `P` 169, 256, 339 and `CSV 03` 17. The claim of first recognition as a **statutory art form** exceeds the cited grant guidance. Describe the change as explicit eligibility for relevant projects under *Arts in Media*. Cite the dated guidelines and distinguish announcement year from funding cycle where applicable. [NEA account of video-game grant eligibility and support](https://www.arts.gov/stories/magazine/2012/4/arts-technology/level)



15. **Conclusion’s methodological framing.** `P` 306–310 presents the proposed sequence and platform trajectory as established outcomes. Carry forward the scope stated at `P` 5 and 17 and `D` 3. Identify the four-stage sequence and the proposed endpoint as theoretical propositions, and tie the empirical conclusions to the specific mechanisms and samples examined.



16. **Footnotes 1, 3, and 4.** `P` 13, 39, 316, 318–319. Correct the journal in `[^1]` to **《民族艺术》** and the Mach title in `[^3]` to **《力学及其发展的批判历史概论》**. For `[^3]` and `[^4]`, cite Newton for absolute time and space and Einstein’s 1905 paper for the special-relativity postulate. The cited Kuhn passage discusses conceptual change. The unlimited-measurement premise at line 39 still needs a source or narrower wording. [Lu’s institutional bibliography](https://arts.seu.edu.cn/2019/1112/c25730a294744/pagem2.htm), [Mach’s publisher](https://www.cp.com.cn/book/search.dhtml?renwu=%E6%9D%8E%E9%86%92%E6%B0%91), [Kuhn edition](https://rprc.scau.edu.cn/_upload/article/files/ee/c5/100481e047ae979656e806ab5976/6968bcfd-3999-42a7-821f-77beba96fdb6.pdf)



17. **Footnote 21.** `P` 120, 336. The passage on disposable time as the measure of wealth is in **《马克思恩格斯全集》第31卷，人民出版社，1998年，第104页**, in Notebook VII. Correct the volume, year, and page. [Chinese edition scan](https://www.marxists.org/chinese/pdf/marx-engels/me2/me2-31.pdf)



18. **Footnote 30.** `P` 202, 345. The italicized direct quotation modernizes and compresses Marx’s wording about the movement of **commodity value** and what happens if the leap fails. Quote the cited edition exactly or remove quotation marks and identify the wording as a paraphrase. [Chinese *Capital* text, p. 127](https://marxists.info/chinese/pdf/marx-engels/me2/me2-44.pdf)



19. **Footnotes 16–18.** `P` 90, 331–333. The text names Spencer, Tolstoy, and Tylor, but the corresponding notes cite only Schiller, Croce, and Lévi-Strauss. Add primary passages for each named attribution and identify the passage that supports classifying Lévi-Strauss under a theory of art’s magical origins.



20. **Footnote 13.** `P` 76, 328. The note to *Distinction* does not identify the scholars alleged to exclude hybrid new-media work, their statements, or the cases being criticized. Cite the specific statements or recast the sentence as a theoretical inference from Bourdieu.



21. **Footnotes 31–32.** `P` 205–206, 346–347. The QJE study measures changes in **electoral cleavages** by education and income. It does not establish governance by those groups within the arts field. Attribute the electoral finding to the study and identify the mapping to arts institutions as this paper’s hypothesis. [Gethin, Martínez-Toledano, and Piketty](https://academic.oup.com/qje/article/137/1/1/6383014)



## NIT findings and remaining citation checks



1. **Streaming presentation.** `CSV 06` 2–7, `P` 225, 302, 351–352, `D` 65–69, and `S` 433–446. Label the Fig. 8b major-group share as a **derived residual** and explain that MIDiA’s published **29.7%** comes from its underlying figures. Dividing the rounded amounts gives **29.56%**. For `[^36]`, add the observation window and a stable source for the `<100` finding. The original *Rolling Stone* article was paywalled during this audit, and the artist-level result was corroborated through contemporaneous reporting. [DJ Mag’s contemporaneous account](https://djmag.com/news/90-streams-go-top-1-artists-data-show)



2. **Chronology citations.** `P` 254–260, 353, `D` 29–33, and `S` 330. Attach `[^38]` or a direct museum citation to the video-game dates, and add direct citations to the Hip-Hop milestones. At `P` 260, use Carnegie Hall’s narrower characterization of 1938 as a **turning point in the acceptance of swing**. [Carnegie Hall](https://www.carnegiehall.org/-/media/CarnegieHall/Files/PDFs/Education/Educators/Link-Up/The-Orchestra-Swings/New-York-City/LU-Orchestra-Swings-Jazz-Artists-at-Carnegie-Hall.pdf?la=en), [Harvard](https://news.harvard.edu/gazette/story/2024/01/how-hip-hop-got-to-harvard/), [Pulitzer Prizes](https://www.pulitzer.org/winners/kendrick-lamar)



3. **Footnote order.** `P` 254, 302, 352–353. `[^38]` first appears before `[^37]`. Swap their labels if the manuscript requires first-use numbering.



4. **Edition-specific locators remain open.** `P` 320–322, 326–327, 330, 334, 349. I could not fully validate the exact locators or their claim-level fit for `[^5]–[^7]`, `[^11]–[^12]`, `[^15]`, `[^19]`, and `[^34]`. Check the cited editions and add chapter or section locators where needed. In particular, identify Simon’s role as a critic of maximization, cite a source for the modern streaming example, and verify the full 1962 Plekhanov volume title.



5. **Piketty edition.** `P` 335, 347. I could not substantiate the **2022 CITIC / 舒小昀** edition in `[^20]`, which also leaves the edition behind `[^32]` unclear. Supply a verified title page or ISBN and exact chapter locators, or cite the identifiable French or English edition. [Harvard University Press edition](https://www.hup.harvard.edu/catalog.php?isbn=9780674980822)



The remaining footnotes, `[^2]`, `[^8]`, `[^9]`, `[^14]`, `[^22]`, `[^23]`, `[^25]`, `[^27]–[^29]`, `[^35]`, and `[^37]`, were corroborated at the bibliography or cited-claim level at `P` 317, 323–324, 329, 337–338, 340, 342–344, 350, and 352. That level of confirmation supports the cited works and their scoped uses. The edition-specific limits above prevent a clean sign-off on all 38 footnotes.



---



# Codex Strict Audit Report (Round 2 — `dispatch-20261130-233700-r2ck`)



OVERALL: FAIL (9 remaining issues)



**17 of 26 findings are resolved.** Three substantive discrepancies and six citation or wording issues remain. I checked the staged sources directly and used the cited publications or institutional records where evidence was unstaged. No files were edited.



**Locations** are relative to `MarxistArtSociology/`. `P` = `paper/马克思主义新艺术社会论_严谨修订版.md`, `D` = `docs/02-empirical-data-audit.md`, and `S` = `scripts/generate_paper_figures.py`. CSV numbers refer to the corresponding files in `data/`.



| Round 1 Finding | Status | Verified Location |

|---|---|---|

| FAIL 1. Working-hours coverage | **PASS** | `P` 79–81, `D` 9–13, `S` 166–200, `data/01_working_hours_huberman_minns_table3.csv` 2–14. All 78 hours values match Table 3. Fig. 3 includes both weighted series and their endpoint declines. |

| FAIL 2. Working-hours splice | **NIT** | `P` 79 and `D` 12 correctly distinguish the 1913 entries and the GGDC splice. They still describe Table 1 as supplying **daily** hours. Huberman & Minns pp. 541 and 547 describe **weekly** hours and weeks worked adjusted for absences. |

| FAIL 3. Goetzmann Table 4 cell assignments | **PASS** | `P` 177, 182–192, `D` 40, `S` 345–354, 398, CSV 04 lines 7–10. The four disputed cells and the editorial reassignment are disclosed. |

| FAIL 4. Econometric coverage and statistic provenance | **FAIL** | `data/04_goetzmann_2011_econometrics.csv` 5 assigns A(1) an SE of **0.2929**. Working-paper p. 28 prints **0.3853** as that SE and places **0.2929** in A(3). CSV lines 5–6 omit A(3)–A(5), and line 14 omits C(3)’s Top income coefficient **0.1626** and SE **0.1565**. `P` 192 therefore points to an incomplete companion table. The descriptive and Johansen sample-size fields are now correctly blank. |

| FAIL 5. Cointegration and scope | **PASS** | `P` 5, 178–190, `D` 41, `S` 372–398. The baseline Trace and maximum-eigenvalue levels are distinguished, failure to reject is stated, and the postwar qualification is included. |

| FAIL 6. Goetzmann version, variables, and figure locator | **PASS** | `P` 175–178, 347–348, `D` 37–39. The working-paper date, index bases, logged `Art`, constructed `Top income`, and figure pages agree with the staged paper. |

| FAIL 7. NEA coverage | **PASS** | `P` 212–216, `D` 48–52, `S` 404–440, CSV 05 lines 2–8. The prose and figure now cover all seven groups and all four indicators. All 35 CSV values checked against the report match. |

| FAIL 8. NEA report number | **PASS** | `P` 216, 354, `D` 47, `S` 440, CSV 05 lines 2–8. Report **#49** matches the staged PDF’s copyright page. |

| FAIL 9. NEA inference | **PASS** | `P` 216 and `D` 51 identify education as a proxy and the proposed screening mechanism as a theoretical interpretation. |

| FAIL 10. Alpha Data royalty inference | **PASS** | `P` 229 and `D` 61 limit the empirical result to play-count concentration and qualify the payout and earnings claims. |

| FAIL 11. 1907 nickelodeon estimate | **PASS** | `P` 66, 331 and `D` 19 now cite Patterson and distinguish his **16 million/week** estimate from the **14 million/week** extrapolation. [Patterson’s article](https://picturegoing.com/?p=5864) |

| FAIL 12. 1955 ticket-price provenance | **PASS** | `P` 66, 71–72, 331, `D` 20, `S` 206–237, CSV 02 lines 3–4. The $0.49 input is a scenario informed by the 1954 Census. The revised calculation gives **0.261 hours**, or **15.6 minutes**. [1954 Census](https://upload.wikimedia.org/wikipedia/commons/7/70/1954_Census_of_Business._Selected_Service_Trades._Summary_Statistics_%28IA_1954censusofbusi05unse%29.pdf), [1955 wage table](https://apps.bea.gov/scb/issues/1956/scb-1956-february.pdf) |

| FAIL 13. Fig. 6 event placement | **PASS** | `S` 291–336, `P` 259–264, CSV 03 lines 13–18. The four game-related events have distinct year coordinates. The figure includes both Hip-Hop offsets and the MoMA department name. |

| FAIL 14. NEA grant eligibility | **NIT** | `P` 169, 260, 345 and `D` 27 correctly describe funding eligibility. `P` 345 still omits the funding-cycle distinction. The notice gives a **September 1, 2011** deadline for projects starting **May 1, 2012** or later. [Archived NEA notice](https://www.tnstate.edu/research-1/documents/archive/NEA_NewAppGuidelinesForArtsInMedia.pdf) |

| FAIL 15. Conclusion framing | **PASS** | `P` 312–316 distinguishes the theoretical model, the evidence for specific mechanisms, and the projected endpoint. |

| FAIL 16. Footnotes 1, 3, and 4 | **PASS** | `P` 13, 39, 322, 324–325. The journal and Mach title are corrected, Newton and Einstein are cited directly, and the unlimited-measurement claim is removed. |

| FAIL 17. Footnote 21 | **PASS** | `P` 120, 342 correctly cites Notebook VII, volume 31, 1998, p. 104. [Chinese edition](https://www.marxists.org/chinese/pdf/marx-engels/me2/me2-31.pdf) |

| FAIL 18. Footnote 30 | **PASS** | `P` 206, 351 now presents the passage as a paraphrase about the movement of commodity value. |

| FAIL 19. Footnotes 16–18 | **FAIL** | `P` 90, 337–339 adds Spencer, Tolstoy, and Tylor. `[^18]` still supplies no passage where Lévi-Strauss proposes a **magical origin of art**. The cited chapter discusses art’s relation to magical thought. Cite a passage that supports the origin claim or narrow the attribution. [*The Savage Mind*, ch. 1](https://web.mit.edu/allanmc/www/levistrauss.pdf) |

| FAIL 20. Footnote 13 | **PASS** | `P` 76, 334 presents exclusion of hybrid media as an inference from Bourdieu and drops the unsupported allegation about unnamed scholars. |

| FAIL 21. Footnotes 31–32 | **FAIL** | `P` 210, 352–353 correctly marks the arts-field mapping as a hypothesis. Line 210 still says **高财富** when summarizing the cross-country finding. The main comparison measures **high income**. The separate wealth check concerns France. [QJE study](https://eml.berkeley.edu/~saez/course131/GethinMartinezPiketty2021QJE.pdf) |

| NIT 1. Streaming presentation | **NIT** | `P` 306, `D` 62, `S` 450 and CSV 06 lines 5–7 correctly label the MIDiA residual and explain rounding. The Alpha Data observation window is still absent from `P` 229, 357 and `D` 58–61. Attribute the window explicitly because contemporaneous accounts describe it differently. [DJ Mag](https://djmag.com/news/90-streams-go-top-1-artists-data-show), [contemporaneous quotation of Rolling Stone](https://metalinjection.net/its-just-business/top-10-of-artists-on-streaming-services-account-for-99-4-of-all-streams) |

| NIT 2. Chronology citations | **NIT** | `P` 258–264, 358 now attaches `[^37]` to all three cases and corrects the swing wording. Line 358 still gives institution-level references for the Hip-Hop and game dates. Add the specific source titles or links. [Harvard](https://news.harvard.edu/gazette/story/2024/01/how-hip-hop-got-to-harvard/), [Pulitzer Prizes](https://www.pulitzer.org/winners/kendrick-lamar), [MoMA arcade chronology](https://www.moma.org/magazine/articles/798) |

| NIT 3. Footnote order | **PASS** | `P` 258–260, 306, 322–359. All 38 definitions are unique and the references first appear in numeric order. |

| NIT 4. Edition-specific locators | **NIT** | `P` 328 assigns Kuhn p. 94 to ch. 9, but the cited edition’s contents place **ch. 10** there. `P` 340 still conflates the 1962 **《没有地址的信·艺术与社会生活》** with other editions. `P` 76, 333 still lacks a source for the modern streaming example. Several other Chinese edition-specific page locators remain unverified. [Kuhn edition](https://rprc.scau.edu.cn/_upload/article/files/ee/c5/100481e047ae979656e806ab5976/6968bcfd-3999-42a7-821f-77beba96fdb6.pdf), [1962 volume catalog](https://webpac.tongji.edu.cn/opac/openlink.php?coden=B512.7&count=35&displaypg=20&doctype=ALL&lang_code=ALL&location=ALL&match_flag=forward&onlylendable=no&orderby=DESC&page=2&showmode=list&sort=CATA_DATE&with_ebook=off) |

| NIT 5. Piketty edition and locators | **NIT** | `P` 341, 353 now identify the 2020 Harvard edition. Use **Part One, ch. 1, “Ternary Societies: Trifunctional Inequality”** and **Part Four, ch. 15, “Brahmin Left: New Euro-American Cleavages.”** Line 353 currently gives a different Part Four title. [Edition contents](https://iucat.iu.edu/catalog/18265169/librarian_view) |