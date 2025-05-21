from backend.src import config


def test_redis_connection():
    config.red.set("data:test", "value")
    assert config.red.get("data:test") == b"value"
    config.red.delete("data:test")
    assert config.red.get("data:test") is None


if __name__ == "__main__":
    test_redis_connection()
