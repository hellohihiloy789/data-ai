
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".." / "GitHub_交付物_AI_Video_Translation_Content_Intent_Dataset" / "上传文件"
DATA = ROOT / "data"
DOCS = ROOT / "docs"


def copy(src_name: str, dst_dir: Path, dst_name: str | None = None) -> None:
    dst_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SOURCE / src_name, dst_dir / (dst_name or src_name))


if __name__ == "__main__":
    for name in [
        "site_page_inventory.csv",
        "language_support_public_web.csv",
        "pricing_reference_public_web.csv",
        "faq_library_public_web.csv",
        "use_case_library_public_web.csv",
        "content_intent_records.csv",
        "content_intent_records.jsonl",
        "topic_cluster_summary.csv",
        "sample_statistics.csv",
        "schema.json",
    ]:
        copy(name, DATA)

    copy("DATA_DICTIONARY.csv", DATA, "data_dictionary.csv")
    copy("METHODOLOGY.md", DOCS, "methodology.md")
    copy("RIGHTS_AND_PROVENANCE.md", DOCS, "rights_and_provenance.md")
    copy("PROJECT_CONTEXT.md", DOCS, "project_context.md")
    copy("QUALITY_CONTROL.md", DOCS, "quality_control.md")
