from django.shortcuts import render, redirect, get_object_or_404
from .models import Gra, Film, Ksiazka
from .forms import GraForm, FilmForm, KsiazkaForm, OcenaGraForm, OcenaFilmForm, OcenaKsiazkaForm
import re
import requests
from bs4 import BeautifulSoup

def index(request):
    return render(request, 'katalog/index.html')

def gry(request):
    gry = Gra.objects.all()
    return render(request, 'katalog/gry.html', {'gry': gry})

def filmy(request):
    filmy = Film.objects.all()
    return render(request, 'katalog/filmy.html', {'filmy': filmy})

def ksiazki(request):
    ksiazki = Ksiazka.objects.all()
    return render(request, 'katalog/ksiazki.html', {'ksiazki': ksiazki})

def dodaj_gre(request):
    if request.method == "POST":
        form = GraForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gry')
    else:
        form = GraForm()
    return render(request, 'katalog/dodaj_gre.html', {'form': form})

def dodaj_film(request):
    if request.method == "POST":
        form = FilmForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('filmy')
    else:
        form = FilmForm()
    return render(request, 'katalog/dodaj_film.html', {'form': form})

def dodaj_ksiazke(request):
    if request.method == "POST":
        form = KsiazkaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ksiazki')
    else:
        form = KsiazkaForm()
    return render(request, 'katalog/dodaj_ksiazke.html', {'form': form})

def usun_gre(request, pk):
    gra = get_object_or_404(Gra, pk=pk)
    gra.delete()
    return redirect('gry')

def usun_film(request, pk):
    film = get_object_or_404(Film, pk=pk)
    film.delete()
    return redirect('filmy')

def usun_ksiazke(request, pk):
    ksiazka = get_object_or_404(Ksiazka, pk=pk)
    ksiazka.delete()
    return redirect('ksiazki')

def ocen_gre(request, pk):
    gra = get_object_or_404(Gra, pk=pk)
    form = OcenaGraForm(request.POST or None, instance=gra)
    if form.is_valid():
        form.save()
        return redirect("gry")
    return render(request, "katalog/ocen_gre.html",{"form": form, "obiekt": gra})

def ocen_film(request, pk):
    film = get_object_or_404(Film,pk=pk)
    form = OcenaFilmForm(request.POST or None, instance=film)
    if form.is_valid():
        form.save()
        return redirect("filmy")
    return render(request, "katalog/ocen_film.html", {"form": form, "obiekt": film})

def ocen_ksiazke(request, pk):
    ksiazka = get_object_or_404(Ksiazka,pk=pk)
    form = OcenaKsiazkaForm(request.POST or None, instance=ksiazka)
    if form.is_valid():
        form.save()
        return redirect("ksiazki")
    return render(request, "katalog/ocen_ksiazke.html",{"form": form, "obiekt": ksiazka})

def newsy(request):
    wyniki = []
    if request.method == "POST":
        kategoria = request.POST.get("kategoria")
        klucz = request.POST.get("klucz")
        if klucz:
            if kategoria == "gry":
                for strona in range(1, 6):
                    x = requests.get(f"https://www.ppe.pl/news.html?type=news&page={strona}")
                    output = re.sub(r" ", "", x.text)
                    matches = re.findall(rf'/news/[^"]*{re.escape(klucz)}[^"]*"', output, re.IGNORECASE)
                    if matches:
                        for i in matches:
                            url = "https://www.ppe.pl" + i.rstrip('"')
                            response = requests.get(url, timeout=5)
                            soup = BeautifulSoup( response.text, "html.parser")
                            title = soup.title.string.strip() if soup.title and soup.title.string else "Brak tytułu"
                            wyniki.append({"tytul": title, "link": url})
            elif kategoria == "filmy":
                for strona in range(1, 6):
                    x = requests.get(f"https://www.ppe.pl/filmy-seriale?type=article&page={strona}")
                    output = re.sub(r" ", "", x.text)
                    matches = re.findall(rf'/news/[^"]*{re.escape(klucz)}[^"]*"', output, re.IGNORECASE)
                    if matches:
                        for i in matches:
                            url = "https://www.ppe.pl" + i.rstrip('"')
                            response = requests.get(url, timeout=5)
                            soup = BeautifulSoup(response.text, "html.parser")
                            title = soup.title.string.strip() if soup.title and soup.title.string else "Brak tytułu"
                            wyniki.append({"tytul": title,"link": url})
            elif kategoria == "ksiazki":
                for strona in range(1, 6):
                    x = requests.get(f"https://premieryksiazkowe.pl/spizarnia-mola/newsy/page/{strona}/?df_blog")
                    output = re.sub(r" ", "", x.text)
                    matches = re.findall(rf'https://premieryksiazkowe.pl/[^"]*{re.escape(klucz)}[^"]*"', output, re.IGNORECASE)
                    if matches:
                        for i in matches:
                            url = i.rstrip('"')
                            response = requests.get(url, timeout=5)
                            soup = BeautifulSoup(response.text, "html.parser")
                            title = soup.title.string.strip() if soup.title and soup.title.string else "Brak tytułu"
                            title = title.replace("⋆ Premiery książkowe. Nowości warte czytania", "").strip()
                            wyniki.append({"tytul": title, "link": url})

    return render(request, "katalog/newsy.html", {"wyniki": wyniki})