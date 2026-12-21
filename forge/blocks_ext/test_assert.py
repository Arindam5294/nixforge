# ⚒ NIXFORGE · evolved block 'test_assert' (E12) — forged by Swanix 🐸
from forge.blocks import block

@block('test_assert', side_effect=False, doc='test_assert(condition: bool, message: str) -> None: raises error if condition is False')
def test_assert(ctx, condition: bool, message: str = "Assertion failed") -> None:
    if not condition:
        raise AssertionError(message)
    return None

test_assert.__test__ = False

def selftest():
    class DummyCtx:
        pass
    ctx = DummyCtx()
    test_assert(ctx, True, "Should pass")
    test_assert(ctx, 1 + 1 == 2, "Math should work")
    
    raised = False
    try:
        test_assert(ctx, False, "Custom failure message")
    except AssertionError as e:
        if str(e) == "Custom failure message":
            raised = True
    assert raised, "test_assert did not raise AssertionError on False condition"
    return True
