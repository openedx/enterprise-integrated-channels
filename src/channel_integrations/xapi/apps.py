"""
Enterprise xAPI Django application initialization.
"""

from django.apps import AppConfig


class XAPIConfig(AppConfig):
    """
    Configuration for the xAPI Django application.
    """

    # Registers this app as an Open edX plugin, so that the LMS installs it
    # whenever this package is installed. See the entry points in pyproject.toml.
    plugin_app: dict = {}
    name = 'channel_integrations.xapi'
    verbose_name = "Enterprise xAPI Integration (Experimental)"
    label = 'xapi_channel'
