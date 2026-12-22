import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_svg/flutter_svg.dart';
import 'package:go_router/go_router.dart';

import 'package:saranidhi/core/router/app_router.dart';
import 'package:saranidhi/core/theme/app_theme.dart';
import 'package:saranidhi/core/theme/theme_provider.dart';
import 'package:saranidhi/l10n/generated/app_localizations.dart';

/// A branded AppBar with the Saranidhi logo, a theme brightness menu button,
/// and a Settings gear icon.
///
/// On medium/large screens (>= 600px), shows logo + title together in center.
/// On small screens, shows logo as leading icon with title centered.
///
/// Always shows a brightness menu and gear icon on the right to navigate to
/// Settings. Supports an optional [bottom] widget (e.g. TabBar).
class BrandedAppBar extends ConsumerWidget implements PreferredSizeWidget {
  const BrandedAppBar({required this.title, this.bottom, super.key});

  final String title;

  /// Optional widget displayed below the app bar (e.g. a [TabBar]).
  final PreferredSizeWidget? bottom;

  @override
  Size get preferredSize => Size.fromHeight(
        kToolbarHeight + (bottom?.preferredSize.height ?? 0),
      );

  IconData _brightnessIcon(ThemeBrightness mode) => switch (mode) {
    ThemeBrightness.light => Icons.light_mode,
    ThemeBrightness.dark => Icons.dark_mode,
    ThemeBrightness.system => Icons.brightness_auto,
  };

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final screenWidth = MediaQuery.sizeOf(context).width;
    final isWide = screenWidth >= 600;
    final brightness = ref.watch(themeProvider).brightness;
    final l10n = AppLocalizations.of(context);

    final actions = [
      PopupMenuButton<ThemeBrightness>(
        icon: Icon(_brightnessIcon(brightness)),
        tooltip: l10n.appearance,
        initialValue: brightness,
        onSelected: (mode) =>
            ref.read(themeProvider.notifier).setBrightness(mode),
        itemBuilder: (context) => [
          for (final mode in ThemeBrightness.values)
            PopupMenuItem<ThemeBrightness>(
              value: mode,
              child: Row(
                children: [
                  Icon(_brightnessIcon(mode), size: 20),
                  const SizedBox(width: 12),
                  Expanded(
                    child: Text(
                      switch (mode) {
                        ThemeBrightness.light => l10n.light,
                        ThemeBrightness.dark => l10n.dark,
                        ThemeBrightness.system => l10n.system,
                      },
                    ),
                  ),
                  if (mode == brightness) const Icon(Icons.check, size: 18),
                ],
              ),
            ),
        ],
      ),
      IconButton(
        icon: const Icon(Icons.settings_outlined),
        tooltip: 'Settings',
        onPressed: () => context.push(AppRoutes.settings),
      ),
    ];

    if (isWide) {
      return AppBar(
        title: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            SvgPicture.asset('public/logo.svg', width: 28, height: 28),
            const SizedBox(width: 8),
            Text(title),
          ],
        ),
        centerTitle: true,
        actions: actions,
        bottom: bottom,
      );
    }

    return AppBar(
      leading: Padding(
        padding: const EdgeInsets.all(10),
        child: SvgPicture.asset('public/logo.svg', width: 24, height: 24),
      ),
      title: Text(title),
      centerTitle: true,
      actions: actions,
      bottom: bottom,
    );
  }
}
