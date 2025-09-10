# Raccolta dei dati

Dal database di alimentisalute in formato MariaDB ho prodotto il file out.csv in resources.

Con il commad django import_posts nel progetto viewer ho caricato nel database PostgreSQL i
dati titolo, testo e external_id

Con ut_load_chroma_db calcolo embeddings e li carico in Chromadb prendendo i dati dal db oracolo di PostgreSQL.

Con ut_create_question prendo un documento a caso completo indicizzato da Chromadb.
Con l'uso di un LLM produco 3 domande puntuali ceh hanno risposta nel testo.
Utilizzo poi queste domande per interrogare ChromaDB e vedere se restituisce chunks dell'articolo giusto.
