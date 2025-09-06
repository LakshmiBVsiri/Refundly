VeriRefund - Production-ready Prototype (Enhanced)
===================================================

What's added vs prototype:
- Model download scripts for Hugging Face (text) and TensorFlow (image) with preprocessing demo.
- Razorpay and Stripe test-mode integration stubs.
- Dockerfiles and docker-compose.yml to run backend + frontend together.
- Token authentication (DRF TokenAuth), admin dashboards improvements.
- Sample data and management command to load it.

Structure
---------
/backend - Django project
/frontend - React app
docker-compose.yml - runs backend and frontend
README.md - this file

Important
---------
- Replace placeholders for RAZORPAY_API_KEY, STRIPE_SECRET_KEY in env or docker-compose before production use.
- Model download scripts will download models on first run (requires internet).
