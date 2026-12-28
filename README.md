# Apeksha Shetty — Portfolio

A Flask portfolio. Edit projects, optional project URLs and statuses, skills, and certificate paths or URLs in `config.py`.

## Run locally

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

Open http://127.0.0.1:5000. On macOS/Linux use `source venv/bin/activate` and `cp .env.example .env`.

## Contact form setup

1. Turn on Google 2-Step Verification and create a [Google App Password](https://support.google.com/accounts/answer/185833). Use the App Password, not your regular Gmail password.
2. In `.env`, set `MAIL_USERNAME` to your Gmail address, `MAIL_PASSWORD` to the App Password, and `CONTACT_RECIPIENT` to the email address where messages should arrive. Generate a random `SECRET_KEY` with `python -c "import secrets; print(secrets.token_hex(32))"` and set it too. Restart the app after changes.
3. Send a test message through the form and confirm it arrives. If Gmail rejects login, check the App Password and account settings. The site reports errors instead of claiming delivery.

Never commit or share `.env`. Optional `CONTACT_EMAIL`, `LINKEDIN_URL` and `GITHUB_URL` control public contact links. Add a certificate file path or an HTTPS `url` to a certificate in `config.py` to display its link.

## Deploy to Render

1. Push your project to a Git repository without `.env` or private files. On Render create a **Python Web Service** connected to the repository.
2. Set the build command to `pip install -r requirements.txt` and start command to `gunicorn app:app`.
3. In Render's environment settings, set `SECRET_KEY`, `MAIL_USERNAME`, `MAIL_PASSWORD`, `CONTACT_RECIPIENT`, and any optional public contact variables. Deploy and test the contact form.

Gmail SMTP uses port 587. [Render blocks ports 465 and 587 on free web services](https://render.com/docs/outbound-connections), so this SMTP configuration needs a paid Render web service; on the free plan the form cannot send through Gmail SMTP. Debug mode is off. See [Render's Flask guide](https://render.com/docs/deploy-flask).
