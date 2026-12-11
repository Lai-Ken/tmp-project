# Usage Guide

## Basic Functions

### `main()`

Returns a simple greeting message.

```python
from tmp_project import main

message = main()
print(message)  # "Hello from tmp-project!"
```

### `greet(name)`

Returns a personalized greeting for the given name.

```python
from tmp_project import greet

message = greet("Alice")
print(message)  # "Hello, Alice! Welcome to tmp-project."
```

## Advanced Usage

### As a CLI Tool (if implemented)

```bash
tmp-project --help
tmp-project greet --name "World"
```

### Configuration

See [Configuration](configuration.md) for environment variables and config file options.

## Examples

See the [examples](../examples/) directory for more complete usage examples.