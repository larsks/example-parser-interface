This repository contains an example of establishing a formal API for "parsers" and implementing a dynamic registration mechanism. The key ideas here are that:

1. We document the parser interface by creating an abstract base class in `coldpress.parsers.base.BaseParser`.
1. We document expected parameters and return types using Pydantic models.
1. All parsers inherit from the BaseParser class.

We're using [uv] for dependency management, so first install `uv`:

[uv]: https://github.com/astral-sh/uv

    pip install uv

And then run the example:

    uv run main.py

This will call the `create_params` method for each parser and display the JSON-encoded result.

