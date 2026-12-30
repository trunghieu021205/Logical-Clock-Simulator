# Logical clock simulator

Three Python threads communicate over thread-safe queues. Every process keeps its own Lamport clock and length-three vector clock. Local/send events increment the process component; receives merge vectors component-wise and update Lamport using `max(local, remote) + 1`, then increment the receiver component.

Run `python logical_clock.py`; install pytest with `python -m pip install -r requirements.txt` and run `python -m pytest -q`.
