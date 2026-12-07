from orders import ping


def test_ping():
    assert ping() == "orders ok"
