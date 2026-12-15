# Mayank Learning OS

Mayank Learning OS aims to help a Class 9 Bihar Board student decide what to study today, practise it, get feedback and revisit weak topics. A parent should be able to see what was covered, what was evaluated and what still needs help. The project extends an existing Learning OS application.

## Start here

Read the [permanent engineering instructions](../../AGENTS.md) before changing anything. The same text is intended for the Mayank Learning OS ChatGPT Project. Repository instructions and ChatGPT Project settings are maintained separately.

| Question | Authority |
| --- | --- |
| What do we implement, in what order, and how is it accepted? | [Master roadmap](MASTER_ROADMAP.md) |
| What has actually been verified and what is next? | [Implementation tracker](IMPLEMENTATION_TRACKER.md) |
| What did the learner do or demonstrate? | Family Learning OS, Mayank only. Check evidence provenance and evaluation completeness before using any outcome. |
| Which application code defines current behavior? | [GitHub repository](https://github.com/tilakkatyayan/learning-os-webapp) at the revision under review |

Airtable goals and programs describe learning objectives. The Markdown roadmap controls engineering work. If evidence and documentation disagree, pause the affected decision, record the discrepancy and reconcile it with the relevant authority.

## Current product boundary

At `2078c1b`, the web app displays Home, Mission, Projects and Technology Radar. Its original read-only server expects five legacy tables. A student can select a learning mode. **Begin** displays a placeholder. The app does not submit an answer, evaluate work, save notes or update mastery. Loss of Airtable access produces an offline notice.

## Confirmed scope

The owner confirmed **Family Learning OS** and Mayank's Class 9 BSEB profile. Every other learner and AI Engineering Career OS are out of scope. The legacy app defaults to the personal base. None of its five table IDs or 56 field IDs match Family Learning OS. Follow the [offline startup instructions](ARCHITECTURE.md). Do not run the README's credentialed launcher for this project.

Family Learning OS already has 20 tables for curriculum, teaching, assessment and related work. Reuse them where appropriate. The first priority is distinguishing authentic student work from synthetic validation artifacts, especially when both share a record. A completed assessment can still have pending evaluation. The [tracker](IMPLEMENTATION_TRACKER.md) records the audit boundaries and what remains open.

## Intended users and outcomes

| User | What success looks like |
| --- | --- |
| Student | Find every enrolled subject, chapter and topic. Resume teaching or self-study, distinguish partial from complete notes, practise, submit homework and see due revisions. |
| Teacher or authorized evaluator | Review each answer, including oral work, apply a rubric, explain errors and retain corrections. An unfinished evaluation stays pending. |
| Parent or guardian | Read a learner-specific report with subject coverage, evaluated results, work awaiting review and useful next steps. |
| Project owner and engineering coordinator | Approve consequential choices, preserve existing data and workflows, and trace every implementation claim to a check. |

These describe intended roles. The current app does not implement role-based access.

## What progress means

- **Coverage** answers which topics were taught or studied against a confirmed syllabus. Show missing curriculum information explicitly.
- **Activity** includes sessions, self-study, notes, assignments and practice. Completing an activity does not establish mastery.
- **Evaluation** distinguishes submitted work, work awaiting marks and completely reviewed attempts. An unanswered or unevaluated item needs an explicit rubric disposition before finalization.
- **Mastery** requires eligible, authentic evidence tied to a learner, topic, evaluation and approved rule. Keep self-reported confidence separate. Synthetic work never counts.
- **Follow-up** connects mistakes to corrective practice and a scheduled review. A resolved mistake needs a recorded recheck.

For example, a student may finish notes on a maths topic and submit a quiz with one unmarked answer. The notes can show complete while the quiz remains pending. The dashboard and parent report must agree, and mastery must stay unchanged. This is a design example, never a student record.

## Engineering guide

1. Pick a package from the tracker. Check the [architecture](ARCHITECTURE.md), [dependency map](DEPENDENCY_MAP.md) and [Airtable dictionary](DATA_DICTIONARY.md) before designing a change.
2. Check the [decision log](DECISION_LOG.md) and [risk register](RISK_REGISTER.md). Stop at decisions requiring owner approval. Record scope and recovery steps before implementation.
3. Run the [regression suite](REGRESSION_TESTS.md) and package acceptance cases. Update the tracker and [changelog](CHANGELOG.md) with evidence. Keep personal data, tokens, exports and backups outside this repository.
