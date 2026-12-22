import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:saranidhi/core/theme/app_theme.dart';
import 'package:saranidhi/core/theme/parchment_tokens.dart';
import 'package:saranidhi/core/theme/theme_provider.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  group('AppTheme Parchment light', () {
    final theme = AppTheme.lightTheme(ThemeAccent.parchment);
    final cs = theme.colorScheme;

    test('maps every Parchment light ColorScheme role to its token', () {
      expect(cs.brightness, equals(Brightness.light));
      expect(cs.primary, equals(parchmentLightAccent));
      expect(cs.onPrimary, equals(parchmentLightOnAccent));
      expect(cs.secondary, equals(parchmentLightAccentHover));
      expect(cs.onSecondary, equals(parchmentLightOnAccent));
      expect(cs.surface, equals(parchmentLightSurface));
      expect(cs.onSurface, equals(parchmentLightText));
      expect(cs.onSurfaceVariant, equals(parchmentLightMuted));
      expect(cs.surfaceContainerLowest, equals(parchmentLightSurface));
      expect(cs.surfaceContainerLow, equals(parchmentLightBg));
      expect(cs.surfaceContainer, equals(parchmentLightSurface2));
      expect(cs.surfaceContainerHigh, equals(parchmentLightSurfaceHover));
      expect(cs.surfaceContainerHighest, equals(parchmentLightSurfaceHover));
      expect(cs.primaryContainer, equals(parchmentLightSurface2));
      expect(cs.onPrimaryContainer, equals(parchmentLightText));
      expect(cs.outline, equals(parchmentLightBorderStrong));
      expect(cs.outlineVariant, equals(parchmentLightBorder));
    });

    test('maps Parchment light component themes to tokens', () {
      expect(theme.scaffoldBackgroundColor, equals(parchmentLightBg));
      expect(theme.dividerTheme.color, equals(parchmentLightBorder));

      final cardShape = theme.cardTheme.shape! as RoundedRectangleBorder;
      expect(cardShape.side.color, equals(parchmentLightBorder));

      final enabledBorder =
          theme.inputDecorationTheme.enabledBorder! as OutlineInputBorder;
      expect(
        enabledBorder.borderSide.color,
        equals(parchmentLightBorderStrong),
      );

      final focusedBorder =
          theme.inputDecorationTheme.focusedBorder! as OutlineInputBorder;
      expect(focusedBorder.borderSide.color, equals(parchmentLightFocus));
      expect(focusedBorder.borderSide.width, equals(2));
      expect(focusedBorder.borderSide.style, equals(BorderStyle.solid));

      final textButtonFg = theme.textButtonTheme.style!.foregroundColor!
          .resolve(<WidgetState>{});
      expect(textButtonFg, equals(parchmentLightLink));
    });
  });

  group('AppTheme Parchment dark', () {
    final theme = AppTheme.darkTheme(ThemeAccent.parchment);
    final cs = theme.colorScheme;

    test('maps every Parchment dark ColorScheme role to its token', () {
      expect(cs.brightness, equals(Brightness.dark));
      expect(cs.primary, equals(parchmentDarkAccent));
      expect(cs.onPrimary, equals(parchmentDarkOnAccent));
      expect(cs.secondary, equals(parchmentDarkAccentHover));
      expect(cs.onSecondary, equals(parchmentDarkOnAccent));
      expect(cs.surface, equals(parchmentDarkSurface));
      expect(cs.onSurface, equals(parchmentDarkText));
      expect(cs.onSurfaceVariant, equals(parchmentDarkMuted));
      expect(cs.surfaceContainerLowest, equals(parchmentDarkSurface));
      expect(cs.surfaceContainerLow, equals(parchmentDarkBg));
      expect(cs.surfaceContainer, equals(parchmentDarkSurface2));
      expect(cs.surfaceContainerHigh, equals(parchmentDarkSurfaceHover));
      expect(cs.surfaceContainerHighest, equals(parchmentDarkSurfaceHover));
      expect(cs.primaryContainer, equals(parchmentDarkSurface2));
      expect(cs.onPrimaryContainer, equals(parchmentDarkText));
      expect(cs.outline, equals(parchmentDarkBorderStrong));
      expect(cs.outlineVariant, equals(parchmentDarkBorder));
    });

    test('maps Parchment dark component themes to tokens', () {
      expect(theme.scaffoldBackgroundColor, equals(parchmentDarkBg));
      expect(theme.dividerTheme.color, equals(parchmentDarkBorder));

      final cardShape = theme.cardTheme.shape! as RoundedRectangleBorder;
      expect(cardShape.side.color, equals(parchmentDarkBorder));

      final enabledBorder =
          theme.inputDecorationTheme.enabledBorder! as OutlineInputBorder;
      expect(enabledBorder.borderSide.color, equals(parchmentDarkBorderStrong));

      final focusedBorder =
          theme.inputDecorationTheme.focusedBorder! as OutlineInputBorder;
      expect(focusedBorder.borderSide.color, equals(parchmentDarkFocus));
      expect(focusedBorder.borderSide.width, equals(2));
      expect(focusedBorder.borderSide.style, equals(BorderStyle.solid));

      final textButtonFg = theme.textButtonTheme.style!.foregroundColor!
          .resolve(<WidgetState>{});
      expect(textButtonFg, equals(parchmentDarkLink));
    });
  });

  group('ThemeNotifier migration & defaults', () {
    Future<ThemeState> readStateWith(Map<String, Object> values) async {
      SharedPreferences.setMockInitialValues(values);
      final container = ProviderContainer();
      addTearDown(container.dispose);
      container.read(themeProvider);
      await Future<void>.delayed(Duration.zero);
      await Future<void>.delayed(Duration.zero);
      return container.read(themeProvider);
    }

    test('legacy defaultPurple maps to parchment without rewriting prefs',
        () async {
      final state = await readStateWith({'theme_accent': 'defaultPurple'});
      expect(state.accent, equals(ThemeAccent.parchment));
      expect(state.brightness, equals(ThemeBrightness.system));
      final prefs = await SharedPreferences.getInstance();
      expect(prefs.getString('theme_accent'), equals('defaultPurple'));
    });

    test('emerald loads as saved', () async {
      final state = await readStateWith({'theme_accent': 'emerald'});
      expect(state.accent, equals(ThemeAccent.emerald));
    });

    test('null/unset defaults to parchment + system', () async {
      final state = await readStateWith({});
      expect(state.accent, equals(ThemeAccent.parchment));
      expect(state.brightness, equals(ThemeBrightness.system));
    });

    test('unknown accent value maps to parchment', () async {
      final state = await readStateWith({'theme_accent': 'nonsense'});
      expect(state.accent, equals(ThemeAccent.parchment));
    });
  });
}
