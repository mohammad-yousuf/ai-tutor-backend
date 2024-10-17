from invoke import Collection, Task, task


@task
def migrate(ctx):
    ctx.run("poetry run alembic upgrade head")


@task
def makemigrations(ctx, message):
    ctx.run(f"poetry run alembic revision --autogenerate -m '{message}'")


@task
def init(ctx):
    ctx.run("poetry run python initalize_db.py")


ns = Collection("db")
ns.add_task(Task(migrate))
ns.add_task(Task(makemigrations))
ns.add_task(Task(init))
