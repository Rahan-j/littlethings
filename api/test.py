from rest_framework.test import APITestCase
from rest_framework import status
from quests.models import Quest 


class QuestAPITest(APITestCase):

    def test_get_quests(self):
        response = self.client.get("/api/quests/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_create_quest(self):
        data = {
            "title": "Find the Lost Key",
            "description": "Find a lost key near the beach.",
            "location": "Beach",
            "status": False
        }

        response = self.client.post("/api/quests/", data)

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        ) 

        self.assertEqual(Quest.objects.count(), 1) 

        self.assertEqual(
            response.data["title"],
            data["title"]
        ) 
 
    def test_create_quest_without_title(self):
        data = {
        "description": "Find a lost key.",
        "location": "Beach",
        "status": False
        }

        response = self.client.post("/api/quests/", data)

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        ) 

        self.assertEqual(Quest.objects.count(), 0) 
