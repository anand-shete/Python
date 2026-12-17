import json

from .serializers import QuestionSerializer
from rest_framework import viewsets, mixins, generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from django.shortcuts import render
from django.views import View, generic
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse


# 1. Django Function Based Views
@csrf_exempt
def user_manage(request):
    """
    `@csrf_exempt` is used to bypass session-based CSRF checks on this view
    """

    if request.method == "GET":
        print("query param:", list(request.GET))
        pass

    if request.method == "POST":
        pass

    return render(request, "user/signup.html", {"name": "Anand"})

    # return JsonResponse({"questions": list(question.values())}, status=200)

    # json_string = json.dumps({"questions": list(question.values())})
    # return HttpResponse(json_string, content_type="application/json", status=200)


def user_login(request):
    return render(request, "user/login.html")


# 7. DRF Concrete view classess
# class QuestionView5(generics.ListCreateAPIView):
#     """
#     DRF concrete view classes like `ListAPIView`, `RetrieveAPIView`, `ListCreateAPIView`, etc. are used
#     **Used when full automation given by Viewsets seems overkill**
#     """

#     queryset = Question.objects.all()
#     serializer_class = QuestionSerializer


# # 8. DRF ViewSet(base class) /ModelViewSet(automated)
# class QuestionView6(viewsets.ModelViewSet):
#     """
#     DRF ModelViewSet combines all CRUD operations into a single class
#     **Used with modern APIs to connect React, mobile apps and third party services**
#     """

#     queryset = Question.objects.all()
#     # serializer_class = QuestionSerializer(question)
