# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Equipos(models.Model):
    id_equipo = models.AutoField(primary_key=True)
    nombre_equipo = models.CharField(unique=True, max_length=100, blank=True, null=True)
    fecha_creacion = models.DateTimeField(blank=True, null=True)
    id_capitan = models.ForeignKey('Usuarios', models.DO_NOTHING, db_column='id_capitan')

    class Meta:
        managed = False
        db_table = 'equipos'


class Inscripciones(models.Model):
    id_inscripcion = models.AutoField(primary_key=True)
    id_equipo = models.ForeignKey(Equipos, models.DO_NOTHING, db_column='id_equipo', blank=True, null=True)
    id_torneos = models.ForeignKey('Torneos', models.DO_NOTHING, db_column='id_torneos', blank=True, null=True)
    fecha_inscripcion = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'inscripciones'


class Miembros(models.Model):
    id_miembros = models.AutoField(primary_key=True)
    id_usuario = models.IntegerField(blank=True, null=True)
    id_equipo = models.IntegerField(blank=True, null=True)
    fecha_union = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'miembros'


class Torneos(models.Model):
    id_torneos = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    juego = models.CharField(max_length=100)
    fecha_inicio = models.DateTimeField()
    fecha_fin = models.DateTimeField()
    premio = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'torneos'


class Usuarios(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100, blank=True, null=True)
    email = models.CharField(unique=True, max_length=150, blank=True, null=True)
    nickname = models.CharField(unique=True, max_length=150, blank=True, null=True)
    fecha_registro = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'usuarios'