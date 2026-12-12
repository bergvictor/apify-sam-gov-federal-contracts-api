from src.parser import matches_set_aside, normalize_opportunity, strip_html


def test_strip_html_cleans_entities_and_tags():
    assert strip_html("<p>Hello&nbsp; <b>World</b></p>") == "Hello World"
    assert strip_html("") is None


def test_normalize_opportunity_extracts_embedded_phone_and_email():
    search_item = {
        "_id": "0093df157e5c472da6471f2cdb21a2a5",
        "isActive": True,
        "isCanceled": False,
        "title": "Sonar Repair",
        "type": {"code": "p", "value": "Presolicitation"},
        "solicitationNumber": "N0010427RNA95",
        "publishDate": "2026-12-12T12:23:20Z",
        "organizationHierarchy": [
            {"level": 1, "name": "DEPT OF DEFENSE"},
            {"level": 2, "name": "DEPT OF THE NAVY"},
            {"level": 3, "name": "NAVSUP"},
        ],
    }
    detail = {
        "data2": {
            "type": "p",
            "title": "58--PROJECTOR,SONAR",
            "naics": [{"code": ["541511"], "type": "primary"}],
            "classificationCode": "5845",
            "solicitation": {
                "setAside": "SBA",
                "deadlines": {"response": "2027-01-26T00:00:00-04:00"},
            },
            "pointOfContact": [
                {
                    "type": "primary",
                    "email": "STEPHEN.A.KNOX.CIV@US.NAVY.MIL",
                    "fullName": "STEPHEN A. KNOX, N744.17, PHONE (717)605-6805, EMAIL STEPHEN.A.KNOX.CIV@US.NAVY.MIL",
                }
            ],
            "placeOfPerformance": {"city": {"name": "Mechanicsburg"}, "state": {"code": "PA"}, "zip": "17050"},
        },
        "description": [{"body": "<p>Repair <strong>sonar</strong> units.</p>"}],
    }

    row = normalize_opportunity(search_item, detail)
    assert row["opportunityId"] == "0093df157e5c472da6471f2cdb21a2a5"
    assert row["department"] == "DEPT OF DEFENSE"
    assert row["agency"] == "DEPT OF THE NAVY"
    assert row["naicsCode"] == "541511"
    assert row["setAside"] == "SBA"
    assert row["contactName"] == "STEPHEN A. KNOX, N744.17"
    assert row["contactEmail"] == "stephen.a.knox.civ@us.navy.mil"
    assert row["contactPhone"] == "(717)605-6805"
    assert row["placeOfPerformance"] == "Mechanicsburg, PA, 17050"
    assert row["description"] == "Repair sonar units."
    assert row["samUrl"] == "https://sam.gov/opp/0093df157e5c472da6471f2cdb21a2a5/view"


def test_matches_set_aside_filter():
    row = {"setAside": "SBA"}
    assert matches_set_aside(row, "")
    assert matches_set_aside(row, "sba")
    assert not matches_set_aside(row, "8A")
