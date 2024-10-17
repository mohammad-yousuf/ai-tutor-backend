import multiprocessing

from invoke import Collection, task


@task
def start(ctx):
    ctx.run(f"poetry run fastapi dev app/main.py --host=0.0.0.0 --port=8000")
    

@task
def start_prod(ctx):
    workers = multiprocessing.cpu_count()
    ctx.run(f"poetry run fastapi run app/main.py --workers {workers} --host=0.0.0.0 --port=8000")


@task
def install(ctx):
    ctx.run("pip3 install --upgrade pip wheel setuptools")
    ctx.run("pip3 install --ignore-installed poetry")
    ctx.run("rm -f poetry.lock")
    ctx.run("poetry install")


@task
def lint(ctx):
    ctx.run("poetry run black app tests")
    ctx.run("poetry run ruff check --fix app tests")
    ctx.run("poetry run isort app tests")
    ctx.run("poetry run mypy --show-error-codes --install-types --non-interactive --namespace-packages --show-traceback app tests")


@task
def test(ctx):
    ctx.run("poetry run pytest --cov=app --cov-report=term --cov-report=term-missing --cov-report=xml .")


@task
def test_file(ctx, file):
    ctx.run(f"poetry run pytest {file} --cov-report=term --cov-report=term-missing --cov-report=xml .")


ns = Collection("backend")
ns.add_task(start)
ns.add_task(start_prod)
ns.add_task(install)
ns.add_task(lint)
ns.add_task(test)
ns.add_task(test_file)
