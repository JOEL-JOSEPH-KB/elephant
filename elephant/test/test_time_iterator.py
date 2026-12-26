from types import SimpleNamespace

from elephant.utils import get_common_start_stop_times


def test_time_iterator():
    recordings = [SimpleNamespace(t_start=0, t_stop=8),
                  SimpleNamespace(t_start=3, t_stop=10)]
    assert get_common_start_stop_times(iter(recordings)) == (3, 8)
