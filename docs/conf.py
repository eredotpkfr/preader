import contextlib
import inspect
import re

from importlib.metadata import version as get_version
from pathlib import PurePath

import preader

project = "preader"
author = "Erdoğan Yoksul"
copyright = "2026, Erdoğan Yoksul"

release = get_version("preader")
version = ".".join(release.split(".")[:2])

extensions = ["sphinx.ext.autodoc", "sphinx.ext.intersphinx", "sphinx_copybutton"]

autodoc_member_order = "bysource"
autodoc_typehints = "signature"
autodoc_class_signature = "separated"

intersphinx_mapping = {"python": ("https://docs.python.org/3", None)}

nitpicky = True
default_role = "literal"

html_theme = "furo"
html_theme_options = {
    "source_repository": "https://github.com/eredotpkfr/preader",
    "source_branch": "main",
    "source_directory": "docs/",
}

pygments_style = "friendly"
pygments_dark_style = "monokai"


PREADER_CLASSES = {name for name, obj in vars(preader).items() if isinstance(obj, type)}


def build_defaults():
    defaults = {}

    for cls_name in PREADER_CLASSES:
        cls = getattr(preader, cls_name)

        with contextlib.suppress(TypeError):
            inst = cls()

            for name, param in inspect.signature(cls).parameters.items():
                val = getattr(inst, name, ...)

                if param.default is not ... or isinstance(val, PurePath):
                    continue

                defaults[name] = repr(val)

    for attr in dir(preader):
        if attr.startswith("DEFAULT_"):
            val = getattr(preader, attr)
            key = attr.removeprefix("DEFAULT_").lower()

            if type(val).__name__ in PREADER_CLASSES:
                defaults[key] = f"{type(val).__name__}()"
            else:
                defaults[key] = repr(val)

    return defaults


DEFAULTS = build_defaults()
INTRADOC_RE = re.compile(r"\[`(\w+)`\]")


def resolve_ellipsis(m):
    return f"{m[1]}={DEFAULTS[m[1]]}" if m[1] in DEFAULTS else m[0]


def resolve_intradoc(m):
    return f":class:`~preader.{m[1]}`" if m[1] in PREADER_CLASSES else m[0]


def fix_signature(app, what, name, obj, options, sig, ret):
    if sig is None:
        return None

    if what == "method" and name.endswith(".__new__"):
        cls = getattr(preader, name.rsplit(".", 2)[-2], None)

        if cls is not None:
            with contextlib.suppress(ValueError, TypeError):
                sig = str(inspect.signature(cls))

    fixed = re.sub(r"(\w+)=Ellipsis", resolve_ellipsis, sig)

    return fixed, ret


def fix_docstring(app, what, name, obj, options, lines):
    for i, line in enumerate(lines):
        lines[i] = INTRADOC_RE.sub(resolve_intradoc, line)


def setup(app):
    app.connect("autodoc-process-signature", fix_signature)
    app.connect("autodoc-process-docstring", fix_docstring)
