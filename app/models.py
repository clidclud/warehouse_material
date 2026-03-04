from django.db import models


class App(models.Model):

    nomenclature = models.CharField("Номенклатура", max_length=255)
    quantity = models.PositiveIntegerField("Количество", null=True, blank=True)

    class Meta:
        verbose_name = "Склад материала"
        verbose_name_plural = "Склад материалов"

    def __str__(self):
        return f"{self.nomenclature} {self.quantity}"
