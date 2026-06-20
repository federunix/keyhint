"""Pure functions for cheatsheet and shortcut search filtering."""

from __future__ import annotations


def normalized_sheet_queries(query: str) -> set[str]:
    """Return normalized variants of a query for cheatsheet ID matching."""
    normalized = query.lower()
    return {normalized, normalized.replace(" ", "-"), normalized.replace(" ", "")}


def sheet_ids_matching_query(query: str, sheet_ids: list[str]) -> list[str]:
    """Return sheet IDs matching a cheatsheet selection query."""
    if not query:
        return sheet_ids

    queries = normalized_sheet_queries(query)
    matches = []
    for sheet_id in sheet_ids:
        sheet_lower = sheet_id.lower()
        segments = sheet_lower.replace("_", "-").split("-")
        if any(
            sheet_lower == part
            or sheet_lower.startswith(part)
            or any(segment == part or segment.startswith(part) for segment in segments)
            for part in queries
        ):
            matches.append(sheet_id)
    return matches


def pick_best_sheet_id(query: str, matches: list[str]) -> str:
    """Pick the best sheet ID from candidates for a selection query."""
    normalized = query.lower()
    for sheet_id in matches:
        if sheet_id.lower() == normalized:
            return sheet_id
    for sheet_id in matches:
        if sheet_id.lower().startswith(normalized):
            return sheet_id
    normalized_hyphen = normalized.replace(" ", "-")
    for sheet_id in matches:
        if sheet_id.lower().startswith(normalized_hyphen):
            return sheet_id
    return matches[0]


def parse_search_text(
    search_text: str, sheet_ids: list[str]
) -> tuple[str | None, list[str]]:
    """Split search text into cheatsheet selection and binding filter terms.

    Examples:
        "vim" -> ("vim", [])
        "vim copy" -> ("vim", ["copy"])
        "copy" -> (None, ["copy"])
    """
    terms = search_text.strip().split()
    if not terms:
        return None, []

    best_sheet_id: str | None = None
    consumed_terms = 0

    for count in range(1, len(terms) + 1):
        query = " ".join(terms[:count])
        matches = sheet_ids_matching_query(query, sheet_ids)
        if matches:
            best_sheet_id = pick_best_sheet_id(query, matches)
            consumed_terms = count

    binding_terms = [term.lower() for term in terms[consumed_terms:]]
    return best_sheet_id, binding_terms


def get_matching_sheet_ids(search_text: str, sheet_ids: list[str]) -> list[str]:
    """Return sheet IDs matching the cheatsheet portion of the search text."""
    if not search_text:
        return sheet_ids

    sheet_id, binding_terms = parse_search_text(search_text, sheet_ids)
    terms = search_text.strip().split()

    if binding_terms and sheet_id is not None:
        sheet_term_count = len(terms) - len(binding_terms)
        if sheet_term_count > 0:
            return sheet_ids_matching_query(
                " ".join(terms[:sheet_term_count]).lower(), sheet_ids
            )

    matches = sheet_ids_matching_query(search_text.strip().lower(), sheet_ids)
    if matches:
        return matches

    return sheet_ids


def pick_sheet_id_for_search(
    search_text: str,
    sheet_ids: list[str],
    initial_sheet_id: str,
    current_sheet_id: str,
) -> str:
    """Pick the sheet ID for the current search text."""
    if not search_text:
        return initial_sheet_id

    sheet_id, _ = parse_search_text(search_text, sheet_ids)
    if sheet_id is not None:
        return sheet_id
    return current_sheet_id


def binding_matches(binding_filter_terms: list[str], filter_text: str) -> bool:
    """Return whether a binding row matches all binding filter terms."""
    if not binding_filter_terms:
        return True

    lowered = filter_text.lower()
    return all(term in lowered for term in binding_filter_terms)
