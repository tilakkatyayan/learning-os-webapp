# Family Learning OS data dictionary

**Mayank only · Step 5.2 · 16 December 2026 (IST)** · Read-only schema inventory for the owner-confirmed Family Learning OS base. It replaces the previous inventory, which described an unrelated application default. Never access the personal career base or other learners' data.

The Airtable metadata API returned **20 tables, 323 fields and 114 link fields in 57 reciprocal pairs**. Thirteen tables link directly to Students. No linked record values, student IDs, configuration contents, files or credentials are stored here. Table and field IDs below identify schema objects only.

**Integration status** · [server.py](../../server.py) uses five legacy table IDs and 56 field IDs. None match this schema. Do not point the legacy app at the Family base. Use [offline regression checks](REGRESSION_TESTS.md) until a scoped read path has been implemented and verified.

## How to interpret the schema

- [Students](#students) is the identity root. Its primary field is a text Student ID, distinct from Airtable's internal record ID. The primary field alone does not prove uniqueness. The owner confirmed the base and intended learner. The Student ID matched one record at audit time. Revalidate identity and learner access before every future integration. A name match alone never authorizes a read.
- The direct Student links are multi-record fields. For any future learner query, require one verified owner and a source restriction that excludes unrelated and shared rows. Verify parent and child paths before including related data. Never list all students to select one in code.
- [Questions](#questions) inherits scope through Assessment. [Learning Items](#learning-items) can belong to several programs. Only traverse verified paths. Shared curriculum metadata cannot establish ownership of personal work.
- [Sources](#sources) has two fields labelled Source Processing Jobs. The distinct field IDs point back to Candidate Sources and Verified Source respectively. Resolve them by ID. Do not merge or recreate these fields.
- The computed fields below list their inputs. The live expressions and their limits appear in [Computed fields](#computed-fields). Confirm external automation, permissions and consumer behavior before relying on them.

## Reuse and gap review

| Need | Structures already present | What must still be established |
| --- | --- | --- |
| School subjects, chapters and topics | Programs, Learning Items, Domains and Curriculum Coverage | Verify year, subject choices, editions and authoritative coverage per subject. A mapped chapter can still contain gaps. |
| Teaching, self-study, practice and homework | Teaching Sessions includes Homework Notes. Learning Notes supports Practice Set. Questions stores marks and results. | Verify independent-study attribution, due dates, attempts, submissions and feedback. A text note is insufficient to prove an assignment was completed. |
| Complete and partial notes | Learning Notes includes Version, Supersedes Note ID, a source checklist, missing concepts and review status. | Decide how completeness is established separately from approval. Keep earlier versions. No note status awards mastery. |
| Quizzes, exams and oral assessment | Assessments includes Oral Test. Questions includes Oral. Evidence includes Oral Explanation. | Verify rubric completeness, skipped responses, finalization rules and who may evaluate. A calculated percentage does not prove finality. |
| English language skills | Learning Skills, Student Skill States and Learning Items | Verify vocabulary, grammar, reading, writing and speaking coverage against the actual syllabus. |
| Mistakes, revision and mastery | Mistakes, Revisions, Student Learning States and Evidence | Resolve conflicting due dates, define rechecks, distinguish confidence from mastery and establish evidence eligibility. Source/Origin is insufficient by itself to exclude synthetic attempts. |
| Dashboards and parent reports | Curriculum Coverage and learner-scoped states, assessments and revision records | Confirm role and recipient controls, reporting periods and reconciliation. Plugin Registry describes available configuration fields only. |

The separate private Step 5.2 audit report covers scoped record counts, duplicate keys, ownership gaps and evidence quality. This dictionary contains schema metadata only. See the [dependency map](DEPENDENCY_MAP.md) and [open decisions](DECISION_LOG.md) before proposing new fields.

## Live schema verification

The 16 December metadata read matched the prior inventory on all 20 table IDs, primary fields, 323 field IDs, names and types, numeric field precision, select choices and 57 inverse link pairs. Each table section includes the view name, type and schema ID returned by Airtable. There were **20 views**, one grid named Grid view on each table. No other view types were returned. Metadata did not establish hidden columns, row filters, grouping, sorting, sharing, interface pages, permissions or automation execution.

| Field type | Count | Field type | Count |
| --- | ---: | --- | ---: |
| multipleRecordLinks | 114 | singleSelect | 54 |
| multilineText | 50 | singleLineText | 48 |
| number | 20 | date | 16 |
| url | 6 | formula | 4 |
| checkbox | 4 | dateTime | 4 |
| count | 2 | multipleAttachments | 1 |

## Computed fields

Airtable marked all four formulas and both count fields valid. No rollup or lookup fields were returned. Expressions below use the original field IDs from the metadata. The field rows in each table give their readable names.

| Table and field | Current behavior | Interpretation limit |
| --- | --- | --- |
| Student Learning States · Mistake Count | Counts links in Mistakes | Includes all linked mistakes regardless of status or origin. |
| Student Learning States · Evidence Count | Counts links in Evidence | Does not test eligibility or independence. |
| Student Learning States · Days Since Last Review | Whole-day difference between today and Last Tested. Blank if missing. | Last Revised is a separate field and is ignored. |
| Student Learning States · Forgetting Risk | Unknown without Last Tested. High at 30 days or more, Medium at 14–29, Low below 14. | A date threshold alone cannot confirm recall or mastery. |
| Student Learning States · Child Coverage | Blank without a linked Learning Item. Otherwise returns fixed text. | Does no child traversal, counting or coverage calculation. |
| Assessments · Percentage | Score divided by positive Total Marks times 100, otherwise blank. Numeric result has zero decimal places of precision. | No check of missing score, question totals, provisional status or evaluator approval. |

**Days Since Last Review**

```text
IF({fldiwR7om0LT02qVf}=BLANK(),BLANK(),DATETIME_DIFF(TODAY(),{fldiwR7om0LT02qVf},'days'))
```

**Forgetting Risk**

```text
IF({fldiwR7om0LT02qVf}=BLANK(),"Unknown",IF(DATETIME_DIFF(TODAY(),{fldiwR7om0LT02qVf},'days')>=30,"High",IF(DATETIME_DIFF(TODAY(),{fldiwR7om0LT02qVf},'days')>=14,"Medium","Low")))
```

**Child Coverage**

```text
IF({fldbphlmpzmRQpd2R}=BLANK(),BLANK(),"Derived from linked child Learning Items")
```

**Percentage**

```text
IF({fldo4xteGbZM2y0tR}>0, {fldCl07xtDVzKoONU}/{fldo4xteGbZM2y0tR}*100, BLANK())
```

## Table index

**Bold** indicates the primary field in each table. Link details give the destination and reciprocal field. Select lists reflect schema options. A dash means no additional detail is listed.

| Table | Fields | Ownership path |
| --- | ---: | --- |
| [Domains](#domains) | 7 | Reference via authorized learning context |
| [Learning Skills](#learning-skills) | 11 | Reference via authorized learning context |
| [Students](#students) | 21 | Identity root |
| [Goals](#goals) | 10 | Direct Student link |
| [Programs](#programs) | 14 | Direct Student link |
| [Learning Items](#learning-items) | 26 | Via approved Programs |
| [Sources](#sources) | 14 | Reference via authorized learning context |
| [Student Learning States](#student-learning-states) | 35 | Direct Student link |
| [Student Skill States](#student-skill-states) | 9 | Direct Student link |
| [Assessments](#assessments) | 16 | Direct Student link |
| [Questions](#questions) | 13 | Via Assessment |
| [Evidence](#evidence) | 15 | Direct Student link |
| [Mistakes](#mistakes) | 14 | Direct Student link |
| [Observations](#observations) | 11 | Direct Student link |
| [Revisions](#revisions) | 18 | Direct Student link |
| [Teaching Sessions](#teaching-sessions) | 11 | Direct Student link |
| [Curriculum Coverage](#curriculum-coverage) | 20 | Direct Student link |
| [Source Processing Jobs](#source-processing-jobs) | 24 | Direct Student link |
| [Learning Notes](#learning-notes) | 24 | Direct Student link |
| [Plugin Registry](#plugin-registry) | 10 | Configuration only |

## Domains

`tblAGt94PYF2nN5gR` · [Index](#table-index)

View · Grid view · `grid` · `viwLKvaBias34Ck7X`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Domain ID** | singleLineText | `fldAyQHJiY0hwhuk2` | — |
| Name | singleLineText | `fldUCaEuxZSqmcjso` | — |
| Description | multilineText | `fldC7YlFlDgJWnI7o` | — |
| Status | singleSelect | `fldrD74OFO2mT7FtK` | Active · Inactive · Archived |
| Parent Domain | multipleRecordLinks | `fldnMWg94JqFIhVcq` | [Domains](#domains) → Child Domains (`fldVrEkvRF8UTEAKX`) |
| Child Domains | multipleRecordLinks | `fldVrEkvRF8UTEAKX` | [Domains](#domains) → Parent Domain (`fldnMWg94JqFIhVcq`) |
| Learning Items | multipleRecordLinks | `fldWBlNlYu8V2sbxE` | [Learning Items](#learning-items) → Domain (`fld1ht8lMoHea9aYQ`) |

## Learning Skills

`tblySvEXZDrco1AfS` · [Index](#table-index)

View · Grid view · `grid` · `viwW0SU1zdRybUhNw`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Skill ID** | singleLineText | `fldm7sDC6gxWXHRN3` | — |
| Name | singleLineText | `fld7okFtwkeiXDgTM` | — |
| Category | singleSelect | `fldnK577obWo6Epri` | Knowledge · Communication · Learning · Language · Reasoning · Study |
| Description | multilineText | `fldlB37q0wInf47TU` | — |
| Level Definition | multilineText | `fldQKVuFCPRuYOw9p` | — |
| Learning Items | multipleRecordLinks | `flduhFrcBcsuDUIqy` | [Learning Items](#learning-items) → Skills (`fldqazYJNBCQ7BYYv`) |
| Student Skill States | multipleRecordLinks | `fldnjc1ffMYLgtuLA` | [Student Skill States](#student-skill-states) → Skill (`fld2CT3M3OpDa1g5B`) |
| Questions | multipleRecordLinks | `fldvL9bP0a88Wc5Cr` | [Questions](#questions) → Skills (`fld7qtXn4ScMRNpTF`) |
| Evidence | multipleRecordLinks | `fldUaxtWa1TrgKoAz` | [Evidence](#evidence) → Skill (`fldhF8P6OWpt8Y4Dm`) |
| Mistakes | multipleRecordLinks | `fldKOvpVlX91RKdJk` | [Mistakes](#mistakes) → Skill (`fldRAIlAMLvqkFYtR`) |
| Observations | multipleRecordLinks | `fldDfYEQBl1i7gtpI` | [Observations](#observations) → Skill (`fldeWBBZipQE5Xy9G`) |

## Students

`tblgMaXB11eiJL2NC` · [Index](#table-index)

View · Grid view · `grid` · `viw6DDNSflQOFxExE`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Student ID** | singleLineText | `fld0PY6obBsDQdTKL` | — |
| Name | singleLineText | `fldqqIH3V8WbDadJf` | — |
| Status | singleSelect | `fldTR2CQdkDVO4Nbm` | Active · Paused · Completed · Archived |
| Grade | singleLineText | `fldvAgwrp6DZTob7o` | — |
| Board | singleSelect | `flde5VLKM5Ujryrwq` | BSEB · CBSE · Other |
| School | singleLineText | `fldwvZHf7kSxZ0VwK` | — |
| Medium | singleSelect | `fldlaNrX3PpjSJg8f` | Hindi · English · Bilingual · Other |
| Notes | multilineText | `fldxgzQ9pTryWQGNt` | — |
| Goals | multipleRecordLinks | `fldkdkmTeaW1afFBr` | [Goals](#goals) → Student (`fldAVFJDfg9KWEhxN`) |
| Programs | multipleRecordLinks | `fldp7Me4taUhCTZa5` | [Programs](#programs) → Student (`fldbIMuE8sIUxRAMe`) |
| Student Learning States | multipleRecordLinks | `fldo6ZKr8lFuG9UkQ` | [Student Learning States](#student-learning-states) → Student (`fld2K2r8MacFgW6Oi`) |
| Student Skill States | multipleRecordLinks | `fldx2WAY4BwChUwbN` | [Student Skill States](#student-skill-states) → Student (`fld7sLmySv4QkruZJ`) |
| Assessments | multipleRecordLinks | `fldOQOEiXKiXbZWdr` | [Assessments](#assessments) → Student (`fldQzhUYtitqHeFoB`) |
| Evidence | multipleRecordLinks | `fldzmvjjJtu0Nst9k` | [Evidence](#evidence) → Student (`fldgXEtH7TCn5KZMz`) |
| Mistakes | multipleRecordLinks | `fldwnnLs6PztXU3La` | [Mistakes](#mistakes) → Student (`fldOZdXNLJFz41fny`) |
| Observations | multipleRecordLinks | `fldZfyAxNv9wSdaJA` | [Observations](#observations) → Student (`fldhGXGVQb83ai8pv`) |
| Revisions | multipleRecordLinks | `fld8oMrC7loP6DyPg` | [Revisions](#revisions) → Student (`fldblONc0FDNEHFFv`) |
| Teaching Sessions | multipleRecordLinks | `fldPJuh3CS4ZnmYpG` | [Teaching Sessions](#teaching-sessions) → Student (`fldEgreTfuboWAHXA`) |
| Curriculum Coverage | multipleRecordLinks | `fldtiroZNzS2LGfNL` | [Curriculum Coverage](#curriculum-coverage) → Student (`fldzSMbf9nooAh3TW`) |
| Source Processing Jobs | multipleRecordLinks | `fldSPXZbmCA4TjxMa` | [Source Processing Jobs](#source-processing-jobs) → Student (`fldh7ahCLelqKXpVc`) |
| Learning Notes | multipleRecordLinks | `fldpIpTM3PX7htrLz` | [Learning Notes](#learning-notes) → Student (`fldtmnzcpHOCTmaGV`) |

## Goals

`tbl5JGP2PTP2bOgTn` · [Index](#table-index)

View · Grid view · `grid` · `viwJ3ZTHqNfN1Eqb6`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Goal ID** | singleLineText | `fld90TSKE2UqS2N13` | — |
| Goal Name | singleLineText | `flduBd3yoXA3d7wBo` | — |
| Description | multilineText | `fldHJSjDqwU5mzkxr` | — |
| Target | singleLineText | `fldztzhneZ5i1LPLQ` | — |
| Priority | singleSelect | `fldOTTzvJDba478t6` | Critical · High · Medium · Low |
| Status | singleSelect | `fldDuNNYG9tVvd8s2` | Active · Paused · Completed · Archived · In progress |
| Start Date | date | `fldkXPhZkq4EkCgjH` | — |
| Target Date | date | `fldrBMRhTN77HU7ew` | — |
| Student | multipleRecordLinks | `fldAVFJDfg9KWEhxN` | [Students](#students) → Goals (`fldkdkmTeaW1afFBr`) |
| Programs | multipleRecordLinks | `fld5VIgCDbByGPeDH` | [Programs](#programs) → Goal (`fldmfEIPEhOX0OzDU`) |

## Programs

`tblC37jczfwqaAWhf` · [Index](#table-index)

View · Grid view · `grid` · `viwIVuOszwNTJobn1`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Program ID** | singleLineText | `fldUIwx4OCc8XnHOZ` | — |
| Name | singleLineText | `fldIjZmnH8JDf0YZp` | — |
| Program Type | singleSelect | `fldKmvRfD4VQOfDI5` | School · Development · Competitive Foundation · Competitive Exam · Skill Development · Exploration · Personal Learning |
| Status | singleSelect | `fld5uRZDvApwsHzoV` | Planned · Active · Paused · Completed · Archived |
| Start Date | date | `fldkxmZgRyuYXxFLb` | — |
| Target Date | date | `fldOl9vEJGWGsZN9s` | — |
| Description | multilineText | `fldCx8JVneN6YmFQQ` | — |
| Student | multipleRecordLinks | `fldbIMuE8sIUxRAMe` | [Students](#students) → Programs (`fldp7Me4taUhCTZa5`) |
| Goal | multipleRecordLinks | `fldmfEIPEhOX0OzDU` | [Goals](#goals) → Programs (`fld5VIgCDbByGPeDH`) |
| Learning Items | multipleRecordLinks | `fldFrIgIqFWPbzSeo` | [Learning Items](#learning-items) → Programs (`fldBdC277mhzJt35J`) |
| Assessments | multipleRecordLinks | `fldH2FBZBqqQnGwUR` | [Assessments](#assessments) → Program (`fldx76hDhMvzncBcZ`) |
| Curriculum Coverage | multipleRecordLinks | `fldny1VjuiJ2vse8F` | [Curriculum Coverage](#curriculum-coverage) → Program (`fldtHwQ8NTGc5gD48`) |
| Source Processing Jobs | multipleRecordLinks | `fldjAfxPwhstfdd93` | [Source Processing Jobs](#source-processing-jobs) → Program (`fldhk3urpOaEer5Yt`) |
| Learning Notes | multipleRecordLinks | `fld23U1UWpnAvv7iB` | [Learning Notes](#learning-notes) → Program (`fldpBeT0tHHFIhhbp`) |

## Learning Items

`tblNuFiXiKBFaToXy` · [Index](#table-index)

View · Grid view · `grid` · `viwKhqBdnEKrMu6gh`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Learning Item ID** | singleLineText | `fldSzccEZj2VhoF1L` | — |
| Name | singleLineText | `fld4RsottC5THsuyr` | — |
| Description | multilineText | `fldCaXRsqEeGmUm3o` | — |
| Difficulty | singleSelect | `fldpkUnDkHfszJYZq` | Beginner · Easy · Medium · Hard · Advanced |
| Status | singleSelect | `fldrIYhgq8I3gRd8i` | Draft · Active · Deprecated · Archived |
| Estimated Time | number | `flddlSJ0bY6IUa6iV` | 0 decimal places |
| Learning Objective | multilineText | `fldQnsZ6Qh4FTEvRn` | — |
| Programs | multipleRecordLinks | `fldBdC277mhzJt35J` | [Programs](#programs) → Learning Items (`fldFrIgIqFWPbzSeo`) |
| Domain | multipleRecordLinks | `fld1ht8lMoHea9aYQ` | [Domains](#domains) → Learning Items (`fldWBlNlYu8V2sbxE`) |
| Parent Learning Item | multipleRecordLinks | `fldjlLJesNbhsX0bU` | [Learning Items](#learning-items) → Child Learning Items (`fld6swwZH72bHEitU`) |
| Child Learning Items | multipleRecordLinks | `fld6swwZH72bHEitU` | [Learning Items](#learning-items) → Parent Learning Item (`fldjlLJesNbhsX0bU`) |
| Prerequisites | multipleRecordLinks | `fldWO9KjR71dJtxvb` | [Learning Items](#learning-items) → Dependent Learning Items (`fldpFWuog7qOSy2f6`) |
| Dependent Learning Items | multipleRecordLinks | `fldpFWuog7qOSy2f6` | [Learning Items](#learning-items) → Prerequisites (`fldWO9KjR71dJtxvb`) |
| Skills | multipleRecordLinks | `fldqazYJNBCQ7BYYv` | [Learning Skills](#learning-skills) → Learning Items (`flduhFrcBcsuDUIqy`) |
| Sources | multipleRecordLinks | `fldBtEHyIOD61CL2f` | [Sources](#sources) → Learning Items (`fldJPZffw5ya42MdN`) |
| Student Learning States | multipleRecordLinks | `fldDTr8DcaCjrdPGZ` | [Student Learning States](#student-learning-states) → Learning Item (`fldbphlmpzmRQpd2R`) |
| Assessments | multipleRecordLinks | `fld4iBqMNdHDmmMG6` | [Assessments](#assessments) → Learning Items (`fldmU1URv1EHRoXuz`) |
| Questions | multipleRecordLinks | `fldKo1QWLUvyEC1gk` | [Questions](#questions) → Learning Items (`fldvYTtT2oNVr3Cnp`) |
| Evidence | multipleRecordLinks | `fldk1hdCG7tw4m6lL` | [Evidence](#evidence) → Learning Item (`fldLnKtHT9GjZLhnZ`) |
| Mistakes | multipleRecordLinks | `fldwlvYX15Cb6AeAQ` | [Mistakes](#mistakes) → Learning Item (`fldRWasnBg3A5tDIz`) |
| Observations | multipleRecordLinks | `fldGu5EnWmmllS42u` | [Observations](#observations) → Learning Item (`fldLuCTVwwQUE7DGv`) |
| Revisions | multipleRecordLinks | `fldCVBFa4I1f9NpcW` | [Revisions](#revisions) → Learning Item (`fldjdZp99r4ZyRFYO`) |
| Teaching Sessions | multipleRecordLinks | `fldXGSlQZyswwHu1x` | [Teaching Sessions](#teaching-sessions) → Learning Items (`fldBD8AIV3zrO6qa1`) |
| Mastery Weight | number | `fldUeztdvOmPlfMiT` | 2 decimal places |
| Curriculum Coverage | multipleRecordLinks | `fldpOc8HzouYYTMn3` | [Curriculum Coverage](#curriculum-coverage) → Mapped Learning Items (`fldx6SY2cLuNdF00T`) |
| Learning Notes | multipleRecordLinks | `fldyXTelT0JmV68BJ` | [Learning Notes](#learning-notes) → Learning Items (`fldOY844rDWrag8lS`) |

## Sources

`tblTHnvwBZTwWSPYr` · [Index](#table-index)

View · Grid view · `grid` · `viwxYLt8gtILtMfV2`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Source ID** | singleLineText | `fldFC6jpfvyVBTH1H` | — |
| Name | singleLineText | `fldy6nIpCczpyo776` | — |
| Type | singleSelect | `fldT4O7V4nJ8ytOBZ` | Textbook · PDF · Handwritten Notes · Teacher Notes · Video · Article · Reference Book · GPT Generated · Claude Generated · Real World · Other |
| URL | url | `fldKY3xhh7GyNfZtc` | — |
| File | multipleAttachments | `fldcNK4xoLH9uiMga` | — |
| Author | singleLineText | `fldO273a5O74oVX5Q` | — |
| Publisher | singleLineText | `fldHszTbV9SPWPDCw` | — |
| Description | multilineText | `fldy3jHp986djRwce` | — |
| Reliability | singleSelect | `fldQsroHFGbbBFpwn` | High · Medium · Low · Unknown |
| Learning Items | multipleRecordLinks | `fldJPZffw5ya42MdN` | [Learning Items](#learning-items) → Sources (`fldBtEHyIOD61CL2f`) |
| Curriculum Coverage | multipleRecordLinks | `fldiCJ5GdLiAYqmGu` | [Curriculum Coverage](#curriculum-coverage) → Textbook Source (`flda8H2JjFIdXlRJ9`) |
| Source Processing Jobs | multipleRecordLinks | `fldRtEtG6SZSf8bKN` | [Source Processing Jobs](#source-processing-jobs) → Candidate Sources (`fldGwRC6Anjo41Huc`) |
| Source Processing Jobs | multipleRecordLinks | `fldlSwhEcDX305ldL` | [Source Processing Jobs](#source-processing-jobs) → Verified Source (`fldVsNa50Ajsz0YaF`) |
| Learning Notes | multipleRecordLinks | `fldqb2hSI4zz8urXy` | [Learning Notes](#learning-notes) → Sources Used (`fldF8UD0Ll2HNDjNY`) |

## Student Learning States

`tblwocgGzz2Jdfo68` · [Index](#table-index)

View · Grid view · `grid` · `viwTWIB4ppJNkas84`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **State ID** | singleLineText | `fldnoR9c1RoOnoW7e` | — |
| Status | singleSelect | `fldPl1XqKrTwaaNDU` | Not Started · Learning · Practicing · Developing · Mastered · Needs Revision |
| Mastery | number | `fld8cok2nLsKU63sd` | 0 decimal places |
| Confidence | number | `fld8S5dnLgucglSZb` | 0 decimal places |
| Recall | number | `fldteaJZTYmZ2NAE4` | 0 decimal places |
| Understanding | number | `fldBM4e5W7FICjMZf` | 0 decimal places |
| Application | number | `fldinMxMVQdjyGTDA` | 0 decimal places |
| Explanation | number | `fldNoh9sudqrowamG` | 0 decimal places |
| Last Learned | date | `fldNEYA8Lb3IN5rUP` | — |
| Last Practiced | date | `fldWdTZK1MbxvrzmG` | — |
| Last Tested | date | `fldiwR7om0LT02qVf` | — |
| Last Revised | date | `fldtRIKq7yfZ7CH0p` | — |
| Next Revision | date | `fldsVMNCMGsa5aP3Q` | — |
| Revision Priority | singleSelect | `fld9uge1LD2QVMIsX` | Critical · High · Medium · Low · None |
| Student | multipleRecordLinks | `fld2K2r8MacFgW6Oi` | [Students](#students) → Student Learning States (`fldo6ZKr8lFuG9UkQ`) |
| Learning Item | multipleRecordLinks | `fldbphlmpzmRQpd2R` | [Learning Items](#learning-items) → Student Learning States (`fldDTr8DcaCjrdPGZ`) |
| Evidence | multipleRecordLinks | `fldQ4VmfngXRki2AJ` | [Evidence](#evidence) → Student Learning States (`fldJjFW9FStrGw53V`) |
| Mistakes | multipleRecordLinks | `fldFFv8WrjYPtLyjE` | [Mistakes](#mistakes) → Student Learning States (`fldSG4f2vsReQP93F`) |
| Mistake Count | count | `fldBwXExCuU3eiafN` | Counts Mistakes |
| Evidence Count | count | `fldVpwyIckpIjpUpP` | Counts Evidence |
| Days Since Last Review | formula | `fldcDtLhet7Kvw9Ku` | Uses Last Tested → number |
| Forgetting Risk | formula | `fldCJBTVSKm7Ahm7A` | Uses Last Tested → singleLineText |
| Child Coverage | formula | `fldL2RZ6pGIguUJOk` | Uses Learning Item → singleLineText |
| Mastery Basis | multilineText | `fld709r10fF4783sY` | — |
| Evidence Confidence | number | `fld0H44Vxp5JKjHtl` | 0 decimal places |
| Evidence Conflict | singleSelect | `fldKmCiY8pJwGNXGv` | None · Low · High · Unresolved |
| Evidence Decision Basis | multilineText | `fldTZjOm1nsXMTVW8` | — |
| Mastery Gate | singleSelect | `fld3RmftIEenIylvZ` | Blocked · Eligible · Promoted |
| Mastery Gate Basis | multilineText | `fldMJgY2BMitNJZky` | — |
| Regression Status | singleSelect | `fldDknqJZtZqZEdhq` | Stable · Watch · Regressed |
| Regression Basis | multilineText | `fldBpSgdmBEsXBbsz` | — |
| Mastery Stability | singleSelect | `fldGDdLWtF0TPivJp` | Newly Promoted · Stabilizing · Stable |
| Learning Trajectory | singleSelect | `fld9iV0P76dm1eJpd` | Improving · Stable · Declining · Recovering |
| Confidence Calibration Status | singleSelect | `fldUIX2oLXE7csyfb` | Unknown · Calibrated · Overconfident · Underconfident · Mixed |
| Adaptation Decision | singleSelect | `fldojpKAWxibhGMnJ` | Advance · Maintain · Intervene · Recover · Diagnose · Build Confidence · Monitor |

## Student Skill States

`tbllNZ5YVap99nfxg` · [Index](#table-index)

View · Grid view · `grid` · `viwzzsSj3SCOgOyMa`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **State ID** | singleLineText | `fldNrJfvWsMsdLBEV` | — |
| Level | number | `fld4BHpNJtsFlkl2s` | 0 decimal places |
| Confidence | number | `fld1O8mI4BzmtNBO6` | 0 decimal places |
| Last Assessed | date | `fldknTxNqYgoTpoUu` | — |
| Trend | singleSelect | `fldSZAEJtwwJh4ITk` | Improving · Stable · Declining · Unknown |
| Evidence Summary | multilineText | `fldVHLqkSiLdZ7dRQ` | — |
| Intervention Strategy | multilineText | `fldSEdik3WbbAx7OO` | — |
| Student | multipleRecordLinks | `fld7sLmySv4QkruZJ` | [Students](#students) → Student Skill States (`fldx2WAY4BwChUwbN`) |
| Skill | multipleRecordLinks | `fld2CT3M3OpDa1g5B` | [Learning Skills](#learning-skills) → Student Skill States (`fldnjc1ffMYLgtuLA`) |

## Assessments

`tblQgH0gMKXAlzbyH` · [Index](#table-index)

View · Grid view · `grid` · `viw4zwePrsBhTbpor`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Assessment ID** | singleLineText | `fldPnNB2bNgt4zLut` | — |
| Assessment Type | singleSelect | `fld6KRWawnse33Sql` | Diagnostic Test · Concept Test · Recall Test · Oral Test · Formal Test · Revision Test |
| Date | date | `fld9TCggzakDNyN0F` | — |
| Total Marks | number | `fldo4xteGbZM2y0tR` | 0 decimal places |
| Score | number | `fldCl07xtDVzKoONU` | 0 decimal places |
| Duration | number | `fldMiOSXXVSCVRrQo` | 0 decimal places |
| Status | singleSelect | `fld71Fr3ePqH0aAn3` | Planned · Assigned · Completed · Reviewed · Archived |
| Notes | multilineText | `fldeH219qS7cXcwY1` | — |
| Student | multipleRecordLinks | `fldQzhUYtitqHeFoB` | [Students](#students) → Assessments (`fldOQOEiXKiXbZWdr`) |
| Program | multipleRecordLinks | `fldx76hDhMvzncBcZ` | [Programs](#programs) → Assessments (`fldH2FBZBqqQnGwUR`) |
| Learning Items | multipleRecordLinks | `fldmU1URv1EHRoXuz` | [Learning Items](#learning-items) → Assessments (`fld4iBqMNdHDmmMG6`) |
| Questions | multipleRecordLinks | `fldRIvIS8RRYdzS1I` | [Questions](#questions) → Assessment (`fldE3ZXxkOLGXnbED`) |
| Evidence | multipleRecordLinks | `fldGCoEZFuYEGS6nK` | [Evidence](#evidence) → Assessment (`fldVFSHuvqpTbL4kA`) |
| Mistakes | multipleRecordLinks | `fldb5h5IJczyZXzuV` | [Mistakes](#mistakes) → Assessment (`fld1AVZ9yxIIfKGFX`) |
| Teaching Sessions | multipleRecordLinks | `fld1r6daJ9gJ0TzCN` | [Teaching Sessions](#teaching-sessions) → Assessment (`fldzroh2bj1MPkXeT`) |
| Percentage | formula | `fldml4JdfVClr1hrv` | Uses Total Marks, Score → number |

## Questions

`tblLeTVTx4oD4xM9n` · [Index](#table-index)

View · Grid view · `grid` · `viwe8kLTGbvBuUVgF`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Question ID** | singleLineText | `fld5dfe8fTCt9F0Z9` | — |
| Question Text | multilineText | `fldd4j4UdLirC2hXC` | — |
| Question Type | singleSelect | `fld5i7CDSqfBjWikG` | MCQ · Fill in the Blank · True/False · Matching · Very Short · Short · Long · Numerical · Graph · Oral |
| Difficulty | singleSelect | `fldhZX92FoULaYRuW` | Beginner · Easy · Medium · Hard · Advanced |
| Expected Answer | multilineText | `flde0pGGkZZsVRREd` | — |
| Marks | number | `fldppGVYyzV3TEL3H` | 0 decimal places |
| Student Result | singleSelect | `fld565kSyFpWrigbf` | Correct · Partially Correct · Incorrect · Skipped · Not Attempted |
| Marks Obtained | number | `fldmAPFr6ebtTxABg` | 0 decimal places |
| Assessment | multipleRecordLinks | `fldE3ZXxkOLGXnbED` | [Assessments](#assessments) → Questions (`fldRIvIS8RRYdzS1I`) |
| Learning Items | multipleRecordLinks | `fldvYTtT2oNVr3Cnp` | [Learning Items](#learning-items) → Questions (`fldKo1QWLUvyEC1gk`) |
| Skills | multipleRecordLinks | `fld7qtXn4ScMRNpTF` | [Learning Skills](#learning-skills) → Questions (`fldvL9bP0a88Wc5Cr`) |
| Evidence | multipleRecordLinks | `fld7cQfWSQwPXPbNG` | [Evidence](#evidence) → Question (`fldQSG0MuvdpJS3hs`) |
| Mistakes | multipleRecordLinks | `fldU3Fm9uCQt9xKM1` | [Mistakes](#mistakes) → Question (`fld5y6k6KgelHHHqV`) |

## Evidence

`tbluiD7ukwvRZoFMb` · [Index](#table-index)

View · Grid view · `grid` · `viw2e2PcxlXZxFg4v`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Evidence ID** | singleLineText | `fldBklBvw7yiqtZ1t` | — |
| Evidence Type | singleSelect | `fldUoYCn1kEaFFXNz` | Correct Answer · Correct Definition · Correct Explanation · Correct Diagram · Successful Application · Independent Solution · Oral Explanation · Delayed Recall · Real-world Application |
| Result | singleSelect | `fldTHjdGqTJgyuEfd` | Strong · Correct · Partial · Weak · Failed |
| Evidence Detail | multilineText | `fldk5PCgJDM08dP3x` | — |
| Date | date | `fld6Dw8miydwCjNhP` | — |
| Source/Origin | singleSelect | `fldeveIoFdS0feMO5` | Teacher · Parent · Student · Assessment · AI Suggestion · Other |
| Student | multipleRecordLinks | `fldgXEtH7TCn5KZMz` | [Students](#students) → Evidence (`fldzmvjjJtu0Nst9k`) |
| Learning Item | multipleRecordLinks | `fldLnKtHT9GjZLhnZ` | [Learning Items](#learning-items) → Evidence (`fldk1hdCG7tw4m6lL`) |
| Assessment | multipleRecordLinks | `fldVFSHuvqpTbL4kA` | [Assessments](#assessments) → Evidence (`fldGCoEZFuYEGS6nK`) |
| Question | multipleRecordLinks | `fldQSG0MuvdpJS3hs` | [Questions](#questions) → Evidence (`fld7cQfWSQwPXPbNG`) |
| Skill | multipleRecordLinks | `fldhF8P6OWpt8Y4Dm` | [Learning Skills](#learning-skills) → Evidence (`fldUaxtWa1TrgKoAz`) |
| Student Learning States | multipleRecordLinks | `fldJjFW9FStrGw53V` | [Student Learning States](#student-learning-states) → Evidence (`fldQ4VmfngXRki2AJ`) |
| Independence Level | singleSelect | `fldcL4KP2ZQ7qKvCA` | Guided · Prompted · Independent · Repeated Independent |
| Evidence Quality | singleSelect | `fldEpjusodVh9bsoX` | Low · Moderate · High · Very High |
| Confidence Calibration | singleSelect | `fldcgSDmHvFauG8ED` | Not Captured · Calibrated · Overconfident · Underconfident |

## Mistakes

`tbl3Gi2muYMEEoqwC` · [Index](#table-index)

View · Grid view · `grid` · `viweFQdWEeWbSnTYW`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Mistake ID** | singleLineText | `fldYXl6QO7QXXCCNC` | — |
| Date | date | `fldIgHEw6g2cfoeLE` | — |
| Description | multilineText | `fldmgdVzJRbO6uKTm` | — |
| Cause | singleSelect | `fldD8KSf6Wu1GXBH3` | Concept Gap · Recall Failure · Calculation Error · Misread Question · Careless Mistake · Language Difficulty · Application Difficulty · Explanation Difficulty · Confidence/Hesitation |
| Correction | multilineText | `fldNuviZDEc2vUyae` | — |
| Severity | singleSelect | `fldHPc7WYVFu1bxtK` | Low · Medium · High · Critical |
| Status | singleSelect | `fldiTECzr4nC5oRPt` | Open · Corrected · Monitoring · Resolved |
| Revision Required | checkbox | `fldpQjzXHYfw4vTM0` | — |
| Student | multipleRecordLinks | `fldOZdXNLJFz41fny` | [Students](#students) → Mistakes (`fldwnnLs6PztXU3La`) |
| Learning Item | multipleRecordLinks | `fldRWasnBg3A5tDIz` | [Learning Items](#learning-items) → Mistakes (`fldwlvYX15Cb6AeAQ`) |
| Skill | multipleRecordLinks | `fldRAIlAMLvqkFYtR` | [Learning Skills](#learning-skills) → Mistakes (`fldKOvpVlX91RKdJk`) |
| Assessment | multipleRecordLinks | `fld1AVZ9yxIIfKGFX` | [Assessments](#assessments) → Mistakes (`fldb5h5IJczyZXzuV`) |
| Question | multipleRecordLinks | `fld5y6k6KgelHHHqV` | [Questions](#questions) → Mistakes (`fldU3Fm9uCQt9xKM1`) |
| Student Learning States | multipleRecordLinks | `fldSG4f2vsReQP93F` | [Student Learning States](#student-learning-states) → Mistakes (`fldFFv8WrjYPtLyjE`) |

## Observations

`tblGIZtfIir9zhXap` · [Index](#table-index)

View · Grid view · `grid` · `viwtgQhGKJIVvzE0A`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Observation ID** | singleLineText | `fldjiKqjdEscb0Vk2` | — |
| Date | date | `fld9fiGrwLedU5QHR` | — |
| Observation | multilineText | `fldtsfTpDJg9NZUBc` | — |
| Severity | singleSelect | `fldnvMsCWy5FFimnK` | Low · Medium · High · Critical |
| Source | singleSelect | `fld1UYAs3GUuEtU2o` | Teacher · Parent · Student · AI Suggestion · Other |
| Recommended Action | multilineText | `fldsEAYohLQNMEDZP` | — |
| Resolved | checkbox | `flduPmRixluIkFz8C` | — |
| Student | multipleRecordLinks | `fldhGXGVQb83ai8pv` | [Students](#students) → Observations (`fldZfyAxNv9wSdaJA`) |
| Learning Item | multipleRecordLinks | `fldLuCTVwwQUE7DGv` | [Learning Items](#learning-items) → Observations (`fldGu5EnWmmllS42u`) |
| Skill | multipleRecordLinks | `fldeWBBZipQE5Xy9G` | [Learning Skills](#learning-skills) → Observations (`fldDfYEQBl1i7gtpI`) |
| Teaching Sessions | multipleRecordLinks | `fld1THZru0Ct823Jo` | [Teaching Sessions](#teaching-sessions) → Observations (`fld2w6rVKIlsYbyTC`) |

## Revisions

`tblbPBaa5ndauiUa6` · [Index](#table-index)

View · Grid view · `grid` · `viwZesXc0wp0UVt0M`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Revision ID** | singleLineText | `fldLwZ92B3LlgNIx9` | — |
| Priority | singleSelect | `fldtnyjolJld3QmwR` | Critical · High · Medium · Low |
| Due Date | date | `fldkSsi68jdwhlm15` | — |
| Reason | multilineText | `fldDy7KowER7n23m1` | — |
| Revision Type | singleSelect | `fldJMCbhSnJFABj3M` | Recall · Re-read · Practice · Oral Explanation · Concept Test · Application |
| Recommended Activity | multilineText | `fldIVMamwIJhK7NPZ` | — |
| Status | singleSelect | `fld8hBPq0gept8LDR` | Planned · Due · In Progress · Completed · Skipped |
| Result | multilineText | `fldzbMN7SYNJLMoAf` | — |
| Student | multipleRecordLinks | `fldblONc0FDNEHFFv` | [Students](#students) → Revisions (`fld8oMrC7loP6DyPg`) |
| Learning Item | multipleRecordLinks | `fldjdZp99r4ZyRFYO` | [Learning Items](#learning-items) → Revisions (`fldCVBFa4I1f9NpcW`) |
| Recommended Interval (Days) | number | `fldC4ffEIC4sjdRl8` | 0 decimal places |
| Scheduling Basis | multilineText | `fldNFfmPGMbsLlG3r` | — |
| Revision Intensity | singleSelect | `fld0bEM1lBl1OoqZC` | Light · Standard · Intensive · Recovery |
| Escalation Reason | multilineText | `fldwk7BunLsYMxCHj` | — |
| Previous Revision | multipleRecordLinks | `fldnMT5fLv2BC1mDB` | [Revisions](#revisions) → From field: Previous Revision (`fldebQUA9zfHS47bY`) |
| From field: Previous Revision | multipleRecordLinks | `fldebQUA9zfHS47bY` | [Revisions](#revisions) → Previous Revision (`fldnMT5fLv2BC1mDB`) |
| Trajectory Action | singleSelect | `fldeSNj3IVcDpBy09` | Accelerate · Maintain · Intervene · Support Recovery |
| Confidence Action | singleSelect | `fldAkCpz2WodqtmWq` | Build Confidence · Challenge Assumption · Normal Progression · Monitor |

## Teaching Sessions

`tblrZE8YI2bHt2IBO` · [Index](#table-index)

View · Grid view · `grid` · `viwffhws9tZl48nI2`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Session ID** | singleLineText | `fldpdnO8BCzHuqK6D` | — |
| Date | dateTime | `fldyfCNUe9rUvST10` | — |
| Duration | number | `fldNGsV6LCzIkT6PT` | 0 decimal places |
| What Was Taught | multilineText | `fldh2ciTFSJXOGwVI` | — |
| What Was Understood | multilineText | `fldSS0Zk91QNsmeQ2` | — |
| Homework Notes | multilineText | `fldekppL0Eb1Bod3n` | — |
| Next Action | multilineText | `fldjhmheFgOXMKuvA` | — |
| Student | multipleRecordLinks | `fldEgreTfuboWAHXA` | [Students](#students) → Teaching Sessions (`fldPJuh3CS4ZnmYpG`) |
| Learning Items | multipleRecordLinks | `fldBD8AIV3zrO6qa1` | [Learning Items](#learning-items) → Teaching Sessions (`fldXGSlQZyswwHu1x`) |
| Observations | multipleRecordLinks | `fld2w6rVKIlsYbyTC` | [Observations](#observations) → Teaching Sessions (`fld1THZru0Ct823Jo`) |
| Assessment | multipleRecordLinks | `fldzroh2bj1MPkXeT` | [Assessments](#assessments) → Teaching Sessions (`fld1r6daJ9gJ0TzCN`) |

## Curriculum Coverage

`tblP4AoH3KoZypPpz` · [Index](#table-index)

View · Grid view · `grid` · `viwdz9Z1oAyUDaIBV`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Coverage ID** | singleLineText | `fldYvd9nMZFzqg84R` | — |
| Student | multipleRecordLinks | `fldzSMbf9nooAh3TW` | [Students](#students) → Curriculum Coverage (`fldtiroZNzS2LGfNL`) |
| Program | multipleRecordLinks | `fldtHwQ8NTGc5gD48` | [Programs](#programs) → Curriculum Coverage (`fldny1VjuiJ2vse8F`) |
| Board | singleLineText | `fldsX0GBpmZfEYCFL` | — |
| Grade | singleLineText | `fldRdkWTqK2lurMeV` | — |
| Academic Year | singleLineText | `fldEqvbOh0C3M1mA1` | — |
| Subject | singleLineText | `fldxyKOeJW3dq9LvI` | — |
| Official Syllabus Reference | url | `fldKTzXhyx5iHkmuU` | — |
| Official Syllabus Topics | multilineText | `fldKg92IsTesPJWSX` | — |
| Textbook Source | multipleRecordLinks | `flda8H2JjFIdXlRJ9` | [Sources](#sources) → Curriculum Coverage (`fldiCJ5GdLiAYqmGu`) |
| Textbook Chapter / Edition | singleLineText | `fldBxr8VvjPtL3Q2m` | — |
| Textbook Page Range | singleLineText | `fldSmb6PgHOdzZcaH` | — |
| Mapped Learning Items | multipleRecordLinks | `fldx6SY2cLuNdF00T` | [Learning Items](#learning-items) → Curriculum Coverage (`fldpOc8HzouYYTMn3`) |
| Coverage Status | singleSelect | `fldpgHCMGb6Ehxipz` | Not Started · Source Located · Extracted · Mapped · Verified · Gap Found · Discrepancy · Blocked - Source Needed |
| Coverage Gaps | multilineText | `fldiqgT3aDiezPvOR` | — |
| Syllabus–Textbook Discrepancies | multilineText | `fldGOPXqqmKmbtVLM` | — |
| Verification Notes | multilineText | `fldiCzcwZ5B8Fijqg` | — |
| Last Verified | date | `fldVTxdBABMR0dc09` | — |
| Source Processing Jobs | multipleRecordLinks | `fldt036AVJ2PlxKrU` | [Source Processing Jobs](#source-processing-jobs) → Curriculum Coverage (`fldGEcG4U04nSlmcu`) |
| Learning Notes | multipleRecordLinks | `fldjVFzHUbuVWcoIy` | [Learning Notes](#learning-notes) → Curriculum Coverage (`fldNCvBIpg7JaHwN4`) |

## Source Processing Jobs

`tblnxoFoyDRcfgBrg` · [Index](#table-index)

View · Grid view · `grid` · `viwLhfsK5gqMxK9fH`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Job ID** | singleLineText | `fldpxUk97SuLdEEGy` | — |
| Student | multipleRecordLinks | `fldh7ahCLelqKXpVc` | [Students](#students) → Source Processing Jobs (`fldSPXZbmCA4TjxMa`) |
| Program | multipleRecordLinks | `fldhk3urpOaEer5Yt` | [Programs](#programs) → Source Processing Jobs (`fldjAfxPwhstfdd93`) |
| Subject | singleLineText | `fldjO63ghpYfXxY5z` | — |
| Chapter / Request | singleLineText | `fldQKhf1EfZ0nd446` | — |
| Requested Task | singleSelect | `fldW6tXfUaeWgktsT` | Notes · Practice Questions · Test · Summary · Revision · Textbook Explanation |
| Job Status | singleSelect | `fldi2bmwzwVQMVgLA` | Requested · Checking Existing Sources · Source Needed · Source Received · Extracting · Indexing · Retrieval Verified · Ready for Generation · Blocked - Source Unreadable · Blocked - Syllabus Missing · Failed · Completed |
| Applicable Syllabus Reference | url | `fld5R0ClL6HNctxVg` | — |
| Syllabus Verification Notes | multilineText | `flddjgnnlQL4bVIfv` | — |
| Candidate Sources | multipleRecordLinks | `fldGwRC6Anjo41Huc` | [Sources](#sources) → Source Processing Jobs (`fldRtEtG6SZSf8bKN`) |
| Verified Source | multipleRecordLinks | `fldVsNa50Ajsz0YaF` | [Sources](#sources) → Source Processing Jobs (`fldlSwhEcDX305ldL`) |
| Chapter Pages | singleLineText | `fldTr57Cz2A0iXg1E` | — |
| Extracted Content Reference | url | `fld1uBvt4zmprmeuy` | — |
| RAG Collection / Namespace | singleLineText | `fldwqjSPqRr7r0pOY` | — |
| Indexed Chunk Count | number | `fldOJNucPF5H1y0Yk` | 0 decimal places |
| Retrieval Validation | singleSelect | `fldyMHBTgDjCErMo9` | Not Run · Passed · Partial Coverage · Failed · Index Unavailable |
| Coverage Gaps | multilineText | `fldKZc3wyS0Ac5Ipf` | — |
| Source Discrepancies | multilineText | `fld84IrYsKPRkEiTu` | — |
| User Follow-up Needed | checkbox | `fldQrB7pabPOxxNtH` | — |
| Next User Action | multilineText | `fldmodA7Zkp6CRJwH` | — |
| Created At | dateTime | `fldyrNuLWjUkO7vdf` | — |
| Completed At | dateTime | `fldJ8lND5FCdm8q7v` | — |
| Learning Notes | multipleRecordLinks | `fldG1ZWv9ehSCN7GC` | [Learning Notes](#learning-notes) → Source Processing Job (`fldUNPvXthgbCtIaj`) |
| Curriculum Coverage | multipleRecordLinks | `fldGEcG4U04nSlmcu` | [Curriculum Coverage](#curriculum-coverage) → Source Processing Jobs (`fldt036AVJ2PlxKrU`) |

## Learning Notes

`tblFh9ZpmhWfKiSWb` · [Index](#table-index)

View · Grid view · `grid` · `viwfaYikp9OfF344l`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Note ID** | singleLineText | `fldBfNUEeGyau5ICG` | — |
| Title | singleLineText | `fldCx1mxPVR0Ajfou` | — |
| Student | multipleRecordLinks | `fldtmnzcpHOCTmaGV` | [Students](#students) → Learning Notes (`fldpIpTM3PX7htrLz`) |
| Program | multipleRecordLinks | `fldpBeT0tHHFIhhbp` | [Programs](#programs) → Learning Notes (`fld23U1UWpnAvv7iB`) |
| Learning Items | multipleRecordLinks | `fldOY844rDWrag8lS` | [Learning Items](#learning-items) → Learning Notes (`fldyXTelT0JmV68BJ`) |
| Source Processing Job | multipleRecordLinks | `fldUNPvXthgbCtIaj` | [Source Processing Jobs](#source-processing-jobs) → Learning Notes (`fldG1ZWv9ehSCN7GC`) |
| Sources Used | multipleRecordLinks | `fldF8UD0Ll2HNDjNY` | [Sources](#sources) → Learning Notes (`fldqb2hSI4zz8urXy`) |
| Artifact Type | singleSelect | `fldFLVXtbISWJrFWu` | Chapter Notes · Short Notes · Diagram / Visual · Practice Set · Test Paper · Answer Key · Revision Sheet · Glossary |
| Version | number | `flddxsUk28P78gnKI` | 0 decimal places |
| Artifact Status | singleSelect | `fldFDddVlE1uwnp3y` | Draft · Source Checked · Coverage Checked · Teacher Review Needed · Approved · Superseded · Blocked |
| Syllabus Reference | url | `fldID6D9KkQ9iFnUu` | — |
| Textbook Edition / Chapter | singleLineText | `fld7vp1pbjuzCdHuP` | — |
| Pages Covered | singleLineText | `fldZVU9DqI6O0btPb` | — |
| Source Coverage Checklist | multilineText | `fldNEHsHhO2IYBNLo` | — |
| Missing / Unverified Concepts | multilineText | `fldWKWHMYacYss9vI` | — |
| Supplementary Material Disclosure | multilineText | `fldzCqFxZfYBtOpAS` | — |
| Content Storage URL | url | `fldSL45yROBttMpk7` | — |
| Content / Extract | multilineText | `fldRQauM6pvEiZ8oN` | — |
| Retrieval Evidence | multilineText | `fldycHnzQ8CobHQYm` | — |
| Quality Review | singleSelect | `fldw7sQ62R5Uo2U1Q` | Not Checked · Passed · Needs Revision · Failed · Draft |
| Quality Review Notes | multilineText | `fldnBZ7XpbdWPxrh2` | — |
| Created At | dateTime | `fldf8ceUya3HnB0e9` | — |
| Supersedes Note ID | singleLineText | `fld4OPt9lXj7DjuD3` | — |
| Curriculum Coverage | multipleRecordLinks | `fldNCvBIpg7JaHwN4` | [Curriculum Coverage](#curriculum-coverage) → Learning Notes (`fldjVFzHUbuVWcoIy`) |

## Plugin Registry

`tbl9RvRCFMuyP3jxt` · [Index](#table-index)

View · Grid view · `grid` · `viwYlgJzrPAs7jFmi`

| Field | Type | Field ID | Link, options or inputs |
| --- | --- | --- | --- |
| **Plugin ID** | singleLineText | `fld3aWbWR2UsraQZT` | — |
| Plugin Name | singleLineText | `fldSgxlpcmjS0wC9Z` | — |
| Category | singleSelect | `fldvmUNBXODsIFAmL` | Core · Curriculum · Content · AI · Retrieval · Assessment · Mastery · Revision · Experience · Integration · Reporting |
| Enabled | checkbox | `fldZnFKsVGk2AJS0b` | — |
| Implementation Status | singleSelect | `fldovf2iyh6uC1tJt` | Active in Airtable · Designed · Scaffold only · Not connected · Planned |
| Provider / Adapter | singleLineText | `fldZwyB0RtV55oUNL` | — |
| Configuration JSON | multilineText | `fldQZ5Ki6dtkNlQw9` | — |
| Dependencies | multilineText | `fldKoKPmcJdqqPpBy` | — |
| Fallback Behavior | multilineText | `fldju9frFJm2cBXlC` | — |
| Notes | multilineText | `fldUNVO11zSfVBBD4` | — |

## Refresh safely

Check the unique authorized Family base using metadata only. With permission to read the schema, request `GET /v0/meta/bases/{familyBaseId}/tables` from Airtable. Stop if the base is ambiguous or the ID differs from the approved target. Never use the legacy server default. Compare primary keys, IDs, labels, types, options, calculated dependencies and inverse links. Review any drift against the [tracker](IMPLEMENTATION_TRACKER.md). Keep credentials, raw metadata, student records and backups out of the checkout. No record reads are needed to refresh this inventory.
