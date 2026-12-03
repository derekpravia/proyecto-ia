import re

def chunk_text(text):

    partes = re.split(
        r'(?=###\s+Licenciatura)',
        text
    )

    chunks = []

    for parte in partes:

        parte = parte.strip()

        if parte:
            chunks.append(parte)

    return chunks