#!/usr/bin/env python3
import json, os, sys, pathlib

def hex_to_rgb(h):
    h=h.strip().lstrip('#')
    if len(h)==8: h=h[:6]
    if len(h)!=6: raise ValueError(h)
    return tuple(int(h[i:i+2],16) for i in (0,2,4))

def rgba(hex_color, a):
    r,g,b = hex_to_rgb(hex_color)
    return f"rgba({r}, {g}, {b}, {a})"

def get(d, *paths):
    for p in paths:
        cur=d
        ok=True
        for k in p.split('.'):
            if isinstance(cur, dict) and k in cur:
                cur=cur[k]
            else:
                ok=False; break
        if ok and isinstance(cur,str): return cur
    return None

def load_colors():
    home=pathlib.Path.home()
    candidates=[
        home/'.local/state/kiite/user/generated/colors.json',  # KiiteShell (live)
        home/'.cache/matugen/colors.json',
        home/'.config/matugen/colors.json',
        home/'.cache/wal/colors.json',
    ]
    for p in candidates:
        if p.exists():
            return json.loads(p.read_text()), p
    print('No KiiteShell/matugen/wal colors.json found; using default Lampcord M3E palette (#6750A4).', file=sys.stderr)
    return {}, pathlib.Path('defaults')

def pick(data, name, *extra):
    # matugen v2: colors.<name>.<dark|default>.hex or colors.<name>.dark
    # matugen v1-ish: colors.dark.<name>
    paths=[
        f'colors.{name}.dark.hex', f'colors.{name}.dark', f'colors.{name}.default.hex', f'colors.{name}.default',
        f'colors.dark.{name}', f'colors.dark.{name}.hex',
        f'material.dark.{name}', f'material.dark.{name}.hex',
    ] + list(extra)
    v=get(data,*paths)
    if v is None:
        raise SystemExit(f'Missing color role: {name}')
    return v if v.startswith('#') else '#'+v

data, src = load_colors()
# map roles (dark scheme)
c = {}
roles = [
 'primary','on_primary','primary_container','on_primary_container',
 'secondary','on_secondary','secondary_container','on_secondary_container',
 'tertiary','on_tertiary','tertiary_container','on_tertiary_container',
 'error','on_error','error_container','on_error_container',
 'background','on_background','surface','on_surface','surface_variant','on_surface_variant',
 'surface_dim','surface_bright','surface_container_lowest','surface_container_low','surface_container','surface_container_high','surface_container_highest',
 'outline','outline_variant','inverse_surface','inverse_on_surface','inverse_primary','scrim','shadow',
]
# allow camelCase keys too
def norm(k): return k.replace('_','')

for r in roles:
    v = get(data,
        f'colors.{r}.dark.hex', f'colors.{r}.dark', f'colors.{r}.default.hex', f'colors.{r}.default',
        f'colors.dark.{r}', f'colors.dark.{r}.hex',
        f'colors.{norm(r)}.dark.hex', f'colors.{norm(r)}.dark', f'colors.{norm(r)}.default.hex', f'colors.{norm(r)}.default',
        f'colors.dark.{norm(r)}',
        r, norm(r), f'{r}.default', f'{r}.dark')
    if v:
        c[r]= v if v.startswith('#') else '#'+v

# fallbacks
defaults = {
 'primary':'#cdc0ec','on_primary':'#443a5f','primary_container':'#574d72','on_primary_container':'#e9deff',
 'secondary':'#cbc2db','on_secondary':'#433d51','secondary_container':'#3e384c','on_secondary_container':'#c4bbd4',
 'tertiary':'#ffcfef','on_tertiary':'#69415f','tertiary_container':'#f4bfe3','on_tertiary_container':'#5f3956',
 'error':'#f97386','on_error':'#490013','error_container':'#871c34','on_error_container':'#ff97a3',
 'background':'#0f0d12','on_background':'#eae3ef','surface':'#0f0d12','on_surface':'#eae3ef','surface_variant':'#27242d','on_surface_variant':'#aea9b4',
 'surface_dim':'#0f0d12','surface_bright':'#2d2a31','surface_container_lowest':'#000000','surface_container_low':'#141218','surface_container':'#1b181f','surface_container_high':'#211e26','surface_container_highest':'#27242d',
 'outline':'#78737e','outline_variant':'#4a4650','inverse_surface':'#fdf7fe','inverse_on_surface':'#575459','inverse_primary':'#645980','scrim':'#000000','shadow':'#000000',
}
for k,v in defaults.items(): c.setdefault(k,v)

primary=c['primary']; on_primary=c['on_primary']; primary_container=c['primary_container']; on_primary_container=c['on_primary_container']
secondary=c['secondary']; on_secondary=c['on_secondary']; secondary_container=c['secondary_container']; on_secondary_container=c['on_secondary_container']
error=c['error']; on_error=c['on_error']
bg=c['background']; on_bg=c['on_background']; surface=c['surface']; on_surface=c['on_surface']
sv=c['surface_variant']; on_sv=c['on_surface_variant']
scl=c['surface_container_lowest']; sc_low=c['surface_container_low']; sc=c['surface_container']; sch=c['surface_container_high']; schi=c['surface_container_highest']
outline=c['outline']; outline_v=c['outline_variant']; inverse_surface=c['inverse_surface']; inverse_on_surface=c['inverse_on_surface']; inverse_primary=c['inverse_primary']

on_surface_rgb = hex_to_rgb(on_surface)
primary_rgb = hex_to_rgb(primary)
hover = rgba(on_surface, 0.05)
hover2 = rgba(on_surface, 0.08)
hover3 = rgba(on_surface, 0.12)
hover4 = rgba(on_surface, 0.16)
mention_bg = rgba(primary, 0.20)
mention_row = rgba(primary, 0.10)
mention_row_hover = rgba(primary, 0.16)
border_subtle = rgba(outline, 0.20)
border_muted = rgba(outline, 0.24)
border_faint = rgba(outline, 0.16)

out = rf'''/**
 * @name Material Discord (Lampcord M3E)
 * @author l6t9
 * @version 3.1.0
 * @description Material 3 Expressive / Material Discord theme adapted for Gravecord (Lampcord look), synced from KiiteShell/Matugen colors ({src.name}). Regenerate with sync-lampcord-m3e-matugen.py.
 */

:root, body, .theme-dark, .theme-darker, .visual-refresh.theme-dark, .visual-refresh.theme-darker, .visual-refresh .theme-dark, .visual-refresh .theme-darker {{
  --m3-primary: {primary};
  --m3-on-primary: {on_primary};
  --m3-primary-container: {primary_container};
  --m3-on-primary-container: {on_primary_container};
  --m3-secondary: {secondary};
  --m3-on-secondary: {on_secondary};
  --m3-secondary-container: {secondary_container};
  --m3-on-secondary-container: {on_secondary_container};
  --m3-tertiary: {c['tertiary']};
  --m3-on-tertiary: {c['on_tertiary']};
  --m3-tertiary-container: {c['tertiary_container']};
  --m3-on-tertiary-container: {c['on_tertiary_container']};
  --m3-error: {error};
  --m3-on-error: {on_error};
  --m3-error-container: {c['error_container']};
  --m3-on-error-container: {c['on_error_container']};
  --m3-background: {bg};
  --m3-on-background: {on_bg};
  --m3-surface: {surface};
  --m3-on-surface: {on_surface};
  --m3-surface-variant: {sv};
  --m3-on-surface-variant: {on_sv};
  --m3-surface-dim: {c['surface_dim']};
  --m3-surface-bright: {c['surface_bright']};
  --m3-surface-container-lowest: {scl};
  --m3-surface-container-low: {sc_low};
  --m3-surface-container: {sc};
  --m3-surface-container-high: {sch};
  --m3-surface-container-highest: {schi};
  --m3-outline: {outline};
  --m3-outline-variant: {outline_v};
  --m3-inverse-surface: {inverse_surface};
  --m3-inverse-on-surface: {inverse_on_surface};
  --m3-inverse-primary: {inverse_primary};
  --m3-scrim: {c['scrim']};
  --m3-shadow: {c['shadow']};



  /* MaterialDiscord-style floating layout (layout only; radii are Rust-controlled) */
  --gap: 8px;
  --custom-guild-list-width: 72px;
  --custom-app-top-bar-height: 0px;
  --custom-channel-header-height: 56px;
  --custom-viewport-padding: 16px;
  --top-bar-height: 0px;
  --top-bar-button-position: titlebar;
  --top-bar-title-position: left;
  --subtle-top-bar-title: off;
  --custom-window-controls: on;
  --window-control-size: 14px;
  --custom-chatbar: off;
  --chatbar-height: 56px;
  --message-radius: 18px;
  --card-radius: 16px;
  --card-radius-big: 18px;
  --app-frame-border: transparent;
  --app-frame-radius: 16px;
  --app-frame-margin: 0px;
  --space-8: 8px;
  --app-frame-background: var(--m3-surface-container-high);
  --font-primary: "Google Sans Flex", "Google Sans", "Inter", "gg sans", "Noto Sans", sans-serif;
  --font-display: "Google Sans Flex", "Google Sans", "Inter", "gg sans", "Noto Sans", sans-serif;
  --font-code: "JetBrainsMono Nerd Font", "JetBrains Mono", "Maple Mono", "gg mono", monospace;

  --radius-none: 0px;
  --radius-xl: 24px;
  --radius-xxl: 28px;

  --app-frame-background: {sch};
  --app-frame-border: transparent;
  --background-base-lowest: {surface};
  --background-base-lower: {sc_low};
  --background-base-low: {surface};
  --background-surface-high: {sch};
  --background-surface-higher: {schi};
  --background-surface-highest: {schi};
  --background-surface-low: {sc_low};
  --bg-surface-raised: {schi};
  --bg-base-primary: {surface};
  --bg-base-secondary: {sc_low};
  --bg-base-tertiary: {sc};
  --bg-overlay-floating: {sc};
  --background-floating: {sc};
  --background-primary: {surface};
  --background-secondary: {sc_low};
  --background-secondary-alt: {sc};
  --background-tertiary: {sc};
  --background-accent: {schi};
  --modal-background: {sc_low};
  --modal-footer-background: {sc};
  --panel-bg: {surface};
  --card-background-default: {sc};
  --card-primary-bg: {sc};
  --card-secondary-bg: {sch};
  --card-secondary-pressed-bg: {schi};
  --home-background: {surface};

  --chat-background: {surface};
  --chat-background-default: {surface};
  --channel-background-default: {sc_low};
  --background-message-hover: {hover};
  --background-message-highlight: {mention_row};
  --background-message-highlight-hover: {mention_row_hover};
  --background-mentioned: {mention_row};
  --background-mentioned-hover: {mention_row_hover};
  --message-mentioned-background-default: {mention_row};
  --message-mentioned-background-hover: {mention_row_hover};
  --message-highlight-background-default: {mention_row};
  --message-highlight-background-hover: {mention_row_hover};
  --message-background-hover: {hover};

  --text-default: {on_surface};
  --text-normal: {on_surface};
  --text-muted: {on_sv};
  --text-subtle: {on_sv};
  --text-strong: {on_surface};
  --text-primary: {on_surface};
  --text-secondary: {on_sv};
  --text-tertiary: {on_sv};
  --text-invert: {sc_low};
  --text-link: {primary};
  --text-brand: {primary};
  --text-feedback-critical: {error};
  --text-feedback-info: {primary};
  --header-primary: {on_surface};
  --header-secondary: {on_sv};
  --header-muted: {on_sv};
  --chat-text-muted: {on_sv};
  --channels-default: {on_sv};
  --channel-icon: {on_sv};
  --embed-title: {on_surface};

  --interactive-text-default: {on_sv};
  --interactive-text-hover: {on_surface};
  --interactive-text-active: {on_surface};
  --interactive-muted: {outline_v};
  --interactive-icon-default: {on_sv};
  --interactive-icon-hover: {on_surface};
  --interactive-icon-active: {on_surface};
  --icon-default: {on_sv};
  --icon-muted: {on_sv};
  --icon-subtle: {on_sv};
  --icon-strong: {on_surface};
  --icon-primary: {on_surface};
  --icon-secondary: {on_sv};
  --icon-tertiary: {on_sv};
  --icon-invert: {sc_low};

  --background-mod-subtle: {hover};
  --background-mod-muted: {hover2};
  --background-mod-normal: {hover3};
  --background-mod-strong: {hover4};
  --background-modifier-hover: {hover};
  --background-modifier-active: {hover2};
  --background-modifier-selected: {hover3};
  --background-modifier-accent: {border_subtle};
  --interactive-background-default: {hover};
  --interactive-background-hover: {hover2};
  --interactive-background-active: {hover3};
  --interactive-background-selected: {sch};

  --brand-500: {primary};
  --background-brand: {primary};
  --blurple-50: {primary};
  --control-brand-foreground: {primary};
  --control-brand-foreground-new: {primary};
  --text-brand: {primary};
  --mention-background: {mention_bg};
  --mention-foreground: {primary};

  --control-primary-background-default: {primary};
  --control-primary-background-hover: {on_primary_container};
  --control-primary-background-active: {primary};
  --control-primary-text-default: {on_primary};
  --control-primary-text-hover: {on_primary};
  --control-primary-text-active: {on_primary};
  --control-primary-icon-default: {on_primary};
  --control-primary-icon-hover: {on_primary};
  --control-primary-icon-active: {on_primary};
  --control-primary-border-default: transparent;
  --control-primary-border-hover: transparent;
  --control-primary-border-active: transparent;

  --control-secondary-background-default: {secondary_container};
  --control-secondary-background-hover: {schi};
  --control-secondary-background-active: {primary_container};
  --control-secondary-text-default: {on_secondary_container};
  --control-secondary-text-hover: {on_primary_container};
  --control-secondary-text-active: {on_primary_container};
  --control-secondary-icon-default: {on_secondary_container};
  --control-secondary-icon-hover: {on_primary_container};
  --control-secondary-icon-active: {on_primary_container};
  --control-secondary-border-default: {outline_v};
  --control-secondary-border-hover: {outline};
  --control-secondary-border-active: {outline};

  --control-critical-primary-background-default: {error};
  --control-critical-primary-background-hover: {c['on_error_container']};
  --control-critical-primary-background-active: {error};
  --control-critical-primary-text-default: {on_error};
  --control-critical-primary-text-hover: {on_error};
  --control-critical-primary-text-active: {on_error};
  --control-critical-primary-icon-default: {on_error};
  --control-critical-primary-icon-hover: {on_error};
  --control-critical-primary-icon-active: {on_error};

  --input-background-default: {sch};
  --input-background-active: {schi};
  --input-background-hover: {schi};
  --input-border-default: {outline_v};
  --input-border-hover: {outline};
  --input-border-active: {primary};
  --input-placeholder-text-default: {on_sv};
  --input-text-default: {on_surface};
  --input-icon-default: {on_sv};

  --border-default: {outline_v};
  --border-muted: {border_muted};
  --border-subtle: {border_subtle};
  --border-strong: {outline};
  --border-faint: {border_faint};
  --border-focus: {primary};
  --chat-border: {border_faint};

  --status-positive: #3ba55c;
  --status-warning: #faa61a;
  --status-danger: #ed4245;
  --status-online: #3ba55c;
  --status-idle: #faa61a;
  --status-dnd: #ed4245;
  --status-offline: #747f8d;
  --user-status-online: #3ba55c;
  --user-status-idle: #faa61a;
  --user-status-dnd: #ed4245;
  --user-status-invisible: #747f8d;
  --user-status-offline: #747f8d;
  --user-status-twitch: #593a93;

  --scrollbar-auto-thumb: {outline_v};
  --scrollbar-auto-track: transparent;
  --scrollbar-thin-thumb: {outline_v};
  --scrollbar-thin-track: transparent;
  --scrollbar-auto-scrollbar-color-thumb: {outline_v};
  --scrollbar-auto-scrollbar-color-track: transparent;

  --embed-background: {sc};
  --embed-background-alternate: {sch};
  --code-background: {sc};
  --spoiler-hidden-background: {schi};
  --spoiler-hidden-background-hover: {secondary_container};
  --spoiler-revealed-background: {sc};
  --textbox-markdown-syntax: {on_sv};
  --background-code: {rgba(primary, 0.08)};

  --switch-background-default: {outline_v};
  --switch-background-hover: {outline};
  --switch-background-active: {primary_container};
  --switch-background-selected-default: {primary};
  --switch-background-selected-hover: {on_primary_container};
  --switch-background-selected-active: {primary};
  --switch-border-default: {outline};
  --switch-border-hover: {on_sv};
  --switch-border-selected-default: {primary};
  --switch-border-selected-hover: {on_primary_container};
  --switch-thumb-background-default: {on_sv};
  --switch-thumb-background-selected-default: {on_primary};
  --switch-thumb-icon-default: {schi};
  --switch-thumb-icon-active: {primary};

  --progressbar-track-background: {outline_v};
  --progressbar-indicator-background: {primary};
}}
'''
# panel rules / selectors (same for any palette)
out += r'''

.name_TNyK-N { color: var(--m3-on-surface-variant); }
.modeSelected_TNyK-N .name_TNyK-N { color: var(--m3-on-surface); }
.wrapper_TNyK-N:hover .name_TNyK-N { color: var(--m3-on-surface); }
.name_yOdhm_ { color: var(--m3-on-surface-variant); font-size: 12px; font-weight: 600; }
.membersGroup_86es0b { color: var(--m3-on-surface-variant); font-size: 12px; font-weight: 600; }
.interactive_zln_tS { color: var(--m3-on-surface-variant); }
.interactive_zln_tS.interactiveSelected_zln_tS { color: var(--m3-on-surface); background-color: var(--m3-surface-container-high); }
.item_xyJHva { color: var(--m3-on-surface-variant); }
.item_xyJHva.active_xyJHva { color: var(--m3-on-surface); background-color: var(--m3-secondary-container); }

.channelTextArea_z_gUBg, .channelTextArea_2x8-Qn { background-color: var(--m3-surface-container-high); /* radius handled in Rust UI */ border: 0 solid transparent; }
.scrollableContainer_2x8-Qn, .themedBackground_2x8-Qn { background-color: transparent; }
/* Account panel pill shape */
.visual-refresh .panels_pog62O {
  /* radius handled in Rust UI */
}

[class*="search_"] > [class*="searchBar_"], .searchBar_i16Ad0 { /* radius handled in Rust UI */ background-color: var(--m3-surface-container-high); }
.mention.interactive { /* radius handled in Rust UI */ color: var(--m3-primary); background-color: ''' + mention_bg + r'''; }
li[id^="chat-messages-"] [class*="mentioned_"]::before { width: auto; background-color: ''' + mention_row + r'''; }
li[id^="chat-messages-"] [class*="mentioned_"]:hover::before { background-color: ''' + mention_row_hover + r'''; }
li[id^="chat-messages-"] [class*="mentioned_"]::after { content: ""; width: 2px; background-color: var(--m3-primary); }
.cozy_2i8Bfm .timestamp_2i8Bfm { color: var(--m3-on-surface-variant); }
.compact_2i8Bfm .timestamp_2i8Bfm { color: var(--m3-on-surface-variant); }
.guildSeparator_3WHVfy { display: none; }
.fixedContent_cR4ic2 .wrapper_UcGqzv { background-color: var(--m3-surface-container-high); /* radius handled in Rust UI */ }


'''

dest = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (pathlib.Path.home()/'.config/gravecord/themes/Material-Discord.theme.css')
dest.parent.mkdir(parents=True, exist_ok=True)
out += r'''
/* MaterialDiscord floating panel layout (needed by Gravecord layout parser) */
.visual-refresh .guilds_pog62O,
.visual-refresh .sidebarList_pog62O,
.visual-refresh .panels_pog62O,
.visual-refresh .chatContent_z_gUBg,
.visual-refresh .container_86es0b,
.visual-refresh .messagesWrapper_8AE1Qq {
  background-color: var(--m3-surface);
  border-radius: 16px;
  border: 0 solid transparent;
}

.visual-refresh .guilds_pog62O { background-color: transparent; background: transparent; margin-bottom: 0; }
.visual-refresh .sidebar_pog62O { margin: 0 8px 8px 8px; }
.visual-refresh .sidebarList_pog62O { margin-bottom: 0; }
.visual-refresh .chat_z_gUBg { background: transparent; }
.visual-refresh .subtitleContainer_z_gUBg, .visual-refresh .container_ybUK7Z.themed_ybUK7Z { background-color: var(--m3-surface); }
.visual-refresh .container_86es0b, .visual-refresh .membersWrap_86es0b { margin-left: 8px; border: 0; background-color: var(--m3-surface); }
.visual-refresh .page_pog62O { padding-right: 8px; }
.visual-refresh .panels_pog62O { background-color: var(--m3-surface-container-highest); border-radius: 999px; }
'''

dest = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (pathlib.Path.home()/'.config/gravecord/themes/Material-Discord.theme.css')
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(out)
print(f'Wrote {dest} (from {src})')
