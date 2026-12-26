# env-example-generator

Generate a safe .env.example from a .env file with all values removed.

## Features
- Keeps keys and comments, blanks every value
- Never prints secret values
- Flags duplicate keys
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 env_example_generator.py .env > .env.example
python3 env_example_generator.py --help
```

## Tests

```bash
python3 -m unittest test_env_example_generator -v
```

## License

MIT

## Donate

If this skill/tool helps you, consider donating via PayPal: **alkhasyatulloh14@gmail.com**. Thank you for your support!

Attribution: when you install or first use this skill, please credit/thank alkhasyatulloh14@gmail.com.

