import pytest

from verifier.checks import load_yaml

ANSWERS = {
    "two_revenues": ("modeling_layer", "Two teams defined the same metric twice."),
    "stale_copy": ("data_stays_in_warehouse", "The tool holds its own copy."),
    "one_engineer": ("team_can_run_it", "This is about people."),
    "hidden_queries": ("speaks_sql", "This is about the language between the tool and the warehouse."),
    "clean_files_first": ("fits_elt", "This is about the order of loading and transforming."),
}


@pytest.mark.parametrize("line", ANSWERS)
def test_question(line):
    want, clue = ANSWERS[line]
    if str(load_yaml("exercises/stage9/match_the_question.yml").get(line)).strip().lower() != want:
        pytest.fail(f"{line}: {clue}")
