from functools import lru_cache

import tensorflow as tf
from django.conf import settings


@lru_cache(maxsize=1)
def get_model():
    """Load the trained model once, on the first upload."""
    return tf.keras.models.load_model(settings.BASE_DIR / "ml" / "caries_model.keras")


def predict(image_bytes):
    """Return the model's caries score from 0 to 1."""
    img = tf.io.decode_image(image_bytes, channels=3, expand_animations=False)
    img = tf.image.resize(img, (224, 224))  # same size as in training
    return float(get_model().predict(img[None], verbose=0)[0][0])
