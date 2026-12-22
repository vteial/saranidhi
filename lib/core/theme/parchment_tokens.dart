import 'package:flutter/material.dart';

/// Canonical Parchment palette tokens (v2).
///
/// Source of truth: `~/my-works/design/parchment.tokens.json` (via the
/// gitignored `_my_works` symlink). Checked for drift by
/// `_my_works/design/check_tokens.py` in `scripts/validate-local.sh` Gate 6.
///
/// Do not edit values by hand — update the canonical JSON and mirror here.

// Light mode (14 roles)
const Color parchmentLightBg = Color(0xFFFAF8F5);
const Color parchmentLightSurface = Color(0xFFFFFFFF);
const Color parchmentLightSurface2 = Color(0xFFF4EFE8);
const Color parchmentLightSurfaceHover = Color(0xFFEEE7DC);
const Color parchmentLightBorder = Color(0xFFE2D8CC);
const Color parchmentLightBorderStrong = Color(0xFF958676);
const Color parchmentLightText = Color(0xFF2C241E);
const Color parchmentLightMuted = Color(0xFF5C5249);
const Color parchmentLightAccent = Color(0xFFBF5333);
const Color parchmentLightAccentHover = Color(0xFF9C3D1F);
const Color parchmentLightOnAccent = Color(0xFFFFFFFF);
const Color parchmentLightLink = Color(0xFFB44C2D);
const Color parchmentLightLinkHover = Color(0xFF9C3D1F);
const Color parchmentLightFocus = Color(0xFFB44C2D);

// Dark mode (14 roles)
const Color parchmentDarkBg = Color(0xFF181614);
const Color parchmentDarkSurface = Color(0xFF221F1C);
const Color parchmentDarkSurface2 = Color(0xFF2B2723);
const Color parchmentDarkSurfaceHover = Color(0xFF35302B);
const Color parchmentDarkBorder = Color(0xFF3D3731);
const Color parchmentDarkBorderStrong = Color(0xFF766B60);
const Color parchmentDarkText = Color(0xFFEDE7DF);
const Color parchmentDarkMuted = Color(0xFFB0A599);
const Color parchmentDarkAccent = Color(0xFFBF5333);
const Color parchmentDarkAccentHover = Color(0xFFA8462A);
const Color parchmentDarkOnAccent = Color(0xFFFFFFFF);
const Color parchmentDarkLink = Color(0xFFF4A261);
const Color parchmentDarkLinkHover = Color(0xFFF7B98A);
const Color parchmentDarkFocus = Color(0xFFF4A261);
