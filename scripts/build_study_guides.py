#!/usr/bin/env python3
"""Build the concise, printable Aprax topic and language guide."""

from pathlib import Path
import textwrap


GUIDES = [
    ("Microsoft Windows", "Operating systems / Desktop", "A concise orientation to current Windows editions, system settings, file management, and the role of Windows in personal and enterprise computing.", ("Compare Windows desktop and server editions.", "Review files, users, updates, and basic system settings.", "Explore how WSL connects Windows with Linux tools.")),
    ("Apple macOS & iOS", "Operating systems / Apple platforms", "An overview of Apple's operating-system family, its Unix foundations, device ecosystem, and official developer resources.", ("Distinguish macOS, iOS, and their target devices.", "Review the Darwin and Unix foundations of macOS.", "Find current platform and developer documentation.")),
    ("Android & ChromeOS", "Operating systems / Mobile and web", "A short introduction to Android and ChromeOS, their Linux foundations, and the tools used to build and manage apps.", ("Compare Android mobile devices with ChromeOS computers.", "Review the Android SDK and platform version resources.", "Learn how ChromeOS Flex supports compatible computers.")),
    ("Kali Linux", "Operating systems / Linux", "An introduction to Kali Linux, a Debian-based distribution for authorized security testing, digital forensics, and security education.", ("Understand Kali's Debian base and specialist purpose.", "Use the official installation and documentation guides.", "Practice only in systems you own or are authorized to test.")),
    ("Parrot Security OS", "Operating systems / Linux", "A concise overview of Parrot OS, its security and privacy focus, and how its official documentation supports safe learning.", ("Compare security, privacy, and general-purpose editions.", "Review official installation and documentation resources.", "Use a legal lab environment for security exercises.")),
    ("Ubuntu & Debian", "Operating systems / Linux", "A quick comparison of two influential Debian-family Linux distributions used on desktops, servers, and cloud systems.", ("Review Debian's stable release approach.", "Explore Ubuntu desktop and server use cases.", "Learn package management and long-term support concepts.")),
    ("Arch Linux & Fedora", "Operating systems / Linux", "An introduction to Arch's rolling-release model and Fedora's community-driven releases, with emphasis on updates and system administration.", ("Compare rolling releases with time-based releases.", "Review official installation and release documentation.", "Understand package updates and system maintenance.")),
    ("UNIX & BSD Pioneers", "Operating systems / History", "A brief historical guide to Unix and BSD, the systems and ideas that shaped modern multiuser operating systems.", ("Trace the influence of early Unix and BSD.", "Compare the roles of FreeBSD and OpenBSD today.", "Use historical archives to explore primary sources.")),
    ("MS-DOS & CP/M", "Operating systems / History", "A short guide to the command-line operating systems that helped define early personal computing and software distribution.", ("Compare CP/M and MS-DOS in early personal computers.", "Review command-line interfaces and disk-based workflows.", "Explore FreeDOS as a modern open-source continuation.")),
    ("Early Mainframe OS (1950s - 60s)", "Operating systems / History", "An introduction to early batch and time-sharing systems, including the ideas that led to modern operating systems.", ("Review batch processing and early job scheduling.", "Explore IBM OS/360 and its historical context.", "Learn how Multics influenced later operating-system design.")),
    ("Python", "Programming languages", "A compact Python learning outline covering readable syntax, core data structures, functions, modules, and practical automation.", ("Practice variables, conditions, loops, and functions.", "Use lists, dictionaries, and modules to organize programs.", "Build small data or automation projects and test them.")),
    ("Bash / Shell Scripting", "Programming languages", "A practical introduction to shell commands and scripts for automating repeatable tasks on Unix-like systems.", ("Practice paths, pipes, redirection, and command options.", "Use variables, conditionals, and loops in scripts.", "Quote inputs and check command exit statuses.")),
    ("Go (Golang)", "Programming languages", "A short guide to Go's compiled workflow, packages, static types, error handling, and built-in concurrency primitives.", ("Create a module and organize code into packages.", "Practice structs, interfaces, and explicit error handling.", "Explore goroutines and channels with small examples.")),
    ("C Language", "Programming languages", "An introduction to C programming, from compilation and functions to pointers, memory, and portable systems code.", ("Compile a small program and understand its build steps.", "Practice arrays, pointers, and function interfaces.", "Use bounds checks and sanitizers while learning memory.")),
    ("C++", "Programming languages", "A concise C++ learning path covering modern language fundamentals, the standard library, resource ownership, and compilation.", ("Practice types, functions, classes, and templates.", "Use standard containers and algorithms.", "Learn RAII and safe resource ownership.")),
    ("Rust", "Programming languages", "A quick introduction to Rust's ownership model, type system, Cargo workflow, and memory-safe systems programming.", ("Create and build a project with Cargo.", "Practice ownership, borrowing, and pattern matching.", "Use Result and Option to handle expected failures.")),
    ("JavaScript & Node.js", "Programming languages", "A short guide to JavaScript in browsers and Node.js, including modern syntax, asynchronous work, and web APIs.", ("Practice modules, objects, arrays, and functions.", "Understand promises and async/await.", "Use browser APIs or Node.js APIs in a small project.")),
    ("SQL (Structured Query Language)", "Programming languages", "A practical overview of relational data and the SQL statements used to define, read, and update it.", ("Model tables with keys and clear relationships.", "Practice SELECT, filtering, joins, and aggregation.", "Use transactions and parameterized queries.")),
    ("Assembly (x86 / ARM)", "Programming languages", "An introduction to processor instructions, registers, memory, and the relationship between assembly and compiled programs.", ("Identify registers, instructions, and addressing modes.", "Compare x86 and ARM instruction-set concepts.", "Study compiler output in a controlled learning environment.")),
    ("Physics", "Science", "A broad map of physics, from motion and energy to fields, waves, quantum ideas, and the structure of the universe.", ("Begin with measurement, units, and vectors.", "Connect forces and motion to conservation of energy.", "Progress from waves and fields to modern physics.")),
    ("Chemistry", "Science", "A concise chemistry outline connecting atomic structure, the periodic table, bonding, reactions, and laboratory safety.", ("Relate atomic structure to periodic trends.", "Practice bonding, equations, and reaction quantities.", "Use reliable procedures and safety guidance in labs.")),
    ("Biology & Earth Science", "Science", "An introduction to living systems and Earth processes, from cells and ecosystems to rocks, oceans, and climate.", ("Review cells, heredity, evolution, and ecosystems.", "Connect geology, oceans, weather, and climate systems.", "Interpret evidence from observations and data.")),
    ("History", "Humanities", "A guide to studying the past through context, chronology, primary sources, and the comparison of different perspectives.", ("Place events in geographic and chronological context.", "Distinguish primary sources from later interpretation.", "Compare evidence and perspectives before drawing conclusions.")),
    ("Mathematics", "Mathematics", "A flexible path through core mathematics, emphasizing clear definitions, worked examples, practice, and connections between ideas.", ("Strengthen algebra and geometry foundations.", "Build toward functions, calculus, and discrete math.", "Use statistics to describe and question data.")),
    ("Computer Science & Cybersecurity", "Technology", "A foundation for computing concepts, software design, networking, and responsible cybersecurity practice.", ("Learn algorithms, data structures, and programming.", "Understand networks, systems, and secure design basics.", "Follow legal, ethical, and responsible security practices.")),
]


def pdf_text(value: str) -> str:
    ascii_value = value.encode("ascii", "replace").decode("ascii")
    return ascii_value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def text_command(x: int, y: int, size: int, font: str, value: str, color: str = "0.10 0.14 0.23") -> str:
    return f"BT /{font} {size} Tf {color} rg {x} {y} Td ({pdf_text(value)}) Tj ET"


def make_page(number: int, guide: tuple[str, str, str, tuple[str, ...]]) -> bytes:
    title, category, summary, bullets = guide
    commands = [
        "q 0.31 0.27 0.84 rg 0 760 612 32 re f Q",
        text_command(48, 724, 10, "F2", "APRAX V1.2  /  2026-2027 STUDY GUIDE", "0.31 0.27 0.84"),
        text_command(48, 690, 10, "F2", category.upper(), "0.40 0.45 0.56"),
    ]

    title_lines = textwrap.wrap(title, width=38) or [title]
    y = 652
    for line in title_lines[:2]:
        commands.append(text_command(48, y, 24, "F2", line))
        y -= 31

    y -= 8
    commands.extend([
        f"q 0.87 0.88 0.95 RG 48 {y} m 564 {y} l S Q",
        text_command(48, y - 34, 13, "F2", "At a glance"),
    ])
    y -= 58
    for line in textwrap.wrap(summary, width=84):
        commands.append(text_command(48, y, 11, "F1", line, "0.34 0.39 0.49"))
        y -= 17

    y -= 25
    commands.append(text_command(48, y, 13, "F2", "A quick study outline"))
    y -= 30
    for bullet in bullets:
        wrapped = textwrap.wrap(bullet, width=79)
        commands.append(f"q 0.31 0.27 0.84 rg 51 {y + 3} 5 5 re f Q")
        for line_index, line in enumerate(wrapped):
            commands.append(text_command(66, y - line_index * 17, 11, "F1", line, "0.22 0.27 0.37"))
        y -= max(33, len(wrapped) * 17 + 14)

    commands.extend([
        "q 0.95 0.95 1 rg 48 110 516 74 re f Q",
        text_command(64, 158, 10, "F2", "STUDY TIP", "0.31 0.27 0.84"),
        text_command(64, 137, 10, "F1", "Write a short summary from memory, then check it against trusted sources.", "0.27 0.32 0.42"),
        text_command(64, 120, 10, "F1", "Use the links on Aprax for deeper reading and current reference material.", "0.27 0.32 0.42"),
        f"q 0.87 0.88 0.95 RG 48 72 m 564 72 l S Q",
        text_command(48, 50, 9, "F1", "Aprax Learning Library  |  Brief reference guide"),
        text_command(530, 50, 9, "F2", str(number), "0.31 0.27 0.84"),
    ])
    return ("\n".join(commands) + "\n").encode("ascii")


def build_pdf() -> None:
    objects: list[bytes] = []

    def add_object(value: bytes) -> int:
        objects.append(value)
        return len(objects)

    catalog_id = add_object(b"")
    pages_id = add_object(b"")
    regular_font_id = add_object(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    bold_font_id = add_object(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")
    page_ids = []

    for page_number, guide in enumerate(GUIDES, start=1):
        stream = make_page(page_number, guide)
        stream_id = add_object(
            b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"endstream"
        )
        page_id = add_object(
            f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 612 792] "
            f"/Resources << /Font << /F1 {regular_font_id} 0 R /F2 {bold_font_id} 0 R >> >> "
            f"/Contents {stream_id} 0 R >>".encode("ascii")
        )
        page_ids.append(page_id)

    kids = " ".join(f"{page_id} 0 R" for page_id in page_ids)
    objects[catalog_id - 1] = f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode("ascii")
    objects[pages_id - 1] = f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode("ascii")

    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for object_number, body in enumerate(objects, start=1):
        offsets.append(len(output))
        output.extend(f"{object_number} 0 obj\n".encode("ascii"))
        output.extend(body)
        output.extend(b"\nendobj\n")

    xref_offset = len(output)
    output.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.extend(
        f"trailer\n<< /Size {len(objects) + 1} /Root {catalog_id} 0 R >>\n"
        f"startxref\n{xref_offset}\n%%EOF\n".encode("ascii")
    )

    destination = Path(__file__).resolve().parents[1] / "study-guides.pdf"
    destination.write_bytes(output)
    print(f"Created {destination} ({len(GUIDES)} pages)")


if __name__ == "__main__":
    build_pdf()
