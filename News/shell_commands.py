# Import
from django.contrib.auth.models import User
from news.models import Author, Category, Post, PostCategory, Comment

# 1. Создать двух пользователей
user1 = User.objects.create_user('user1')
user2 = User.objects.create_user('user2')

# 2. Создать два объекта модели Author, связанные с пользователями.
author1 = Author.objects.create(user=user1)
author2 = Author.objects.create(user=user2)

# 3. Добавить 4 категории в модель Category.
category1 = Category.objects.create(name='Sports')
category2 = Category.objects.create(name='Politics')
category3 = Category.objects.create(name='Education')
category4 = Category.objects.create(name='Technology')

# 4. Добавить 2 статьи и 1 новость.
post1 = Post.objects.create(
    author=author1,
    post_type='article',
    title='First Article',
    text='This is the text of the first article. It contains some interesting information about various topics that might be relevant to our readers. The content should be engaging and informative, providing value to those who take the time to read it.'
)

post2 = Post.objects.create(
    author=author2,
    post_type='article',
    title='Second Article',
    text='Another piece of content for our portal. This article explores different aspects of modern life and how technology is changing the way we interact with the world around us. The discussion includes examples from recent studies and expert opinions.'
)

post3 = Post.objects.create(
    author=author1,
    post_type='news',
    title='Breaking News',
    text='Important news event just happened! This breaking news story covers the latest developments in a situation that is unfolding right now. We will continue to update this story as more information becomes available to our reporters on the ground.'
)

# 5. Присвоить им категории (как минимум в одной статье/новости должно быть не меньше 2 категорий).
post1.categories.add(category1, category2)
post2.categories.add(category3)
post3.categories.add(category1, category4)

# 6. Создать как минимум 4 комментария к разным объектам модели Post (в каждом объекте должен быть как минимум один комментарий).
comment1 = Comment.objects.create(post=post1, user=user1, text='Great article!')
comment2 = Comment.objects.create(post=post2, user=user2, text='I disagree with some points.')
comment3 = Comment.objects.create(post=post3, user=user1, text='This is breaking indeed!')
comment4 = Comment.objects.create(post=post1, user=user2, text='Looking forward to more.')

# 7. Применяя функции like() и dislike() к статьям/новостям и комментариям, скорректировать рейтинги этих объектов.
post1.like()
post1.like()
post1.dislike()
post2.like()
post3.dislike()
post3.dislike()

comment1.like()
comment1.like()
comment2.dislike()
comment3.like()
comment4.like()
comment4.dislike()

# 8. Обновить рейтинги пользователей.
author1.update_rating()
author2.update_rating()

# 9. Вывести username и рейтинг лучшего пользователя (применяя сортировку и возвращая поля первого объекта).
best_author = Author.objects.all().order_by('-rating').first()
print(f"Best author: {best_author.user.username}, rating: {best_author.rating}")

# 10. Вывести дату добавления, username автора, рейтинг, заголовок и превью лучшей статьи, основываясь на лайках/дислайках к этой статье.
best_post = Post.objects.all().order_by('-rating').first()
print(f"Best post: {best_post.created_at}, {best_post.author.user.username}, {best_post.rating}, {best_post.title}, {best_post.preview()}")

# 11. Вывести все комментарии (дата, пользователь, рейтинг, текст) к этой статье.
comments = Comment.objects.filter(post=best_post).order_by('created_at')
for comment in comments:
    print(f"{comment.created_at}, {comment.user.username}, {comment.rating}, {comment.text}")