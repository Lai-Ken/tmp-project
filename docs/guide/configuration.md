# Configuration

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `YOUR_PACKAGE_NAME_DEBUG` | Enable debug logging | `false` |
| `YOUR_PACKAGE_NAME_CONFIG` | Path to config file | `~/.config/your-package-name/config.toml` |

## Configuration File

Create a config file at `~/.config/your-package-name/config.toml`:

```toml
# ~/.config/your-package-name/config.toml

[general]
debug = false
default_name = "World"

[output]
format = "text"  # or "json"
color = true
```

## Programmatic Configuration

```python
from your_package_name import configure

configure(
    debug=True,
    default_name="User",
)
```