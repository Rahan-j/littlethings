from django.db import models


from django.db import models


class Quest(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=100)
    status = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class QuestStep(models.Model):
    quest = models.ForeignKey(
        Quest,
        on_delete=models.CASCADE,
        related_name="steps"
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    step_number = models.PositiveIntegerField()
    is_completed = models.BooleanField(default=False)

    class Meta:
        ordering = ["step_number"]
        unique_together = ["quest", "step_number"]

    def __str__(self):
        return f"{self.quest.title} - Step {self.step_number}"


class Reward(models.Model):
    REWARD_TYPES = [
        ("coin", "Coin"),
        ("item", "Item"),
        ("ability", "Ability"),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    reward_type = models.CharField(max_length=20, choices=REWARD_TYPES)
    is_consumable = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class QuestReward(models.Model):
    quest = models.ForeignKey(
        Quest,
        on_delete=models.CASCADE,
        related_name="rewards"
    )
    reward = models.ForeignKey(
        Reward,
        on_delete=models.CASCADE,
        related_name="quest_rewards"
    )
    quantity = models.PositiveIntegerField(default=1)
    quest_step = models.ForeignKey(
        QuestStep,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="rewards"
    )

    def __str__(self):
        return f"{self.reward.name} - {self.quest.title}"


class RewardEffect(models.Model):
    reward = models.ForeignKey(
        Reward,
        on_delete=models.CASCADE,
        related_name="effects"
    )
    name = models.CharField(max_length=100)
    description = models.TextField()
    effect_type = models.CharField(max_length=50)
    effect_value = models.IntegerField(default=0)

    def __str__(self):
        return self.name


class RewardUsage(models.Model):
    reward = models.ForeignKey(
        Reward,
        on_delete=models.CASCADE,
        related_name="usages"
    )
    location = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return f"{self.reward.name} - {self.location}"
