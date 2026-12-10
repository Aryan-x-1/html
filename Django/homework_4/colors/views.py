from django.shortcuts import render
from .forms import ColorForm

def color_view(request):
    if request.method == 'POST':
        form = ColorForm(request.POST)
        if form.is_valid():
            return render(request, 'result.html', {
                'name': form.cleaned_data['name'],
                'color': form.cleaned_data['color'],
                'formData': request.POST
            })
        return render(request, 'index.html', {'form': form})
    return render(request, 'index.html')