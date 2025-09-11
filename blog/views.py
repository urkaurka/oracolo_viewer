from django.shortcuts import render, get_object_or_404
from blog.models import Post

from django.views.decorators.csrf import csrf_exempt

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../codebase')))

from keyword_extractor import KeywordExtractor


def post_list(request):
    posts = Post.objects.all()
    return render(request, 'blog/post_list.html',
                  {
                      'posts': posts[:20],
                      'nr_posts': len(posts),
                  })


def post_detail(request, external_id: int):
    post = get_object_or_404(Post, external_id=external_id)
    return render(request, 'blog/post_detail.html',
                  {'post': post})


@csrf_exempt
def repeat_string(request):
    value = ''
    if request.method == 'POST':
        question = request.POST.get('input_text', '')
        ke = KeywordExtractor(question)
        results = ke.extract_keywords()
    return render(request, 'blog/repeat_string.html', {'result': results, 'value': value})
