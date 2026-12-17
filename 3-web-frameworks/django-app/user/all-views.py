import json

from .models import Question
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
def users_list(request):
    """
    `@csrf_exempt` is used to bypass session-based CSRF checks on this view
    """

    if request.method == "GET":
        print("query param:", list(request.GET))
        pass

    if request.method == "POST":
        pass

    return render(request, "user/index.html", {"name": "Anand"})

    # return JsonResponse({"questions": list(question.values())}, status=200)

    # json_string = json.dumps({"questions": list(question.values())})
    # return HttpResponse(json_string, content_type="application/json", status=200)


# 2. Django Class based views
class QuestionView1(View):
    """
    Class based view require class methods like `get()` for GET request, `post()`, `put()`, etc.

    template to render must be inside templates/ directory of same app when `APP_DIRS` is set to True (default)
    """

    def get(self, request, question_id):
        question = Question.objects.all()
        return render(request, "users/test_page.html", {
                      "question": list(question.values()),
                      "title": "Django Class Based views"
                      })

    def post(self, request, data):
        pass


# 3. Django Generic Class Based View
class QuestionView2(generic.DetailView):
    """
    Refer to https://ccbv.co.uk
    `DetailView` only returns a single object

    - The URL param must be called `pk`
    - The template should be named `modelname_detail.html`
    - The data context will be called `object`
    """

    model = Question
    template_name = "users/test_page.html"
    pk_url_kwarg = "question_id"


# 4. DRF function based views
@api_view(['GET', 'POST'])
def question_view2(request, question_id):
    """
    DRF `@api_view` decorator can be used to create function based views
    """

    if request.method == "GET":
        questions = Question.objects.all()

        serializer = QuestionSerializer(questions, many=True)

        return Response(serializer.data)

    if request.method == "POST":
        pass


# 5. DRF Class Based Views
class QuestionView3(APIView):

    def get(self, request):
        questions = Question.objects.all()
        seriazlier = QuestionSerializer(questions, many=True)

        return Response(seriazlier.data)


# 6. DRF Generic API Views
class QuestionView4(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)


# 7. DRF Concrete view classess
class QuestionView5(generics.ListCreateAPIView):
    """
    DRF concrete view classes like `ListAPIView`, `RetrieveAPIView`, `ListCreateAPIView`, etc. are used
    **Used when full automation given by Viewsets seems overkill**
    """

    queryset = Question.objects.all()
    serializer_class = QuestionSerializer


# 8. DRF ViewSet(base class) /ModelViewSet(automated)
class QuestionView6(viewsets.ModelViewSet):
    """
    DRF ModelViewSet combines all CRUD operations into a single class
    **Used with modern APIs to connect React, mobile apps and third party services**
    """

    queryset = Question.objects.all()
    # serializer_class = QuestionSerializer(question)
