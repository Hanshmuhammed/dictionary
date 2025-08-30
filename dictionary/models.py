# dictionary/models.py
from django.db import models

class DictionaryWord(models.Model):
    english_word = models.CharField(max_length=255)
    part_of_speech = models.CharField(max_length=50)
    malayalam_definition = models.TextField()

    def __str__(self):
        return self.english_word

