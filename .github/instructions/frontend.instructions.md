---
applyTo: "**/src/**/*.{ts,tsx}"
---

# Frontend Instructions

## Language & Tooling
- TypeScript strict mode enabled at all times
- Use **ESLint** and **Prettier** with the repo config
- Imports ordered: external → internal → relative

## Components
- Functional components only — no class components
- Props must have explicit TypeScript interfaces
- Co-locate component, styles, and test in the same folder
- Prefix event handlers with `handle` (e.g., `handleSubmit`)

## State Management
- Server state: **React Query** (`useQuery`, `useMutation`)
- Client/UI state: **Zustand** or `useState` for local state
- Do not use Redux unless the existing codebase already uses it

## Styling
- Use **Tailwind CSS** utility classes
- Extract repeated patterns into reusable component classes via `@apply`
- Avoid inline styles except for dynamic values

## Next.js Conventions
- Use the **App Router** (`app/` directory)
- Prefer Server Components by default; mark client components with `"use client"`
- Use `next/image` for all images; never use a raw `<img>` tag

## Accessibility
- All interactive elements must have accessible labels
- Use semantic HTML elements (`button`, `nav`, `main`, `section`)
- Test with keyboard navigation in mind
