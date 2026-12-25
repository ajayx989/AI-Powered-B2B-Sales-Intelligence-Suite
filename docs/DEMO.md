# Demo walkthrough

## Offline, no accounts needed
1. Read `configs/fmcg-icp.md`.
2. Inspect `examples/demo_accounts.json`: these are fictional records, not researched businesses.
3. Run `python scripts/account_priority.py examples/demo_accounts.json --output examples/demo_pipeline.csv`.
4. Open the CSV in Excel. Demo A is high priority; B needs more evidence; C is outside the target industry.
5. Explain that minimum score uses only supported evidence. The maximum includes unassessed criteria. Coverage measures how much weighted evidence is recorded, not its reliability.
6. Run the tests. The script is deterministic and does not call an LLM.

## Live demonstration (after local setup)
1. Copy the ICP to `IDEAL-CUSTOMER-PROFILE.md` in the working directory.
2. Run a research command against a publicly accessible company website.
3. Verify the returned citations and dates manually; label uncertainty explicitly.
4. Convert the evidence to a JSON record matching the example format. The scoring script does not automatically parse agent prose.
5. Run the scoring utility against that file. Ask the agent to draft a short, factual message based on validated company observations.
6. Ask for discovery questions about budget, authority, need and timeline; do not state that any are confirmed unless actually verified.

## Limitations
- An identified buying role is not proof of authority or contact permission.
- Heuristics must not be reported as predictive probabilities or actual pipeline revenue.
- Public websites may be stale or inaccessible. Do not bypass access controls.
- Do not claim a real meeting, customer, conversion, productivity gain or production deployment from the synthetic demonstration.
- Original contact and outreach utilities require review before use; do not collect private contact information or send external messages automatically.
