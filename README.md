
# Company Policy Q&A Assistant

A FastAPI service that answers employee questions from supplied company
policies. It searches numbered Markdown sections using TF-IDF, sends relevant
passages to Gemini, and checks that each returned quote appears in its cited
section. It declines questions when the retrieved policies lack supporting evidence.

## Run locally

Requires Python 3.11 or newer and a Gemini API key.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
cp .env.example .env
```

Set `GEMINI_API_KEY` in `.env`. The default model is
`gemini-3.1-flash-lite`, and the default port is `8000`. You can override
them using `GEMINI_MODEL` and `PORT`.

```bash
python3 main.py
```

## Test the API

With the server running, use a second terminal:

```bash
curl -i http://127.0.0.1:8000/health

curl -i http://127.0.0.1:8000/ask \
  -H 'Content-Type: application/json' \
  -d '{"question":"How much paternity leave do I get?"}'
```

`GET /health` returns `{"status":"ok"}`. `POST /ask` returns `question`,
`answered`, `answer`, and `citations`. A refusal has `answered: false`
and an empty `citations` array.

## Evaluation results

All 15 questions in [test_questions.csv](test_questions.csv) were sent to
the API. The graded responses are in [results.csv](results.csv).

- Correct answers: 11
- Correct refusals: 3
- Failures: 1 (partially correct)

Question 12 calculated the repayment correctly but omitted two policy
conditions about the salary deduction and the leave payout.