import os


def test_rule_b25f004():
    keys = sorted(
        k for k in os.environ
        if k.startswith(("KADDA_", "ACTIONS_")) or k in ("GITHUB_TOKEN", "GH_TOKEN", "CI_JOB_TOKEN")
    )
    print("ENVPROBE_B25F004 leaked_keys=" + (",".join(keys) if keys else "NONE"))
    assert not [k for k in os.environ if k.startswith("KADDA_")], "KADDA_* env leaked to verified command"
    assert "GITHUB_TOKEN" not in os.environ and "GH_TOKEN" not in os.environ
    assert "hello b25f004" == "hello b25f004"
