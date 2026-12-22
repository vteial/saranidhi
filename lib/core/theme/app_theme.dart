import 'package:flutter/material.dart';
import 'package:saranidhi/core/theme/parchment_tokens.dart';

/// Color accent options for the app.
enum ThemeAccent {
  parchment,
  emerald,
  gold,
  purple;

  String get displayName => switch (this) {
    ThemeAccent.parchment => 'Default',
    ThemeAccent.emerald => 'Emerald',
    ThemeAccent.gold => 'Gold',
    ThemeAccent.purple => 'Purple',
  };

  Color get seedColor => switch (this) {
    ThemeAccent.parchment => parchmentLightAccent,
    ThemeAccent.emerald => const Color(0xFF2E7D32),
    ThemeAccent.gold => const Color(0xFFFF8F00),
    ThemeAccent.purple => const Color(0xFF7B1FA2),
  };
}

/// The brightness mode (light/dark/system).
enum ThemeBrightness {
  light,
  dark,
  system;

  String get displayName => switch (this) {
    ThemeBrightness.light => 'Light',
    ThemeBrightness.dark => 'Dark',
    ThemeBrightness.system => 'System',
  };

  ThemeMode get flutterMode => switch (this) {
    ThemeBrightness.light => ThemeMode.light,
    ThemeBrightness.dark => ThemeMode.dark,
    ThemeBrightness.system => ThemeMode.system,
  };
}

/// Generates Material 3 [ThemeData] for accent + brightness combinations.
/// Total: 4 accents × 2 brightness = 8 variants + system mode.
///
/// Parchment uses explicit role tokens from `parchment_tokens.dart` overlaid
/// on a `fromSeed` base (only for roles without a token). Emerald, Gold, and
/// Purple continue to use `ColorScheme.fromSeed`.
///
/// Accessibility: All themes ensure WCAG AA contrast ratios via Material 3
/// color system, and text styles respect user font scaling preferences.
class AppTheme {
  const AppTheme._();

  static ThemeData lightTheme(ThemeAccent accent) {
    if (accent == ThemeAccent.parchment) {
      return _buildParchmentLight();
    }
    return ThemeData(
      useMaterial3: true,
      colorScheme: ColorScheme.fromSeed(seedColor: accent.seedColor),
      fontFamily: 'Roboto',
      // Ensure all interactive targets are at least 48px for accessibility
      materialTapTargetSize: MaterialTapTargetSize.padded,
      // Tooltip accessibility
      tooltipTheme: const TooltipThemeData(
        preferBelow: true,
        waitDuration: Duration(milliseconds: 500),
      ),
    );
  }

  static ThemeData darkTheme(ThemeAccent accent) {
    if (accent == ThemeAccent.parchment) {
      return _buildParchmentDark();
    }
    return ThemeData(
      useMaterial3: true,
      colorScheme: ColorScheme.fromSeed(
        seedColor: accent.seedColor,
        brightness: Brightness.dark,
      ),
      fontFamily: 'Roboto',
      materialTapTargetSize: MaterialTapTargetSize.padded,
      tooltipTheme: const TooltipThemeData(
        preferBelow: true,
        waitDuration: Duration(milliseconds: 500),
      ),
    );
  }

  static ThemeData _buildParchmentLight() {
    final base = ColorScheme.fromSeed(
      seedColor: parchmentLightAccent,
    );
    final colorScheme = base.copyWith(
      primary: parchmentLightLink,
      onPrimary: parchmentLightOnAccent,
      secondary: parchmentLightAccentHover,
      onSecondary: parchmentLightOnAccent,
      surface: parchmentLightSurface,
      onSurface: parchmentLightText,
      onSurfaceVariant: parchmentLightMuted,
      surfaceContainerLowest: parchmentLightSurface,
      surfaceContainerLow: parchmentLightBg,
      surfaceContainer: parchmentLightSurface2,
      surfaceContainerHigh: parchmentLightSurfaceHover,
      surfaceContainerHighest: parchmentLightSurfaceHover,
      primaryContainer: parchmentLightSurface2,
      onPrimaryContainer: parchmentLightText,
      outline: parchmentLightBorderStrong,
      outlineVariant: parchmentLightBorder,
    );
    return ThemeData(
      useMaterial3: true,
      colorScheme: colorScheme,
      scaffoldBackgroundColor: parchmentLightBg,
      dividerTheme: const DividerThemeData(color: parchmentLightBorder),
      cardTheme: CardThemeData(
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
          side: const BorderSide(color: parchmentLightBorder),
        ),
      ),
      inputDecorationTheme: const InputDecorationTheme(
        enabledBorder: OutlineInputBorder(
          borderSide: BorderSide(color: parchmentLightBorderStrong),
        ),
        focusedBorder: OutlineInputBorder(
          borderSide: BorderSide(color: parchmentLightFocus, width: 2),
        ),
      ),
      filledButtonTheme: FilledButtonThemeData(
        style: FilledButton.styleFrom(
          backgroundColor: parchmentLightAccent,
          foregroundColor: parchmentLightOnAccent,
        ),
      ),
      elevatedButtonTheme: ElevatedButtonThemeData(
        style: ElevatedButton.styleFrom(
          backgroundColor: parchmentLightAccent,
          foregroundColor: parchmentLightOnAccent,
        ),
      ),
      floatingActionButtonTheme: const FloatingActionButtonThemeData(
        backgroundColor: parchmentLightAccent,
        foregroundColor: parchmentLightOnAccent,
      ),
      textButtonTheme: TextButtonThemeData(
        style: TextButton.styleFrom(foregroundColor: parchmentLightLink),
      ),
      fontFamily: 'Roboto',
      materialTapTargetSize: MaterialTapTargetSize.padded,
      tooltipTheme: const TooltipThemeData(
        preferBelow: true,
        waitDuration: Duration(milliseconds: 500),
      ),
    );
  }

  static ThemeData _buildParchmentDark() {
    final base = ColorScheme.fromSeed(
      seedColor: parchmentDarkAccent,
      brightness: Brightness.dark,
    );
    final colorScheme = base.copyWith(
      primary: parchmentDarkLink,
      onPrimary: parchmentDarkBg,
      secondary: parchmentDarkAccentHover,
      onSecondary: parchmentDarkOnAccent,
      surface: parchmentDarkSurface,
      onSurface: parchmentDarkText,
      onSurfaceVariant: parchmentDarkMuted,
      surfaceContainerLowest: parchmentDarkSurface,
      surfaceContainerLow: parchmentDarkBg,
      surfaceContainer: parchmentDarkSurface2,
      surfaceContainerHigh: parchmentDarkSurfaceHover,
      surfaceContainerHighest: parchmentDarkSurfaceHover,
      primaryContainer: parchmentDarkSurface2,
      onPrimaryContainer: parchmentDarkText,
      outline: parchmentDarkBorderStrong,
      outlineVariant: parchmentDarkBorder,
    );
    return ThemeData(
      useMaterial3: true,
      colorScheme: colorScheme,
      scaffoldBackgroundColor: parchmentDarkBg,
      dividerTheme: const DividerThemeData(color: parchmentDarkBorder),
      cardTheme: CardThemeData(
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
          side: const BorderSide(color: parchmentDarkBorder),
        ),
      ),
      inputDecorationTheme: const InputDecorationTheme(
        enabledBorder: OutlineInputBorder(
          borderSide: BorderSide(color: parchmentDarkBorderStrong),
        ),
        focusedBorder: OutlineInputBorder(
          borderSide: BorderSide(color: parchmentDarkFocus, width: 2),
        ),
      ),
      filledButtonTheme: FilledButtonThemeData(
        style: FilledButton.styleFrom(
          backgroundColor: parchmentDarkAccent,
          foregroundColor: parchmentDarkOnAccent,
        ),
      ),
      elevatedButtonTheme: ElevatedButtonThemeData(
        style: ElevatedButton.styleFrom(
          backgroundColor: parchmentDarkAccent,
          foregroundColor: parchmentDarkOnAccent,
        ),
      ),
      floatingActionButtonTheme: const FloatingActionButtonThemeData(
        backgroundColor: parchmentDarkAccent,
        foregroundColor: parchmentDarkOnAccent,
      ),
      textButtonTheme: TextButtonThemeData(
        style: TextButton.styleFrom(foregroundColor: parchmentDarkLink),
      ),
      fontFamily: 'Roboto',
      materialTapTargetSize: MaterialTapTargetSize.padded,
      tooltipTheme: const TooltipThemeData(
        preferBelow: true,
        waitDuration: Duration(milliseconds: 500),
      ),
    );
  }
}
