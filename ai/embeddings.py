from sentence_transformers import SentenceTransformer

from .config import MODEL_NAME


# ------------------------------------------
# SBERT MODEL
# ------------------------------------------

_model = None


def get_model():
    """
    Load the SBERT model once and reuse it.
    """

    global _model

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model


# ------------------------------------------
# GENERATE EMBEDDINGS FOR MULTIPLE TEXTS
# ------------------------------------------

def generate_embeddings(texts):
    """
    Convert multiple text strings into
    SBERT embeddings.
    """

    model = get_model()

    return model.encode(
        texts,
        convert_to_numpy=True
    )


# ------------------------------------------
# GENERATE EMBEDDING FOR ONE TEXT
# ------------------------------------------

def generate_embedding(text):
    """
    Convert a single text string into
    an SBERT embedding.
    """

    model = get_model()

    return model.encode(
        [text],
        convert_to_numpy=True
    )