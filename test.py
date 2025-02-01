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


if __name__ == "__main__":
    unittest.main()
