Changelog
=========

.. You should *NOT* be adding new change log entries to this file.
   You should create a file in the news directory instead.
   For helpful instructions, please see:
   https://github.com/plone/plone.releaser/blob/master/ADD-A-NEWS-ITEM.rst

.. towncrier release notes start

4.0.2 (2026-12-15)
------------------

Bug fixes:


- Security: fields marked with ``ignore_querystring`` are now also ignored when a tile is opened directly with POST or another method, not only with GET.
  This includes views on a tile that render it, like ``@@esi-body`` and ``@@esi-head``.
  Before, a form on another site could make the browser of an editor POST unsafe data to a tile, and the tile would show it.
  Requests to other views, like the tile edit form, and subrequests are not affected.
  [maurits]


Internal:


- Update configuration files.
  [plone devs]


4.0.1 (2026-11-27)
------------------

Bug fixes:


- Fix a deprecation warning.
  @ale-rt


Internal:


- Move package metadata from ``setup.py`` to ``pyproject.toml``.
  [plone devs]
- Update configuration files.
  [plone devs]


4.0.0 (2026-05-18)
------------------

Internal:


- Make final release, no further changes.


4.0.0a1 (2025-11-19)
--------------------

Breaking changes:


- Replace ``pkg_resources`` namespace with PEP 420 native namespace.
  Support only Plone 6.2 and Python 3.10+. (#3928)


3.0.3 (2025-09-11)
------------------

Internal:


- Move distribution to src layout [gforcada] (#4217)


3.0.2 (2025-09-10)
------------------

Bug fixes:


- Drop ``pkg_resources`` usage.  [maurits] (#4126)


3.0.1 (2025-06-19)
------------------

Bug fixes:


- Implement `PersistentTile.absolute_url()` to fix canonical header introduced in `plone.namedfile`. @petschki


3.0.0 (2025-06-05)
------------------

Breaking changes:


- Remove Python 2 and Plone 5.2 support. @petschki


Internal:


- Update configuration files.
  [plone devs]


2.3.1 (2021-10-07)
------------------

Bug fixes:


- Fix incorrectly set condition for plone.protect.
  [thet] (#33)


2.3.0 (2020-09-07)
------------------

New features:


- Drop Plone 4.3 support.
  [maurits] (#3130)


Bug fixes:


- Fixed deprecation warning for ComponentLookupError.
  [maurits] (#3130)


2.2.2 (2020-04-22)
------------------

Bug fixes:


- Minor packaging updates. (#1)
- Fixed tests on Travis.
  [maurits] (#33)


2.2.1 (2019-05-01)
------------------

Bug fixes:


- Fixed issue where creating a Mosaic page with shared content layout with filled rich text fields ended up having empty rich text fields, because the rich text field is marked primary (as it should be), and primary fields were never parsed from query string by default. (#30)


2.2.0 (2018-11-21)
------------------

New features:


- Add support for Python 3. [pbauer] (#29)


Bug fixes:


- Initialize towncrier. [gforcada] (#2548)


2.1 (2018-07-05)
----------------

- Dependency on zope.app.publisher removed,
  needed parts were moved to zope.browserpage long time ago.
  This probably breaks Plone 4.2 support (removed).
  [jensens]


2.0.0 (2018-04-13)
------------------

- Fix license classifier.


2.0.0b3 (2017-08-22)
--------------------

Breaking changes:

- Fix querystring en-/decoder to always skip primary fields
  [datakurre]


2.0.0b2 (2017-03-29)
--------------------

Bug fixes:

- Do not swallow ``AttributeError`` inside ``index()`` on template rendering.
  [hvelarde]

- Fix code analysis errors.
  [gforcada]


2.0.0b1 (2017-02-24)
--------------------

Breaking changes:

- Tiles no longer add relative ``X-Tile-Url``-header in ``__call__``.
  Tiles still add absolute ``X-Tile-Url``-header during traversal, but
  it gets removed after rendering when request is not CSRF-authorized.
  [datakurre]

- Generic ESI helper check now that the request is authorized to render
  the tile according to the registered view permission to the tile.
  [datakurre]

- Transactions of requests to ESI helper views are automatically aborted,
  because ESI requests should always be immutable GET requests
  [datakurre]

- plone.app.theming (transform) is now disabled with X-Theme-Disabled-header
  for requests rendering tiles
  [datakurre]

- plone.protect's ProtectTransform is skipped for tile requests with correct
  CSRF token prevent its side-effects on tile editors rendering tiles
  individually
  [datakurre]

New features:

- Added X-Frame-Options -header for ESI-tile views with matching behavior
  with plone.protect
  [datakurre]

Bug fixes:

- Fix issue where ESI-tile helper views didn't get correct
  Cache-Control-headers, because ESI-helpers views were not acquisition
  wrapped
  [datakurre]


1.8.2 (2017-01-10)
------------------

Bug fixes:

- Fix issue where transient tile was unable to encode data
  with list of unicode strings
  [datakurre]

- Remove unused unittest2 requirement
  [tomgross]


1.8.1 (2016-11-24)
------------------

Bugfix:

- Fix encode error in nested unicodes (like in plone.app.querystring)
  [tomgross]

- Restructure testing
  [tomgross]


1.8.0 (2016-09-13)
------------------

New features:

  - Provide ignore_querystring form directive to mark particular tiles fields
    that are not allowed to default data from query string data
    [vangheem]


1.7.1 (2016-09-12)
------------------

- Fix issue where collective.cover was broken, because internal changes in
  default data managers
  [datakurre]

1.7.0 (2016-09-08)
------------------

New features:

- Option to customize storage layer with ITileDataStorage adapter
  [datakurre]


1.6.1 (2016-09-07)
------------------

Bug fixes:

- Reformat docs.
  [gforcada]

- Add coveralls shield.
  [gforcada]


1.6 (2016-06-27)
----------------

- Let TileType instances (tile registration utility) know about the view
  permission too.
  [jensens]


1.5.2 (2016-03-28)
------------------

- Fix issue where ESI href was not properly replaced.
  [jensens]

- Add section "ZCML Reference" to README.rst.
  [jensens]

- PEP8, code-analysis, documentation and packaging fixes.
  [jensens, mauritsvanrees]


1.5.1 (2015-10-09)
------------------

- Fix decoding List type of Choice value types
  [vangheem]


1.5.0 (2015-09-04)
------------------

- Add support for overriding transient data manager with persistent data
  manager by adding X-Tile-Persistent=1 into tile URL
  [datakurre]

- Fix persistent data manager to read its default from query string
  [vangheem]

1.4.0 (2015-05-25)
------------------

- Add support for encoding dictionary fields into tile URL
  [datakurre]
- Fix issue where saving or deleting transient tile data mutated the current request
  [datakurre]
- Fix issue where non-ascii characters in tile data raised UnicodeEncode/DecodeErrors
  [datakurre]

1.3.0 (2015-04-21)
------------------

- Fix edit_permission and delete_permission to default
  to add_permission only in TileType constructor
  [datakurre]

- Fix argument order in TileType constructor call
  [datakurre]

- Fix absolute_url-adapter to fallback to relative URL
  [datakurre]

- Add response to include absolute X-Tile-Url header
  [bloodbare]

1.2 (2012-11-07)
----------------

- Adding icon property for tiletype
  [garbas]

- Url that we pass via X-Tile-Url should be relative to current context
  [garbas]

- Adding support for more robust permissions for edit and delete on tiles
  [cewing calvinhp]

1.1 (2012-06-22)
----------------

- X-Tile-Uid header is passed on tile view containing tile's id.
  [garbas]

- PEP 8/Pyflakes (ignoring E121, E123, E126, E127 and E501).
  [hvelarde]

1.0 (2012-05-14)
----------------

- Refactor ESI support. To use the ``ESITile`` and ``ESIPersistentTile``
  base classes, you should either use a template assigned via ZCML or
  override the ``render()`` method. See ``esi.rst`` for full details.
  [optilude]

- Internationalized title and description of the tile directive.
  [vincentfretin]

- Use a  json-encoded parameter in transient tiles as first option.
  [dukebody]

- Use adapters for the Zope Publisher type casting
  [dukebody]

- Conditionally support z3c.relationfield's RelationChoice fields
  [dukebody]

- Ignore type casting for fields without fixed type, like zope.schema.Choice
  [dukebody]

1.0a1 (2010-05-17)
------------------

- Initial release.
