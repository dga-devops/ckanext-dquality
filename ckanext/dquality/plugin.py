from importlib.metadata import version, PackageNotFoundError
import ckan.plugins as plugins
import ckan.plugins.toolkit as toolkit
from logging import getLogger
from ckanext.dquality import blueprint
from ckanext.dquality.cli import cli


log = getLogger(__name__)

def get_version():
    try:
        return version("ckanext-dquality")
    except PackageNotFoundError:
        # package is not installed
        return "unknown"

@toolkit.chained_action
@toolkit.side_effect_free
def custom_status_show(original_status_show, context, data_dict):
    toolkit.check_access("status_show", context, data_dict)

    original_status = original_status_show(context, data_dict)

    status = {}

    for key, value in original_status.items():
        status[key] = value

        if key == "ckan_version":
            status["dquality_version"] = get_version()

    status.setdefault("dquality_version", get_version())

    return status



class dqualityPlugin(plugins.SingletonPlugin):
    plugins.implements(plugins.IConfigurer)
    plugins.implements(plugins.IBlueprint)
    plugins.implements(plugins.IClick)
    plugins.implements(plugins.IActions)

    # IClick
    def get_commands(self):
        return cli.get_commands()

    # IActions
    def get_actions(self):
        return {
            'status_show': custom_status_show,
        }

    # IConfigurer
    def update_config(self, config_):
        toolkit.add_template_directory(config_, 'templates')
        toolkit.add_public_directory(config_, 'public')
        toolkit.add_resource('assets',
            'dquality')
    
    # IBlueprint
    def get_blueprint(self):
        return blueprint.qa


