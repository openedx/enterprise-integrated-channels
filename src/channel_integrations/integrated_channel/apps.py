"""
Enterprise Integrated Channel Django application initialization.
"""

from django.apps import AppConfig


class IntegratedChannelConfig(AppConfig):
    """
    Configuration for the Enterprise Integrated Channel Django application.
    """

    # Registers this app as an Open edX plugin, so that the LMS installs it and mounts
    # our URLs whenever this package is installed. See the entry points in pyproject.toml.
    plugin_app = {
        "url_config": {
            "lms.djangoapp": {
                # No namespace: these URLs have always been reversed by their bare names.
                "namespace": "",
                "relative_path": "plugin_urls",
            },
        },
    }
    name = 'channel_integrations.integrated_channel'
    verbose_name = "Enterprise Integrated Channels (Experimental)"
    label = 'channel_integration'

    def ready(self):
        """
        Register signal handlers, configure structured logging, and register social-auth pipeline steps.
        """
        # pylint: disable=import-outside-toplevel, unused-import
        from channel_integrations.integrated_channel import signals
        from channel_integrations.integrated_channel.pipeline import register_pipeline_steps
        from channel_integrations.integrated_channel.structured_logging import configure_structured_logging

        configure_structured_logging()
        register_pipeline_steps()
