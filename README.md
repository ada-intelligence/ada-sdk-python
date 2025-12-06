# Ada SDK for Python

**PUBLIC REPOSITORY** - Official Python SDK for Ada intelligence and automation.

## Installation

```bash
pip install ada-intelligence
```

## Quick Start

```python
from ada import Ada

# Initialize client
ada = Ada()

# Analyze a webpage
result = ada.analyze('https://example.com')
print(f"Patterns: {result.patterns}")
print(f"Intent: {result.intent}")

# Get saved patterns
patterns = ada.get_patterns()
for pattern in patterns:
    print(f"{pattern.id}: {pattern.domain}")

# Execute automation
result = ada.automate('pattern-123', {
    'username': 'user',
    'password': 'pass'
})
print(f"Success: {result.success}")
```

## API Reference

### Client Initialization

```python
from ada import Ada, AdaConfig

# Default configuration
ada = Ada()

# Custom configuration
config = AdaConfig(
    api_url='http://localhost:8080',
    api_key='your-api-key'
)
ada = Ada(config)

# From environment variables
# ADA_API_URL and ADA_API_KEY
ada = Ada()
```

### Methods

#### `analyze(url: str, html: Optional[str] = None) -> AnalyzeResult`

Analyze a webpage for automation patterns.

```python
result = ada.analyze('https://github.com/login')
# AnalyzeResult(
#     patterns=['login_form', 'oauth'],
#     intent='authentication',
#     suggestions=['Use OAuth', 'Enable 2FA']
# )
```

#### `get_patterns() -> List[Pattern]`

Get all saved automation patterns.

```python
patterns = ada.get_patterns()
for pattern in patterns:
    print(f"{pattern.id}: {pattern.domain}")
    print(f"Actions: {', '.join(pattern.actions)}")
```

#### `save_pattern(pattern: Pattern) -> None`

Save a new automation pattern.

```python
from ada import Pattern

pattern = Pattern(
    id='my-login',
    domain='example.com',
    actions=['click #login', 'fill #username', 'fill #password']
)
ada.save_pattern(pattern)
```

#### `automate(pattern_id: str, params: Optional[Dict] = None) -> AutomateResult`

Execute automation using a saved pattern.

```python
result = ada.automate('my-login', {
    'username': 'myuser',
    'password': 'mypass'
})

if result.success:
    print("Automation successful!")
    print(f"Result: {result.result}")
```

#### `health() -> Dict[str, str]`

Check API health.

```python
health = ada.health()
print(f"Status: {health['status']}")
print(f"Version: {health['version']}")
```

## Type Hints

This SDK uses Pydantic for data validation and type hints:

```python
from ada import Ada, Pattern, AnalyzeResult, AutomateResult

ada: Ada = Ada()
result: AnalyzeResult = ada.analyze('https://example.com')
patterns: list[Pattern] = ada.get_patterns()
```

## Examples

### Basic Automation Script

```python
from ada import Ada, Pattern
import os

def main():
    # Initialize
    ada = Ada()

    # Analyze login page
    result = ada.analyze('https://example.com/login')

    # Save pattern if login detected
    if result.intent == 'login':
        pattern = Pattern(
            id='example-login',
            domain='example.com',
            actions=[
                'click #login-btn',
                'fill #username',
                'fill #password',
                'click #submit'
            ]
        )
        ada.save_pattern(pattern)
        print("Pattern saved!")

    # Execute automation
    automation_result = ada.automate('example-login', {
        'username': os.getenv('USER'),
        'password': os.getenv('PASS')
    })

    if automation_result.success:
        print("Login successful!")
    else:
        print("Login failed")

if __name__ == '__main__':
    main()
```

### Async Support

```python
import asyncio
from concurrent.futures import ThreadPoolExecutor
from ada import Ada

async def analyze_multiple_urls(urls):
    ada = Ada()
    with ThreadPoolExecutor() as executor:
        loop = asyncio.get_event_loop()
        tasks = [
            loop.run_in_executor(executor, ada.analyze, url)
            for url in urls
        ]
        results = await asyncio.gather(*tasks)
        return results

# Usage
urls = ['https://example1.com', 'https://example2.com']
results = asyncio.run(analyze_multiple_urls(urls))
```

## Development

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Type checking
mypy ada

# Format code
black ada
```

## License

MIT License
