import pytest
from tracker.fake_tracker import FakeTracker

@pytest.fixture
def tracker():
    return FakeTracker()


def test_get_version(tracker):
    assert tracker.handle("GET VERSION") == "VERSION 1.0.0"

def test_get_version(tracker):
    assert tracker.handle("GET VERSION") == "VERSION 1.0.0"
    
def test_get_interval_default(tracker):
    assert tracker.handle("GET INTERVAL") == "INTERVAL 30"
    
def test_set_interval_valid_is_stored(tracker):
    assert tracker.handle("SET INTERVAL 60") == "OK"
    assert tracker.handle("GET INTERVAL") == "INTERVAL 60"
    
def test_set_interval_non_number(tracker):
    assert tracker.handle("SET INTERVAL abc") == "ERROR BAD VALUE"
    
def test_set_interval_out_of_range_keeps_old_value(tracker):
    assert tracker.handle("SET INTERVAL 5") == "ERROR OUT OF RANGE"
    assert tracker.handle("GET INTERVAL") == "INTERVAL 30"
    
def test_unknown_command(tracker):
    assert tracker.handle("REBOOT") == "ERROR UNKNOWN COMMAND"
    
def test_empty_command(tracker):
    assert tracker.handle("") == "ERROR UNKNOWN COMMAND"
    
def test_a_changes_interval(tracker):
    tracker.handle("SET INTERVAL 100")
    assert tracker.handle("GET INTERVAL") == "INTERVAL 100"


def test_b_sees_default(tracker):
    assert tracker.handle("GET INTERVAL") == "INTERVAL 30"