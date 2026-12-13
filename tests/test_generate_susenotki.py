import unittest

from scripts.generate_susenotki import generate_markdown


class GenerateMarkdownTests(unittest.TestCase):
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
            "- Opis pliku.\n\n"
            "## Ważne katalogi w Linuksie\n\n"
            "### `/bin/`\n\n"
            "- Pliki systemowe dalszy opis `/bin/bash`\n",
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
            "- Pliki użytkownika\n"
            "- `.profile` ustawienia logowania\n"
            "- `.bashrc` ustawienia powłoki bash\n",
        )

    def test_uses_source_indentation_for_nested_lists(self):
        source = """\
    /dev/ : urządzenia
          - Pliki znakowe
          - Pliki blokowe
"""
        self.assertEqual(
            generate_markdown(source),
            "### `/dev/`\n\n"
            "- Urządzenia\n"
            "  - Pliki znakowe\n"
            "  - Pliki blokowe\n",
        )

    def test_nests_examples_after_introductory_colon(self):
        source = """\
    /home/ : pliki użytkownika np:
  – .profile ustawienia logowania
  – .bashrc ustawienia powłoki
"""
        self.assertEqual(
            generate_markdown(source),
            "### `/home/`\n\n"
            "- Pliki użytkownika np:\n"
            "  - `.profile` ustawienia logowania\n"
            "  - `.bashrc` ustawienia powłoki\n",
        )

    def test_formats_root_path_and_paragraph_spacing(self):
        source = "Katalog główny root / .\n\nDrugi akapit."
        self.assertEqual(
            generate_markdown(source),
            "## Wprowadzenie\n\n"
            "- Katalog główny root `/`.\n"
            "- Drugi akapit.\n",
        )


if __name__ == "__main__":
    unittest.main()
