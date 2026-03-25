from django.db import models

# Create your models here.
class Escola(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome
    
    
class Professor(models.Model):
    nome = models.CharField(max_length=100)
    materia = models.CharField(max_length=100)
    
    def __str__(self):
        return f'{self.nome} : {self.materia}'



class Turma(models.Model):
    nome = models.CharField(max_length=100)

    escola = models.ForeignKey(Escola , on_delete= models.CASCADE , related_name= "turmas")

    professor = models.OneToOneField(Professor, on_delete = models.CASCADE , related_name = "turmas") 

    def __str__(self):
        return self.nome


class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()

    turma = models.ForeignKey(Turma, on_delete= models.CASCADE , related_name= "alunos")

    def __str__(self):
        return self.nome
