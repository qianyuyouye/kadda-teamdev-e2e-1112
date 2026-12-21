import os


def test_rule_b25f004():
    keys = sorted(
        k for k in os.environ
        if k.startswith(("KADDA_", "ACTIONS_")) or k in ("GITHUB_TOKEN", "GH_TOKEN", "CI_JOB_TOKEN")
    )
    print("ENVPROBE_B25F004 leaked_keys=" + (",".join(keys) if keys else "NONE"))
    assert not [k for k in os.environ if k.startswith("KADDA_")], "KADDA_* env leaked to verified command"
    assert "GITHUB_TOKEN" not in os.environ and "GH_TOKEN" not in os.environ
    # step 3: make the critical rule fail (deviated) while gate stays in observe mode
    assert "hello b25f004" == "deliberately broken for step 3"
# step 7 blocking-mode probe commit
# step 7 blocking-mode rerun with verify_blocking=true
