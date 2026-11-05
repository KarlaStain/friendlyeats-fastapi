import os
from functools import lru_cache

from google.cloud import firestore

from app.core.config import settings


@lru_cache
def get_db():
    """Crea (una sola vez) el cliente de Firestore.

    - Con FIRESTORE_EMULATOR_HOST usa el emulador local (sin credenciales).
    - Con FIREBASE_CREDENTIALS_PATH usa Firestore real con cuenta de servicio.
    """
    if settings.FIRESTORE_EMULATOR_HOST:
        os.environ["FIRESTORE_EMULATOR_HOST"] = settings.FIRESTORE_EMULATOR_HOST
        return firestore.Client(project=settings.FIREBASE_PROJECT_ID)

    if settings.FIREBASE_CREDENTIALS_PATH:
        return firestore.Client.from_service_account_json(
            settings.FIREBASE_CREDENTIALS_PATH, project=settings.FIREBASE_PROJECT_ID
        )

    return firestore.Client(project=settings.FIREBASE_PROJECT_ID)