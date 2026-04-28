"""Manage (save/check) task dependency-on-files data."""

import os
import hashlib
import subprocess
import inspect
import json
from collections import defaultdict
import importlib
import dbm

# note: to check which DBM backend is being used:
#   >>> doit dumpdb


class DatabaseException(Exception):
    """Exception class for whatever backend exception"""
    pass


def get_md5(input_data):
    """return md5 from string or unicode"""
    pass


def get_file_md5(path):
    """Calculate the md5 sum from file content.

    @param path: (string) file path
    @return: (string) md5
    """
    pass


class JSONCodec():
    """default implmentation for codec used to save individual task's data"""
    def __init__(self):
        self.encoder = json.JSONEncoder()
        self.decoder = json.JSONDecoder()

    def encode(self, data):
        pass

    def decode(self, data):
        pass



class JsonDB:
    """Backend using a single text file with JSON content"""

    def __init__(self, name, codec, *, module_name=None):
        """Open/create a DB file"""
        self.name = name
        self.codec = codec
        if not os.path.exists(self.name):
            self._db = {}
        else:
            self._db = self._load()

    def _load(self):
        """load db content from file"""
        pass

    def dump(self):
        """save DB content in file"""
        pass

    def set(self, task_id, dependency, value):
        """Store value in the DB."""
        pass


    def get(self, task_id, dependency):
        """Get value stored in the DB.

        @return: (string) or (None) if entry not found
        """
        pass


    def in_(self, task_id):
        """@return bool if task_id is in DB"""
        pass


    def remove(self, task_id):
        """remove saved dependencies from DB for taskId"""
        pass

    def remove_all(self):
        """remove saved dependencies from DB for all tasks"""
        pass


def get_dbm_module(mod_name):
    pass


class DbmDB:
    """Backend using a DBM file with individual values encoded in JSON

    On initialization all items are read from DBM file and loaded on ``_dbm``.
    During execution whenever an item is read (``get`` method) the `json` value
    is cached on ``_db``.
    If an item is modified ``_db`` is update and the `id` is added
    to the `dirty` set. Only on ``dump`` all dirty items values are encoded
    in json into ``_dbm`` and the DBM file is saved.

    :ivar str name: file name/path
    :ivar module: DBM implementation name one of: 'dbm.gun', 'dbm.ndbm', 'dbm.dumb'.
    :ivar dbm _dbm: items with json encoded values
    :ivar dict _db: items with python-dict as value
    :ivar set dirty: id of modified tasks
    """
    DBM_CONTENT_ERROR_MSG = 'db type could not be determined'

    def __init__(self, name, codec, *, module_name=None):
        """Open/create a DB file"""
        self.name = name
        self.codec = codec
        self.module = get_dbm_module(module_name)
        try:
            self._dbm = self.module.open(self.name, 'c')
        except dbm.error as exception:
            message = str(exception)
            if message == self.DBM_CONTENT_ERROR_MSG:
                # When a corrupted/old format database is found
                # suggest the user to just remove the file
                new_message = (
                    'Dependencies file in %(filename)s seems to use '
                    'an old format or is corrupted.\n'
                    'To fix the issue you can just remove the database file(s) '
                    'and a new one will be generated.'
                    % {'filename': repr(self.name)})
                raise DatabaseException(new_message)
            else:
                # Re-raise any other exceptions
                raise DatabaseException(message)

        self._db = {}
        self.dirty = set()

    def dump(self):
        """save/close DBM file"""
        pass


    def set(self, task_id, dependency, value):
        """Store value in the DB."""
        pass


    def _in_dbm(self, key):
        """
        should be just::
          return key in self._dbm

         for get()/set() key is convert to bytes but not for 'in'
        """
        pass


    def get(self, task_id, dependency):
        """Get value stored in the DB.

        :return: string or None if entry not found
        """
        pass


    def in_(self, task_id):
        """@return bool if task_id is in DB"""
        pass


    def remove(self, task_id):
        """remove saved dependencies from DB for taskId"""
        pass


    def remove_all(self):
        """remove saved dependencies from DB for all tasks"""
        pass



class SqliteDB:
    """ sqlite3 json backend """

    def __init__(self, name, codec, *, module_name=None):
        self.name = name
        self.codec = codec
        self._conn = self._sqlite3(self.name)
        self._cache = {}
        self._dirty = set()

    def _sqlite3(self, name):
        """Open/create a sqlite3 DB file"""
        pass

    def get(self, task_id, dependency):
        """Get value stored in the DB.

        @return: (string) or (None) if entry not found
        """
        pass

    def _get_task_data(self, task_id):
        pass

    def set(self, task_id, dependency, value):
        """Store value in the DB."""
        pass


    def in_(self, task_id):
        pass

    def dump(self):
        """save/close sqlite3 DB file"""
        pass

    def remove(self, task_id):
        """remove saved dependencies from DB for taskId"""
        pass

    def remove_all(self):
        """remove saved dependencies from DB for all task"""
        pass


class FileChangedChecker:
    """Base checker for dependencies, must be inherited."""

    CheckerError = os.error

    def exists(self, file_path):
        pass

    def info(self, file_path):
        pass

    def check_modified(self, file_path, file_stat, state):
        """Check if file in file_path is modified from previous "state".

        @param file_path (string): file path
        @param file_stat: result of os.stat() of file_path
        @param state: state that was previously saved with ``get_state()``
        @returns (bool): True if dep is modified

        """
        raise NotImplementedError()

    def get_state(self, dep, current_state):
        """Compute the state of a task after it has been successfully executed.

        @param dep (str): path of the dependency file.
        @param current_state (tuple): the current state, saved from a previous
            execution of the task (None if the task was never run).
        @returns: the new state. Return None if the state is unchanged.

        The parameter `current_state` is passed to allow speed optimization,
        see MD5Checker.get_state().
        """
        raise NotImplementedError()


class MD5Checker(FileChangedChecker):
    """MD5 checker, uses the md5sum.

    This is the default checker used by doit.

    As an optimization the check uses (timestamp, file-size, md5).
    If the timestamp is the same it considers that the file has the same
    content. If file size is different its content certainly is modified.
    Finally the md5 is used for a different timestamp with the same size.
    """

    def check_modified(self, file_path, file_stat, state):
        """Check if file in file_path is modified from previous "state".
        """
        pass


    def get_state(self, dep, current_state):
        pass


class TimestampChecker(FileChangedChecker):
    """Checker that use only the timestamp."""

    def check_modified(self, file_path, file_stat, state):
        pass

    def get_state(self, dep, current_state):
        """@returns float: mtime for file `dep`"""
        pass


# name of checkers class available
CHECKERS = {'md5': MD5Checker,
            'timestamp': TimestampChecker}


class DependencyStatus:
    """Result object for Dependency.get_status.

    @ivar status: (str) one of "run", "up-to-date" or "error"
    """

    def __init__(self, get_log):
        self.get_log = get_log
        self.status = 'up-to-date'
        # save reason task is not up-to-date
        self.reasons = defaultdict(list)
        self.error_reason = None

    def add_reason(self, reason, arg, status='run'):
        """sets state and append reason for not being up-to-date
        :return boolean: processing should be interrupted
        """
        pass

    def set_reason(self, reason, arg):
        """sets state and reason for not being up-to-date
        :return boolean: processing should be interrupted
        """
        pass

    def get_error_message(self):
        '''return str with error message'''
        pass



class Dependency:
    """Manage tasks dependencies.

    Each dependency is saved in "db". There are several "db" backends.
    It uses a Key-Value format where the key is task-name
    and value is a dictionary.
    Each task has a dictionary where keys are `dependency`'s (absolute file path),
    and the value is the dependency signature.
    Apart from dependencies other values are also saved on the task dictionary:

    * ``_values_:`` task's values
    * ``result:`` task result

    And also some internal doit attributes:

    * ``ignore:``
    * ``deps:``
    * ``checker:``

    Those can be accessed with generic DB ``get()``, see below...

    :ivar string name: filepath of the DB file
    :ivar bool _closed: DB was flushed to file
    """
    def __init__(self, db_class, backend_name, checker_cls=MD5Checker,
                 codec_cls=JSONCodec, module_name=None):
        self._closed = False
        self.checker = checker_cls()
        self.db_class = db_class
        self.backend = db_class(backend_name, codec=codec_cls(), module_name=module_name)
        self._set = self.backend.set
        self._get = self.backend.get
        self.remove = self.backend.remove
        self.remove_all = self.backend.remove_all
        self._in = self.backend.in_
        self.name = self.backend.name

    def close(self):
        """Write DB in file"""
        pass


    ####### task specific

    def save_success(self, task, result_hash=None):
        """save info after a task is successfully executed

        :param str result_hash: explicitly set result_hash
        """
        pass

    def get_values(self, task_name):
        """get all saved values from a task

        :return dict:
        """
        pass

    def get_value(self, task_id, key_name):
        """get saved value from task

        :param str task_id:
        :param str key_name: key result dict of the value
        """
        pass

    def get_result(self, task_name):
        """get the result saved from a task

        :return (dict or md5sum):
        """
        pass

    def remove_success(self, task):
        """remove saved info from task"""
        pass

    def ignore(self, task):
        """mark task to be ignored"""
        pass

    def status_is_ignore(self, task):
        """check if task is marked to be ignored"""
        pass

    def get_status(self, task, tasks_dict, get_log=False):
        """Check if task is up to date. set task.dep_changed

        If the checker class changed since the previous run, the task is
        deleted, to be sure that its state is not re-used.

        @param task: (Task)
        @param tasks_dict: (dict: Task) passed to objects used on uptodate
        @param get_log: (bool) if True, adds all reasons to the return
                               object why this file will be rebuild.
        @return: (DependencyStatus) a status object with possible status
                                    values up-to-date, run or error

        task.dep_changed (list-strings): file-dependencies that are not
        up-to-date if task not up-to-date because of a target, returned value
        will contain all file-dependencies regardless they are up-to-date
        or not.
        """
        pass



#############

class UptodateCalculator:
    """Base class for 'uptodate' that need access to all tasks
    """
    def __init__(self):
        self.get_val = None  # Dependency._get
        self.tasks_dict = None  # dict with all tasks

    def setup(self, dep_manager, tasks_dict):
        """@param"""
        pass


if __name__ == '__main__':
    # inspect available DBM modules and used extensions
    import tempfile
    from pathlib import Path
    import os

    for name in dbm._names:
        with tempfile.TemporaryDirectory() as tmpdir:
            print(f'# {name}')
            try:
                mod = __import__(name, fromlist=['open'])
            except ImportError:
                print('NOT FOUND')
                continue
            db = mod.open(f'{tmpdir}/test', 'c')
            db['foo'] = 'bar'
            db.close()

            for file in Path(tmpdir).iterdir():
                print(file.name)
