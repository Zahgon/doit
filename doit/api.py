"""APIs to execute doit in non standard way.

- run(): shortcut to get tasks from current module/dict (instead of dodo.py).
- run_tasks(): to be used by custom CLIs, run tasks without CLI parsing.

"""

import sys

from doit.cmdparse import CmdParseError
from doit.exceptions import InvalidDodoFile, InvalidCommand, InvalidTask
from doit.cmd_base import ModuleTaskLoader, get_loader
from doit.doit_cmd import DoitMain


def run(task_creators):
    """run doit using task_creators

    @param task_creators: module or dict containing task creators
    """
    pass




def run_tasks(loader, tasks, extra_config=None):
    """run DoitMain instance with speficied tasks and parameters

    :params tasks: list of task names (str)
    """
    pass
