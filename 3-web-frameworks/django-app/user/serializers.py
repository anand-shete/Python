from django.db.migrations import serializer
from rest_framework import serializers


class QuestionSerializer(serializers.Serializer):
    """
    Common
    """
    id = serializers.IntegerField(read_only=True)
    username = serializers.CharField()


class QuestionSerializer2(serializers.ModelSerializer):
    """
    Serializers in Django handle
    1. validation and parsing (for _incoming requests_)
    2. Serialization which converts data to JSON (for _outgoing response_)
    """

    class Meta:
        """
        `Meta` class is needed for `ModelSerializer`

        `fields` are exported in DB query results
        `model`
        """

        fields = ("id", "question_text", "pub_date")
        # model = Question
