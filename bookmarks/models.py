# bookmarks/models.py
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Bookmark(models.Model):
    """
    북마크 모델
    """
    # 기존 필드들
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bookmarks',
        verbose_name='소유자'
    )
    title = models.CharField('제목', max_length=200)
    url = models.URLField('URL')
    description = models.TextField('설명', blank=True)

    # 새로 추가하는 필드
    is_public = models.BooleanField('공개 여부', default=True)
    # BooleanField: True 또는 False만 저장
    # default=True: 값을 안 넣으면 자동으로 True

    created_at = models.DateTimeField('생성일', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
