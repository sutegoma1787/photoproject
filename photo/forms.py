from django.forms import ModelForm
from .models import PhotoPost  

class PhotoPostForm(ModelForm):
    '''PhotoPostモデルのフォームクラス
    '''
    class Meta:
        '''フォームのメタ情報を設定するクラス
        '''
        # フォームのモデルにPhotoPostモデルを指定
        model = PhotoPost
        # フォームに表示するフィールドを指定
        fields = ['category', 'title', 'comment', 'image1', 'image2']