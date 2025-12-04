class InMemoryDB:
    def __init__(self):
        self._store = {}
        self._in_transaction = False
        self._changes = {}

    def begin_transaction(self):
        if self._in_transaction:
            raise RuntimeError()
        self._in_transaction = True
        self._changes = {}

    def put(self, key, val):
        if not self._in_transaction:
            raise RuntimeError()
        self._changes[key] = val

    def get(self, key):
        return self._store.get(key, None)

    def commit(self):
        if not self._in_transaction:
            raise RuntimeError()
        for k, v in self._changes.items():
            self._store[k] = v
        self._in_transaction = False
        self._changes = {}

    def rollback(self):
        if not self._in_transaction:
            raise RuntimeError()
        self._in_transaction = False
        self._changes = {}
