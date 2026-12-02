"""Builders for blog post bodies: Gutenberg blocks, classic HTML and shortcodes.

Image tokens are resolved by seed-blog.php:
  %%IMGID:file.jpg%%  → attachment ID
  %%IMGURL:file.jpg%% → attachment URL
"""
import json


def P(t):
    return f"<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->"


def H(t, level=2):
    attrs = "" if level == 2 else f' {{"level":{level}}}'
    return f'<!-- wp:heading{attrs} -->\n<h{level} class="wp-block-heading">{t}</h{level}>\n<!-- /wp:heading -->'


def UL(items, ordered=False):
    tag = "ol" if ordered else "ul"
    attrs = ' {"ordered":true}' if ordered else ""
    lis = "".join(f"<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->" for i in items)
    return f'<!-- wp:list{attrs} -->\n<{tag} class="wp-block-list">{lis}</{tag}>\n<!-- /wp:list -->'


def IMG(file, caption="", alt=""):
    cap = f'<figcaption class="wp-element-caption">{caption}</figcaption>' if caption else ""
    return (f'<!-- wp:image {{"id":%%IMGID:{file}%%,"sizeSlug":"large","linkDestination":"none"}} -->\n'
            f'<figure class="wp-block-image size-large"><img src="%%IMGURL:{file}%%" alt="{alt}" class="wp-image-%%IMGID:{file}%%"/>{cap}</figure>\n'
            f'<!-- /wp:image -->')


def EXT_IMG(url, alt=""):
    """Hot-linked image (not in the media library)."""
    return (f'<!-- wp:image {{"sizeSlug":"large"}} -->\n<figure class="wp-block-image size-large"><img src="{url}" alt="{alt}"/></figure>\n'
            f'<!-- /wp:image -->')


def QUOTE(t, cite=""):
    c = f"<cite>{cite}</cite>" if cite else ""
    return (f'<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n<p>{t}</p>\n'
            f'<!-- /wp:paragraph -->{c}</blockquote>\n<!-- /wp:quote -->')


def TABLE(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<!-- wp:table -->\n<figure class="wp-block-table"><table><thead><tr>{th}</tr></thead>'
            f'<tbody>{trs}</tbody></table></figure>\n<!-- /wp:table -->')


def COLUMNS(*cols):
    inner = "".join(
        f'<!-- wp:column -->\n<div class="wp-block-column">{c}</div>\n<!-- /wp:column -->' for c in cols)
    return f'<!-- wp:columns -->\n<div class="wp-block-columns">{inner}</div>\n<!-- /wp:columns -->'


def EMBED(url, provider="youtube"):
    a = json.dumps({"url": url, "type": "video", "providerNameSlug": provider, "responsive": True})
    return (f'<!-- wp:embed {a} -->\n<figure class="wp-block-embed is-type-video is-provider-{provider} wp-block-embed-{provider}">'
            f'<div class="wp-block-embed__wrapper">\n{url}\n</div></figure>\n<!-- /wp:embed -->')


def BUTTON(label, url):
    return (f'<!-- wp:buttons -->\n<div class="wp-block-buttons"><!-- wp:button -->\n<div class="wp-block-button">'
            f'<a class="wp-block-button__link wp-element-button" href="{url}">{label}</a></div>\n<!-- /wp:button --></div>\n<!-- /wp:buttons -->')


def SEP():
    return '<!-- wp:separator -->\n<hr class="wp-block-separator has-alpha-channel-opacity"/>\n<!-- /wp:separator -->'


def MORE():
    return "<!-- wp:more -->\n<!--more-->\n<!-- /wp:more -->"


def HTML(raw):
    return f"<!-- wp:html -->\n{raw}\n<!-- /wp:html -->"


def doc(*parts):
    return "\n\n".join(parts)
