import unittest

from scripts.generate_susenotki import generate_markdown


class GenerateMarkdownTests(unittest.TestCase):
    def test_formats_numbered_chapters_and_subchapters_as_headings(self):
        source = """\
----- 1. SYSTEM PLIKÓW--------

Opis pliku.

1.1 Ważne katalogi w Linuksie:

1.1.1 Katalog podstawowy:
Opis katalogu.

1.2 Adresowanie względne:
Adresy opisane w tekście.

1.4.1 wyświetlanie informacji:
Polecenia i ich opisy.
"""
        self.assertEqual(
            generate_markdown(source),
            "# 1. SYSTEM PLIKÓW\n\n"
            "## Wprowadzenie\n\n"
            "Opis pliku.\n\n"
            "## 1.1 Ważne katalogi w Linuksie\n\n"
            "### 1.1.1 Katalog podstawowy\n\n"
            "Opis katalogu.\n\n"
            "## 1.2 Adresowanie względne\n\n"
            "Adresy opisane w tekście.\n\n"
            "### 1.4.1 Wyświetlanie informacji\n\n"
            "Polecenia i ich opisy.\n",
        )

    def test_formats_definition_labels_as_subchapter_headings(self):
        source = """\
1.3 Typy plików:

Normalne : pliki tekstowe i programy.

Katalogi : zawierają wpisy.
"""
        self.assertEqual(
            generate_markdown(source),
            "## 1.3 Typy plików\n\n"
            "### Normalne\n\n"
            "pliki tekstowe i programy.\n\n"
            "### Katalogi\n\n"
            "zawierają wpisy.\n",
        )

    def test_formats_headings_and_directory_sections(self):
        source = """\
    -----SYSTEM PLIKÓW--------

Opis pliku.

    Ważne katalogi w Linuksie:

      /bin/  : pliki systemowe
          dalszy opis /bin/bash
"""
        self.assertEqual(
            generate_markdown(source),
            "# System plików\n\n"
            "## Wprowadzenie\n\n"
            "Opis pliku.\n\n"
            "## Ważne katalogi w Linuksie\n\n"
            "### `/bin/`\n\n"
            "pliki systemowe dalszy opis `/bin/bash`\n",
        )

    def test_keeps_wrapped_list_items_separate(self):
        source = """\
 /home/ : pliki użytkownika
 – .profile ustawienia logowania
 – .bashrc ustawienia
   powłoki bash
"""
        self.assertEqual(
            generate_markdown(source),
            "### `/home/`\n\n"
            "pliki użytkownika\n\n"
            "- `.profile` ustawienia logowania\n"
            "- `.bashrc` ustawienia powłoki bash\n",
        )

    def test_keeps_explanations_as_paragraphs_and_only_source_lists_as_bullets(self):
        source = """\
    /dev/ : urządzenia są reprezentowane jako pliki.
    Mogą być znakowe albo blokowe.
"""
        self.assertEqual(
            generate_markdown(source),
            "### `/dev/`\n\n"
            "urządzenia są reprezentowane jako pliki. Mogą być znakowe albo blokowe.\n",
        )

    def test_formats_source_list_items_without_turning_prose_into_lists(self):
        source = """\
    /home/ : pliki użytkownika np:
  – .profile ustawienia logowania
  – .bashrc ustawienia powłoki
"""
        self.assertEqual(
            generate_markdown(source),
            "### `/home/`\n\n"
            "pliki użytkownika np:\n\n"
            "- `.profile` ustawienia logowania\n"
            "- `.bashrc` ustawienia powłoki\n",
        )

    def test_formats_indented_command_examples_as_nested_list_items(self):
        source = """\
1.4.1 Informacje:
  - "ls" pokazuje pliki
    "ls -a" pokazuje ukryte pliki
    "ls -F" pokazuje typy plików
"""
        self.assertEqual(
            generate_markdown(source),
            "### 1.4.1 Informacje\n\n"
            "- \"ls\" pokazuje pliki\n"
            "  - \"ls -a\" pokazuje ukryte pliki\n"
            "  - \"ls -F\" pokazuje typy plików\n",
        )

    def test_separates_grep_command_from_explanation_and_preserves_backslashes(self):
        source = """\
4.2 Przykłady grep:
  - grep '\\.log$' lista.txt               wiersze kończące się dosłownie na .log
  - grep -E '[0-9]{4}-[0-9]{2}-[0-9]{2}'  daty.txt data w formacie RRRR-MM-DD
  - grep -E '(GET|POST) /api/'  access.log    grupuje metody GET/POST przed "/api/"
"""
        self.assertEqual(
            generate_markdown(source),
            "## 4.2 Przykłady grep\n\n"
            "- <code>grep '\\.log$' lista.txt</code> — wiersze kończące się dosłownie na `.log`\n"
            "- <code>grep -E '[0-9]{4}-[0-9]{2}-[0-9]{2}' daty.txt</code> — data w formacie RRRR-MM-DD\n"
            "- <code>grep -E '(GET|POST) /api/' access.log</code> — grupuje metody GET/POST przed \"`/api/`\"\n",
        )

    def test_formats_root_path_and_paragraph_spacing(self):
        source = "Katalog główny root / .\n\nDrugi akapit."
        self.assertEqual(
            generate_markdown(source),
            "## Wprowadzenie\n\n"
            "Katalog główny root `/`.\n\n"
            "Drugi akapit.\n",
        )


if __name__ == "__main__":
    unittest.main()
