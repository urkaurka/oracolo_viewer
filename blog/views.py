from django.shortcuts import render, get_object_or_404
from blog.models import Post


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
