# Backend

### Prerequisites

- Python 3.11 or higher
- poetry package manager

### Installing

1. Install the invoke command
.
```
pip install invoke
```
....
2. Install dependencies

```.
invoke backend.install
```

### Database setup
1. Create a database locally or hosted
2. Add the credentials of your database to `config.yaml` file
3. Run the migrations using command
```
invoke db.migrate
```
4. Create a sample lesson plan using command
```
invoke db.init
```
5. Update the uuid of the lesson plan generated in `config.yaml` file

### Running the Application

To start the FastAPI application, run the following command:

```
invoke backend.start
```

This will launch the application using uvicorn with appropriate settings.

### Development

During development, you may want to run linting tasks. Run the following command to lint the code:

```
invoke backend.lint
```

This will run linting tools such as black, ruff, isort, and mypy to ensure code quality.

## Environment Variables

Set the environment variable `ENV` as either `local` `dev ` or `prod`

## Usage

Go to http://0.0.0.0:8000/docs for Swagger UI

