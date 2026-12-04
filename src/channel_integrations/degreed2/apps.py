# -*- coding: utf-8 -*-
"""
Enterprise Integrated Channel Degreed2 Django application initialization.
"""

from django.apps import AppConfig


class Degreed2Config(AppConfig):
    """
    Configuration for the Enterprise Integrated Channel Degreed2 Django application.
    """

    # Registers this app as an Open edX plugin, so that the LMS installs it
    # whenever this package is installed. See the entry points in pyproject.toml.
    plugin_app: dict = {}
    name = 'channel_integrations.degreed2'
    verbose_name = "Enterprise Degreed2 Integration (Experimental)"
    oauth_api_path = "/oauth/token"
    courses_api_path = "/api/v2/content/courses"
    completions_api_path = "/api/v2/completions"
    skill_api_path = "api/v2/content/{contentId}/relationships/skills"
    label = 'degreed2_channel'
