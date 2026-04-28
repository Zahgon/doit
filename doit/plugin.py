import importlib
from importlib.metadata import entry_points


def entry_points_impl():
    pass


class PluginEntry:
    """A Plugin entry point

    The entry-point is not loaded/imported on creation.
    Use the method `get()` to import the module and get the attribute.
    """

    class Sentinel:
        pass

    # indicate the entry-point object is not loaded yet
    NOT_LOADED = Sentinel()

    def __init__(self, category, name, location):
        """
        :param category str: plugin category name
        :param name str: plugin name (as used by doit)
        :param location str: python object location as <module>:<attr>
        """
        self.obj = self.NOT_LOADED
        self.category = category
        self.name = name
        self.location = location

    def __repr__(self):
        return "PluginEntry('{}', '{}', '{}')".format(
            self.category, self.name, self.location)

    def get(self):
        """return obj, get from cache or load"""
        pass

    def load(self):
        """load/import reference to obj from named module/obj"""
        pass


class PluginDict(dict):
    """Item values *might* be a PluginEntry or a direct reference to class/obj.

    Values should not be accessed directly, use `get_plugin()`
    to make sure the plugin is loaded.

    Typically, one dict is created for each kind of plugin.
    doit supports 4 categories:
     - COMMAND
     - LOADER
     - BACKEND
     - REPORTER
    """

    entry_point_prefix = 'doit'

    def add_plugins(self, cfg_data, category):
        """read all items from a ConfigParser section containing plugins & entry-points.

        Plugins from entry-point have higher priority
        """
        pass

    def _from_ini(self, cfg_data, category):
        """plugins from INI file

        INI `section` names map exactly to plugin `category`.
        """
        pass

    def _from_entry_points(self, category):
        """get all plugins from setuptools entry_points"""
        pass


    def get_plugin(self, key):
        """load and return a single plugin"""
        pass

    def to_dict(self):
        """return a standard dict with all plugins values loaded (no PluginEntry)"""
        pass
