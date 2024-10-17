# Backend

### Prerequisites

- Python 3.11 or higher
- poetry package manager

### Installing

1. Install the invoke command
.
```

python3 -m venv myenv

source myenv/bin/activate


pip install -r requirements.txt
```
....
2. Install poetry dependencies

```.
invoke backend.install
```
```.
invoke backend.start
```.
## Usage

Go to http://0.0.0.0:8000/docs for Swagger UI

