# Backup and recovery plan

**Phase 0 · 16 December 2026 IST · Plan for review**
The application stays offline. This document grants no permission to copy, change or restore production records. The [decision log](DECISION_LOG.md) governs scope, access, retention and approval.

## Available recovery points

| Asset | Current evidence | Limit |
| --- | --- | --- |
| Application | Git source `d949a32`. Server, interface, launcher and tests unchanged during Steps 5.1–5.3. | Git cannot restore Airtable or external systems. |
| Local pre-5.3 files | Private Cloud archive `Mayank-Phase0-before-5.3.zip` outside the checkout. Includes the 16 tracked files as they stood after Steps 5.1 and 5.2. SHA-256 `79aa8946a9cc3361d202d69ce5cd58e598c4af9f255ffe03be969e97cc3f48e5`. | All 16 files extracted to a temporary directory and matched byte for byte. Workspace-local copy only. It excludes .git, private reports, environment settings, untracked files, credentials and Airtable data. |
| Prior to Phase 0 closure | Private Cloud archive `Mayank-Pre-Phase-0-closure.zip` outside the checkout. SHA-256 `fcd80491a53b84203e0a9d234a5ba62de3b5dda48b9b9b9ab4e3b6c97c9080fb`. | All 19 tracked files at `38f3e7f` including pending historical comparison edits matched on isolated extraction. No Airtable data. |
| Family data and configuration | Schema inventory and scoped audit only. | No recoverable record snapshot, attachment backup, automation export, interface export or tested restore is established. The dictionary and report cannot reconstruct history. |

## Restore local code or documentation

1. Stop the development process and preserve current work separately. Record the affected files and compare against both the Git revision and the pre-step snapshot. Avoid reverting unrelated edits.
2. Verify the archive digest, inspect its members and extract into a clean private directory outside the served root. Compare file contents against the intended recovery point. Preserve owner restrictions in AGENTS.md, D07 and D14.
3. For Step 5.3 rollback, restore only the affected regression guide, tracker and changelog from the pre-step copy. Set aside only the newly added baseline scripts and this plan. Retain the Step 5.1 and 5.2 updates. Verify the diff before accepting it.
4. Verify token-free health and the disconnected state, then run the applicable [offline checks](REGRESSION_TESTS.md). Compare results case by case and record deviations. Never run a restored live launcher.

## Family data and external services

**Proposed procedure only.** Before any production operation, resolve D08 access and retention, D15 evidence provenance and D13 approval for that specific operation. Historical deletion requires separate explicit approval. A base-wide duplicate could include another learner. Do not create one within the current scope.

1. **Define scope and owner.** Record the approved operator, affected claims, tables, devices, consumers and time window. Agree on the latest acceptable recovery point, maximum downtime, encrypted storage, access list, retention and disposal before copying data. These decisions remain open.
2. **Prepare a scoped recovery point.** Require source-side exclusion of all other learners and shared or ambiguous personal work. Preserve stable keys, versions, corrections, timestamps, complete authorized link sets, evaluation status and provenance. Include permitted attachments and their checksums where applicable. Document inaccessible assets. Never put raw backups or secrets in Git, the served root or testing logs.
3. **Capture dependencies.** Inventory field IDs and types, formulas, choices, views, forms, scripts, interfaces, permissions, integrations, triggers, recipients and schedules. Record which consumers can write back. Stop if a required dependency cannot be recovered or isolated. Record a manifest with revision, timestamp, row counts, link counts and integrity hashes.
4. **Rehearse in isolation under WP-02.** Start with artificial examples in a disposable environment. Disable outbound calls, automations and reporting. Recreate schema and reference structures first, then parent records, children and links. Map old and new internal IDs explicitly. Check versions, inverse links, missing owners, corrections, duplicates and synthetic exclusions. Replaying a correction must preserve originals and create no additional attempt.
5. **Respond to an incident.** Stop affected processing within authorized scope, preserve evidence and identify the last known good point. Prepare the smallest reversible correction. Obtain separate approval for production recovery. Preserve intervening work and use traceable corrections. Never overwrite learning history silently.
6. **Verify before reopening.** Compare manifests, owner paths, attachments, pending evaluations, approved totals and downstream reports. Require zero unrelated records and no unapproved deliveries. On mismatch keep processing suspended, preserve both versions and escalate to the owner. After review, re-enable only approved consumers and monitor retries. Log verification and outstanding exceptions without private data.

The local extraction check does not complete WP-02. No production recovery was attempted. See the [Phase 0 gate](IMPLEMENTATION_TRACKER.md#phase-0-completion-gate).
