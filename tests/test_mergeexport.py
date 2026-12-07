import pytest
import web.mergeexport as mod

CASES = [
    ("mge_span_restore", (1,)),
    ("mge_header_layers", (1,)),
    ("mge_size_mapping", (1,)),
    ("mge_wrap_preserve", (1,)),
    ("mge_number_write", (1,)),
    ("mge_style_template", (1,)),
    ("load_mergeexport", (1,)),
    ("build_mergeexport", (1,)),
    ("render_mergeexport", (1,)),
    ("validate_mergeexport", (1,)),
    ("metrics_mergeexport", (1,)),
    ("audit_mergeexport", (1,)),
    ("fallback_mergeexport", (1,)),
    ("determinism_mergeexport", (1,)),
    ("replay_mergeexport", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
