# Groq integration (BBGN)

This is an optional, minimal Groq client for AI-assisted research workflows. It is
not part of any mathematical certificate and must never be treated as proof,
verification, or a substitute for exact computational audits.

## Secret setup

1. Revoke the API key that was pasted into chat and create a replacement in the
   Groq console.
2. In GitHub, open **Settings → Secrets and variables → Actions → New repository
   secret**.
3. Name the secret `GROQ_API_KEY` and paste the replacement value there. Do not
   put the key in source files, commits, issues, logs, notebooks, or workflow YAML.
4. Optionally add an Actions repository variable named `GROQ_MODEL`. If omitted,
   the client uses `llama-3.3-70b-versatile`; model availability is controlled by
   Groq and may change.

The key is not added by this pull request. Repository secrets must be configured
by an authorized repository owner through GitHub settings.

## Local use

Set the environment variable in your shell (do not paste it into source code):

```bash
export GROQ_API_KEY="your-rotated-key"
export GROQ_MODEL="llama-3.3-70b-versatile"  # optional
python -m unittest discover -s tests -p 'test_groq_client.py' -v
python -m integrations.groq.smoke
```

Example from Python:

```python
from integrations.groq.client import GroqClient

client = GroqClient()
answer = client.ask(
    "Summarize this non-sensitive experiment log.",
    system="Separate observations from hypotheses; never label a result PROVED "
           "without a supplied proof or exact certificate.",
)
print(answer)
```

## GitHub Actions

The manually triggered workflow `.github/workflows/groq-smoke.yml` runs unit
tests and, only when manually dispatched, sends a fixed connectivity prompt to
Groq. It requires the repository secret `GROQ_API_KEY`. It does not run on
pull-request events and does not upload prompts, research data, or artifacts.

## Research and security boundaries

- Never send unpublished manuscripts, private correspondence, credentials, or
  personal data without a separate explicit decision.
- Keep API output labelled as AI-generated and independently review it.
- Preserve BBGN evidence labels: PROVED, EXACT_CERTIFICATE, NUMERIC,
  CONDITIONAL, OPEN.
- A Groq response is not a mathematical proof or a reproducibility certificate.
- Rotate exposed keys immediately. Deleting a key from Git history does not
  revoke it; revocation must happen in the Groq console.
