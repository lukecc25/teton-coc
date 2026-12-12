import json
import pytest
from pathlib import Path

from build_sentences import (
    articles,
    build_sentence,
    choose_sentence_structure,
    fix_agreement,
    get_article,
    get_pronoun,
    get_seven_letter_word,
    get_word,
    parse_json_from_file,
    pronouns,
    structures,
)

WORD_LISTS_PATH = Path(__file__).resolve().parent / "word_lists.json"


def _word_lists_sample():
    """Minimal lists with 26 entries so A–Z index lookup works."""
    return {
        "adjectives": [f"adj{i}" for i in range(26)],
        "nouns": [f"noun{i}" for i in range(26)],
        "verbs": [f"verb{i}" for i in range(26)],
        "adverbs": [f"adv{i}" for i in range(26)],
        "prepositions": [f"prep{i}" for i in range(26)],
    }


def test_get_seven_letter_word(mocker):
    mock_input = mocker.patch("builtins.input", return_value="abcdefg")
    assert get_seven_letter_word() == "ABCDEFG"
    mock_input.assert_called_once_with("Please enter a word with at least 7 letters: ")


def test_get_seven_letter_word_too_short_raises(mocker):
    mocker.patch("builtins.input", return_value="short")
    with pytest.raises(ValueError):
        get_seven_letter_word()


def test_parse_json_from_file(tmp_path):
    payload = {"nouns": ["cat"], "verbs": ["run"]}
    file_path = tmp_path / "data.json"
    file_path.write_text(json.dumps(payload), encoding="utf-8")
    assert parse_json_from_file(file_path) == payload


def test_parse_json_from_file_missing_raises():
    with pytest.raises(FileNotFoundError):
        parse_json_from_file("nonexistent_file_xyz.json")


def test_parse_json_from_file_invalid_json_raises(tmp_path):
    bad_file = tmp_path / "bad.json"
    bad_file.write_text("{ not valid json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        parse_json_from_file(bad_file)


def test_choose_sentence_structure_in_list():
    assert choose_sentence_structure() in structures


def test_choose_sentence_structure(mocker):
    mock_choice = mocker.patch("random.choice", return_value=structures[2])
    assert choose_sentence_structure() == structures[2]
    mock_choice.assert_called_once_with(structures)


def test_get_pronoun_in_list():
    assert get_pronoun() in pronouns


def test_get_pronoun(mocker):
    mock_choice = mocker.patch("random.choice", return_value="they")
    assert get_pronoun() == "they"
    mock_choice.assert_called_once_with(pronouns)


def test_get_article_in_list():
    assert get_article() in articles


def test_get_article(mocker):
    mock_choice = mocker.patch("random.choice", return_value="the")
    assert get_article() == "the"
    mock_choice.assert_called_once_with(articles)


def test_get_word():
    data = _word_lists_sample()
    assert get_word("A", data["nouns"]) == "noun0"
    assert get_word("G", data["adjectives"]) == "adj6"


def test_fix_agreement_he_verb():
    sentence = ["he", "adv", "run", "other"]
    fix_agreement(sentence)
    assert sentence[2] == "runs"


def test_fix_agreement_she_verb():
    sentence = ["she", "adv", "jump"]
    fix_agreement(sentence)
    assert sentence[2] == "jumps"


def test_fix_agreement_a_to_an():
    sentence = ["a", "adj", "apple"]
    fix_agreement(sentence)
    assert sentence[0] == "an"


def test_fix_agreement_a_stays_consonant():
    sentence = ["a", "adj", "cat"]
    fix_agreement(sentence)
    assert sentence[0] == "a"


def test_fix_agreement_the_at_start():
    sentence = ["the", "w1", "w2", "w3", "walk"]
    fix_agreement(sentence)
    assert sentence[4] == "walks"


def test_build_sentence_structure_without_pronoun(mocker):
    mocker.patch("build_sentences.get_article", side_effect=["the", "a"])
    data = _word_lists_sample()
    structure = structures[0]
    seed = "ABCDEFG"
    result = build_sentence(seed, structure, data)
    expected = "The adj0 noun1 adv2 verb3s prep4 a adj5 noun6"
    assert result == expected


def test_build_sentence_structure_with_pronoun(mocker):
    mocker.patch("build_sentences.get_pronoun", return_value="he")
    mocker.patch("build_sentences.get_article", side_effect=["a", "the"])
    data = _word_lists_sample()
    # Noun two words after first "a" uses letter D -> nouns[3]
    data["nouns"][3] = "egg"
    structure = structures[1]
    seed = "ABCDEFG"
    result = build_sentence(seed, structure, data)
    expected = "He adv0 verb1s an adj2 egg prep4 the adj5 noun6"
    assert result == expected


def test_build_sentence_with_real_word_file():
    data = parse_json_from_file(WORD_LISTS_PATH)
    structure = structures[0]
    result = build_sentence("TESTING", structure, data)
    assert isinstance(result, str)
    assert len(result) > 0
    assert result[0].isupper()