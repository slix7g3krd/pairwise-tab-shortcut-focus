import pytest
import desktop.tabfocus as mod

CASES = [
    ("tsf_focus_scope", (1,)),
    ("tsf_global_priority", (1,)),
    ("tsf_scroll_focus", (1,)),
    ("tsf_close_adjacent", (1,)),
    ("tsf_visual_order", (1,)),
    ("tsf_input_active", (1,)),
    ("load_tabfocus", (1,)),
    ("build_tabfocus", (1,)),
    ("render_tabfocus", (1,)),
    ("validate_tabfocus", (1,)),
    ("metrics_tabfocus", (1,)),
    ("audit_tabfocus", (1,)),
    ("fallback_tabfocus", (1,)),
    ("determinism_tabfocus", (1,)),
    ("replay_tabfocus", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
