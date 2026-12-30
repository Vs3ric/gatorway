# GatorWay — Campus Companion
An independent, map-first campus navigation and class reminder prototype for San Francisco State University.

## Features
- Interactive campus map, building and nearby-food search.
- Recurring weekly class schedule, next-class countdown, travel buffers and reminders.
- Calendar ICS export, JSON backup/import, Apple Maps and Google Maps handoff.
- Local-first storage. Example course and room are fictional demo data.

## Run locally
Serve the dist directory with a static HTTP server. For example:

    python -m http.server 8000 --directory dist
    node --test tests/*.test.cjs

Open http://localhost:8000. No API key required.

## Limitations
Browser reminders require the app to be open; native calendar exports can be used for device reminders. Walking estimates are approximations, and building markers are not verified entrances. Verify course and route details with the university.

## Credits
OpenStreetMap contributors, Leaflet, and Wikimedia Commons. See THIRD_PARTY_NOTICES.md for licenses. This is not an official SFSU application.

Directed and tested by Eric Varela, with AI-assisted implementation and reliability review.