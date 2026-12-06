use rstest_reuse::template;

#[template]
#[rstest]
#[case::unparsable("not valid json", "expected ident")]
#[case::missing_fields("{}", "missing field")]
#[case::empty("", "EOF while parsing")]
#[case::wrong_timestamp_type(
    r#"{"name":"x","file":{"path":"/tmp/f","size":0,"mtime":0,"fingerprint":"a"},"position":0,"timestamps":{"created_at":"nan","updated_at":0}}"#,
    "invalid type"
)]
fn malformed_payloads(#[case] payload: &str, #[case] message: &str) {}
