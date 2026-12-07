# Day 28: Saving and Serving Models 🚢

> **Phase 5: Model Selection and Engineering** · ⏱️ 60 minutes

## What you will learn

A model in a notebook helps nobody. Today you turn the apartment price model into something an app can call: save it with `joblib`, **validate every incoming request** (missing fields, wrong types, impossible values, unknown districts) before it reaches the model, return predictions as JSON friendly dicts with a model version, handle a batch where some rows are bad, and write a model card. A ready made **FastAPI** app (`app.py`) wraps your functions in a real web API as a stretch goal.

## Concepts

| Concept | Why |
|---------|-----|
| `joblib.dump` / `joblib.load` | saves the **whole pipeline** (preprocessing + model); load it with the same scikit-learn version |
| Input validation | models happily predict nonsense for `area_m2 = −5`; production code must refuse it |
| Schema | one dict that says, for every field, its type and allowed range or values |
| Model version | every prediction says which model made it, so you can trace problems |
| Batch with errors | one bad row must not crash the whole batch |
| Model card | what the model is for, its features, metrics, version and limitations |

## Reading from your library 📚

* **DMLS**, Ch. 7 *Model Deployment and Prediction Service* (batch vs online prediction, model compression, ML on the cloud and on the edge).
* **MLE** (Burkov), chapters *Model Deployment* and *Model Serving, Monitoring, and Maintenance*.
* **Machine Learning Systems** (Harvard, Janapa Reddi), the chapters on ML operations and deployment.

## Your tasks (in `serving.py`)

1. `train_and_save(path, df)`: fit the provided `build_model()` on all rows and save it
2. `validate_payload(payload)`: list of error messages (empty list = valid)
3. `predict_one(model, payload)`: `{"price_billion": ..., "model_version": ...}` or `ValueError`
4. `predict_batch(model, payloads)`: one result per payload; invalid rows become `{"error": "..."}`
5. `model_card(metrics, created)`: dict for the JSON card

## How to check your work

```bash
cd "Day28 - Saving and Serving Models"
python -m pytest -v
python serving.py

# stretch: a real web API (pip install fastapi uvicorn)
uvicorn app:app --reload        # then open http://127.0.0.1:8000/docs
```

<details>
<summary>💡 Hints</summary>

* Error message formats the tests expect: `"missing field: area_m2"`, `"area_m2 must be a number"`, `"area_m2 must be between 15 and 500"`, `"district must be one of: ..."`, `"unknown field: colour"`.
* Booleans are numbers in Python (`True == 1`); reject them for numeric fields with `isinstance(v, bool)`.

</details>

## Stretch goals ⭐

1. Run `app.py` with uvicorn and call it from the browser's `/docs` page.
2. Add a `/health` endpoint and a request counter.

## Self-check questions

* Why save the whole pipeline instead of only the Ridge coefficients?
* What should happen when a request has a district that did not exist at training time?
