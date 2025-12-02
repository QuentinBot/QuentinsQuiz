from flask import Flask
import os


def create_app():
    """Create and configure the Flask app."""
    # Ensure templates in the project-level `templates/` directory are found.
    pkg_dir = os.path.abspath(os.path.dirname(__file__))
    project_templates = os.path.normpath(os.path.join(pkg_dir, "..", "templates"))
    app = Flask(__name__, template_folder=project_templates)
    # NOTE: replace this in production with a secure random value
    app.secret_key = "change-me"

    # Import and register routes (they use the app instance)
    from . import routes  # noqa: F401
    # routes defines a Blueprint `bp` (geogame.bp)
    app.register_blueprint(routes.bp)

    return app
