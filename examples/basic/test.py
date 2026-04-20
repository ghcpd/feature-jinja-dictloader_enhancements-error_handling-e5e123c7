from jinja2 import Environment
from jinja2.loaders import DictLoader


def add_comment_header(name, source):
    """Preprocessor that adds a comment identifying the template source."""
    return "{# source: " + name + " #}\n" + source


# Template source definitions - insertion order is preserved by DictLoader
# for predictable template discovery and compilation.
templates = {
    "child.html": """\
{% extends default_layout or 'default.html' %}
{% import 'helpers.html' as helpers %}
{% macro get_the_answer() %}42{% endmacro %}
{% set title = page_title | default('Hello World') %}
{% block body %}
    {{ get_the_answer() }}
    {{ helpers.conspirate() }}
    {% if site_name %}
    <footer>{{ site_name }}</footer>
    {% endif %}
{% endblock %}
""",
    "default.html": """\
<!doctype html>
<title>{{ title }}</title>
{% block body %}{% endblock %}
""",
    "helpers.html": """\
{% macro conspirate() %}23{% endmacro %}
""",
    "greeting.html": """\
<p>Hello, {{ user_name }}! Welcome to {{ site_name }}.</p>
""",
}

# Per-template default variables provide sensible defaults for each
# template without polluting the global environment namespace.
defaults = {
    "child.html": {
        "site_name": "Example Site",
        "page_title": "Welcome",
    },
    "greeting.html": {
        "user_name": "Guest",
        "site_name": "Example Site",
    },
}

env = Environment(
    loader=DictLoader(
        templates,
        preprocessor=add_comment_header,
        template_defaults=defaults,
    )
)

# List available templates - preserves insertion order from the dict
print("Available templates (in definition order):")
for name in env.list_templates():
    print(f"  - {name}")
print()

# Render child template using per-template defaults
tmpl = env.get_template("child.html")
print(f"Template: {tmpl.name}, File: {tmpl.filename}")
print("--- Default rendering ---")
print(tmpl.render())

# Render greeting template with overridden user_name
greeting = env.get_template("greeting.html")
print("--- Greeting with default ---")
print(greeting.render())
print("--- Greeting with override ---")
print(greeting.render(user_name="Alice"))
