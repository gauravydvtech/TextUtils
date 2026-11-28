from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'student.html')

def analyze(request):
    # 1. Text aur saare checkboxes ki value lein
    djtext = request.POST.get('text', 'default')
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')
    extraspaceremover = request.POST.get('extraspaceremover', 'off')

    # 2. Remove Punctuation
    if removepunc == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed = ""
        for char in djtext:
            if char not in punctuations:
                analyzed = analyzed + char
        djtext = analyzed

    # 3. UPPERCASE
    if fullcaps == "on":
        analyzed = ""
        for char in djtext:
            analyzed = analyzed + char.upper()
        djtext = analyzed

    # 4. New Line Remover
    if newlineremover == "on":
        analyzed = ""
        for char in djtext:
            if char != "\n" and char != "\r":
                analyzed = analyzed + char
        djtext = analyzed

    # 5. Extra Spaces Remover
    if extraspaceremover == "on":
        analyzed = ""
        for index, char in enumerate(djtext):
            if not (djtext[index] == " " and index + 1 < len(djtext) and djtext[index + 1] == " "):
                analyzed = analyzed + char
        djtext = analyzed

    # 6. Agar koi bhi checkbox ON nahi hai toh error dikhayein
    if (removepunc != "on" and fullcaps != "on" and newlineremover != "on" and extraspaceremover != "on"):
        return HttpResponse("Error: Please select at least one option")

    params = {'purpose': 'Analyzed Text', 'analyzed_text': djtext}
    return render(request, 'analyze.html', params)