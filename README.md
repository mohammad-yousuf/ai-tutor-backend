Here's the corrected markdown:

# Backend

### Prerequisites

- Python 3.11 or higher
- Poetry package manager

### Installing

1. Set up the virtual environment and install dependencies:

```bash
python3 -m venv myenv
source myenv/bin/activate
pip install -r requirements.txt
```

2. Install Poetry dependencies:

```bash
invoke backend.install
```

3. Start the backend:

```bash
invoke backend.start
```

## Usage

Go to [http://0.0.0.0:8000/docs](http://0.0.0.0:8000/docs) for the Swagger UI.

To start chatting for the YouTube course, use this `lesson_id`:

```
824f5125-6da1-4c90-a7d3-383427d8db0d
```

To start chatting with the PDF course, use this `lesson_id`:

```
1e39e695-1344-47f9-813b-ce325def8803
```