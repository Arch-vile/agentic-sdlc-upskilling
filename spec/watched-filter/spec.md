---
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-16T12:30:26+00:00"
verified:
  - by: "human:neea.laakso"
    at: "2026-12-16T12:32:30+00:00"
---

# Watched filter for recommendations

## Context

Mikko cannot find anything to watch on Netflix, because Netflix keeps recommending titles he has already watched to the end. New options get lost among them, and the viewer has to remember what they have already seen. Mikko is an example of a viewer who has already watched a lot of the catalogue.

We are consumer users, not Netflix, so we cannot change Netflix's service or its recommendations. This is therefore a proof of concept that works alongside Netflix. It must be light enough to finish in a couple of hours. It runs locally on a single developer's machine and is not shared with anyone else.

The viewer must not have to download viewing history files by hand from time to time; the data has to stay current on its own. Netflix offers no public API, and Netflix shows viewing history only on a page of its own. A companion browser extension therefore reads the data with the viewer's existing Netflix session in the browser, and fetches the viewing history in the background. This is automated access that Netflix's terms of use restrict. We accept that for a personal proof of concept, but do not store credentials or run a separate automated browser.

To fit in a couple of hours, the proof of concept relies only on what Netflix itself shows. It does not measure how much of a title the viewer has watched. As a result, a series the viewer abandoned after one episode, or removed from Continue Watching by hand, counts as watched. When titles have to be matched by name, a shared or localised name can also mark the wrong title. We accept these mistakes for the proof of concept.

## Blueprint

The proof of concept shows the viewer which of Netflix's recommended titles are new to them and which they have already watched. The viewer does not need to check or remember their viewing history.

Recommendations are the rows of Netflix's home page, including Continue Watching. The app shows the same rows, so a title may appear on several rows. Viewing history is that of the Netflix profile the viewer is using in the browser; after the viewer switches profiles, the app shows only the new profile's data.

Each time the viewer opens Netflix's home page, the extension captures the home page rows and fetches the whole viewing history at the same moment, and the app replaces its data with them. If any part of the capture fails, the app keeps its previous data and tells the viewer it may be out of date. Until the first capture, the app tells the viewer to open Netflix's home page in the browser.

A title counts as in the viewing history when the history contains the title itself or any episode of it. Titles are matched by Netflix's own title identifier when the extension can read it, and otherwise by name. A title's state is decided once and is the same on every row where it appears.

| Title's state for the viewer | Treated as |
| --- | --- |
| Not in the viewing history | New |
| On the Continue Watching row | New |
| Netflix shows a new season or new episodes badge on it | New |
| In the viewing history, and none of the above | Watched |

Watched titles carry a marker. The viewer can also turn on a filter that leaves only new titles visible. When the filter is off, all recommendations are shown with their markers. The filter is off whenever the app opens. If the filter leaves nothing visible, the app says that every recommendation shown has already been watched.

### Architecture

| Part | Responsibility |
| --- | --- |
| Companion browser extension | When the viewer opens Netflix's home page, captures its rows, fetches the viewing history with the viewer's session, and sends both to the local app. |
| Local app | Shows the latest captured rows with watched markers and the filter. |

The implementer chooses the browser and the form of the local app, as long as both run on the developer's machine. The implementer also decides whether all home page rows or only those Netflix has loaded are captured, whether captured data survives an app restart, whether an open app refreshes itself when new data arrives, and how games and other badges are handled.

### Constraints

- No changes are made to Netflix's service or its recommendations.
- The proof of concept runs locally on one developer's machine and is not offered to other users.
- The viewer never downloads or imports data files by hand.
- The proof of concept never stores the viewer's Netflix credentials and never runs a separate automated browser.

## Scenarios

```gherkin
Feature: Watched filter for recommendations

  Scenario: Before any data
    Given the extension has not sent any data
    When the viewer opens the local app
    Then the app tells the viewer to open Netflix's home page in the browser

  Scenario: Watched film in recommendations
    Given a film is in the viewer's viewing history
    And it is not on the Continue Watching row
    And it is on a home page row
    When the viewer views recommendations in the local app
    Then the film carries the watched marker

  Scenario: Series with one episode in the history
    Given the viewing history contains one episode of a series
    And the series is not on the Continue Watching row
    And Netflix shows no new-content badge on it
    And it is on a home page row
    When the viewer views recommendations in the local app
    Then the series carries the watched marker

  Scenario: Title on the Continue Watching row
    Given a series is in the viewer's viewing history
    And it is on the Continue Watching row
    And it also appears on another home page row
    When the viewer views recommendations in the local app
    Then the series carries no watched marker on either row

  Scenario Outline: Watched series with a new-content badge
    Given a series is in the viewer's viewing history
    And it is not on the Continue Watching row
    And Netflix shows a <badge> badge on it
    When the viewer views recommendations in the local app
    Then the series does not carry the watched marker

    Examples:
      | badge        |
      | new season   |
      | new episodes |

  Scenario: Title the viewer has not watched
    Given a title on a home page row is not in the viewer's viewing history
    When the viewer views recommendations in the local app
    Then the title does not carry the watched marker

  Scenario: Show only new titles
    Given the filter is off
    And recommendations include unwatched, watched, continue-watching and new-season titles
    When the viewer turns on the filter
    Then the watched titles are hidden
    And the unwatched, continue-watching and new-season titles remain visible

  Scenario: Every recommendation already watched
    Given the filter is off
    And every recommendation is watched
    When the viewer turns on the filter
    Then no titles are visible
    And the app says every recommendation shown has already been watched

  Scenario: Filter turned off
    Given the filter is on
    When the viewer turns the filter off
    Then all recommendations are visible again
    And watched titles still carry the marker

  Scenario: Filter starts off
    Given the viewer turned the filter on and closed the app
    When they open the app again
    Then the filter is off
    And any recommendations shown are visible with their markers

  Scenario: Data updates without manual downloads
    Given the local app shows a recommended film without the watched marker
    And the viewer then watches the film on Netflix in the browser
    And Netflix no longer shows it on the Continue Watching row
    When the viewer opens Netflix's home page
    And then views recommendations in the local app
    Then the film carries the watched marker

  Scenario: Capture fails
    Given the local app shows data from an earlier capture
    When the viewer opens Netflix's home page
    And fetching the viewing history fails
    Then the local app keeps the earlier data
    And it tells the viewer the data may be out of date

  Scenario: Switching profiles
    Given the local app shows data for one Netflix profile
    When the viewer switches to another profile and opens Netflix's home page
    Then the local app shows only the other profile's rows and markers
```
