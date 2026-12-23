# Handelsregister API Examples (`registerapi.de`)

Minimal examples for calling the German Handelsregister REST API demo endpoints (GmbH, UG, eGbR, XML/PDF metadata).

## Quickstart (`curl`)

```bash
curl https://registerapi.de/v1/demo/muster-gmbh
curl https://registerapi.de/v1/demo/beispiel-egbr
```

With an instant sandbox key (50 free demo calls):

```bash
curl -H "X-API-Key: demo_YOUR_KEY" https://registerapi.de/v1/demo/muster-gmbh
```

Get a free sandbox key at [https://registerapi.de](https://registerapi.de).

## Python (`example.py`)

```bash
python3 example.py
```
