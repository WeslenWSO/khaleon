import re

from django import template

register = template.Library()


@register.filter
def split_title(value):
    """Divide um título em (início, destaque) para o bloco colorido do hero.

    Usa o travessão como separador quando existe; senão, destaca a metade final.
    """
    text = str(value or "").strip()
    parts = re.split(r"\s+[—–-]\s+", text, maxsplit=1)
    if len(parts) == 2:
        return parts
    words = text.split()
    middle = len(words) // 2
    return [" ".join(words[:middle]), " ".join(words[middle:])]
