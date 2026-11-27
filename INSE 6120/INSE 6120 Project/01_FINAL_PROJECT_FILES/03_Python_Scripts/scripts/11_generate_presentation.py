"""Generate the INSE 6120 AI browser assistants project presentation."""

from __future__ import annotations

import csv
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "06_Analysis_Results" / "step9_consolidated_results"
ANALYSIS = ROOT / "06_Analysis_Results"
OUTPUT = ROOT / "08_PPT" / "AI_Browser_Assistants_Network_Study.pptx"

WIDTH = 13.333
HEIGHT = 7.5

NAVY = "142B3B"
INK = "182E3D"
MUTED = "62737B"
PAPER = "F6F4EF"
WHITE = "FFFFFF"
TEAL = "2E7777"
MINT = "DDEBE6"
CORAL = "E27D59"
PALE = "E8E5DC"
BLUE = "4A85A0"
GOLD = "E7B65C"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def load_evidence() -> dict[str, object]:
    summary = {row["metric"]: row for row in read_csv(RESULTS / "consolidated_project_summary.csv")}
    domains = read_csv(ANALYSIS / "step4_domain_analysis" / "domain_category_counts.csv")
    endpoints = read_csv(ANALYSIS / "step6_endpoint_analysis" / "endpoint_type_summary.csv")
    statuses = read_csv(ANALYSIS / "step5_http_status" / "http_status_counts.csv")
    prompts = read_csv(ANALYSIS / "step8_payload_analysis" / "payload_detection_audit.csv")

    domain_counts = {row["category"]: int(row["request_count"]) for row in domains}
    endpoint_counts = {row["endpoint_type"]: int(row["request_count"]) for row in endpoints}
    status_counts: dict[str, int] = {}
    for row in statuses:
        group = row["status_group"]
        status_counts[group] = status_counts.get(group, 0) + int(row["request_count"])

    prompt_request_count = sum(int(row["exact_prompt_request"]) for row in prompts)
    prompt_capture_count = sum(int(row["exact_prompt_request"]) > 0 for row in prompts)
    primary_requests = int(summary["Primary requests"]["value"])
    primary_captures = int(summary["Primary captures"]["value"])
    supplementary_requests = int(summary["Supplementary requests"]["value"])
    supplementary_captures = int(summary["Supplementary captures"]["value"])

    if sum(domain_counts.values()) != primary_requests:
        raise ValueError("Domain-classification totals do not match primary request count.")
    if sum(endpoint_counts.values()) != primary_requests:
        raise ValueError("Endpoint-classification totals do not match primary request count.")
    if sum(status_counts.values()) != primary_requests:
        raise ValueError("HTTP-status totals do not match primary request count.")
    if (primary_captures, primary_requests, supplementary_captures, supplementary_requests) != (
        12,
        983,
        13,
        723,
    ):
        raise ValueError("Project summary differs from the verified capture totals.")
    if (prompt_request_count, prompt_capture_count) != (5, 3):
        raise ValueError("Prompt audit differs from the documented request-body matches.")

    return {
        "primary_captures": primary_captures,
        "primary_requests": primary_requests,
        "supplementary_captures": supplementary_captures,
        "supplementary_requests": supplementary_requests,
        "unique_hosts": int(summary["Unique hosts in primary captures"]["value"]),
        "domain_counts": domain_counts,
        "endpoint_counts": endpoint_counts,
        "status_counts": status_counts,
        "prompt_request_count": prompt_request_count,
        "prompt_capture_count": prompt_capture_count,
        "prompt_audited_captures": len(prompts),
    }


def color(hex_color: str) -> RGBColor:
    return RGBColor.from_string(hex_color)


def add_box(slide, x, y, w, h, fill, radius=False, line=None):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(
        shape_type, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color(fill)
    shape.line.fill.background() if line is None else None
    if line is not None:
        shape.line.color.rgb = color(line)
    if radius:
        shape.adjustments[0] = 0.12
    return shape


def add_text(
    slide,
    x,
    y,
    w,
    h,
    text,
    size=18,
    fill=INK,
    bold=False,
    font="Helvetica Neue",
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    margin=0,
):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(margin)
    frame.margin_right = Inches(margin)
    frame.margin_top = Inches(margin)
    frame.margin_bottom = Inches(margin)
    frame.vertical_anchor = valign
    paragraph = frame.paragraphs[0]
    paragraph.alignment = align
    paragraph.space_before = Pt(0)
    paragraph.space_after = Pt(0)
    run = paragraph.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color(fill)
    return shape


def add_bullet(slide, x, y, w, text, size=17, fill=INK, dot=TEAL, h=0.52):
    dot_shape = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(x), Inches(y + 0.12), Inches(0.10), Inches(0.10)
    )
    dot_shape.fill.solid()
    dot_shape.fill.fore_color.rgb = color(dot)
    dot_shape.line.fill.background()
    add_text(slide, x + 0.22, y, w - 0.22, h, text, size=size, fill=fill)


def add_footer(slide, number, dark=False, source=None):
    line_color = "35505D" if dark else "DEDCD3"
    text_color = "B7C7CA" if dark else MUTED
    y = 7.12
    add_box(slide, 0.55, y, 12.22, 0.012, line_color)
    add_text(slide, 0.58, y + 0.12, 9.7, 0.18,
             source or "INSE 6120  ·  AI browser assistants network study",
             size=8.5, fill=text_color)
    add_text(slide, 12.1, y + 0.09, 0.6, 0.22, f"{number:02d}",
             size=10, fill=text_color, bold=True, align=PP_ALIGN.RIGHT)


def new_slide(prs, bg=PAPER):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color(bg)
    return slide


def add_header(slide, eyebrow, title, subtitle=None, dark=False):
    eyebrow_color = GOLD if dark else TEAL
    title_color = WHITE if dark else INK
    body_color = "D3DEDF" if dark else MUTED
    add_text(slide, 0.62, 0.38, 11.9, 0.3, eyebrow.upper(),
             size=10, fill=eyebrow_color, bold=True)
    add_text(slide, 0.62, 0.78, 12.05, 0.64, title,
             size=29, fill=title_color, bold=True, font="Helvetica Neue")
    if subtitle:
        add_text(slide, 0.65, 1.48, 11.9, 0.48, subtitle,
                 size=13, fill=body_color)


def add_stat_card(slide, x, y, w, h, value, label, note, accent=TEAL, dark=False):
    fill = "203B4C" if dark else WHITE
    label_fill = "CAD7D9" if dark else MUTED
    note_fill = "ADC0C4" if dark else MUTED
    add_box(slide, x, y, w, h, fill, radius=True)
    add_box(slide, x, y, 0.07, h, accent)
    add_text(slide, x + 0.25, y + 0.20, w - 0.45, 0.64, value,
             size=34, fill=WHITE if dark else INK, bold=True, font="Helvetica Neue")
    add_text(slide, x + 0.26, y + 0.91, w - 0.48, 0.34, label,
             size=15, fill=label_fill, bold=True)
    add_text(slide, x + 0.26, y + 1.35, w - 0.48, h - 1.48, note,
             size=11, fill=note_fill)


def add_bar(slide, x, y, max_w, label, value, maximum, fill, detail, label_w=3.0):
    add_text(slide, x, y, label_w, 0.34, label, size=14, fill=INK, bold=True)
    bar_x = x + label_w
    bar_w = max_w - label_w
    add_box(slide, bar_x, y + 0.02, bar_w, 0.25, PALE, radius=True)
    actual = max(0.04, bar_w * value / maximum)
    add_box(slide, bar_x, y + 0.02, actual, 0.25, fill, radius=True)
    add_text(slide, bar_x + bar_w + 0.12, y - 0.02, 1.8, 0.34,
             detail, size=13, fill=INK, bold=True)


def create_presentation(data: dict[str, object]) -> None:
    prs = Presentation()
    prs.slide_width = Inches(WIDTH)
    prs.slide_height = Inches(HEIGHT)
    prs.core_properties.title = "What does an AI browser assistant connect to?"
    prs.core_properties.subject = "Observational network-traffic analysis of AI-assisted browsing"
    prs.core_properties.author = "INSE 6120 project"
    prs.core_properties.keywords = "AI browser assistants, HAR, network traffic, privacy"

    # 1. Cover
    slide = new_slide(prs, NAVY)
    add_box(slide, 9.78, 0, WIDTH - 9.78, HEIGHT, "1B3949")
    add_box(slide, 10.36, 1.13, 1.95, 1.95, TEAL, radius=True)
    add_box(slide, 10.70, 1.48, 1.27, 1.27, MINT, radius=True)
    add_box(slide, 10.99, 1.77, 0.69, 0.69, CORAL, radius=True)
    add_box(slide, 10.14, 3.53, 2.45, 0.06, GOLD, radius=True)
    add_box(slide, 10.14, 3.85, 1.75, 0.06, "7EABB0", radius=True)
    add_box(slide, 10.14, 4.17, 2.14, 0.06, "7EABB0", radius=True)
    add_text(slide, 0.8, 0.76, 8.2, 0.32, "INSE 6120  /  PROJECT PRESENTATION",
             size=11, fill=GOLD, bold=True)
    add_text(slide, 0.8, 1.55, 8.4, 1.65,
             "What does an AI browser\nassistant connect to?",
             size=34, fill=WHITE, bold=True, font="Helvetica Neue")
    add_text(slide, 0.83, 3.55, 7.9, 0.78,
             "An observational look at network traffic during AI-assisted browsing",
             size=19, fill="D2DEDF")
    add_text(slide, 0.83, 5.86, 7.8, 0.42,
             "HAR captures  ·  983 primary requests  ·  12 primary captures",
             size=12, fill="B7C7CA")
    add_footer(slide, 1, dark=True)

    # 2. Question and scope
    slide = new_slide(prs)
    add_header(slide, "The question", "What can a network capture actually tell us?",
               "The project examines visible traffic around AI-assisted browsing on a university site.")
    add_box(slide, 0.68, 2.15, 7.55, 3.65, NAVY, radius=True)
    add_text(slide, 1.02, 2.55, 6.8, 0.32, "STUDY QUESTION", size=10, fill=GOLD, bold=True)
    add_text(slide, 1.02, 3.05, 6.6, 1.5,
             "Which destinations and request patterns appear in the captured browser traffic?",
             size=27, fill=WHITE, bold=True, font="Helvetica Neue")
    add_text(slide, 1.04, 5.06, 6.55, 0.46,
             "The unit of evidence is the recorded request—not a provider's full data handling.",
             size=13, fill="CFDCDD")
    add_text(slide, 8.75, 2.25, 3.8, 0.32, "WE LOOKED AT", size=10, fill=TEAL, bold=True)
    add_bullet(slide, 8.74, 2.75, 3.95, "Contacted hosts and domain categories", 16)
    add_bullet(slide, 8.74, 3.56, 3.95, "Endpoint patterns and HTTP statuses", 16)
    add_bullet(slide, 8.74, 4.37, 3.95, "Exact test-string matches in readable fields", 16)
    add_box(slide, 8.74, 5.4, 3.9, 0.66, MINT, radius=True)
    add_text(slide, 8.98, 5.55, 3.45, 0.35,
             "Observed traffic ≠ complete privacy audit", size=12, fill=INK, bold=True)
    add_footer(slide, 2)

    # 3. Capture scope
    slide = new_slide(prs, NAVY)
    add_header(slide, "The evidence", "Two evidence sets, with different capture contexts",
               "Primary results describe webpage/baseline captures; supplementary captures stay separate.",
               dark=True)
    add_stat_card(slide, 0.72, 2.30, 3.72, 2.05, "12", "primary captures",
                  "AI-assisted webpage and baseline captures", accent=GOLD, dark=True)
    add_stat_card(slide, 4.81, 2.30, 3.72, 2.05, "983", "primary requests",
                  "Used for the main domain, endpoint, and status analysis", accent=TEAL, dark=True)
    add_stat_card(slide, 8.90, 2.30, 3.72, 2.05, "40", "unique hosts",
                  "Hostname count in the primary dataset", accent=CORAL, dark=True)
    add_box(slide, 0.73, 4.76, 11.90, 1.30, "203B4C", radius=True)
    add_text(slide, 1.02, 4.98, 1.3, 0.4, "SEPARATE", size=11, fill=GOLD, bold=True)
    add_text(slide, 2.37, 4.91, 2.9, 0.48, "13 captures  ·  723 requests",
             size=17, fill=WHITE, bold=True)
    add_text(slide, 5.50, 4.93, 6.7, 0.70,
             "Supplementary set: 12 service-worker captures plus one broader Comet assistant/browser capture. "
             "These are not a like-for-like extension of the primary set.",
             size=12, fill="CFDCDD")
    add_footer(slide, 3, dark=True,
               source="Sources: consolidated project summary; Step 3 primary dataset README")

    # 4. Method
    slide = new_slide(prs)
    add_header(slide, "How the analysis works", "From a HAR file to a bounded finding",
               "The workflow prioritizes request metadata and explicit limits on what the record can show.")
    steps = [
        ("01", "Capture", "Save browser network activity as HAR."),
        ("02", "Select", "Inventory captures and keep distinct contexts apart."),
        ("03", "Normalize", "Analyze request metadata; remove query strings and fragments."),
        ("04", "Classify", "Group hosts, response statuses, and endpoint patterns."),
        ("05", "Inspect", "Search readable HAR body fields for the exact suggested string."),
    ]
    x_positions = [0.72, 3.23, 5.74, 8.25, 10.76]
    for i, (num, heading, body) in enumerate(steps):
        x = x_positions[i]
        add_box(slide, x, 2.55, 1.95, 0.58, NAVY, radius=True)
        add_text(slide, x + 0.16, 2.68, 1.56, 0.29, num + "  " + heading.upper(),
                 size=11, fill=WHITE, bold=True)
        add_box(slide, x + 0.78, 3.42, 0.04, 0.56, TEAL)
        add_text(slide, x, 4.18, 2.00, 1.18, body, size=13, fill=INK)
        if i < 4:
            add_text(slide, x + 2.08, 2.70, 0.34, 0.3, "›",
                     size=23, fill=CORAL, bold=True, align=PP_ALIGN.CENTER)
    add_box(slide, 0.75, 5.82, 11.82, 0.60, MINT, radius=True)
    add_text(slide, 1.00, 5.97, 11.3, 0.30,
             "Primary metadata excludes request/response bodies, cookies, authorization values, and headers.",
             size=12, fill=INK, bold=True)
    add_footer(slide, 4, source="Source: Step 3 primary dataset README; project analysis scripts")

    # 5. Domain categories
    domains = data["domain_counts"]
    google = domains["Third-party Google service / infrastructure"]
    university = domains["Concordia / first-party university"]
    other = data["primary_requests"] - google - university
    slide = new_slide(prs)
    add_header(slide, "Finding 01  /  destinations", "University and Google hosts account for most classified requests",
               "Host-based categories describe where requests went; they do not reveal the full payload.")
    add_text(slide, 0.82, 2.22, 7.85, 0.32, "PRIMARY REQUESTS BY DOMAIN CATEGORY", size=10, fill=TEAL, bold=True)
    maximum = max(google, university, other)
    add_bar(slide, 0.85, 2.90, 7.30, "Google services / infrastructure", google, maximum,
            TEAL, f"{google}  ·  {google / 983:.1%}", label_w=3.45)
    add_bar(slide, 0.85, 3.78, 7.30, "Concordia / first-party", university, maximum,
            BLUE, f"{university}  ·  {university / 983:.1%}", label_w=3.45)
    add_bar(slide, 0.85, 4.66, 7.30, "All other categories", other, maximum,
            CORAL, f"{other}  ·  {other / 983:.1%}", label_w=3.45)
    add_box(slide, 9.00, 2.40, 3.48, 3.35, NAVY, radius=True)
    add_text(slide, 9.30, 2.75, 2.85, 0.44, f"{google + university}",
             size=34, fill=WHITE, bold=True, font="Helvetica Neue")
    add_text(slide, 9.32, 3.34, 2.84, 0.48, "of 983 requests",
             size=14, fill="CFDCDD")
    add_text(slide, 9.32, 4.09, 2.72, 0.82,
             f"{(google + university) / 983:.0%} were classified as Google or Concordia.",
             size=16, fill=GOLD, bold=True)
    add_text(slide, 9.32, 5.04, 2.78, 0.38,
             "Classification is based on hostnames.", size=11, fill="CFDCDD")
    add_footer(slide, 5, source="Source: Step 4 domain_category_counts.csv; 983 primary requests")

    # 6. Endpoint types
    endpoints = data["endpoint_counts"]
    static = endpoints["Static asset"]
    supporting = endpoints["Webpage or supporting service request"]
    telemetry = endpoints["Telemetry / reporting / browser service"]
    other_endpoint = sum(endpoints.values()) - static - supporting - telemetry
    slide = new_slide(prs)
    add_header(slide, "Finding 02  /  request patterns", "Most requests were assets or supporting services",
               "Endpoint labels are analyst classifications based on observed hosts and URL paths.")
    add_text(slide, 0.83, 2.23, 7.75, 0.32, "PRIMARY ENDPOINT CLASSIFICATION", size=10, fill=TEAL, bold=True)
    maximum = max(static, supporting, telemetry, other_endpoint)
    add_bar(slide, 0.84, 2.85, 7.20, "Static assets", static, maximum,
            TEAL, f"{static}", label_w=2.65)
    add_bar(slide, 0.84, 3.62, 7.20, "Webpage / supporting service", supporting, maximum,
            BLUE, f"{supporting}", label_w=2.65)
    add_bar(slide, 0.84, 4.39, 7.20, "Telemetry / browser service", telemetry, maximum,
            GOLD, f"{telemetry}", label_w=2.65)
    add_bar(slide, 0.84, 5.16, 7.20, "Other identified types", other_endpoint, maximum,
            CORAL, f"{other_endpoint}", label_w=2.65)
    add_box(slide, 8.72, 2.45, 3.85, 3.55, MINT, radius=True)
    add_text(slide, 9.02, 2.79, 3.20, 0.34, "SPECIFIC PATTERNS", size=10, fill=TEAL, bold=True)
    add_bullet(slide, 9.02, 3.31, 3.17,
               "MaxAI: 2 summary and 2 upload endpoint requests", 13, h=0.78)
    add_bullet(slide, 9.02, 4.26, 3.17,
               "Opera Composer: 2 chat and 3 conversation-retrieval requests", 13, h=0.92)
    add_text(slide, 9.02, 5.40, 3.10, 0.38,
             "Small counts are not proof that other AI activity was absent.",
             size=10, fill=MUTED)
    add_footer(slide, 6, source="Source: Step 6 endpoint_type_summary.csv; endpoint labels are inferential")

    # 7. Status codes
    statuses = data["status_counts"]
    success = statuses["2xx"]
    redirects = statuses["3xx"]
    unknown = statuses["Unknown"]
    slide = new_slide(prs, NAVY)
    add_header(slide, "Finding 03  /  responses", "Most recorded responses were successful",
               "Status describes the HTTP response code in the HAR—not whether a transfer was privacy-safe.",
               dark=True)
    add_text(slide, 0.83, 2.43, 3.85, 1.16, f"{success / 983:.1%}",
             size=58, fill=WHITE, bold=True, font="Helvetica Neue")
    add_text(slide, 0.90, 3.73, 3.60, 0.44, f"{success} of {983} primary requests",
             size=15, fill="CAD7D9")
    add_box(slide, 0.88, 4.47, 6.95, 0.35, "35505D", radius=True)
    add_box(slide, 0.88, 4.47, 6.95 * success / 983, 0.35, TEAL, radius=True)
    add_text(slide, 0.90, 5.02, 6.90, 0.32,
             "2xx responses", size=12, fill=GOLD, bold=True)
    add_box(slide, 8.27, 2.55, 4.18, 1.20, "203B4C", radius=True)
    add_text(slide, 8.58, 2.77, 1.40, 0.54, str(redirects),
             size=30, fill=GOLD, bold=True)
    add_text(slide, 10.00, 2.89, 2.0, 0.33, "redirects (3xx)",
             size=13, fill=WHITE, bold=True)
    add_box(slide, 8.27, 4.04, 4.18, 1.20, "203B4C", radius=True)
    add_text(slide, 8.58, 4.27, 1.40, 0.54, str(unknown),
             size=30, fill=CORAL, bold=True)
    add_text(slide, 10.00, 4.39, 2.0, 0.33, "unknown status",
             size=13, fill=WHITE, bold=True)
    add_text(slide, 8.30, 5.62, 4.12, 0.50,
             "No security or privacy ranking follows from status counts alone.",
             size=11, fill="CFDCDD")
    add_footer(slide, 7, dark=True, source="Source: Step 5 http_status_counts.csv; primary captures only")

    # 8. Prompt visibility
    slide = new_slide(prs)
    add_header(slide, "Finding 04  /  readable content", "Exact prompt text was visible in a small subset of HAR bodies",
               "A positive string match is evidence of visibility in that field; a missing match is inconclusive.")
    add_box(slide, 0.78, 2.35, 3.25, 2.85, NAVY, radius=True)
    add_text(slide, 1.08, 2.69, 2.66, 0.95, "5", size=60, fill=WHITE, bold=True, font="Helvetica Neue")
    add_text(slide, 1.11, 3.83, 2.58, 0.80,
             "request-body matches for the exact suggested string",
             size=15, fill="CFDCDD", bold=True)
    add_box(slide, 4.38, 2.35, 3.25, 2.85, MINT, radius=True)
    add_text(slide, 4.69, 2.69, 2.66, 0.95, "3", size=60, fill=TEAL, bold=True, font="Helvetica Neue")
    add_text(slide, 4.72, 3.83, 2.58, 0.80,
             "supplementary service-worker captures with a request match",
             size=15, fill=INK, bold=True)
    add_box(slide, 7.99, 2.35, 4.47, 2.85, "F0E7D7", radius=True)
    add_text(slide, 8.31, 2.69, 3.80, 0.45, "What this does not establish",
             size=17, fill=INK, bold=True)
    add_bullet(slide, 8.31, 3.34, 3.80,
               "Whether unmatching page content was transmitted", 13, h=0.55, dot=CORAL)
    add_bullet(slide, 8.31, 4.04, 3.80,
               "What a server stored, inferred, or did with data", 13, h=0.66, dot=CORAL)
    add_text(slide, 0.84, 5.68, 11.80, 0.64,
             "Prompt wording varied across captures. The exact string was not detected in the primary webpage captures; "
             "absence from inspected fields is not proof of no transmission.",
             size=13, fill=MUTED)
    add_footer(slide, 8, source="Source: Step 8 payload_detection_audit.csv; exact-string search of inspected HAR fields")

    # 9. Limits
    slide = new_slide(prs, NAVY)
    add_header(slide, "Interpretation", "What this dataset can—and cannot—support",
               "The strongest conclusion is about visibility in these captures, not universal assistant behavior.",
               dark=True)
    add_text(slide, 0.85, 2.29, 5.35, 0.34, "SUPPORTED BY THE CAPTURES", size=10, fill=GOLD, bold=True)
    add_bullet(slide, 0.86, 2.82, 5.30,
               "Observed hosts, request counts, endpoint patterns, and recorded statuses", 15,
               fill=WHITE, dot=TEAL, h=0.77)
    add_bullet(slide, 0.86, 3.78, 5.30,
               "Exact-string matches where readable request bodies were present", 15,
               fill=WHITE, dot=TEAL, h=0.77)
    add_bullet(slide, 0.86, 4.74, 5.30,
               "A bounded map of network activity in the captured sessions", 15,
               fill=WHITE, dot=TEAL, h=0.77)
    add_box(slide, 6.72, 2.35, 5.72, 3.75, "203B4C", radius=True)
    add_text(slide, 7.08, 2.70, 4.96, 0.34, "NOT ESTABLISHED HERE", size=10, fill=CORAL, bold=True)
    add_bullet(slide, 7.08, 3.22, 4.94,
               "Identical behavior under standardized prompts or durations", 14,
               fill=WHITE, dot=CORAL, h=0.70)
    add_bullet(slide, 7.08, 4.10, 4.94,
               "Complete payload contents or provider-side processing", 14,
               fill=WHITE, dot=CORAL, h=0.70)
    add_bullet(slide, 7.08, 4.98, 4.94,
               "A privacy-risk score from request volume alone", 14,
               fill=WHITE, dot=CORAL, h=0.70)
    add_footer(slide, 9, dark=True,
               source="Limitations: Step 9 consolidated findings; capture inventory and primary dataset README")

    # 10. Takeaway
    slide = new_slide(prs)
    add_header(slide, "Takeaway", "A useful map of connections—not a verdict on privacy",
               "The HAR data reveals where captured requests went and how they were classified.")
    add_box(slide, 0.77, 2.26, 7.25, 3.60, TEAL, radius=True)
    add_text(slide, 1.12, 2.67, 6.45, 0.36, "THE CENTRAL RESULT", size=10, fill="D7ECE6", bold=True)
    add_text(slide, 1.12, 3.25, 6.35, 1.60,
             "Requests span university, Google, and other service infrastructure—while readable prompt evidence is limited.",
             size=25, fill=WHITE, bold=True, font="Helvetica Neue")
    add_box(slide, 8.48, 2.26, 4.00, 3.60, NAVY, radius=True)
    add_text(slide, 8.82, 2.68, 3.26, 0.34, "NEXT QUESTIONS", size=10, fill=GOLD, bold=True)
    add_bullet(slide, 8.82, 3.26, 3.22,
               "Repeat with standardized prompts and duration", 13, fill=WHITE, h=0.74)
    add_bullet(slide, 8.82, 4.20, 3.22,
               "Inspect payloads safely in a controlled environment", 13, fill=WHITE, h=0.74)
    add_bullet(slide, 8.82, 5.14, 3.22,
               "Keep webpage and service-worker evidence separate", 13, fill=WHITE, h=0.62)
    add_text(slide, 0.84, 6.20, 11.65, 0.34,
             "Thank you  ·  Questions", size=16, fill=INK, bold=True)
    add_footer(slide, 10, source="Evidence: primary analysis (12 captures / 983 requests); supplementary evidence kept separate")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUTPUT)


if __name__ == "__main__":
    create_presentation(load_evidence())
    print(f"Created {OUTPUT}")
