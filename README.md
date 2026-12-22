# awesome-operating-systems

**Developer preview · MIT**

## Purpose

Simulate deterministic round-robin CPU scheduling for small jobs. This compact, original exercise turns the curated reading list into a reproducible decision or invariant.

## Official reading path

- [Linux scheduler design](https://docs.kernel.org/scheduler/sched-design-CFS.html)
- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/)

## Reproduce

Prerequisites: Python 3.12 or later.

Run:

```sh
python -m unittest -v
```

The tests use small synthetic inputs, require no credentials, and make no network calls.

## Example

Run the command above to verify the documented invariant. Change one synthetic input, rerun the checks, and compare the resulting decision.

## Limitations

The simulation omits I/O, priorities, interrupts, multicore execution, memory management and real timing.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

