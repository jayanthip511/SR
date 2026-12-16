# SAR AI Agent Studio — Streamlit Landing Page

Bilingual English + Telugu landing page with a blue visual theme, service pricing, five horizontally scrollable business cards, local SVG images and an enquiry form.

## Files
- app.py — Streamlit app
- content.json — editable brand, services and business content
- requirements.txt — dependencies
- assets/ — five bundled business illustrations
- .streamlit/secrets.toml.example — webhook setup example

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Extract the ZIP and upload all files and folders to a GitHub repository.
2. Keep app.py, content.json, requirements.txt and assets/ together in the repository root.
3. Create an app from that repository and select app.py as the main file.
4. Deploy.

## Connect an n8n webhook (optional)
Activate your n8n Webhook node. In Streamlit Cloud, open App settings → Secrets and add:
```toml
WEBHOOK_URL = "https://YOUR-N8N-DOMAIN/webhook/YOUR-WEBHOOK-PATH"
```
Save and reboot. Test the form and verify that n8n receives the submitted data.

## Important
The five business visuals are original local SVG illustrations, not stock photographs. The enquiry form only sends leads after a valid webhook is configured. Review service prices and contact details before publishing.
