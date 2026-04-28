import sys
import os
import re

from .exceptions import InvalidCommand
from .action import CmdAction
from .task import Task
from .cmd_run import Run


# filter to display only files from cwd
opt_show_all = {
    'name': 'show_all',
    'short': 'a',
    'long': 'all',
    'type': bool,
    'default': False,
    'help': "display all files (not only from within CWD path)",
}

opt_keep_trace = {
    'name': 'keep_trace',
    'long': 'keep',
    'type': bool,
    'default': False,
    'help': "save strace command output into strace.txt",
}


class Strace(Run):
    doc_purpose = "use strace to list file_deps and targets"
    doc_usage = "TASK"
    doc_description = """
The output is a list of files prefixed with 'R' for open in read mode
or 'W' for open in write mode.
The files are listed in chronological order.

This is a debugging feature with many limitations.
  * can strace only one task at a time
  * can only strace CmdAction
  * the process being traced itself might have some kind of cache,
    that means it might not write a target file if it exist
  * does not handle chdir

So this is NOT 100% reliable, use with care!
"""

    cmd_options = (opt_show_all, opt_keep_trace)

    TRACE_CMD = "strace -f -e trace=file %s 2>>%s "
    TRACE_OUT = 'strace.txt'

    def execute(self, params, args):
        """remove existing output file if any and do sanity checking"""
        pass

    def _execute(self, show_all):
        """1) wrap the original action with strace and save output in file
           2) add a second task that will generate the report from temp file
        """
        pass


    @classmethod
    def wrap_strace(cls, task):
        """wrap task actions into strace command"""
        pass


def find_deps(outstream, strace_out, show_all):
    """read file witn strace output, return dict with deps, targets"""
    pass
