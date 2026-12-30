import queue
import threading


class Process(threading.Thread):
    def __init__(self, process_id, channels, start_event):
        super().__init__(daemon=True)
        self.process_id = process_id
        self.channels = channels
        self.start_event = start_event
        self.lamport = 0
        self.vector = [0, 0, 0]
        self.events = []

    def _record(self, name, kind):
        self.events.append({
            "name": name,
            "kind": kind,
            "lamport": self.lamport,
            "vector": self.vector.copy(),
        })

    def local(self, name):
        self.lamport += 1
        self.vector[self.process_id] += 1
        self._record(name, "LOCAL")

    def send(self, destination, name):
        self.lamport += 1
        self.vector[self.process_id] += 1
        message = (self.process_id, self.lamport, self.vector.copy())
        self.channels[destination].put(message)
        self._record(name, "SEND")

    def receive(self, name):
        _source, remote_lamport, remote_vector = self.channels[self.process_id].get(timeout=2)
        self.lamport = max(self.lamport, remote_lamport) + 1
        self.vector = [max(local, remote) for local, remote in zip(self.vector, remote_vector)]
        self.vector[self.process_id] += 1
        self._record(name, "RECEIVE")

    def run(self):
        self.start_event.wait(timeout=2)
        if self.process_id == 0:
            self.local("P0-local-before")
            self.send(1, "P0-send-to-P1")
            self.local("P0-local-after")
        elif self.process_id == 1:
            self.receive("P1-receive-from-P0")
            self.local("P1-after-receive")
        else:
            self.local("P2-independent")


def happens_before(left, right):
    return all(a <= b for a, b in zip(left, right)) and any(a < b for a, b in zip(left, right))


def concurrent(left, right):
    return not happens_before(left, right) and not happens_before(right, left)


def run_simulation():
    channels = [queue.Queue() for _ in range(3)]
    start_event = threading.Event()
    processes = [Process(i, channels, start_event) for i in range(3)]
    for process in processes:
        process.start()
    start_event.set()
    for process in processes:
        process.join(timeout=3)
        if process.is_alive():
            raise RuntimeError(f"P{process.process_id} did not finish")
    return processes


if __name__ == "__main__":
    for process in run_simulation():
        for event in process.events:
            print(f"P{process.process_id}: {event}")
    print("Independent vector events concurrent:", concurrent([2, 0, 0], [0, 0, 1]))
