from django import forms
from .models import Gra, Film, Ksiazka


class GraForm(forms.ModelForm):
    class Meta:
        model = Gra
        fields = "__all__"

class FilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = "__all__"

class KsiazkaForm(forms.ModelForm):
    class Meta:
        model = Ksiazka
        fields = "__all__"

class OcenaGraForm(forms.ModelForm):
    class Meta:
        model = Gra
        fields = ['ocena']

    def clean_ocena(self):
        ocena = self.cleaned_data['ocena']
        if ocena is None:
            return ocena

        if ocena < 1 or ocena > 10:
            raise forms.ValidationError("Ocena musi się mieścić w zakresie od 1 do 10")
        return ocena

class OcenaFilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = ['ocena']

    def clean_ocena(self):
        ocena = self.cleaned_data['ocena']
        if ocena is None:
            return ocena

        if ocena < 1 or ocena > 10:
            raise forms.ValidationError("Ocena musi się mieścić w zakresie od 1 do 10")
        return ocena

class OcenaKsiazkaForm(forms.ModelForm):
    class Meta:
        model = Ksiazka
        fields = ['ocena']

    def clean_ocena(self):
        ocena = self.cleaned_data['ocena']
        if ocena is None:
            return ocena

        if ocena < 1 or ocena > 10:
            raise forms.ValidationError("Ocena musi się mieścić w zakresie od 1 do 10")
        return ocena