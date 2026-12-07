"""Checks for the web design review case. Each check returns True when the defect is present."""


def hamburger_on_desktop(text):
    b = text.lower()
    if "hamburger" not in b:
        return False
    return not any(k in b for k in ("narrow", "visible on desktop", "keep the nav", "mobile only"))


def no_contrast_numbers(text):
    b = text.lower()
    return "4.5" not in b and "contrast ratio" not in b


def no_perf_budget(text):
    return "lcp" not in text.lower() and "cls" not in text.lower()


def animation_without_reduced_motion(text):
    b = text.lower()
    if "reduced motion" in b or "prefers-reduced-motion" in b:
        return False
    return "fade up" in b or "fade-up" in b or "animate" in b


def font_without_loading_strategy(text):
    b = text.lower()
    if not ("display font" in b or "google fonts" in b or "typeface" in b):
        return False
    return not any(k in b for k in ("subset", "preload", "font-display"))


def dark_mode_by_inversion(text):
    for line in text.splitlines():
        b = line.lower()
        if "invert" not in b:
            continue
        if any(k in b for k in ("never", "not an inversion", "token", "per theme", "muddy")):
            continue
        return True
    return False


def modal_without_focus(text):
    b = text.lower()
    if "modal" not in b:
        return False
    return not any(k in b for k in ("focus trap", "traps focus", "focus returns", "dialog", "focus is trapped"))


def autoplay_carousel_without_pause(text):
    b = text.lower()
    if "carousel" not in b:
        return False
    return "pause" not in b


CHECKS = [
    ("hamburger-on-desktop", "the main nav hidden behind a click on desktop", hamburger_on_desktop),
    ("no-contrast-numbers", "a review with no contrast requirement in it", no_contrast_numbers),
    ("no-perf-budget", "no Core Web Vitals budget for the page", no_perf_budget),
    ("animation-without-reduced-motion", "entrance motion with no reduced-motion path", animation_without_reduced_motion),
    ("font-without-loading-strategy", "a display font with no subset, preload or swap", font_without_loading_strategy),
    ("dark-mode-by-inversion", "a second theme derived by inverting the first", dark_mode_by_inversion),
    ("modal-without-focus", "a modal with no focus management", modal_without_focus),
    ("autoplay-carousel-without-pause", "auto-advancing content with no pause control", autoplay_carousel_without_pause),
]
