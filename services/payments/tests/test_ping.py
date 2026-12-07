from payments import ping


def test_ping():
    assert ping() == "payments ok"
