from tracker.fake_tracker import FakeTracker

def test_get_version():
    t = FakeTracker()
    assert t.handle("GET VERSION") == "VERSION 1.0.0"
    
def test_get_interval():
    t = FakeTracker()
    assert t.handle("GET INTERVAL") == "INTERVAL 30"
    
def test_set_interval():
    t = FakeTracker()
    assert t.handle("SET INTERVAL 60") == "OK"
    assert t.handle("SET INTERVAL abc") == "ERROR BAD VALUE"
    