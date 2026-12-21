from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_f6c309():
    raw = [" relay ", "foxtrot\n", "  ", "cobalt"]
    assert process_data(raw) == ["relay", "foxtrot", "cobalt"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
