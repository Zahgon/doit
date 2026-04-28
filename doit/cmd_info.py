"""command doit info - display info on task metadata"""

import pprint

from .cmd_base import DoitCmdBase
from .exceptions import InvalidCommand


opt_hide_status = {
    'name': 'hide_status',
    'long': 'no-status',
    'type': bool,
    'default': False,
    'help': """Hides reasons why this task would be executed.
 [default: %(default)s]"""
}


class Info(DoitCmdBase):
    """command doit info"""

    doc_purpose = "show info about a task"
    doc_usage = "TASK"
    doc_description = None

    cmd_options = (opt_hide_status, )

    def _execute(self, pos_args, hide_status=False):
        pass

    @staticmethod
    def get_reasons(reasons):
        '''return string with description of reason task is not up-to-date'''
        pass
