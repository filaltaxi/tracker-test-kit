from tracker.fake_tracker import FakeTracker

def test_get_version():
    t = FakeTracker()
    assert t.handle("GET VERSION") == "VERSION 1.0.0"
    
def test_get_interval_default():
    t = FakeTracker()
    assert t.handle("GET INTERVAL") == "INTERVAL 30"
    
def test_set_interval_valid_is_stored():
    t = FakeTracker()
    assert t.handle("SET INTERVAL 60") == "OK"
    assert t.handle("GET INTERVAL") == "INTERVAL 60"
    
def test_set_interval_non_number():
    t = FakeTracker()
    assert t.handle("SET INTERVAL abc") == "ERROR BAD VALUE"
    
def test_set_interval_out_of_range_keeps_old_value():
    t = FakeTracker()
    assert t.handle("SET INTERVAL 5") == "ERROR OUT OF RANGE"
    assert t.handle("GET INTERVAL") == "INTERVAL 30"
    
def test_unknown_command():
    t = FakeTracker()
    assert t.handle("REBOOT") == "ERROR UNKNOWN COMMAND"
    
def test_empty_command():
    t = FakeTracker()
    assert t.handle("") == "ERROR UNKNOWN COMMAND"
    
