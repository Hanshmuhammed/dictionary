from django.shortcuts import render
from dictionary.models import DictionaryWord
from collections import defaultdict

def search(request):
    query = request.GET.get("q", "")
    grouped_results = {}
    related_phrases = []

    if query:
        results = DictionaryWord.objects.filter(english_word__iexact=query)

        # group meanings by part_of_speech
        grouped = defaultdict(list)
        for r in results:
            grouped[r.part_of_speech or "Other"].append(r.malayalam_definition)
            # related_phrases logic removed because your model has no 'related_phrase' field

        grouped_results = dict(grouped)

    return render(request, "search.html", {
        "query": query,
        "grouped_results": grouped_results,
        "related_phrases": related_phrases
    })

