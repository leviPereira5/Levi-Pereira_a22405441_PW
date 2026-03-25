from django.db import models

class Ginasio(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Personal(models.Model):
    nome = models.CharField(max_length=100)

    ginasio = models.ForeignKey(
        Ginasio,
        on_delete=models.CASCADE,
        related_name="pts"
    )

    def __str__(self):
        return self.nome


class Membro(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()

    ginasio = models.ForeignKey(
        Ginasio,
        on_delete=models.CASCADE,
        related_name="membros"
    )

    def __str__(self):
        return self.nome


class Sessao(models.Model):
    data = models.DateField()
    hora = models.TimeField()

    membro = models.ForeignKey(
        Membro,
        on_delete=models.CASCADE,
        related_name="sessoes"
    )

    pt = models.ForeignKey(
        Personal,
        on_delete=models.CASCADE,
        related_name="sessoes"
    )

    class Meta:
        unique_together = ('pt', 'data', 'hora')

    def __str__(self):
        return f"{self.membro} com {self.pt} em {self.data} às {self.hora}"