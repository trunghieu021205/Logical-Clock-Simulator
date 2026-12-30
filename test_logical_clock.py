from logical_clock import concurrent, happens_before, run_simulation


def test_lamport_and_vector_receive_updates():
    processes = run_simulation()
    sent = processes[0].events[1]
    received = processes[1].events[0]
    assert received["lamport"] > sent["lamport"]
    assert received["vector"] == [2, 1, 0]


def test_vector_happens_before_and_concurrency():
    assert happens_before([1, 0, 0], [2, 1, 0])
    assert concurrent([2, 0, 0], [0, 0, 1])
    assert not concurrent([1, 0, 0], [1, 1, 0])
