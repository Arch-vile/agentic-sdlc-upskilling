---
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-16T12:05:00+00:00"
verified: []
---

# Watched filter for recommendations

## Context

Mikko cannot find anything to watch on Netflix, because Netflix keeps recommending titles he has already watched to the end. New options get lost among them, and the viewer has to remember what they have already seen. Mikko is an example of a viewer who has already watched a lot of the catalogue.

We are consumer users, not Netflix, so we cannot change Netflix's service or its recommendations. This is therefore a proof of concept that works alongside Netflix. It must be light enough to finish in a couple of hours. It runs locally on a single developer's machine and is not shared with anyone else.

## Blueprint

The proof of concept shows the viewer which of Netflix's recommended titles are new to them and which they have already watched to the end. The viewer does not need to check or remember their viewing history.

Watched titles carry a marker. The viewer can also turn on a filter that leaves only new titles visible. When the filter is off, all recommendations are shown with their markers.

| Title's state for the viewer | Treated as |
| --- | --- |
| Not watched | New |
| Started but not finished | New |
| Series watched, but a new season or episode has been released | New |
| Watched to the end | Watched |

### Constraints

- No changes are made to Netflix's service or its recommendations.
- The proof of concept runs locally on one developer's machine and is not offered to other users.
- Watched titles are not recommended for rewatching.

## Scenarios

```gherkin
Feature: Watched filter for recommendations

  Scenario: Fully watched title in recommendations
    Given the viewer has watched a film to the end
    And Netflix recommends it to them
    When the viewer browses recommendations
    Then the film carries the watched marker

  Scenario: Show only new titles
    Given recommendations include both new and fully watched titles
    When the viewer turns on the filter that shows only new titles
    Then only new titles remain visible
    And partly watched titles and new seasons are still visible

  Scenario: Filter turned off
    Given the viewer has filtered recommendations to new titles only
    When they turn the filter off
    Then all recommendations are visible again
    And watched titles still carry the marker

  Scenario: Partly watched title in recommendations
    Given the viewer has watched half of a series
    And Netflix recommends it to them
    When the viewer browses recommendations
    Then the series does not carry the watched marker

  Scenario: New season of a watched series
    Given the viewer has watched every season of a series to the end
    And a new season of the series has been released
    When the viewer browses recommendations
    Then the series does not carry the watched marker

  Scenario: Title the viewer has not watched
    Given the viewer has not watched a title
    And Netflix recommends it to them
    When the viewer browses recommendations
    Then the title does not carry the watched marker
```
