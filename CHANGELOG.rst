=========
Changelog
=========

3.2.1 (2026-12-11)
==================

* fix: Categories without aliases could not be selected in the "Create Alias" form and the alias admin (#407)
* fix: "Add category" link in the "Create Alias" form did not open a popup (#407)
* fix: Publishing or unpublishing an alias did not invalidate the page cache and the placeholder cache of the pages showing it (#408)
* fix: Pages with an alias plugin were not stored in the page cache when rendered for the first time (#409)
* fix: Creating an alias from a plugin or placeholder, and detaching an alias, did not check the user's permission to change the source or target placeholder (#414, `GHSA-vpm9-7cxc-qpxg <https://github.com/django-cms/djangocms-alias/security/advisories/GHSA-vpm9-7cxc-qpxg>`_)
* fix: Replacing a placeholder's content with an alias also moved the plugins of all other languages into the alias (#415)
* fix: "Aliases" toolbar menu entry could be placed before "Pages" or after "Administration", and was shown based on the category change permission instead of the alias view permission
* ci: Add Python 3.15 to the test matrix (#403)


3.2.0 (2026-08-28)
==================

* feat: Add djangocms-rest support by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/378
* feat: Clearer overview of alias usages in both the usage and delete view by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/377
* fix: Add induced migration by django-parler 2.4 by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/367
* fix: Refactor current site detection to respect the request object by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/371
* fix: Render Django 6.1 breadcrumb markup on the alias usage page by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/396
* fix: Use Django admin autocomplete widgets in alias plugin form by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/397

3.1.1 (2026-05-20)
==================

* fix: djangocms-versioning was not recognized for django CMS 5.0 or less

3.1.0 (2026-05-14)
==================

* feat: Add search box by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/333
* feat: Support djangocms-versioning contract by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/336
* feat: Allow slot-specific preview templates by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/345
* feat: add support for python 3.14 and replace django-fsm to django-fsm-2 by @vinitkumar in https://github.com/django-cms/djangocms-alias/pull/314
* fix: Show fallback languages in changelist view by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/334
* fix: Only add first-level alias as editable by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/347
* fix: Remove outdated django CMS select2 dependency by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/362
* doc: add short note about versioning (management command, doc website link) in README by @corentinbettiol in https://github.com/django-cms/djangocms-alias/pull/337
* docs: specify how to customize preview & edit alias template by @entuziaz in https://github.com/django-cms/djangocms-alias/pull/343

**New Contributors**

* @corentinbettiol made their first contribution in https://github.com/django-cms/djangocms-alias/pull/337
* @entuziaz made their first contribution in https://github.com/django-cms/djangocms-alias/pull/343

3.0.3 (2026-01-13)
==================

* fix: Admin complained about missing methods get_author and get_modified_date by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/307
* fix: If static alias has no name, use static code as name by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/326


3.0.2 (2025-10-08)
==================

* fix: Adds missing migrations and test for missing migrations by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/303


3.0.1 (2025-09-18)
==================

* fix: Draft static aliases disappeared when viewing pages on site by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/295
* fix: Error message message referred to wrong package by @mbi in https://github.com/django-cms/djangocms-alias/pull/296


3.0.0 (2025-09-17)
==================

* feat: (Re-) Introduce static aliases in the structure board by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/283
* fix: CSP-compliant data bridge for Django CMS 5 by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/285
* fix: Only allow turning plugins into alias if they can be a root plugin by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/286
* fix: Migration 0005 used manager not available in migration by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/288
* fix: Improve placeholder retrieval and admin representation for alias models, fix deletion signal emission, and clean up alias tag behavior. by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/292


2.0.5 (2025-06-29)
==================

* fix: Use cms_config to register wizards robustly by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/276


2.0.4 (2025-06-18)
==================

* fix: Create Alias plugin form is missing autocompletion by @krmax44 in https://github.com/django-cms/djangocms-alias/pull/274
* build: Remove node and webpack by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/271


2.0.3 (2025-05-15)
==================

* feat: Prepare for django CMS 5.1 by @dependabot in https://github.com/django-cms/djangocms-alias/pull/247
* build: Add a description for pypi by @marksweb in https://github.com/django-cms/djangocms-alias/pull/264


2.0.2 (2024-11-07)
==================

* fix: `get_absolute_url` method not found while creating new alias and category from wizard button.
* feat: Added search capability in AliasContent admin (migrate the 4.0.x feature from PR #236)


2.0.1 (2024-03-27)
==================

* fix: Remove newline from alias template by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/220
* fix Sync pre-commit checks (#216) by @raffaellasuardini in https://github.com/django-cms/djangocms-alias/pull/226
* fix: Remove `get_absolute_url` from both `Alias` and `AliasContent` models by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/199
* fix djangocms-versioning draft deletion bug (#214) by @fscherf in https://github.com/django-cms/djangocms-alias/pull/215

**New Contributors**

* @aacimov made their first contribution in https://github.com/django-cms/djangocms-alias/pull/213
* @raffaellasuardini made their first contribution in https://github.com/django-cms/djangocms-alias/pull/217
* @fscherf made their first contribution in https://github.com/django-cms/djangocms-alias/pull/215


2.0.0 (2023-12-12)
==================
* fix: avoid generating migrations based on settings.LANGUAGE by @vasekch in https://github.com/django-cms/djangocms-alias/pull/186
* fix: Enable caching for `static_alias` template tag by @vasekch in https://github.com/django-cms/djangocms-alias/pull/200
* fix: `static_alias` unnecessarily creates new content objects when used with versioning by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/202
* feat: Django 5.0 support, fixed test suite by @fsbraun in https://github.com/django-cms/djangocms-alias/pull/203
* fix: Migration dependency on latest django-cms migration.
* fix: Allow using a variable as the identifier in static_alias template tag
* fest: Django 4.0, 4.1, and 4.2 support added
* fest: Django 2.2 support removed
* fest: Python 3.7 support removed
* ci: Changed test setup to run tox from github actions for consistency in testing
* feat: Use django CMS 4.1 GrouperModelAdmin utility (breaking change wrt. django CMS 4.0)
* fix: Admin menu entry show alias change list in the language of the currently shown object
* fix: Automatically create static aliases in the language needed (fixing #162)

1.11.0 (2022-10-14)
===================
* feat: Hiding Aliases entry from admin index menu as aliases are managed through Alias Content
* fix: Removed refs to missing static files (#143)

1.10.0 (2022-09-21)
===================
* feat: Enabled edit button from ExtendedVersionAdminMixin

1.9.0 (2022-09-07)
==================
* feat: Edit alias plugin opens in side-frame

1.8.0 (2022-07-18)
==================
* fix: remove back button from alias preview and associated unused custom views

1.7.2 (2022-07-14)
==================
* fix: Resetting category field in plugin to null instead of using placeholder when site is changed

1.7.1 (2022-06-10)
==================
* fix: AliasContent Category admin_order_field incorrect ordering
* fix: Alias field in plugin should be disabled unless site/category is populated

1.7.0 (2022-05-31)
==================
* feat: Clean out old sass, js and css dist from gulp and package.json
* feat: Create plugin alias filter to use category and or site
* fix: Outdated build scripts from Node 5 to Node 16

1.6.1 (2022-05-13)
==================
* fix: Moved category list filter after site
* fix: Ordering category filter by name

1.6.0 (2022-04-29)
==================
* feat: Add AliasContent admin changelist Category filter

1.5.0 (2022-04-26)
==================
* feat: Add AliasContent admin changelist UnPublished filter
* fix: Add correct icons for Alias Manager actions
* build: Added ``long_description_content_type`` for setuptools.
* ci: Changed test workflow so that the coverage reporting happens after all unittests run
* ci: Updated deprecated isort v4 CLI flags for the v5 double-dashed arguments
* fix: Added parler to the installation instructions as an installed app

1.4.1 (2022-04-13)
==================
* fix: Re-order AliasContent changelist filters as per the spec

1.4.0 (2022-04-12)
==================
* feat: Add AliasContent admin changelist Site filter

1.3.0 (2022-04-12)
==================
* feat: Add site dropdown to create alias wizard and change alias admin

1.2.0 (2022-04-11)
==================
* feat: Changed Site dropdown url for Aliases to point to the admin changelist
* feat: Refactor alias topdown and versioning action menus

1.1.0 (2022-04-06)
==================
* feat: Remove Add cta and hide delete dropdown actions from AliasContent admin ChangeList
* feat: Site field added to plugin

1.0.2 (2022-04-01)
==================
* feat: Add more Alias actions to Alias AliasContent Manager versioning actions

1.0.1 (2022-04-01)
==================
* feat: Close the sideframe when following links to the alias placeholder endpoints

1.0.0 (2022-03-30)
==================
* feat: Add preview link to Alias AliasContent Manager versioning actions
* feat: Add versioning actions to Alias AliasContent Manager
* feat: Github Actions integration
* Python 3.8, 3.9 support added
* Django 3.0, 3.1 and 3.2 support added
* Python 3.5 and 3.6 support removed
* Django 1.11 support removed
