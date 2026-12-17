from django.views.generic import TemplateView
from django.shortcuts import render

class HomePageView(TemplateView):
    template_name = "homepage/index.html"


def page_not_found(request, exception):
    """
    Обработчик ошибки 404.
    Возвращает кастомную страницу, если она есть, или стандартный ответ.
    """
    try:
        return render(request, 'homepage/404.html', status=404)
    except Exception:
        # Если шаблона 404.html нет, возвращаем простой текст
        from django.http import HttpResponse
        return HttpResponse("404 - Страница не найдена", status=404)
