# Booking, dates and time

Calendars, date and range pickers, time fields, schedulers, countdowns, timers. First stop for any appointment or reservation flow.

Each line: name — what it is · npm deps · → folder (relative to `components/`). Numbered variants are collapsed; their folders are `<name>-<n>` or `<name><n>`.

## Pines · HTML + Alpine + Tailwind

- **date-picker** —  → `vendor/pines/date-picker`

## shadcn/ui · React + Tailwind

- **calendar** —  · cn, date-fns, react-day-picker → `vendor/shadcn/calendar`

## coss ui (successor of Origin UI) · React + Tailwind

- **calendar** —  · @daypicker/react, lucide-react → `vendor/coss/calendar`
- **p-calendar** (25 variants) — Basic calendar · date-fns, lucide-react → `vendor/coss/p-calendar…`
- **p-combobox** (2 variants) — Timezone combobox · lucide-react → `vendor/coss/p-combobox…`
- **p-date-picker** (9 variants) — Basic date picker · date-fns, lucide-react → `vendor/coss/p-date-picker…`
- **p-select-13** — Timezone select → `vendor/coss/p-select-13`
- **p-switch** (3 variants) — Weekly availability editor with time range combobox pickers · lucide-react → `vendor/coss/p-switch…`

## Kibo UI · React + Tailwind

- **calendar** — The calendar view displays features on a grid calendar. Specifically it shows the end dat… · date-fns, jotai, lucide-react → `vendor/kibo/calendar`
- **mini-calendar** — A composable mini calendar component for picking dates close to today. · @radix-ui/react-use-controllable-state, date-fns, lucide-react, radix-ui → `vendor/kibo/mini-calendar`
- **relative-time** — A component that displays time in various timezones. · @radix-ui/react-use-controllable-state → `vendor/kibo/relative-time`

## BoardUI (free) · React 19 + Tailwind 4

- **date-calendar** — Inline month calendar for a date or a range, on Date Picker's month panel, with today mar… · @internationalized/date, react-aria-components → `vendor/boardui/date-calendar`
- **date-picker** — Single-date picker with month navigation, built on React Aria. · @internationalized/date, @remixicon/react, motion, react-aria-components → `vendor/boardui/date-picker`
- **date-range-picker** — Two-month range picker sharing the date-picker chrome. · @internationalized/date, @remixicon/react, motion, react-aria-components → `vendor/boardui/date-range-picker`
- **meeting-scheduler** — Date + time-slot scheduler popover. · @internationalized/date, @remixicon/react, react-aria-components → `vendor/boardui/meeting-scheduler`
- **time-field** — Time of day typed segment by segment in Input's field, with 12 and 24 hour cycles, second… · @remixicon/react, react-aria-components → `vendor/boardui/time-field`

## Cult UI · React + Tailwind + Motion

- **timer** — Countdown timer component with customizable duration and visual styles · class-variance-authority, lucide-react → `vendor/cult-ui/timer`

## Kokonut UI · React + Tailwind + Motion

- **boarding-pass** —  · lucide-react, motion → `vendor/kokonut/boarding-pass`
- **seat-map** —  · lucide-react, motion → `vendor/kokonut/seat-map`
- **slot-picker** —  · lucide-react, motion → `vendor/kokonut/slot-picker`
- **stay-picker** —  · lucide-react, motion → `vendor/kokonut/stay-picker`
- **timezone-planner** —  · motion → `vendor/kokonut/timezone-planner`

## SmoothUI · React + Tailwind + Motion

- **calendar** — Calendar date picker grid for SmoothUI built on react-day-picker. · lucide-react, react-day-picker → `vendor/smoothui/calendar`
- **duration-picker** — A DurationPicker component for SmoothUI. · motion → `vendor/smoothui/duration-picker`
- **time-machine-stack** — A TimeMachineStack component for SmoothUI. · motion → `vendor/smoothui/time-machine-stack`

## UI Layouts · React + Tailwind + Motion

- **date-picker** —  · chrono-node, react-day-picker → `vendor/ui-layouts/date-picker`
- **flipcountdown** —  → `vendor/ui-layouts/flipcountdown`
- **time-picker** —  · chrono-node, react-day-picker → `vendor/ui-layouts/time-picker`
