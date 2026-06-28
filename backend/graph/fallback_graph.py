"""In-memory graph — loaded from studio universe."""

from backend.data.studio_universe import get_studio_graph

STUDIO_GRAPH = get_studio_graph()
FILM_X_GRAPH = STUDIO_GRAPH  # backwards compatibility

DEPARTMENTS = [
    "concept", "modeling", "texturing", "grooming", "rigging", "muscle",
    "animation", "cloth_modeling", "lookdev", "fx", "cloth_sim",
    "muscle_sim", "hair_sim", "lighting", "compositing",
]
