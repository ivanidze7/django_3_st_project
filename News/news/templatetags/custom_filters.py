from django import template

register = template.Library()

@register.filter()
def censor(value):
    unwanted_words = ['сволочь', 'мудила', 'придурок']
    for word in unwanted_words:
        value = value.replace(word, word[0] + '*'*(len(word)-1))
    return value