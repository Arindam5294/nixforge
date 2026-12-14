# ⚒ NIXFORGE · evolved block 'repeat_until_success' (E11) — forged by Swanix 🐸
import time
from forge.blocks import block, retry

@block('repeat_until_success', side_effect=False, doc='repeat_until_success(action, max_attempts=3, interval_seconds=60) -> result of action; retries action up to max_attempts with delay')
def repeat_until_success(ctx, action, max_attempts=3, interval_seconds=60):
    last_exc = None
    for attempt in range(max_attempts):
        try:
            if callable(action):
                try:
                    return action(ctx)
                except TypeError:
                    return action()
            return action
        except Exception as exc:
            last_exc = exc
            if attempt + 1 < max_attempts and interval_seconds > 0:
                time.sleep(interval_seconds)
    if last_exc is not None:
        raise last_exc
    raise RuntimeError(f"Action failed after {max_attempts} attempts")

def selftest():
    calls = []
    def flaky():
        calls.append(1)
        if len(calls) < 2:
            raise ValueError("transient failure")
        return "success"

    res = repeat_until_success({}, flaky, max_attempts=3, interval_seconds=0)
    assert res == "success"
    assert len(calls) == 2
    return True
