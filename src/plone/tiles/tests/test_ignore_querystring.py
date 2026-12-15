"""Fields marked with ignore_querystring are not taken from the request."""

from plone.subrequest.interfaces import ISubRequest
from plone.tiles import Tile
from plone.tiles.directives import ignore_querystring
from plone.tiles.esi import ESIBody
from plone.tiles.esi import ESIHead
from plone.tiles.esi import ESITile
from plone.tiles.interfaces import ITileDataManager
from plone.tiles.interfaces import ITileType
from plone.tiles.testing import PLONE_TILES_INTEGRATION_TESTING
from plone.tiles.type import TileType
from zope import schema
from zope.component import getGlobalSiteManager
from zope.interface import alsoProvides
from zope.interface import Interface

import unittest


TILE_NAME = "sample.ignorequerystring"


class ISampleTile(Interface):
    unsafe = schema.Text(title="Unsafe")
    ignore_querystring("unsafe")
    safe = schema.Text(title="Safe")


class SampleTile(Tile):
    __name__ = TILE_NAME


class SampleESITile(ESITile):
    __name__ = TILE_NAME

    def render(self):
        unsafe = self.data.get("unsafe") or ""
        return (
            f"<html><head><title>{unsafe}</title></head>"
            f"<body><p>{unsafe}</p></body></html>"
        )


class OtherView:
    """Something that is not a tile, like the edit form of plone.app.tiles."""


class TestIgnoreQuerystring(unittest.TestCase):
    layer = PLONE_TILES_INTEGRATION_TESTING

    def setUp(self):
        self.tile_type = TileType(
            TILE_NAME, "Sample", "zope2.View", "zope2.View", schema=ISampleTile
        )
        getGlobalSiteManager().registerUtility(
            self.tile_type, ITileType, name=TILE_NAME
        )
        self.request = self.layer["request"]
        self.request.form.update({"unsafe": "<script>", "safe": "hello"})

    def tearDown(self):
        getGlobalSiteManager().unregisterUtility(
            self.tile_type, ITileType, name=TILE_NAME
        )

    def get_data(self, method="GET", published=None):
        self.request.environ["REQUEST_METHOD"] = method
        tile = SampleTile(self.layer["app"], self.request)
        tile.id = "tile1"
        if published == "tile":
            published = tile
        elif published == "method":
            published = tile.__call__
        if published is not None:
            self.request["PUBLISHED"] = published
        return ITileDataManager(tile).get()

    def test_get(self):
        data = self.get_data("GET")
        self.assertEqual(data["safe"], "hello")
        self.assertNotIn("unsafe", data)

    def test_head(self):
        self.assertNotIn("unsafe", self.get_data("HEAD"))

    def test_get_tile_published(self):
        self.assertNotIn("unsafe", self.get_data("GET", published="tile"))

    def test_post_tile_published(self):
        """A form on another site can make the browser of an editor do this."""
        data = self.get_data("POST", published="tile")
        self.assertEqual(data["safe"], "hello")
        self.assertNotIn("unsafe", data)

    def test_post_tile_method_published(self):
        self.assertNotIn("unsafe", self.get_data("POST", published="method"))

    def test_put_tile_published(self):
        self.assertNotIn("unsafe", self.get_data("PUT", published="tile"))

    def test_post_other_published(self):
        """A POST to another view, like the tile edit form, is not filtered."""
        data = self.get_data("POST", published=OtherView())
        self.assertEqual(data["unsafe"], "<script>")

    def test_post_nothing_published(self):
        """Without a published object we keep the old behavior."""
        self.assertEqual(self.get_data("POST")["unsafe"], "<script>")

    def test_subrequest(self):
        """Subrequests render the tiles of a stored layout: trust them."""
        alsoProvides(self.request, ISubRequest)
        self.assertEqual(self.get_data("GET")["unsafe"], "<script>")

    def get_esi_view(self, view_class, method="POST"):
        """Return an ESI view on a tile, as the published object.

        This is what you get for <tile url>/@@esi-body and @@esi-head.
        """
        self.request.environ["REQUEST_METHOD"] = method
        tile = SampleESITile(self.layer["app"], self.request)
        tile.id = "tile1"
        view = view_class(tile, self.request)
        self.request["PUBLISHED"] = view
        return view

    def test_get_esi_body_published(self):
        view = self.get_esi_view(ESIBody, "GET")
        self.assertNotIn("unsafe", view.context.data)
        self.assertNotIn("<script>", view())

    def test_post_esi_body_published(self):
        """@@esi-body is a view on the tile, and renders the tile."""
        view = self.get_esi_view(ESIBody)
        self.assertEqual(view.context.data["safe"], "hello")
        self.assertNotIn("unsafe", view.context.data)
        self.assertNotIn("<script>", view())

    def test_post_esi_head_published(self):
        """@@esi-head is a view on the tile, and renders the tile."""
        view = self.get_esi_view(ESIHead)
        self.assertNotIn("unsafe", view.context.data)
        self.assertNotIn("<script>", view())
