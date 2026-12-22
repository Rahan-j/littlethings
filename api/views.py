from rest_framework.views import APIView
from rest_framework.response import Response
from quests.models import Quest 
from .serializers import QuestSerializer 



class QuestListView(APIView):
    
    def get(self, request): 
        quests = Quest.objects.all() 
        serializer = QuestSerializer(quests, many=True) 

        return Response(serializer.data)

    def post(self, request): 
        data = request.data
        serializer = QuestSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)
        