from django.template import loader
from django.http import HttpResponse
from django.shortcuts import render
from bboard.models import Bb, Rubric

from django.views.generic import CreateView
from bboard.forms import BbForm
from django.urls import reverse_lazy
import requests



#
# def index(request):
#     s = 'Список обьявлений\r\n\r\n\r\n'
#
#     for bb in Bb.objects.order_by('-published'):
#         s += bb.title + '\r\n' + bb.content + '\r\n\r\n'
#
#     return HttpResponse(s, content_type='text/plain; charset=utf-8')


# def index(request):
#     template = loader.get_template('index.html')
#
#     bbs = Bb.objects.order_by('-published')
#     context = {'bbs': bbs}
#
#
#     return HttpResponse(template.render(context, request))


# def index(request):
#     bbs = Bb.objects.order_by('-published')
#     context = {'bbs': bbs}
#
#     return render(request, 'index.html', context)


def index(request):
    bbs = list(Bb.objects.order_by('-published'))

    response = requests.get('https://jsonplaceholder.typicode.com/todos/')
    if response.status_code == 200:
        todos = response.json()[:10]
    else:
        todos = []

    for todo in todos:
        bbs.append({
            'title': todo['title'].capitalize(),
            'content': f"Статус: {'Выполнено' if todo['completed'] else 'Не выполнено'}",
            'published': '2026-02-05 22:00:00'
        })

    for todo in todos:
        print(f"ID: {todo['id']}, Title: {todo['title']}, Completed: {todo['completed']}")

    return render(request, 'index.html', {'bbs': bbs})

def by_rubric(request, rubric_id):
    bbs = Bb.objects.filter(rubric=rubric_id)
    rubrics = Rubric.objects.all()
    current_rubric = Rubric.objects.get(pk=rubric_id)

    context = {
        'bbs': bbs,
        'rubrics': rubrics,
        'current_rubric': current_rubric
    }
    return render(request, 'by_rubric.html', context)

class BbCreateView(CreateView):
    template_name = 'create.html'
    form_class = BbForm
    success_url = reverse_lazy('bboard:index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context
