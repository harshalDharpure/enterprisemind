"""Small permission-aware lexical search over fictional documents."""
import math
import re
from collections import Counter

DOCUMENTS = (
    {'id': 'POL-01', 'title': 'Remote work policy', 'text': 'Employees may request remote work arrangements with manager approval.', 'roles': ('guest', 'reviewer')},
    {'id': 'POL-02', 'title': 'Information security', 'text': 'Employees must report suspicious emails and never share passwords.', 'roles': ('guest', 'reviewer')},
    {'id': 'FIN-01', 'title': 'Synthetic finance report', 'text': 'The fictional annual finance review covers budget and expenses.', 'roles': ('reviewer',)},
)

def terms(text):
    return re.findall(r'[a-z0-9]+', text.lower())

def search(query, role='guest', documents=DOCUMENTS):
    if not isinstance(query, str) or not query.strip() or len(query) > 200:
        raise ValueError('Query must be 1 to 200 characters')
    if role not in ('guest', 'reviewer'):
        raise ValueError('Unknown role')
    # Filter first: restricted documents do not affect either results or ranking statistics.
    visible = [document for document in documents if role in document['roles']]
    tokens = list(dict.fromkeys(terms(query)))
    if not tokens:
        return []
    corpus = [Counter(terms(doc['title'] + ' ' + doc['text'])) for doc in visible]
    results = []
    for doc, counts in zip(visible, corpus):
        score = sum((1 + math.log(1 + len(visible) / (1 + sum(term in row for row in corpus)))) * counts[term] for term in tokens)
        if score:
            results.append({'id': doc['id'], 'title': doc['title'], 'snippet': doc['text'], 'score': round(score, 4)})
    return sorted(results, key=lambda row: (-row['score'], row['id']))
