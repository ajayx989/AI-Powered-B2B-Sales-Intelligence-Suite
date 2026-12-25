# AI-Powered B2B Sales Intelligence Suite

A Claude Code portfolio adaptation for evidence-led enterprise prospecting, sales research, lead prioritization and personalized outreach drafts.

**Base project:** [AI Sales Team for Claude Code](https://github.com/zubair-trabzada/ai-sales-team-claude) by Zubair Trabzada, MIT licensed. Upstream snapshot: `efef8b8a4ce8c93d8d6b4af9d1423db38f0de2ce`. The original copyright and MIT license are retained in `LICENSE`. The agents, core skills, original Python utilities, report templates and installer are upstream work. This adaptation was prepared with AI assistance and includes the extensions listed below.

## Architecture

```mermaid
flowchart TD
    U[User: sales command] --> M[Claude Code orchestrator]
    P[Enterprise FMCG ICP] --> M
    M --> A[Company research]
    M --> B[Buying roles]
    M --> C[Opportunity qualification]
    M --> D[Competitor analysis]
    M --> E[Outreach strategy]
    A --> R[Consolidated prospect brief]
    B --> R
    C --> R
    D --> R
    E --> R
    R --> H[Human reviews source evidence]
    H --> J[Structured account signals JSON]
    J --> S[Deterministic account priority]
    S --> CSV[Spreadsheet-ready CSV]
```

The five specialist agents and core sales commands come from the original project. The added scoring utility is a separate, local post-processing step: a human or agent must populate the structured JSON from checked research evidence first.

## Portfolio extensions

- Example FMCG ideal customer profile oriented toward consumer goods distribution, field sales and enterprise digitalization.
- Updated main and prospect skills to distinguish public observations, hypotheses and unanswered discovery questions.
- An evidence-aware account prioritization script: supported signals contribute to a lower-bound fit score, unknown signals widen the possible range, and evidence coverage controls the priority. The rule-based score is not a probability of winning a deal.
- Spreadsheet-ready ranked CSV, synthetic demo input/output and six unit tests.
- Documentation of setup, limitations, safe review and attribution.

## Upstream commands

| Command | Purpose |
| --- | --- |
| `/sales prospect <url>` | Comprehensive account brief |
| `/sales research <url>` | Company and firmographic research |
| `/sales contacts <url>` | Public decision-maker research |
| `/sales qualify <url>` | Preliminary BANT/MEDDIC assessment |
| `/sales outreach <prospect>` | Draft personalized outreach |
| `/sales followup <prospect>` | Draft follow-up sequence |
| `/sales prep <url>` | Discovery meeting preparation |
| `/sales competitors <url>` | Competitive intelligence |
| `/sales icp <description>` | Ideal customer definition |
| `/sales report-pdf` | PDF pipeline report |

## Quick start

Requires Claude Code, Git and Python 3. Review the upstream installer before running it; it installs skills and agents into your Claude home directory. On Windows, use Git Bash or another compatible Bash environment for that installer.

```bash
python -m pip install -r requirements.txt
bash install.sh
cp configs/fmcg-icp.md IDEAL-CUSTOMER-PROFILE.md
claude
```

From the repository working directory, try `/sales research <public-company-url>`. Start with research and drafts only, review the citations, and leave real prospect communications unsent.

To run the added scoring tool without Claude or external dependencies:

```bash
python scripts/account_priority.py examples/demo_accounts.json --output examples/demo_pipeline.csv
python -m unittest discover -s tests -v
```

The example companies and all example signals are fictional. The CSV is an actual result of the local scoring script, not evidence of real sales results.

## Scoring configuration

| Criterion | Weight |
| --- | ---: |
| Industry alignment | 30 |
| Distribution complexity | 25 |
| Field-sales need | 20 |
| Digital initiative | 15 |
| Buyer role identified | 10 |

A signal has one of three states: supported, contradicted or unknown. Supporting and contradicting signals need an evidence note. Evidence-note content is not independently verified by the script. For real use, cite the source and date. High priority needs supported industry fit, sufficient evidence coverage and a minimum score of 75; a contradicted industry fit is out of ICP.

See [demo and limitations](docs/DEMO.md) for the walkthrough.

## Validation status

The added offline Python scoring utility and synthetic fixture were tested. The inherited Claude Code integrations, web research, report generation and external tools were not executed or validated in this environment. No CRM or bulk email sending integration is provided or claimed. This is a portfolio prototype, not a production deployment.

## License and credit

MIT — original copyright (c) 2026 Zubair Trabzada. See [LICENSE](LICENSE). This repository is an attributed adaptation, not an assertion of original authorship of the upstream project.
