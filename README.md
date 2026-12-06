# Django starter for Infrly

A minimal [Django](https://www.djangoproject.com/) app served by gunicorn, with a health check and an optional PostgreSQL connection. It deploys on [Infrly](https://getinfrly.com/?utm_source=github&utm_medium=listing&utm_campaign=template_django_starter) the first time, with no Dockerfile and no configuration.

[![Deploy to Infrly](https://getinfrly.com/deploy-button.svg)](https://app.getinfrly.com/deploy?repo=https://github.com/Infrly/django-starter)

## Deploy on Infrly

**Quickest:** click **Deploy to Infrly** above. Sign in with GitHub, check the settings and press **Deploy**. Infrly is free during its public beta.

**From your own copy:** click **Use this template** on GitHub, then in Infrly choose **New service → Web Service** and pick your copy. Infrly reads `manage.py` and fills in:

| Setting | Value |
|---|---|
| Runtime | Python |
| Install command | `pip install -r requirements.txt` |
| Start command | `gunicorn mysite.wsgi --bind 0.0.0.0:$PORT --access-logfile -` |

Every push to your branch deploys the new version.

## Before you build on it

Set these in the service's **Environment** tab, then redeploy:

| Variable | Why |
|---|---|
| `SECRET_KEY` | Django signs sessions and tokens with it. Use a long random value. |
| `ALLOWED_HOSTS` | Your domains, comma-separated (default `*`). |
| `CSRF_TRUSTED_ORIGINS` | `https://your-domain` once you add forms. |

## Add a database

In the same Infrly project, create a **PostgreSQL** service. Copy its internal connection URL into this service's environment variables as `DATABASE_URL` and redeploy. The home page then shows the connection. Run migrations from your start command, for example `python manage.py migrate && gunicorn mysite.wsgi --bind 0.0.0.0:$PORT --access-logfile -`.

## Run it locally

```bash
pip install -r requirements.txt
python manage.py runserver
```

Then edit `mysite/urls.py`.

## Learn more

- [Deploy Django on Infrly](https://docs.getinfrly.com/guides/django.html)
- [Infrly](https://getinfrly.com/?utm_source=github&utm_medium=listing&utm_campaign=template_django_starter): deploy web apps, static sites, cron jobs and databases from GitHub

MIT licensed.
