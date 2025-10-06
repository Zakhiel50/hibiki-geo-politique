Hibiki Geo-Politique

Application de communication / traduction géopolitique en temps réel pour dirigeants.

Démarrage rapide

Backend (FastAPI)
1. Ouvrir un terminal:
```bash
cd backend
/usr/bin/python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

- Santé: `GET http://localhost:8000/health/`
- Traduction texte: `POST http://localhost:8000/translate/text`
  - Body JSON: `{ "source_lang": "fr", "target_lang": "en", "text": "Bonjour" }`
- WebSocket: `ws://localhost:8000/translate/ws`

Frontend (React + Vite)
Dans un autre terminal:
```bash
cd frontend
npm install
npm run dev
```
Ouvrez `http://localhost:5173`.

Configuration
- Exemple d'env backend: créer `backend/.env` à partir de:
```
APP_NAME=hibiki-geo-politique-backend
ENVIRONMENT=development
JWT_SECRET_KEY=change-me-in-prod
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRES_MINUTES=60
HIBIKI_BASE_URL=
HIBIKI_API_KEY=
CORS_ALLOW_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```
- CORS: autorise `http://localhost:5173` par défaut.

Intégration Hibiki (Kyutai)
- Le backend contient un client Hibiki mock (`backend/app/hb_client.py`). Remplacez l'implémentation par les appels réels lorsque vous disposez de l'API/SDK Hibiki.
- Variables pertinentes: `HIBIKI_BASE_URL`, `HIBIKI_API_KEY`.

Sécurité
- Un stub JWT est présent (`backend/app/security.py`). À renforcer en production (rotation des clés, stockage secret, RBAC, etc.).

Dépannage
- Si `npm install` échoue suite à des conflits de peerDependencies (ex: paquets React Native comme `moshi`), évitez de les installer côté web. Cette app web n'utilise pas React Native.
- Si le WebSocket n'arrive pas à se connecter depuis le front, vérifiez que le backend écoute sur `localhost:8000` et que les CORS sont corrects.


