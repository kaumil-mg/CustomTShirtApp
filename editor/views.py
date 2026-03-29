from django.shortcuts import render

def editor_view(request):
    return render(request, 'editor/fabric_canvas.html')
