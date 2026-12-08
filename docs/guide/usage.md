# Usage Guide

## Basic Functions

### `main()`

Returns a simple greeting message.

```python
from your_package_name import main

message = main()
print(message)  # "Hello from your-package-name!"
```

### `greet(name)`

Returns a personalized greeting for the given name.

```python
from your_package_name import greet

message = greet("Alice")
print(message)  # "Hello, Alice! Welcome to your-package-name."
```

## Advanced Usage

### As a CLI Tool (if implemented)

```bash
your-package-name --help
your-package-name greet --name "World"
```

### Configuration

See [Configuration](configuration.md) for environment variables and config file options.

## Examples

See the [examples](../examples/) directory for more complete usage examples.