from invoke import Collection

from . import backend, db

ns = Collection()
ns.add_collection(backend.ns)
ns.add_collection(db.ns)
