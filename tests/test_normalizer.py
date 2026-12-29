
from src.matcher.taxonomy.normalizer import extract_skills


def test_empty_text():
    assert extract_skills("")["canonical_skills"] == []


def test_python():
    assert extract_skills("Python")["canonical_skills"] == ["python"]


def test_python_alias():
    assert extract_skills("Python3")["canonical_skills"] == ["python"]


def test_nodejs():
    assert extract_skills("Node.js")["canonical_skills"] == ["nodejs"]


def test_sklearn():
    assert extract_skills("sklearn")["canonical_skills"] == ["scikit-learn"]


def test_cpp():
    assert extract_skills("C++")["canonical_skills"] == ["cpp"]


def test_csharp():
    assert extract_skills("C#")["canonical_skills"] == ["csharp"]


def test_dotnet():
    assert extract_skills(".NET")["canonical_skills"] == ["dotnet"]


def test_go_not_google():
    assert "go" not in extract_skills("Google")["canonical_skills"]


def test_r_not_react():
    assert "r" not in extract_skills("React")["canonical_skills"]


def test_c_not_cpp():
    assert "c" not in extract_skills("C++")["canonical_skills"]


def test_ai_false_positive():
    assert "artificial-intelligence" not in (
        extract_skills("Gmail")["canonical_skills"]
    )


def test_duplicate_skills():
    result = extract_skills("Python Python Python3")
    assert result["canonical_skills"] == ["python"]


def test_case_insensitive():
    assert extract_skills("PYTHON")["canonical_skills"] == ["python"]


def test_multiple_skills():
    result = extract_skills("Python, Docker, SQL")
    assert result["canonical_skills"] == ["docker", "python", "sql"]


def test_punctuation():
    result = extract_skills("Python,Node.js;C++")
    assert result["canonical_skills"] == ["cpp", "nodejs", "python"]


def test_matched_aliases():
    result = extract_skills("Python3")
    assert result["matched_aliases"] == ["Python3"]


def test_sorted_output():
    result = extract_skills("SQL Python Docker")
    assert result["canonical_skills"] == ["docker", "python", "sql"]


def test_go():
    assert extract_skills("Go")["canonical_skills"] == ["go"]


def test_messy_resume():
    result = extract_skills(
        "Experienced in PYTHON, NodeJS, Vue 3 and sklearn."
    )

    assert result["canonical_skills"] == [
        "nodejs", "python", "scikit-learn", "vue"
    ]
