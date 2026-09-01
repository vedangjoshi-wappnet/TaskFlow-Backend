from pathlib import Path
from jinja2 import Environment, FileSystemLoader

TEMPLATE_DIR = Path(__file__).parent / "templates"

environment = Environment(
    loader=FileSystemLoader(TEMPLATE_DIR)
)

def render_template(
    template_name: str,
    **context
) -> str:

    template = environment.get_template(template_name)

    return template.render(**context)