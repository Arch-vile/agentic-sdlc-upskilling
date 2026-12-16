---
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-16T12:24:46+00:00"
verified: []
---

# Watched filter for recommendations

## Context

Mikko cannot find anything to watch on Netflix, because Netflix keeps recommending titles he has already watched to the end. New options get lost among them, and the viewer has to remember what they have already seen. Mikko is an example of a viewer who has already watched a lot of the catalogue.

We are consumer users, not Netflix, so we cannot change Netflix's service or its recommendations. This is therefore a proof of concept that works alongside Netflix. It must be light enough to finish in a couple of hours. It runs locally on a single developer's machine and is not shared with anyone else.

The viewer must not have to download viewing history files by hand from time to time; the data has to stay current on its own. Netflix offers no public API, and reading Netflix with stored credentials or automated browsing breaks Netflix's terms of use and is fragile. A companion browser extension therefore passes on what the viewer's own Netflix session already shows.

## Blueprint

The proof of concept shows the viewer which of Netflix's recommended titles are new to them and which they have already watched to the end. The viewer does not need to check or remember their viewing history.

Recommendations are the titles on the rows of Netflix's home page, as the viewer last saw them in the browser. Viewing history is that of the Netflix profile the viewer is using in the browser.

Watched titles carry a marker. The viewer can also turn on a filter that leaves only new titles visible. When the filter is off, all recommendations are shown with their markers. The filter is off whenever the app opens. If the filter leaves nothing visible, the app says that every recommendation shown has already been watched.

| Title's state for the viewer | Treated as |
| --- | --- |
| Not in the viewer's viewing history | New |
| On Netflix's Continue Watching row | New |
| Netflix shows a new season or new episodes badge on it | New |
| In the viewing history, and none of the above | Watched |

"Watched to the end" means only what Netflix itself shows: a title in the viewing history that Netflix no longer offers to continue. The proof of concept does not measure how much of a film or series the viewer has watched. This keeps it within a couple of hours.

### Architecture

| Part | Responsibility |
| --- | --- |
| Companion browser extension | While the viewer browses Netflix, sends their viewing history and Netflix's current recommendations to the local app. |
| Local app | Shows Netflix's recommendations with watched markers and the filter. |

The local app never handles the viewer's Netflix credentials. Its data is as current as the viewer's latest Netflix visit in the browser.

### Constraints

- No changes are made to Netflix's service or its recommendations.
- The proof of concept runs locally on one developer's machine and is not offered to other users.
- The viewer never downloads or imports data files by hand.

## Scenarios

```gherkin
Feature: Watched filter for recommendations

  Scenario: Fully watched title in recommendations
    Given a film is in the viewer's viewing history
    And it is not on the Continue Watching row
    And Netflix recommends it to them
    When the viewer browses recommendations
    Then the film carries the watched marker

  Scenario: Show only new titles
    Given recommendations include unwatched, watched, continue-watching and new-season titles
    When the viewer turns on the filter that shows only new titles
    Then the watched titles are hidden
    And the unwatched, continue-watching and new-season titles remain visible

  Scenario: Every recommendation already watched
    Given every recommendation is watched
    When the viewer turns on the filter
    Then no titles are visible
    And the app says every recommendation shown has already been watched

  Scenario: Filter starts off
    Given the viewer turned the filter on and closed the app
    When they open the app again
    Then the filter is off
    And all recommendations are visible with their markers

  Scenario: Filter turned off
    Given the viewer has filtered recommendations to new titles only
    When they turn the filter off
    Then all recommendations are visible again
    And watched titles still carry the marker

  Scenario: Partly watched title in recommendations
    Given a series is in the viewer's viewing history
    And it is on the Continue Watching row
    And Netflix recommends it to them
    When the viewer browses recommendations
    Then the series does not carry the watched marker

  Scenario: New season of a watched series
    Given a series is in the viewer's viewing history
    And it is not on the Continue Watching row
    And Netflix shows a new season badge on it
    When the viewer browses recommendations
    Then the series does not carry the watched marker

  Scenario: Title the viewer has not watched
    Given a title is not in the viewer's viewing history
    And Netflix recommends it to them
    When the viewer browses recommendations
    Then the title does not carry the watched marker

  Scenario: History updates without manual downloads
    Given the local app shows a recommended film without the watched marker
    And the viewer then watches the film to the end on Netflix in their browser
    When the viewer next opens the local app
    Then the film carries the watched marker
```
