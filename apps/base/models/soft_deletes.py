from django.db import models
from django.utils import timezone


class SoftDeleteQuerySet(models.QuerySet):
    """ QuerySet для массового мягкого удаления, восстановления и полного удаления """

    def delete(self):
        """ Мягкое массовое удаление (проставляет deleted_at всем объектам в выборке) """
        return super().update(deleted_at=timezone.now())

    def hard_delete(self):
        """ Физическое удаление записей из базы данных """
        return super().delete()

    def restore(self):
        """ Восстановление мягко удаленных записей (сбрасывает deleted_at в None) """
        return super().update(deleted_at=None)

    def alive(self):
        """ Только активные (не удаленные) записи """
        return self.filter(deleted_at__isnull=True)

    def dead(self):
        """ Только мягко удаленные записи """
        return self.filter(deleted_at__isnull=False)


class SoftDeleteManager(models.Manager):
    """ Менеджер по умолчанию: скрывает удаленные записи и поддерживает soft delete / restore """

    def get_queryset(self):
        return SoftDeleteQuerySet(self.model, using=self._db).alive()

    def restore(self):
        """ Позволяет вызывать восстановление напрямую через менеджер (например, all_objects.restore()) """
        return SoftDeleteQuerySet(self.model, using=self._db).dead().restore()
