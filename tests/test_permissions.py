from cms.api import add_plugin
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType

from djangocms_alias.cms_plugins import Alias
from djangocms_alias.models import Alias as AliasModel
from djangocms_alias.utils import is_versioning_enabled

from .base import BaseAliasPluginTestCase


class AliasPermissionsTestCase(BaseAliasPluginTestCase):
    def test_can_create_alias_superuser(self):
        self.assertTrue(
            Alias.can_create_alias(
                self.get_superuser(),
                [self.plugin],
            ),
        )

    def test_can_create_alias_standard_user(self):
        self.assertFalse(
            Alias.can_create_alias(
                self.get_standard_user(),
                [self.plugin],
            ),
        )

    def test_can_create_alias_staff_no_permissions(self):
        self.assertFalse(
            Alias.can_create_alias(
                self.get_staff_user_with_no_permissions(),
                [self.plugin],
            ),
        )

    def test_can_create_alias_staff_partial_permissions(self):
        user = self.get_staff_user_with_no_permissions()
        user.user_permissions.add(
            Permission.objects.get(
                content_type=ContentType.objects.get_for_model(
                    AliasModel,
                ),
                codename="add_alias",
            )
        )
        user.user_permissions.add(
            Permission.objects.get(
                content_type=ContentType.objects.get_for_model(
                    Alias.model,
                ),
                codename="add_aliasplugin",
            )
        )
        alias = self._create_alias(self.placeholder.get_plugins())
        add_plugin(
            self.placeholder,
            Alias,
            language=self.language,
            alias=alias,
        )
        self.assertFalse(
            Alias.can_create_alias(
                user,
                self.placeholder.get_plugins(),
            ),
        )

    def test_can_create_alias_staff_enough_permissions(self):
        user = self.get_staff_user_with_std_permissions()
        user.user_permissions.add(
            Permission.objects.get(
                content_type=ContentType.objects.get_for_model(
                    AliasModel,
                ),
                codename="add_alias",
            )
        )
        self.add_global_permission(user, can_change=True)
        self.assertTrue(
            Alias.can_create_alias(
                user,
                self.placeholder.get_plugins(),
            ),
        )

    def _get_user_with_alias_and_plugin_permissions(self):
        """Staff user holding all model permissions to create aliases and to replace
        plugins by them, but no (page) permission to change any page."""
        user = self.get_staff_user_with_std_permissions()
        for codename in ("add_alias", "add_aliascontent", "change_aliascontent", "add_aliasplugin"):
            self.add_permission(user, codename)
        return user

    def test_can_create_alias_requires_change_permission_on_source(self):
        user = self._get_user_with_alias_and_plugin_permissions()
        self.assertFalse(self.page.has_change_permission(user))

        self.assertFalse(Alias.can_create_alias(user, [self.plugin]))
        self.assertFalse(Alias.can_create_alias(user, list(self.placeholder.get_plugins())))

        self.add_page_permission(user, self.page, can_change=True)
        user = type(user).objects.get(pk=user.pk)  # Clear permission caches
        self.assertTrue(Alias.can_create_alias(user, [self.plugin]))

    def test_can_create_alias_replace_requires_change_permission_on_source(self):
        user = self._get_user_with_alias_and_plugin_permissions()
        placeholder = self.placeholder
        if is_versioning_enabled():
            placeholder = self._get_draft_page_placeholder()
        plugin = add_plugin(placeholder, "TextPlugin", language=self.language, body="test")

        self.assertFalse(Alias.can_create_alias(user, [plugin], replace=True))

        self.add_page_permission(user, self.page, can_change=True)
        user = type(user).objects.get(pk=user.pk)  # Clear permission caches
        self.assertTrue(Alias.can_create_alias(user, [plugin], replace=True))

    def test_can_create_alias_checks_one_shot_iterables(self):
        user = self._get_user_with_alias_and_plugin_permissions()

        self.assertFalse(Alias.can_create_alias(user, iter([self.plugin])))
        self.assertFalse(Alias.can_create_alias(user, (plugin for plugin in [self.plugin])))

    def test_can_create_alias_checks_each_source_placeholder(self):
        user = self._get_user_with_alias_and_plugin_permissions()
        self.add_page_permission(user, self.page, can_change=True)
        other_page = self._create_page("other")
        other_plugin = add_plugin(
            other_page.get_placeholders(self.language).get(slot="content"),
            "TextPlugin",
            language=self.language,
            body="restricted",
        )

        self.assertTrue(Alias.can_create_alias(user, [self.plugin]))
        self.assertFalse(Alias.can_create_alias(user, [self.plugin, other_plugin]))

    def test_can_detach_requires_change_permission_on_target(self):
        user = self._get_user_with_alias_and_plugin_permissions()
        alias = self._create_alias(self.placeholder.get_plugins())
        placeholder = self.placeholder
        if is_versioning_enabled():
            placeholder = self._get_draft_page_placeholder()
        plugins = alias.get_placeholder(self.language).get_plugins()

        self.assertFalse(Alias.can_detach(user, placeholder, plugins))

        self.add_page_permission(user, self.page, can_change=True)
        user = type(user).objects.get(pk=user.pk)  # Clear permission caches
        self.assertTrue(Alias.can_detach(user, placeholder, plugins))

    def test_can_detach_no_permission(self):
        user = self.get_staff_user_with_no_permissions()
        alias = self._create_alias(self.placeholder.get_plugins())
        self.assertFalse(
            Alias.can_detach(
                user,
                self.placeholder,
                alias.get_placeholder(self.language).get_plugins(),
            ),
        )

    def test_can_detach_has_permission(self):
        user = self.get_staff_user_with_std_permissions()
        self.add_global_permission(user, can_change=True)
        alias = self._create_alias(self.placeholder.get_plugins())
        placeholder = self.placeholder
        if is_versioning_enabled():
            placeholder = self._get_draft_page_placeholder()
        self.assertTrue(
            Alias.can_detach(
                user,
                placeholder,
                alias.get_placeholder(self.language).get_plugins(),
            ),
        )
