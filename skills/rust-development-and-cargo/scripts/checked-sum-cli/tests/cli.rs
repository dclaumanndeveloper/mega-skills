use std::process::Command;

fn invoke(args: &[&str]) -> std::process::Output {
    Command::new(env!("CARGO_BIN_EXE_checked-sum-cli"))
        .args(args)
        .output()
        .expect("launch compiled CLI")
}

#[test]
fn successful_request() {
    let result = invoke(&["2", "-3", "10"]);
    assert!(result.status.success());
    assert_eq!(String::from_utf8(result.stdout).unwrap().trim_end(), "9");
    assert!(result.stderr.is_empty());
}

#[test]
fn invalid_request_does_not_emit_partial_total() {
    for (args, expected) in [
        (vec![], "expected at least one integer"),
        (vec!["2", "bad"], "invalid i64 at argument 2"),
        (
            vec!["9223372036854775807", "1"],
            "i64 overflow at argument 2",
        ),
    ] {
        let result = invoke(&args);
        assert_eq!(result.status.code(), Some(2));
        assert!(result.stdout.is_empty());
        assert_eq!(
            String::from_utf8(result.stderr).unwrap().trim_end(),
            expected
        );
    }
}

#[cfg(unix)]
#[test]
fn rejects_non_unicode_argument_without_panicking() {
    use std::ffi::OsString;
    use std::os::unix::ffi::OsStringExt;

    let result = Command::new(env!("CARGO_BIN_EXE_checked-sum-cli"))
        .arg(OsString::from_vec(vec![0xff]))
        .output()
        .expect("launch compiled CLI");
    assert_eq!(result.status.code(), Some(2));
    assert!(result.stdout.is_empty());
    assert_eq!(
        String::from_utf8(result.stderr).unwrap().trim_end(),
        "arguments must be valid Unicode"
    );
}
