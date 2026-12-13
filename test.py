import json
import unittest
from flatmate import flatten

with open("./data/code.json") as f:
    data = json.load(f)


class FlattenTests(unittest.TestCase):
    def test_flatten(self):
        releases = flatten(data, start="releases", stringify=True)
        self.assertEqual(len(releases), 1168)
        self.assertEqual(
            releases[0],
            {
                "releases.contact.email": "gsa-github.support@gsa.gov",
                "releases.description": "System now maintained in open repo https://github.com/GSA/search-gov.",
                "releases.governmentWideReuseProject": "",
                "releases.homepageURL": "https://search.gov",
                "releases.laborHours": "0",
                "releases.languages": "",
                "releases.license": "",
                "releases.name": "usasearch",
                "releases.openSourceProject": "",
                "releases.organization": "GSA",
                "releases.permissions.licenses": "null",
                "releases.permissions.licenses.URL": "",
                "releases.permissions.licenses.name": "",
                "releases.permissions.usageType": "governmentWideReuse",
                "releases.repositoryURL": "https://github.com/GSA/usasearch",
                "releases.tags": "GSA",
                "releases.vcs": "git",
            },
        )
        self.assertEqual(releases[9]["releases.languages"], "Ruby;Shell")

    def test_flatten_no_stringify(self):
        releases = flatten(data, start="releases", stringify=False)
        self.assertEqual(len(releases), 1168)
        self.assertEqual(
            releases[0],
            {
                "releases.contact.email": "gsa-github.support@gsa.gov",
                "releases.description": "System now maintained in open repo https://github.com/GSA/search-gov.",
                "releases.governmentWideReuseProject": None,
                "releases.homepageURL": "https://search.gov",
                "releases.laborHours": 0,
                "releases.languages": None,
                "releases.license": None,
                "releases.name": "usasearch",
                "releases.openSourceProject": None,
                "releases.organization": "GSA",
                "releases.permissions.licenses": None,
                "releases.permissions.licenses.URL": None,
                "releases.permissions.licenses.name": None,
                "releases.permissions.usageType": "governmentWideReuse",
                "releases.repositoryURL": "https://github.com/GSA/usasearch",
                "releases.tags": "GSA",
                "releases.vcs": "git",
            },
        )
        self.assertEqual(releases[9]["releases.languages"], ["Ruby", "Shell"])


class SkipEmptyColumnsTests(unittest.TestCase):
    def test_preserves_values_before_an_empty_final_row(self):
        items = [{"value": "keep"}, {"value": ""}]
        for stringify in (True, False):
            with self.subTest(stringify=stringify):
                self.assertEqual(
                    flatten(
                        items,
                        columns={"value": "value"},
                        skip_empty_columns=True,
                        stringify=stringify,
                    ),
                    items,
                )

    def test_checks_each_column_across_all_rows(self):
        items = [
            {"earlier": "first", "later": "", "empty": ""},
            {"earlier": "", "later": "last", "empty": ""},
        ]
        for stringify in (True, False):
            with self.subTest(stringify=stringify):
                self.assertEqual(
                    flatten(
                        items,
                        columns={key: key for key in items[0]},
                        skip_empty_columns=True,
                        stringify=stringify,
                    ),
                    [
                        {"earlier": "first", "later": ""},
                        {"earlier": "", "later": "last"},
                    ],
                )

    def test_preserves_zero_and_false(self):
        items = [{"zero": 0, "flag": False}, {"zero": None, "flag": None}]
        self.assertEqual(
            flatten(
                items,
                columns={"zero": "zero", "flag": "flag"},
                skip_empty_columns=True,
                stringify=False,
            ),
            items,
        )

    def test_removes_columns_empty_in_every_row(self):
        items = [
            {"value": "first", "empty": "", "null": None},
            {"value": "last", "empty": "", "null": None},
        ]
        for stringify in (True, False):
            with self.subTest(stringify=stringify):
                self.assertEqual(
                    flatten(
                        items,
                        columns={key: key for key in items[0]},
                        skip_empty_columns=True,
                        stringify=stringify,
                    ),
                    [{"value": "first"}, {"value": "last"}],
                )

    def test_empty_input(self):
        self.assertEqual(
            flatten([], columns={"value": "value"}, skip_empty_columns=True), []
        )


if __name__ == "__main__":
    unittest.main()
