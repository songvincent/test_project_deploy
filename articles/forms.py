from django import forms

from .models import Article


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ["title", "content"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "请输入文章标题"}),
            "content": forms.Textarea(attrs={"rows": 14, "placeholder": "请输入文章内容"}),
        }
