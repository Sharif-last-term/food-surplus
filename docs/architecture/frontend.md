# Shabnam · شبنم

Use Shabnam for all هم‌سفره screens. The [shared stylesheet](../../web/app/style.css) defines the visual rules. [Account access](../../web/app/sign-in/account-form.tsx) and [food requests](../../web/app/requests/institution-requests.tsx) are the working examples. Keep page layout in the feature’s CSS module.

## Building a screen

1. Start with `<main>` and `<WorkspaceHeader />` from [ui.tsx](../../web/app/ui.tsx). Put one page heading and its main action in a `.bar`. The brand leads home. Use the existing `Icon` with a visible Persian label or an accessible button name.
2. Use `.surface` for a related group, such as a summary or a list. Separate rows with `--line`. The shared page background supplies the mint wash and leaf branches. Keep these out of individual components.
3. Give the main action `.primary` and supporting actions `.secondary`. Use a link for navigation and a button for an action. Group mutually exclusive filters in `.segments` with a Persian accessible name and `aria-pressed` on each button.
4. Use `.badge pending` for an open request and `.badge` for an allocation. Always include the [glossary label](../product/glossary.md). Allocation does not confirm delivery. For a filtered list, state whether totals cover all records or only the visible subset.

## Visual rules

| Purpose | Shared values |
|---|---|
| Text | `--ink` for headings and values, `--muted` for hints, dates and context |
| Actions | `--accent`, `--hover` and `--tint` for foreground, hover and quiet backgrounds |
| Feedback | `--danger` for errors, with text explaining how to recover |
| Shape and space | `--radius` for controls, `--panel` and `--space` for groups. Use 0.5rem between related controls and 1rem between fields |
| Type | Estedad for Persian text and Vazirmatn for the wordmark. Inherit body text and heading sizes. Avoid letter spacing and forced tabular digits |

## Forms and data

- Keep Persian labels visible above fields. Use logical CSS properties, RTL reading order and `<bdi>` around user-entered names. Email and native date fields use `dir="ltr"`.
- Keep native input constraints. Use [showInvalidField](../../web/app/validation.ts) to focus the first invalid field and report a Persian error. Preserve input after an error. Disable submission while saving. Announce errors through `role="alert"` and success through `role="status"`.
- Follow the [API contract](contracts.md). Use Persian digits for counts and Tehran time for display. Label Gregorian date inputs explicitly. Describe remaining portions separately from allocated portions.
- Check keyboard focus, escape from dialogs, long names, empty and filtered lists, invalid submissions and recovery. Verify at 320px and desktop widths with Playwright, then run `./scripts/check`.
