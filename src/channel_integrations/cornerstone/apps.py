"""
Enterprise Integrated Channel Cornerstone Django application initialization.
"""

from django.apps import AppConfig


class CornerstoneConfig(AppConfig):
    """
    Configuration for the Enterprise Integrated Channel Cornerstone Django application.
    """

    # Registers this app as an Open edX plugin, so that the LMS installs it
    # whenever this package is installed. See the entry points in pyproject.toml.
    plugin_app: dict = {}
    name = 'channel_integrations.cornerstone'
    verbose_name = "Enterprise Cornerstone Integration (Experimental)"
    label = 'cornerstone_channel'
