from tracker.fake_tracker import FakeTracker

t = FakeTracker()
assert t.handle("GET VERSION") == "VERSION 1.0.0"
assert t.handle("GET INTERVAL") == "INTERVAL 30"

assert t.handle("SET INTERVAL 60") == "OK"
assert t.handle("GET INTERVAL") == "INTERVAL 60"

assert t.handle("SET INTERVAL abc") == "ERROR BAD VALUE"
assert t.handle("SET INTERVAL") == "ERROR BAD VALUE"
assert t.handle("SET INTERVAL 5") == "ERROR OUT OF RANGE"
assert t.handle("GET INTERVAL") == "INTERVAL 60"

assert t.handle("REBOOT") == "ERROR UNKNOWN COMMAND"
assert t.handle("") == "ERROR UNKNOWN COMMAND"
assert t.handle("  GET VERSION  ") == "VERSION 1.0.0"

assert t.handle("SET VERSION 50") == "ERROR UNKNOWN COMMAND"
assert t.handle("GET FOO") == "ERROR UNKNOWN COMMAND"
assert t.handle("GET") == "ERROR UNKNOWN COMMAND"

t.reset()
assert t.handle("GET INTERVAL") == "INTERVAL 30"
assert t.handle("GET VERSION") == "VERSION 1.0.0"

t2 = FakeTracker()
t.handle("SET INTERVAL 100")
assert t2.handle("GET INTERVAL") == "INTERVAL 30"

print("all checks passed")