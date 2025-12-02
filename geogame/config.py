"""Configuration and question definitions for the geography game."""
import os

QUESTIONS = [
    {"id": 0, "text": "Wo befinden wir uns gerade?", "lat": 52.3759, "lon": 9.7320},
    {"id": 1, "text": "Wo befindet sich der höchste Berg der Welt?", "lat": 27.9881, "lon": 86.9250},
    {"id": 2, "text": "Wo befindet sich der Uluru?", "lat": -25.3444, "lon": 131.0369},
    {"id": 3, "text": "Wo steht die Freiheitsstatue?", "lat": 40.6892, "lon": -74.0445},
    {"id": 4, "text": "Wo befindet sich das Opernhaus von Sydney?", "lat": -33.8568, "lon": 151.2153},
    {"id": 5, "text": "Wo liegt Machu Picchu?", "lat": -13.1631, "lon": -72.5450},
    {"id": 6, "text": "Wo war die Schlacht von Waterloo?", "lat": 50.6806, "lon": 4.4125},
    {"id": 7, "text": "Wo befindet sich die Atombomben-Gedenkstätte in Hiroshima?", "lat": 34.3955, "lon": 132.4536},
    {"id": 8, "text": "Wo liegt der Kilimandscharo?", "lat": -3.0674, "lon": 37.3556},
    {"id": 9, "text": "Wo befindet sich Stonehenge?", "lat": 51.1789, "lon": -1.8262},
    {"id": 10, "text": "Wo stand der Checkpoint Charlie?", "lat": 52.5076, "lon": 13.3904},
    {"id": 11, "text": "Wo liegt die Galápagos-Insel?", "lat": -0.6200, "lon": -90.3500},
    {"id": 12, "text": "Wo wurde die höchste jemals gemessene Temperatur auf der Erde aufgezeichnet?", "lat": 36.4550, "lon": 116.8667},
    {"id": 13, "text": "Wo entspringt der Nil?", "lat": -1.2921, "lon": 29.8739},
    {"id": 14, "text": "Wo liegt das berühmte Stoneface 'Mount Rushmore'?", "lat": 43.8791, "lon": -103.4591},
    {"id": 15, "text": "Wo liegt Bilbo Beutlins Zuhause?", "lat": -37.8720, "lon": 175.6826},
    {"id": 16, "text": "Wo liegt der Eingang zum Gleis 9¾?", "lat": 51.5308, "lon": -0.1238},


]

# Master password — can be overridden with environment variable GEOGAME_MASTER_PASSWORD
MASTER_PASSWORD = os.environ.get("GEOGAME_MASTER_PASSWORD", "secret")
