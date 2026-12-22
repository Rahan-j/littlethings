from django.urls import path
from .views import QuestListView 

urlpatterns = [
    path("quests/", QuestListView.as_view(), name="quest-list"),
] 