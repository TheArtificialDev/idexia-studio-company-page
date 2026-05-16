import sys

def validate_env(env_file='.env', example_file='.env.example'):
    def load_keys(f):
        with open(f) as fp:
            return {l.split('=')[0].strip()
                    for l in fp if l.strip() and not l.startswith('#')}
    required = load_keys(example_file)
    present  = load_keys(env_file)
    missing  = required - present
    extra    = present - required
    if missing: print(f"MISSING: {missing}")
    if extra:   print(f"EXTRA:   {extra}")
    if not missing and not extra: print("✓ .env is valid")

validate_env()
