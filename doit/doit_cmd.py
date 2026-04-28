"""doit CLI (command line interface)"""

import os
import sys
import traceback
from collections import defaultdict
from configparser import ConfigParser
import importlib

from .version import VERSION
from .plugin import PluginDict
from .exceptions import InvalidDodoFile, InvalidCommand, InvalidTask
from .cmdparse import CmdOption, CmdParseError, CmdParse
from .cmd_base import get_loader
from .cmd_help import Help
from .cmd_run import Run
from .cmd_clean import Clean
from .cmd_list import List
from .cmd_info import Info
from .cmd_forget import Forget
from .cmd_ignore import Ignore
from .cmd_dumpdb import DumpDB
from .cmd_strace import Strace
from .cmd_completion import TabCompletion
from .cmd_resetdep import ResetDep


# used to save variable values passed from command line
_CMDLINE_VARS = None

def reset_vars():
    pass

def get_var(name, default=None):
    # Ignore if not initialized.
    # This is a work-around for Windows multi-processing
    # See https://github.com/pydoit/doit/issues/164
    pass

def set_var(name, value):
    pass



class DoitConfig():
    """Parse and store values taken from INI and TOML configuration files"""
    # support TOML python libs
    _TOML_LIBS = ['tomllib', 'tomli', 'tomlkit']
    PLUGIN_TYPES = ['command', 'loader', 'backend', 'reporter']

    def __init__(self):
        self._toml = None
        self.config = defaultdict(dict)

    def loads(self, config_filenames):
        pass

    @property
    def toml(self):
        """get available toml lib, if any"""
        pass

    def as_dict(self):
        """return values in legacy dict format"""
        pass


    @staticmethod
    def load_config_ini(filenames):
        """read config from INI files

        :param files: str or list of str.
                      Like ConfigParser.read() param filenames
        """
        pass


    def load_config_toml(self, filename, prefix):
        """read config from a TOML file, adapt to ConfigParser structure

        :param filename: str

        returns an empty dictionary if tool.doit is not present in the parsed data
        """
        pass


class DoitMain:
    # core doit commands
    BIN_NAME = os.path.split(sys.argv[0])[-1]
    DOIT_CMDS = (Help, Run, List, Info, Clean, Forget, Ignore, DumpDB,
                 Strace, TabCompletion, ResetDep)

    def __init__(self, task_loader=None,
                 config_filenames=('pyproject.toml', 'doit.cfg'),
                 extra_config=None):
        """
        :param extra_config: dict of extra argument values (by argument name)
                             This is parameter is only used by explicit API call.
        """
        self.task_loader = task_loader

        # backward compability: convert single filename to list
        if isinstance(config_filenames, str):
            config_filenames = [config_filenames]

        # ignore config files do that not exist
        config_filenames = [fn for fn in config_filenames if os.path.exists(fn)]

        self.config = defaultdict(dict)
        if extra_config:
            for section, items in extra_config.items():
                self.config[section].update(items)

        # combine config option from INI/TOML files and API
        config_in = DoitConfig()
        config_in.loads(config_filenames)
        for section, vals in config_in.as_dict().items():
            self.config[section].update(vals)



    @staticmethod
    def print_version():
        """print doit version (includes path location)"""
        pass


    def get_cmds(self):
        """get all sub-commands
        :return dict: name - Command class
        """
        pass


    def process_args(self, cmd_args):
        """process cmd line set "global" variables/parameters
        return list of args without processed variables
        """
        pass


    def get_commands(self):  # pragma: no cover
        '''Notice for application subclassing DoitMain with old API'''
        pass


    def run(self, all_args):
        """entry point for all commands

        :param all_args: list of string arguments from command line

        return codes:
          0: tasks executed successfully
          1: one or more tasks failed
          2: error while executing a task
          3: error before task execution starts,
             in this case the Reporter is not used.
             So be aware if you expect a different formatting (like JSON)
             from the Reporter.
        """
        pass
