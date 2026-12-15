#!/usr/bin/env python3
"""Builds every page of Amanda Hanssen's portfolio from the content below.

Run it from the repository folder:  python3 scripts/build.py
It writes index.html, about.html, personal.html, 404.html and work/*.html.
To change words or images, edit the content in this file and run it again.
A project with "hidden": True is left off the site (no page, no link).
"""
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_URL = "https://amandahanssen.com"
EMAIL = "amandahanssen04@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/amanda-hanssen-8711a0237/"
INSTAGRAM = "https://www.instagram.com/reidlinmae/"
RESUME = "files/Amanda-Hanssen-Resume.pdf"
GUEST_SITE = "https://amandahanssen.com/Intertwine/?invite=demo-rosa"
COUPLE_SITE = "https://amandahanssen.com/Intertwine/couple.html"


def img(src, alt, fit=False, bg=None, ratio=None, cap=None, maxw=None):
    return {"src": src, "alt": alt, "fit": fit, "bg": bg, "ratio": ratio, "cap": cap, "maxw": maxw}


# ---------------------------------------------------------------- projects
# Order here is the order on the Home page and the "Next project" chain.
PROJECTS = [
  {
    "slug": "intertwine", "title": "Intertwine", "year": "2026", "featured": True,
    "tags": "iOS app · Website · Brand",
    "summary": "One wedding, in one place: an iPhone app (and a matching website) where couples plan events, guests, a registry and vendors, and a website where every guest RSVPs with a personal link. Designed and built from research to working code, and now on the App Store.",
    "cover_phones": ["images/intertwine/o7-home.jpg", "images/intertwine/gh1-guesthome.jpg"],
    "eyebrow": "Case study · iOS app & website · 2026",
    "intro": "One wedding, in one place. Couples plan events, guests, a registry and vendors in an iPhone app or on the web, and each guest opens a personal invite link: no app or account needed.",
    "buttons": [("Get it on the App Store", "https://apps.apple.com/app/intertwine-weddings/id6841235747"), ("Try the couple website", COUPLE_SITE), ("See the guest website", GUEST_SITE)],
    "facts": [("My role", "Solo: research, UX/UI, brand, and building the app and website"), ("Timeline", "Fall 2026"),
              ("Course", "Everyday Enhancements, Module 3 · MassArt"), ("Tools", "Figma, Illustrator, SwiftUI, HTML/CSS/JS, Supabase")],
    "story": [
      {"type": "phonepanel", "images": [img("images/intertwine/o1-welcome.jpg", "Intertwine welcome screen"), img("images/intertwine/o7-home.jpg", "Couple home screen"), img("images/intertwine/gh1-guesthome.jpg", "Guest home screen")]},
      {"type": "split", "label": "The problem", "heading": "Wedding details live everywhere: texts, spreadsheets, websites and registries.",
       "body": ["Couples answer the same guest questions over and over, and guests dig through group chats for times, places and dress codes. Most wedding apps make guests download something or create an account first.",
                "Intertwine splits the job in two: the couple gets one place to plan, in an iPhone app or on the web, and every guest gets one personal link that just works in their browser."]},
      {"type": "images", "title": "Mapping two journeys", "label": "Site map", "cols": 1,
       "intro": "I mapped every screen for both sides: the couple setting up a wedding and the guest opening an invite. Onboarding alone became a 12-step flow, from choosing a role to publishing the first event.",
       "images": [img("images/intertwine/onboarding-map.jpg", "Onboarding flow, all screens", fit=True, bg="paper", ratio="2400/899", cap="The couple’s first-time setup, in light and dark mode, from welcome to the first published event.")]},
      {"type": "phones", "title": "Setting up a wedding", "label": "Couple · onboarding",
       "images": [img("images/intertwine/o4-wedding.jpg", "Wedding info step", cap="Names, date and place, one short step at a time."),
                  img("images/intertwine/o54-preview.jpg", "Guest preview", cap="Couples see exactly what guests will see before publishing."),
                  img("images/intertwine/o55-ready.jpg", "Ready to publish", cap="A final check, then one tap sends it live."),
                  img("images/intertwine/o7-home.jpg", "Couple home", cap="Home: countdown, next event and RSVP numbers.")]},
      {"type": "phones", "title": "Running it day to day", "label": "Couple · tabs",
       "images": [img("images/intertwine/cg2-rsvp.jpg", "RSVP tracking", cap="Every guest’s reply to an event, sent in from the website."),
                  img("images/intertwine/cp1-planning.jpg", "Planning tab", cap="To-dos and vendors, private to the couple."),
                  img("images/intertwine/cr1-registry.jpg", "Registry", cap="A registry with gifts and cash funds."),
                  img("images/intertwine/o7-home-dark.jpg", "Dark mode", cap="The app follows the phone’s light or dark mode.")]},
      {"type": "site", "title": "For guests: one link", "label": "Website",
       "intro": "Each guest gets a personal invite link. No app, no account, no password: open it, RSVP, and find everything about the weekend.",
       "desktop": "images/intertwine/site-desktop.jpg", "mobile": "images/intertwine/site-mobile.jpg",
       "cap": "The live guest website on desktop and phone, using the demo invite."},
      {"type": "phones", "title": "What guests can do", "label": "Guest · website",
       "images": [img("images/intertwine/gs1-schedule.jpg", "Schedule", cap="The schedule, event by event, with every reply in view."),
                  img("images/intertwine/gh3-sent.jpg", "RSVP sent", cap="A clear confirmation, with add-to-calendar."),
                  img("images/intertwine/gd2-registry.jpg", "Guest registry", cap="“I’ll get this” claims a gift so nobody doubles up."),
                  img("images/intertwine/g-rsvpall.jpg", "RSVP to every event", cap="One page to RSVP to every event at once.")]},
      {"type": "site", "who": "Couple", "title": "For couples: the app, on the web too", "label": "Couple website",
       "intro": "Not every couple has an iPhone, and a developer account costs $99 a year. So the couple side also runs as a free website, with the same account, the same wedding and the same tabs. Both read from one shared database.",
       "desktop": "images/intertwine/cw-desktop.jpg", "mobile": "images/intertwine/cw-home.jpg",
       "cap": "The couple website with the Mia & Ryan demo wedding. Home leads with the countdown and a big card for the next event."},
      {"type": "phones", "title": "Built from feedback", "label": "Couple website",
       "intro": "The first round of feedback asked for a simpler registry, a bigger next event, a way to reset a password and fonts that match the brand. Each became a change on the site.",
       "images": [img("images/intertwine/cw-registry.jpg", "Couple registry", cap="The Registry tab is just the gift list now."),
                  img("images/intertwine/cw-thanks.jpg", "Thank-you notes on Home", cap="Thank-you notes and other stores moved to Home, where couples check in daily."),
                  img("images/intertwine/cw-guests.jpg", "Guest list", cap="Add one guest, paste a list or import a contacts file."),
                  img("images/intertwine/cw-forgot.jpg", "Reset password", cap="“Forgot password?” emails a link to choose a new one.")]},
      {"type": "phones", "title": "Planning and mood boards", "label": "Couple and guest website",
       "intro": "Class feedback led to a private Planning tab for the couple. Mood boards followed: a dress code is easier to follow when guests can see it.",
       "images": [img("images/intertwine/cw-planning.jpg", "Planning to-do list", cap="A to-do list, with a starter checklist counted back from the wedding date."),
                  img("images/intertwine/cw-vendors.jpg", "Vendor list", cap="Vendors with contacts and notes, linked to an event if needed."),
                  img("images/intertwine/cw-quiz.jpg", "Mood board quiz", cap="Not sure of the look? Three questions pick a ready-made board."),
                  img("images/intertwine/gw1-wear.jpg", "Mood board on the guest website", cap="Guests see the board right beside the dress code.")]},
      {"type": "system", "title": "The system", "label": "Brand pass",
       "intro": "Calm, warm and trustworthy: wedding planning is stressful, so the interface stays quiet. Colors and spacing live as tokens shared by Figma, the app and the website, so all three always match.",
       "colors": [("Canvas", "#FCF5E5", "Background"), ("Slate", "#3F5562", "Accent and buttons"), ("Ink", "#202B31", "Text"),
                  ("Sage", "#E3ECE2", "Success: RSVP yes"), ("Clay", "#9E3A3A", "Errors")],
       "type_faces": [("Headings", "Elido", "The brand heading font, warm with a touch of romance. Both websites load it from Adobe Fonts; the app uses Alegreya Sans, a close match, until Elido is licensed for apps."),
                      ("Interface", "SF Pro", "Apple’s system font for body text and controls, so the app feels at home on iPhone.")],
       "images": [img("images/intertwine/components.jpg", "Component library", fit=True, bg="paper", ratio="1280/2000", maxw="760px", cap="The component library: buttons, fields, badges, cards, tabs and flow parts, all built on the shared color and spacing tokens.")]},
      {"type": "steps", "heading": "From site map to a working app.", "steps": [
        ("Step 1", "Research", "How couples and guests share wedding info today."),
        ("Step 2", "Site map", "Every screen for both the couple and the guest."),
        ("Step 3", "Brand pass", "A script monogram, warm neutrals, tokens and components."),
        ("Step 4", "Build", "A SwiftUI iPhone app, a guest website and a couple website, all connected by Supabase."),
        ("Step 5", "Refine", "Feedback rounds added planning and mood boards, then one shared design across both websites, with the app updated to match.")]},
      {"type": "reflection", "quote": "“Designing both sides at once made every feature connect end to end.”", "points": [
        ("What worked", "Designing both sides at once. Seeing the couple’s screen next to the guest’s made every feature, like RSVPs and the registry, connect end to end."),
        ("What I learned", "Building it myself changes how I design: shared tokens and components save hours and keep Figma and code in sync."),
        ("Next time", "I’d test it through a real couple’s wedding, add push notifications for new RSVPs and questions, and learn from the first App Store users.")]},
    ],
  },
  {
    "slug": "dreamcast", "proto": "https://www.figma.com/proto/WoM22UAjFxfXVJeuQMfhNq/Listen-up-project?page-id=49%3A2&scaling=scale-down&content-scaling=fixed", "note": "A student concept, not affiliated with Headspace.", "title": "DreamCast", "year": "2025",
    "tags": "App concept · UX/UI · Motion",
    "summary": "A Headspace feature that helps you fall asleep and remember your dreams. Personas, journey maps, storyboards, the interface and a motion video, made over seven weeks.",
    "cover": img("images/dreamcast/cover.jpg", "DreamCast on an iPhone lock screen", fit=True, bg="ink"),
    "eyebrow": "Case study · App concept · 2025",
    "intro": "A Headspace feature that helps people fall asleep, remember their dreams and explore their subconscious in a mindful way.",
    "facts": [("My role", "Concept, personas, journey map, wireframes, interface and video (started with a partner, then my own version)"),
              ("Timeline", "7 weeks · Fall 2025"), ("Course", "Information Architecture 1, with Martha Rettig"),
              ("Tools", "Figma, After Effects, Google Suite")],
    "hero": [img("images/dreamcast/cover.jpg", "DreamCast notification on an iPhone", fit=True, bg="ink", ratio="1280/620")],
    "story": [
      {"type": "split", "label": "The brief", "heading": "Design a new feature for an app people already use.",
       "body": ["My partner and I started by exploring apps to build a feature for. We landed on dreams: an app that could help people fall asleep and remember their dreams more easily. I’ve always been fascinated by dreams, and I’ve even practiced lucid dreaming, so I loved the idea right away.",
                "Our first pitch mixed Kindle with dream tracking. I chose to build it inside Headspace instead, because it already helps people with mindfulness and sleep, so a dream feature fits there naturally. That became DreamCast."]},
      {"type": "images", "title": "Who it’s for", "label": "Week 3", "cols": 2,
       "intro": "Two personas kept me honest: one realistic, one from the dream world. They helped me think about how DreamCast could serve everyday users and still feel imaginative.",
       "images": [img("images/dreamcast/persona-flora.jpg", "Persona: Flora Miller", ratio="16/9", cap="Flora Miller, 21, a college student balancing school stress and sleep. She wants to sleep better and use her dreams as a creative outlet."),
                  img("images/dreamcast/persona-maya.jpg", "Persona: Maya Light", ratio="16/9", cap="Maya Light, guardian of the Dream Portal, who guides people through the dream world. A playful second lens on the experience.")]},
      {"type": "images", "title": "Mapping Flora’s night", "label": "Week 4", "cols": 1,
       "intro": "I had so many feature ideas that the happy path got crowded. Mapping Flora’s goals, actions and feelings, from scrolling in bed to waking up groggy, showed me which moments actually mattered.",
       "images": [img("images/dreamcast/journey-map.jpg", "DreamCast journey map and happy path", fit=True, bg="paper", ratio="2800/762", cap="The journey map and happy path: Flora’s goals, actions, feelings and the opportunities DreamCast could answer.")]},
      {"type": "beforeafter", "title": "From sketch to screen", "label": "Weeks 3–5",
       "intro": "My first wireframes were busy with ideas. Working in Figma, I cut the flow down to Flora’s night and made every screen feel like it belonged in Headspace.",
       "before": img("images/dreamcast/wireframes.jpg", "Hand-drawn wireframes", fit=True, bg="paper", ratio="16/9", cap="Week 3: hand-drawn wireframes for the home, player and dream log."),
       "after": img("images/dreamcast/night-home.jpg", "Final night home screen", fit=True, bg="ink", ratio="16/9", cap="Week 7: the night home screen, with a DreamCast card that offers to help pick a story."),
       "notes": ["Kept Headspace’s tabs, cards and illustration style, so DreamCast feels like a feature, not a separate app.",
                 "Gave Headspace’s assistant, Ebb, the job of guiding Flora at night and checking in about her dream in the morning.",
                 "Made the home screen change with the time of day: a night sky before bed, a sunrise in the morning."]},
      {"type": "phones", "title": "The bedtime flow", "label": "Final interface",
       "intro": "From a gentle reminder to falling asleep to a story.",
       "images": [img("images/dreamcast/notification.jpg", "Bedtime notification", cap="A gentle reminder: tonight’s sleepcast is ready."),
                  img("images/dreamcast/night-home.jpg", "Night home screen", cap="The night home screen offers help picking a story."),
                  img("images/dreamcast/ebb-story.jpg", "Ebb helping pick a story", cap="Ebb asks how Flora feels and suggests a story."),
                  img("images/dreamcast/dreamcasts.jpg", "Dreamcasts collection", cap="The Dreamcasts collection of guided dream stories.")]},
      {"type": "phones", "title": "The morning after", "label": "Final interface",
       "images": [img("images/dreamcast/listening.jpg", "Sleep story player", cap="An eight-hour sleep story with ambience and voice controls."),
                  img("images/dreamcast/morning-home.jpg", "Morning home screen", cap="In the morning, a sunrise and a prompt to log the dream."),
                  img("images/dreamcast/ebb-reflect.jpg", "Ebb dream reflection", cap="Ebb helps Flora reflect and suggests what to listen to next.")]},
      {"type": "steps", "heading": "Seven weeks, from a dream to a video.", "steps": [
        ("Week 2", "Research", "Explored apps with my partner and settled on dreams."),
        ("Week 3", "Personas", "Flora and Maya, user stories and first wireframes."),
        ("Week 4", "Journey map", "Mapped the happy path and cut features down to Flora’s needs."),
        ("Week 5", "Storyboards", "Script, storyboards and a second interface draft that fits Headspace."),
        ("Weeks 6–7", "Video", "Recorded flows, wrote narration, then polished pacing and transitions.")]},
      {"type": "video", "title": "The final video", "label": "Motion",
       "src": "videos/dreamcast.mp4", "poster": "images/dreamcast/video-poster.jpg",
       "cap": "The full bedtime flow as an ad, from notification to morning log. 1 min 12 s."},
      {"type": "reflection", "quote": "“Once every feature had to support Flora’s night, the app felt calmer.”", "points": [
        ("What worked", "Focusing on Flora. Once every feature had to support her night, the happy path got simpler and the app felt calmer."),
        ("What I learned", "In motion, pacing is everything. My first video draft needed smoother transitions and a clearer link between visuals and narration."),
        ("Next time", "I’d test the flow with real people who struggle with sleep, and see if the morning reflection actually helps them remember more.")]},
    ],
  },
  {
    "slug": "droplet", "title": "Droplet", "year": "2026",
    "tags": "Product · Character · 3D printing",
    "summary": "A 3D-printed keychain that counts your water refills, one click at a time. Character, prototypes, packaging and a social campaign.",
    "cover": img("images/droplet/cover.jpg", "The Droplet logo: a blue water-drop character above a curved wordmark"),
    "eyebrow": "Case study · Product design · 2026",
    "intro": "A keychain that spins one click every time you refill your water bottle. No app, no streaks, no guilt: just a satisfying click and a number that goes up.",
    "facts": [("My role", "Concept, character, 3D printing, packaging and social posts"), ("Timeline", "6 weeks · Fall 2026"),
              ("Course", "Graphic Design 4, with Joe Quackenbush"), ("Tools", "Illustrator, Tinkercad, Bambu Studio, Bambu Lab A1 3D printer, PLA")],
    "hero": [img("images/droplet/print-blue.jpg", "A blue Droplet keychain resting on a laptop", ratio="628/620"),
             img("images/droplet/pack-sky.jpg", "Packaged Droplet in a holographic pouch against a cloudy sky", ratio="628/620")],
    "story": [
      {"type": "split", "label": "The problem", "heading": "Your brain is thirsty.",
       "body": ["Nobody warns you that “I can’t focus” during a 9am lecture might just be your brain running low on water. Students carry bottles everywhere and still lose track of how much they drink.",
                "Hydration apps ask for one more notification and one more streak to feel bad about. Droplet is the opposite: a keychain you clip anywhere, spin at the fountain, and flex your weekly count to absolutely no one but yourself."]},
      {"type": "beforeafter", "title": "From blob to buddy", "label": "Character",
       "intro": "Droplet started as a simple black silhouette under an arched wordmark. As the keychain took shape, the character grew into the product itself.",
       "before": img("images/droplet/logo-sketch.jpg", "Early black Droplet silhouette with raised arms under an arched wordmark", fit=True, bg="paper", ratio="3/4", cap="Early: a black silhouette with star hands and stubby legs."),
       "after": img("images/droplet/character.jpg", "Final Droplet character with one big eye, a number window, a tongue and purple sneakers", fit=True, bg="paper", ratio="3/4", cap="Final: the keychain hole became the top of the drop, and the counter window sits right next to a big eye."),
       "notes": ["Made the character and the keychain the same shape, so the mascot is the product.",
                 "Turned the spinning number wheel into a big googly eye, with a small window that shows the count.",
                 "Added a tongue and purple sneakers to keep it goofy, not clinical."]},
      {"type": "images", "title": "Prototyping", "label": "Print tests", "cols": 2,
       "intro": "The first prints came out in white and grey to test how the body, the number wheel and the rings fit together before committing to color.",
       "images": [img("images/droplet/proto-white.jpg", "White prototype keychain held in a hand", ratio="3/4", cap="A white prototype in hand."),
                  img("images/droplet/plate-grey.jpg", "Print bed covered in grey keychain bodies, wheels and rings", ratio="3/4", cap="A grey test plate: bodies, wheels and rings.")]},
      {"type": "images", "title": "Printing in blue", "label": "Production", "cols": 3,
       "intro": "Once the fit worked, whole plates of blue Droplets went through a Bambu Lab A1.",
       "images": [img("images/droplet/printer.jpg", "Bambu Lab A1 printer loaded with blue filament", ratio="3/4", cap="Blue PLA loaded on the A1."),
                  img("images/droplet/plate-blue.jpg", "Print bed with two rows of blue droplet shapes", ratio="3/4", cap="Two rows of drops, mid-print."),
                  img("images/droplet/plate-parts.jpg", "Print bed with blue rings mid-print", ratio="3/4", cap="A plate of blue rings, mid-print.")]},
      {"type": "images", "title": "Ready for the shelf", "label": "Packaging", "cols": 3,
       "intro": "Each Droplet hangs on a bottle-shaped card printed with the logo, sealed in a black pouch with a holographic window.",
       "images": [img("images/droplet/card.jpg", "Bottle-shaped backing card with the Droplet logo and keychain", ratio="3/4", cap="The bottle-shaped backing card."),
                  img("images/droplet/pack-sill.jpg", "Packaged Droplet on a sunny windowsill with succulents", ratio="3/4", cap="Packed and ready, on the windowsill."),
                  img("images/droplet/pack-side.jpg", "Side view of the pouch catching the light", ratio="3/4", cap="The holographic window catching the sun.")]},
      {"type": "images", "title": "Sip happens", "label": "Social campaign", "cols": 5,
       "intro": "A set of story-sized posts introduces Droplet, names the problem and shows where it goes, in the same sky blue and bubbly type as the logo.",
       "images": [img("images/droplet/post-logo.jpg", "Post: the Droplet logo on sky blue", fit=True, bg="paper", ratio="310/552", cap="The logo."),
                  img("images/droplet/post-sip.jpg", "Post: Sip happens, drink water! Your brain is thirsty", fit=True, bg="paper", ratio="310/552", cap="The problem."),
                  img("images/droplet/post-meet.jpg", "Post: Meet the Droplet", fit=True, bg="paper", ratio="310/552", cap="The product."),
                  img("images/droplet/post-keys.jpg", "Post: Put it on your keys, put it on your water", fit=True, bg="paper", ratio="310/552", cap="Where it goes."),
                  img("images/droplet/post-hydrated.jpg", "Post: Stay hydrated! over the packaged keychain", fit=True, bg="paper", ratio="310/552", cap="The sign-off.")]},
      {"type": "steps", "heading": "From a silhouette to a shelf.", "steps": [
        ("Step 1", "Concept", "A low-effort way for students to track water, with no app."),
        ("Step 2", "Character", "From a black silhouette to a blue drop with a counting eye."),
        ("Step 3", "Prototype", "White and grey test prints to get the wheel and rings to fit."),
        ("Step 4", "Produce", "Plates of blue Droplets printed on a Bambu Lab A1."),
        ("Step 5", "Launch", "Bottle-shaped cards, holographic pouches and social posts.")]},
      {"type": "reflection", "quote": "“Just a satisfying click and a number that goes up.”", "points": [
        ("What worked", "Making the character and the product the same thing. The keychain hole, the eye and the counter all became part of Droplet’s face."),
        ("What I learned", "Physical products need lots of test prints. Small changes in fit decide whether the wheel spins with a satisfying click or not at all."),
        ("Next time", "I’d give Droplets to classmates for a week and see if counting refills actually makes them drink more.")]},
    ],
  },
  {
    "slug": "fruits-of-passion", "title": "Fruits of Passion", "year": "2026",
    "tags": "Exhibition · Brand · Print · Social",
    "summary": "A one-night student exhibition of the work Communication Design students make outside of class, curated by a team of three: identity, call for art, posters, social, wall text, takeaways and a website.",
    "cover": img("images/fruits/cover.jpg", "The Fruits of Passion logo on a crimson gallery wall"),
    "eyebrow": "Case study · Exhibition design · 2026",
    "buttons": [("Try the website prototype", "https://www.figma.com/proto/JnFndhfTsZf3LztxWglklq/fruitsofpassionwebsite?node-id=126-3812&viewport=241%2C162%2C0.12&scaling=scale-down&content-scaling=fixed&starting-point-node-id=126%3A4417&page-id=126%3A3811")],
    "intro": "Designers are artists too. Fruits of Passion pulled back the curtain on the paintings, photos, ceramics and animations Communication Design students make just because they love it: 35 works by 19 artists, for one night.",
    "facts": [("My role", "Co-curator in a team of three, with Ella Berard and Sarah McMahon. I led the posters, social posts, email and wall text, and worked with the team on the rest"), ("Timeline", "Fall 2026 · Opening Dec 8, 2026"),
              ("Course", "AP1 Exhibits · MassArt"), ("Tools", "Illustrator, Photoshop, InDesign")],
    "hero": [img("images/fruits/hallway.jpg", "Visitors filling the DMC 3rd floor hallway during the exhibition", ratio="628/620"),
             img("images/fruits/opening.jpg", "Visitors in front of the crimson logo wall at the entrance", ratio="628/620")],
    "story": [
      {"type": "split", "label": "The idea", "heading": "What do design students make when nobody assigns it?",
       "body": ["Most people only see the class projects. But our classmates paint, shoot film, sculpt, print and animate on their own time, and that work shapes how they design.",
                "We sent a call for art to every Communication Design student: any medium, any subject, as long as it was made outside of class. Then we built an exhibition, and a brand around it, to give that work a night of its own."]},
      {"type": "images", "title": "The identity", "label": "Team · Brand", "cols": 1,
       "intro": "The name plays on “passion fruit”: the work students grow on their own. The wordmark pairs a thin italic “fruits of” with a heavy retro “Passion”, with a halved passion fruit standing in for the o. Plum, gold, pink and cream carried it through everything that followed.",
       "images": [img("images/fruits/logo.jpg", "The Fruits of Passion wordmark with a passion fruit for the o", fit=True, bg="paper", ratio="16/7", maxw="900px", cap="The final logo, made as a team.")]},
      {"type": "images", "title": "Call for art", "label": "Team · Recruiting artists", "cols": 2,
       "intro": "First we needed the art. A poster and an Instagram post asked every Communication Design major for a project they love, with a QR code straight to the sign-up form. Any medium, any subject, as long as it was made outside of class.",
       "images": [img("images/fruits/callforart-poster.jpg", "Call for art poster with passionflowers and a QR code", fit=True, bg="paper", ratio="4/5", cap="The printed call for art, hung around the design floor."),
                  img("images/fruits/callforart-post.jpg", "Call for art Instagram story", fit=True, bg="paper", ratio="4/5", cap="The same ask, sized for Instagram.")]},
      {"type": "images", "title": "A poster series led by the art", "label": "My part · Posters", "cols": 3,
       "intro": "Instead of one poster about the show, I made three, each led by a piece from it. The artwork does the talking; the logo, date and place sit in a calm band underneath, so the series reads as one family.",
       "images": [img("images/fruits/poster-orange.jpg", "Poster with an orange painting", ratio="2/3", cap="Orange, by Kara Balboni."),
                  img("images/fruits/poster-carnival.jpg", "Poster with a carnival animals painting", ratio="2/3", cap="Carnival Animals, by Kelly Borrayo."),
                  img("images/fruits/poster-night.jpg", "Poster with a digital illustration of a figure on a bed", ratio="2/3", cap="Night Alone, by Ava DeLuca.")]},
      {"type": "images", "title": "Social and email", "label": "My part · Promotion", "cols": 3,
       "intro": "Three posts built up to the night: an invite, a sneak peek at four works, then the full list of artists. Each also came as a story, and the email gathered all of it in one place.",
       "images": [img("images/fruits/post-invite.jpg", "Instagram invite post", ratio="4/5", cap="1. The invite."),
                  img("images/fruits/post-peek.jpg", "Instagram sneak peek post", ratio="4/5", cap="2. A sneak peek."),
                  img("images/fruits/post-featuring.jpg", "Instagram post listing the featured artists", ratio="4/5", cap="3. Every artist in the show.")]},
      {"type": "images", "cols": 3,
       "images": [img("images/fruits/story-invite.jpg", "Instagram story invite", ratio="9/16", cap="Story 1: the invite."),
                  img("images/fruits/story-peek.jpg", "Instagram story sneak peek", ratio="9/16", cap="Story 2: a sneak peek."),
                  img("images/fruits/story-featuring.jpg", "Instagram story listing the artists", ratio="9/16", cap="Story 3: every artist in the show.")]},
      {"type": "images", "cols": 3,
       "images": [img("images/fruits/email-1.jpg", "Top of the exhibition email with the orange painting and event details", ratio="488/800", cap="The email, top to bottom: “It’s here!” and the details,"),
                  img("images/fruits/email-2.jpg", "Middle of the exhibition email with a sneak peek of the works", ratio="488/800", cap="a sneak peek at the work,"),
                  img("images/fruits/email-3.jpg", "Bottom of the exhibition email with the artist list", ratio="488/800", cap="then every artist in the show.")]},
      {"type": "images", "title": "Words on the wall", "label": "My part · Wall text", "cols": 3,
       "intro": "A large didactic at the entrance explained the show. We asked each artist about their piece, why they made it and how it differs from their class work, and their answers became large pull quotes next to the art. Every work also got a cream label with a small passion fruit in the corner.",
       "images": [img("images/fruits/didactic-panel.jpg", "Large wall didactic introducing Fruits of Passion", fit=True, bg="paper", ratio="1/1", cap="The entrance didactic: what the show is and what’s in it."),
                  img("images/fruits/pullquote.jpg", "Large pull quote from photographer Sam Poindexter", fit=True, bg="paper", ratio="1/1", cap="A pull quote from Sam Poindexter, one of four large quotes."),
                  img("images/fruits/labels.jpg", "Sheet of wall labels with artist, title, medium and size", fit=True, bg="paper", ratio="1/1", cap="Wall labels: artist, title, medium, size and year.")]},
      {"type": "video", "title": "The exhibition website", "label": "Team · Web", "src": "videos/fruits-website.mp4", "poster": "images/fruits/website-poster.jpg",
       "cap": "A teammate led the website, prototyped in Figma: a gallery of every work, the four video pieces that couldn’t hang on a wall, and the artists’ quotes, so the show lives on after one night. Try it with the button at the top of this page."},
      {"type": "images", "title": "Things to take home", "label": "Team · Takeaways", "cols": 2,
       "intro": "Visitors could leave with a piece of the show: a passionflower-shaped sticker holder, postcards of the work and a ticket for the night.",
       "images": [img("images/fruits/sticker-front.jpg", "Green flower-shaped sticker holder, front", fit=True, bg="paper", ratio="1/1", cap="The sticker holder, front: a passionflower with a window for the sticker."),
                  img("images/fruits/sticker-back.jpg", "Plum flower-shaped sticker holder with the logo, back", fit=True, bg="paper", ratio="1/1", cap="The back, with the logo."),
                  img("images/fruits/postcard.jpg", "Postcard of a letterpress print by Nicole Lefebvre", fit=True, bg="paper", ratio="3/2", cap="A postcard of Nicole Lefebvre’s letterpress print."),
                  img("images/fruits/ticket.jpg", "Event ticket with the logo and passionflowers", fit=True, bg="paper", ratio="3/2", cap="The ticket: Dec 8th, DMC 3rd floor hallway.")]},
      {"type": "images", "title": "Planning the hallway", "label": "Team · Layout", "cols": 1,
       "images": [img("images/fruits/floorplan.jpg", "Floor plan of the DMC 3rd floor hallway with wall sections marked", fit=True, bg="paper", ratio="1600/939", maxw="900px", cap="A floor plan of the hallway, used to place every work before install.")]},
      {"type": "images", "title": "Install day", "label": "December 6, 2026", "cols": 2,
       "images": [img("images/fruits/install-tables.jpg", "Labels and tools spread across tables in the hallway during install", ratio="4/3", cap="Labels, tools and a floor plan, spread out on folding tables."),
                  img("images/fruits/install-ready.jpg", "The finished hallway with the crimson logo wall and art on both sides", ratio="4/3", cap="The hallway, hung and ready for opening night.")]},
      {"type": "video", "title": "Walk through the show", "label": "Video", "src": "videos/fruits-walkthrough.mp4", "poster": "images/fruits/walkthrough-poster.jpg", "ratio": "9/16", "maxw": "420px",
       "cap": "A walk down the hallway after install: the logo wall, the work, the labels and the pull quotes."},
      {"type": "images", "title": "Opening night", "label": "December 8, 2026", "cols": 3,
       "images": [img("images/fruits/label-wall.jpg", "A painting hung above its wall label and artist quote", ratio="4/5", cap="Labels paired each work with the artist’s own words."),
                  img("images/fruits/visitors.jpg", "Visitors looking at paintings on the wall", ratio="4/5", cap="Visitors take in the work."),
                  img("images/fruits/crowd.jpg", "Visitors reading labels in the busy hallway", ratio="4/5", cap="A full hallway on opening night.")]},
      {"type": "reflection", "quote": "“Let the work lead. The best poster for a show is a piece from the show.”", "points": [
        ("What worked", "A tight system: one logo, cream cards, plum and pink. It stretched from posters to phone screens to wall text without ever feeling repeated."),
        ("What I learned", "Curating is design too, and it’s a team sport: splitting the work three ways meant trusting each other’s pieces to fit one system, from a sign-up form to a hallway full of people on one night.")]},
    ],
  },
  {
    "slug": "vows", "note": "A student project. Stories and photos are placeholder content used for class.", "title": "VOWS", "year": "2026",
    "tags": "Editorial · Typography · Web",
    "summary": "A magazine about nontraditional weddings, later turned into an interactive website.",
    "cover": img("images/vows/cover.jpg", "VOWS wordmark"),
    "eyebrow": "Case study · Editorial design · 2026",
    "intro": "A magazine about modern, nontraditional weddings for Gen Z and women in their 20s and 30s, printed and bound by hand, then rebuilt as an interactive website.",
    "facts": [("My role", "Concept, writing and editing, editorial design, typography, print production and web design"), ("Timeline", "10 weeks · Spring 2026"),
              ("Course", "Typography III & Information Architecture, with Katherine Hughes & Rita Ferreira"),
              ("Tools", "InDesign, Illustrator, Photoshop, Figma")],
    "hero": [img("images/vows/print/covers.jpg", "Printed VOWS back and front cover", ratio="1242/795")],
    "story": [
      {"type": "split", "label": "The idea", "heading": "Bridal magazines sell one idea of a perfect wedding. VOWS shows the rest.",
       "body": ["Traditional bridal magazines are built on an idealized, luxury look. I wanted a magazine for weddings that look like the people in them: courthouse ceremonies, small budgets, rainy days and couples who do it their own way.",
                "The audience is Gen Z and women in their 20s and 30s who follow fashion, art and social media. Five keywords guided every choice: nontraditional, editorial, bold, playful and expressive."]},
      {"type": "images", "title": "Building the system", "label": "Weeks 1–2", "cols": 2,
       "intro": "Before any spreads, I organized the content into sections and built a flexible grid. Type galleys tested how each typeface pairing handled headlines, body text and captions.",
       "images": [img("images/vows/galley.jpg", "Type galley", fit=True, bg="paper", ratio="4/3", cap="A type galley, comparing typefaces for headings and body text."),
                  img("images/vows/type.jpg", "Type exploration spread", fit=True, bg="paper", ratio="4/3", cap="Testing hierarchy through size, weight and contrast.")]},
      {"type": "images", "title": "Experimental spreads", "label": "Week 3", "cols": 3,
       "intro": "I pushed each layout in a different direction, changing image scale, type emphasis and pacing, to see how far the grid could stretch while still feeling like one magazine.",
       "images": [img("images/vows/early-afford.jpg", "Early spread: Could I afford to get married?", fit=True, bg="paper", ratio="3/4", cap="“Could I afford to get married?”: big type over a full-bleed photo."),
                  img("images/vows/early-drowning.jpg", "Early spread: Are you drowning in love?", fit=True, bg="paper", ratio="3/4", cap="“Are you drowning in love?”: an underwater photo carrying the headline."),
                  img("images/vows/early-lucky.jpg", "Early spread: Lucky days to get married", fit=True, bg="paper", ratio="3/4", cap="“Lucky days to get married”: dates as an illustrated list.")]},
      {"type": "beforeafter", "title": "Smaller, more personal", "label": "Week 3 critique",
       "intro": "In critique I realized my 10 × 13 in format felt too big and too formal. A wedding magazine should feel intimate, so I resized everything to 8 × 9.5 in, and then rethought the color and ornament to match.",
       "before": img("images/vows/early-rainy.jpg", "Early black and white Rainy Days spread", fit=True, bg="paper", ratio="4/3", cap="Week 3: “Rainy Days Aren’t Bad Luck,” black and white at 10 × 13 in."),
       "after": img("images/vows/print/rainy.jpg", "Printed Rainy Days spread", fit=True, bg="paper", ratio="4/3", cap="Printed: the same idea in wine on butter yellow at 8 × 9.5 in, paired with “Wedding Superstitions.”"),
       "notes": ["Resized from 10 × 13 to 8 × 9.5 in, so it feels like a book you hold, not a poster.",
                 "Replaced black with deep wine on butter yellow and cream, for a romantic tone without the luxury clichés.",
                 "Turned the flowers and lace into a recurring motif across the magazine and, later, the website."]},
      {"type": "beforeafter", "title": "Reworking a feature", "label": "Weeks 3–5",
       "before": img("images/vows/early-drowning.jpg", "Early drowning spread", fit=True, bg="paper", ratio="4/3", cap="First draft: a single photo with the headline set over it."),
       "after": img("images/vows/print/drowning.jpg", "Printed drowning spread", fit=True, bg="paper", ratio="4/3", cap="Printed: the photo bleeds across the spread, and the gold headline floats in the water."),
       "notes": ["Let the image cross the gutter, so the spread feels like one continuous scene.",
                 "Swapped the bold sans headline for a gold serif with a decorative initial, which feels more like the story."]},
      {"type": "system", "title": "The system", "label": "Design decisions",
       "intro": "Romantic but not precious: wine, butter yellow and cream, lace and floral ornaments, and two typefaces with real personality.",
       "colors": [("Wine", "#4E1F2B", "Primary: headlines, ornaments, lace"), ("Butter", "#F6E6A8", "Panels and covers"),
                  ("Cream", "#FBF7EE", "Paper"), ("Gold", "#E9C98A", "Headlines on dark photos"), ("Plum", "#7A3B5C", "Feature pages")],
       "type_faces": [("Display", "Elido", "A friendly, bold sans with matching ornaments, for the VOWS wordmark and big headlines like “Rainy Days Aren’t Bad Luck.”"),
                      ("Serif", "Odile", "A warm serif with decorative initials, for the contents, “Lucky Days” and long articles.")],
       "images": [img("images/vows/print/contents.jpg", "Contents and masthead spread", fit=True, bg="paper", ratio="1245/789", cap="Contents and masthead, with the lace running down the edge."),
                  img("images/vows/print/lace.jpg", "Lace endpapers", ratio="1281/762", cap="Lace endpapers inside the covers.")]},
      {"type": "images", "title": "The finished magazine", "label": "Print · 8 × 9.5 in", "cols": 3,
       "intro": "Cover, spine and back cover, front matter, two features, an interview, a visual essay and departments. I printed every page at full scale in black and white to check alignment, then printed, bound and trimmed the final copy myself.",
       "images": [img("images/vows/print/tasting-3.jpg", "Tasting Questions opening spread", fit=True, bg="paper", ratio="16/10", cap="“Tasting Questions”: an interview with a caterer, opening on a grid of food photos."),
                  img("images/vows/print/tasting-9.jpg", "Tasting Questions closing spread", fit=True, bg="paper", ratio="16/10", cap="The interview closes on a full-page photo and a short pull paragraph."),
                  img("images/vows/print/superstitions-13.jpg", "Wedding Superstitions spread", fit=True, bg="paper", ratio="16/10", cap="“Wedding Superstitions”: the raindrop pattern falls through the text and photos."),
                  img("images/vows/print/lucky.jpg", "Lucky Days to Get Married spread", fit=True, bg="paper", ratio="16/10", cap="“Lucky Days to Get Married”: a 2027–2028 calendar in gold on wine."),
                  img("images/vows/print/superbowl-open.jpg", "ER to the Super Bowl opening spread", fit=True, bg="paper", ratio="16/10", cap="“ER to the Super Bowl”: a real love story set over a full-bleed beach photo."),
                  img("images/vows/print/superbowl-23.jpg", "You like Bad Bunny spread", fit=True, bg="paper", ratio="16/10", cap="A pull quote, “You like Bad Bunny?”, breaks up the story.")]},
      {"type": "images", "title": "Real love stories", "label": "Print", "cols": 3,
       "images": [img("images/vows/print/married-open.jpg", "Just Married, but Still Separated opening spread", fit=True, bg="paper", ratio="16/10", cap="“Just Married, but Still Separated”: the headline splits across two portraits."),
                  img("images/vows/print/married-35.jpg", "They hope to be reunited there spread", fit=True, bg="paper", ratio="16/10", cap="Butter panels hold the long text, with a closing pull quote."),
                  img("images/vows/print/old-new.jpg", "Old Weddings Mixed With New spread", fit=True, bg="paper", ratio="16/10", cap="“Old Weddings Mixed With New,” the visual essay opener, with ornament initials.")]},
      {"type": "images", "title": "Print to screen", "label": "Weeks 6–10", "cols": 2,
       "intro": "The second half of the project turned the magazine into a seven-page website. I mapped a sitemap, made black-and-white wireframes, then rebuilt each section for scrolling: bigger type, narrower columns, full-bleed images and oversized pull quotes.",
       "images": [img("images/vows/web/home.jpg", "VOWS website home page", ratio="1/1", cap="The homepage, introducing the issue."),
                  img("images/vows/web/issue.jpg", "Issue landing page", ratio="1/1", cap="The issue landing page: contents, editor’s letter and contributors.")]},
      {"type": "images", "cols": 2,
       "images": [img("images/vows/web/feature.jpg", "Feature article page", ratio="1/1", cap="The interactive feature, where scrolling sets the pace."),
                  img("images/vows/web/visual-essay.jpg", "Visual essay page", ratio="1/1", cap="The visual essay, adapted for screen.")]},
      {"type": "steps", "heading": "Ten weeks, two formats.", "steps": [
        ("Week 1", "Direction", "Theme, audience, keywords and a flexible grid."),
        ("Week 2", "Type", "Type galleys for headlines, body text and captions."),
        ("Week 3", "Resize", "Critique moved the format from 10 × 13 to 8 × 9.5 in."),
        ("Weeks 4–5", "Production", "Full text, front matter, cover and spine; printed, bound, trimmed."),
        ("Weeks 6–10", "Website", "Sitemap, wireframes, then scroll-based storytelling.")]},
      {"type": "reflection", "quote": "“The project started to come together as a complete system rather than a series of individual layouts.”", "points": [
        ("What worked", "Resizing the magazine. A smaller page made every story feel more personal, and it changed how I designed the rest."),
        ("What I learned", "Print and screen need different pacing. On the website I had to slow readers down with scale, white space and big quotes."),
        ("Next time", "I’d plan the website alongside the magazine, so ideas like the scrolling feature could shape the print version too.")]},
    ],
  },
  {
    "slug": "the-bench", "hidden": True, "note": "A fictional festival for a student project. Film stills and the newspaper masthead are for demonstration only.", "title": "The Bench Film Festival", "year": "2025",
    "tags": "Brand identity · Print",
    "summary": "Identity, a 24-page program and a poster for a festival of true crime and documentary film.",
    "cover": img("images/bench/cover.jpg", "The Bench festival program, tickets and envelope"),
    "eyebrow": "Case study · Brand identity · 2025",
    "intro": "An identity for a new film festival of true crime, documentary and psychological drama, designed as a study of judgment and truth.",
    "facts": [("My role", "Concept, naming, identity, 24-page program, poster and digital applications"), ("Timeline", "6 weeks · Fall 2025"),
              ("Course", "Graphic Design 2: Making Meaning, with Joe Quackenbush"), ("Tools", "Illustrator, InDesign, Photoshop, Figma")],
    "hero": [img("images/bench/applications.jpg", "The Bench brand applications title card", fit=True, bg="ink", ratio="1280/620")],
    "story": [
      {"type": "split", "label": "The brief", "heading": "Invent a film festival, then give it a voice.",
       "body": ["Graphic Design 2 asked us to create a festival from scratch: a name, a mission, a lineup, a visual identity and a printed program. I chose the space where true crime, documentary and psychological drama meet.",
                "My mission statement: to show how true stories can be cinematic, emotional and thoughtful, beyond just headlines. The audience: film fans, true-crime fans, justice-minded viewers and curious people who want more than the sensational version."]},
      {"type": "images", "title": "Research", "label": "Week 1", "cols": 3,
       "intro": "I looked at three existing festivals (the UK’s True Crime Film Festival, True Crime Fest in Europe and the Toronto True Crime Film Festival), curated a 15-film lineup, and made three moodboards to test different moods.",
       "images": [img("images/bench/moodboard-1.jpg", "Moodboard 1", ratio="16/9", cap="Moodboard I: crime-scene evidence, case files and a red-and-black thriller mood."),
                  img("images/bench/moodboard-2.jpg", "Moodboard 2", ratio="16/9", cap="Moodboard II: bold editorial illustration with a bit of satire."),
                  img("images/bench/moodboard-3.jpg", "Moodboard 3", ratio="16/9", cap="Moodboard III: the courtroom, with gavels, scales and Lady Justice. This one became the final direction.")]},
      {"type": "images", "cols": 1,
       "images": [img("images/bench/lineup.jpg", "Proposed film lineup", ratio="16/9", cap="The proposed lineup, from Boston Strangler and Girl in the Basement to The Alabama Solution and The Truth vs. Alex Jones.")]},
      {"type": "beforeafter", "title": "From The Evidence Room to The Bench", "label": "Weeks 1–5",
       "intro": "My first concept, The Evidence Room, leaned on crime-scene clichés: black, red, police tape and case files. After critique, I reset the whole idea around the courtroom. The festival became less about the crime and more about judgment.",
       "before": img("images/bench/evidence-room.jpg", "The Evidence Room title slide", ratio="16/9", cap="Week 1: The Evidence Room, a stark white sans on black with a forensic red line."),
       "after": img("images/bench/final-cover.jpg", "The Bench final program cover", fit=True, bg="paper", ratio="16/9", cap="Week 6: The Bench, with navy, aged cream and a hand-drawn scale."),
       "notes": ["The name moved from the crime to the verdict. The bench is where a judge sits, and where the audience sits to watch.",
                 "Red went from blood to a single accent. Navy and cream took over to feel institutional and trustworthy.",
                 "The scale replaced crime-scene imagery and doubles as the wordmark, with “The” and “Bench” resting in its two pans."]},
      {"type": "images", "title": "Finding the mark", "label": "Weeks 2–3", "cols": 2,
       "intro": "I drew 100 wordmark variations, exploring redacted and forensic letterforms, then refined three directions in Illustrator so they’d hold up from a ticket stub to a poster.",
       "images": [img("images/bench/draft-logo.jpg", "Early hand-drawn wordmark", fit=True, bg="paper", ratio="4/3", cap="An early hand-drawn wordmark: playful, but too light for the subject."),
                  img("images/bench/logo-colors.jpg", "Final scale mark in four colors", fit=True, bg="paper", ratio="4/3", cap="The final scale mark, tested in the brand colors.")]},
      {"type": "system", "title": "The system", "label": "Design decisions",
       "intro": "Every choice points back to one idea, a formal judicial dossier: authoritative colors, document-like paper and type that reads like a court transcript.",
       "colors": [("Pantone 533 C", "#263854", "Primary: authority"), ("Pantone 468 C", "#E7DDCD", "Aged document cream"),
                  ("Pantone 3546 C", "#C63430", "Accent: tension, used sparingly"), ("Pantone 4975 C", "#4D3D3D", "Deep shadow"), ("Pantone 7544 C", "#ABB0BB", "Secondary type")],
       "type_faces": [("Display", "Social Gothic", "Condensed, slightly rough capitals that feel stamped and urgent, for titles and the wordmark."),
                      ("Text", "Paralucent", "A clean, geometric sans for synopses, schedules and credits, like a court transcript.")],
       "images": [img("images/bench/colors.jpg", "Scale mark in the five Pantone colors", fit=True, bg="paper", ratio="4/3", cap="The scale mark in all five Pantone colors."),
                  img("images/bench/patterns.jpg", "Gavel and column patterns", ratio="4/3", cap="Gavel and column patterns, used as borders across every piece.")]},
      {"type": "beforeafter", "title": "Reworking the program", "label": "Weeks 3–6",
       "intro": "The program had to hold a lot: 15 films, three days, synopses, ratings, quotes and showtimes. My first drafts were loud; the final version is calmer, so the information can do the work.",
       "before": img("images/bench/draft-program.jpg", "First program draft", fit=True, bg="paper", ratio="16/10", cap="First draft: red, white and blue film pages with heavy headers."),
       "after": img("images/bench/spread-day2.jpg", "Final program spread", fit=True, bg="paper", ratio="16/10", cap="Final spread: cream pages, gavel borders and a steady grid."),
       "notes": ["Moved from loud patriotic colors to the courtroom palette.",
                 "Built one grid so stills, synopses, ratings and showtimes sit in the same place on every page.",
                 "Added the gavel border so every page reads as part of one dossier."]},
      {"type": "images", "title": "The 24-page program", "label": "Final", "cols": 3,
       "images": [img("images/bench/spread-mission.jpg", "Mission and schedule spread", fit=True, bg="paper", ratio="16/10", cap="The mission and the three-day schedule."),
                  img("images/bench/spread-venue.jpg", "Opening day spread with venue map", fit=True, bg="paper", ratio="16/10", cap="Opening day, with a map of the venue."),
                  img("images/bench/spread-day3.jpg", "Day 3 film spread", fit=True, bg="paper", ratio="16/10", cap="Day 3: each spread pairs two films with stills, quotes and details.")]},
      {"type": "steps", "heading": "Six weeks, one verdict.", "steps": [
        ("Week 1", "Discovery", "Mission, visual thesis, 15-film lineup and three moodboards."),
        ("Week 2", "Identity", "100 wordmarks exploring redacted and forensic letterforms."),
        ("Weeks 3–4", "Refine", "Three logo directions refined and 10 program sketches."),
        ("Week 5", "Reset", "A new concept built around judgment and the courtroom."),
        ("Week 6", "Synthesis", "Grid, gavel borders and the scale icon across every touchpoint.")]},
      {"type": "images", "title": "Brand applications", "label": "Print & digital", "cols": 3,
       "images": [img("images/bench/newspaper-layout.jpg", "Newspaper ad layout", ratio="4/3", cap="A newspaper ad: “Take your seat at the bench.”"),
                  img("images/bench/bus-shelter.jpg", "Posters in a bus shelter", ratio="4/3", cap="Posters in a bus shelter."),
                  img("images/bench/posters.jpg", "Poster series", ratio="4/3", cap="A poster series pairing film stills with the festival’s lines."),
                  img("images/bench/web.jpg", "Website screens", ratio="4/3", cap="Website screens for tickets and the lineup."),
                  img("images/bench/notebook.jpg", "Notebook with gavel pattern", ratio="4/3", cap="A notebook wrapped in the gavel pattern."),
                  img("images/bench/tickets.jpg", "Festival tickets", ratio="4/3", cap="Tickets for each festival day.")]},
      {"type": "video", "title": "Breathe in", "label": "Motion",
       "src": "videos/bench-breathing.mp4", "poster": "images/bench/breathing-poster.jpg",
       "cap": "A calming motion piece built from the gavel pattern, for screens between films. 1 min."},
      {"type": "images", "title": "Printed and assembled", "label": "Physical deliverables", "cols": 3,
       "images": [img("images/bench/photo-envelope.jpg", "Printed program, envelope and tickets", ratio="4/3", cap="The printed program, envelope and tickets."),
                  img("images/bench/photo-spread.jpg", "Inside the printed program", ratio="4/3", cap="Inside the printed program."),
                  img("images/bench/photo-newspaper.jpg", "Printed newspaper ad", ratio="4/3", cap="The printed newspaper ad.")]},
      {"type": "reflection", "quote": "“A strong metaphor does more than a strong image.”", "points": [
        ("What worked", "Resetting the concept in week 5 was scary, but it gave every piece one clear idea, judgment, and after that each decision got easier."),
        ("What I learned", "A strong metaphor does more than a strong image. The scale, the bench and the gavel all point back to the same question."),
        ("Next time", "I’d test my concept on people earlier, before spending weeks on a direction, and push the website further.")]},
    ],
  },
  {
    "slug": "paws-pastries", "note": "A fictional café for a class project.", "title": "Paws & Pastries", "year": "2025",
    "tags": "Brand identity · Print",
    "summary": "A warm, playful identity for a dog-friendly café: logo, menus and a 24 × 36 in poster.",
    "cover": img("images/paws/cover.jpg", "Paws & Pastries bone-shaped logo"),
    "eyebrow": "Case study · Brand identity · 2025",
    "intro": "A brand for a dog-friendly café in Carmel-by-the-Sea, with treats for people and pups: name, logo, menus and a 24 × 36 in poster.",
    "facts": [("My role", "Brand strategy, naming, logo, type system, menus and poster"), ("Timeline", "7 weeks · Fall 2025"),
              ("Course", "Graphic Design 2: Making Meaning, with Joe Quackenbush"), ("Tools", "Illustrator, InDesign, Photoshop, Figma")],
    "hero": [img("images/paws/mark.jpg", "Paws & Pastries brand mark", ratio="1280/620")],
    "story": [
      {"type": "split", "label": "The brief", "heading": "Start with food memories, end with a bone.",
       "body": ["Graphic Design 2 asked us to invent a restaurant and build its whole brand. I started with a mind map around food memories, the smells, places and people tied to eating, and kept coming back to slow mornings, pastries and dogs under the table.",
                "That became Paws & Pastries: “Where sweet treats and wagging tails come together.” A café with a shaded patio, water bowls and leash hooks, a dog park out back, weekly events with shelter dogs, and a menu for both people and pups."]},
      {"type": "images", "title": "Research", "label": "Week 1", "cols": 2,
       "intro": "I set the café in Carmel-by-the-Sea, a storybook village on California’s Monterey Peninsula known for being dog friendly. Two moodboards tested the feeling, and two personas kept the brand grounded in real people.",
       "images": [img("images/paws/location.jpg", "Location: Carmel-by-the-Sea", ratio="16/9", cap="The location: Carmel-by-the-Sea, a dog-friendly village on the Monterey Peninsula."),
                  img("images/paws/moodboards.jpg", "Two moodboards", ratio="16/9", cap="Two moodboards: warm pastries, cottage storefronts and dogs at the table, in plum, pink, butter and coral."),
                  img("images/paws/personas.jpg", "Customer and employee personas", ratio="16/9", cap="Personas: Claire, a local who adopted her dog at one of the café’s events, and Rosa, a college student who works the counter."),
                  img("images/paws/features.jpg", "What keeps customers coming back", ratio="16/9", cap="What makes customers come back: the patio, the dog park, the community garden and weekly events.")]},
      {"type": "images", "title": "From 100 marks to one", "label": "Weeks 2–4", "cols": 3,
       "intro": "I sketched 100 marks, literal and metaphoric, then ran the name through hundreds of typefaces. The ten strongest went into Illustrator. The winner was a bone holding the name, simple enough to work at any size.",
       "images": [img("images/paws/sketches.jpg", "Early logo sketch", fit=True, bg="paper", ratio="1/1", cap="An early sketch: a dog and a pastry in one line."),
                  img("images/paws/type-test.jpg", "Type test of the name", fit=True, bg="paper", ratio="1/1", cap="A type run, testing how the name reads in different letterforms."),
                  img("images/paws/refined-logos.gif", "Animation cycling through the refined logos", fit=True, bg="paper", ratio="1/1", cap="The refined marks, shown one after another.")]},
      {"type": "images", "title": "The dual lockup", "label": "Week 4", "cols": 3,
       "intro": "One mark, two shapes: a horizontal bone for signs and the website, and a stacked version for menus and narrow pieces. I tested both in positive and negative, so the weight holds on any background.",
       "images": [img("images/paws/lockup-bone.jpg", "Horizontal bone lockup", fit=True, bg="paper", ratio="1/1", cap="Horizontal lockup, in black."),
                  img("images/paws/lockup-round.jpg", "Round lockup", fit=True, bg="paper", ratio="1/1", cap="A round badge version."),
                  img("images/paws/lockup-negative.jpg", "Negative lockup", fit=True, bg="ink", ratio="1/1", cap="The stacked lockup in negative, white on black.")]},
      {"type": "system", "title": "The system", "label": "Design decisions",
       "intro": "Everything had to feel like a cozy bakery, not a pet store. Deep chocolate keeps it grown-up, pink and butter make it sweet, and patterns built from the logo’s shapes tie every piece together.",
       "colors": [("Chocolate", "#4A1F1F", "Primary: logo and text"), ("Butter", "#F8E7B0", "Background and paper"),
                  ("Pastry pink", "#E9A0AE", "Accent: warmth and play"), ("Berry", "#C4505A", "Highlights and menus"), ("Cream", "#FFF8EC", "Light backgrounds")],
       "type_faces": [("Display", "Decoy", "A soft, rounded serif with a bakery feel, for the logo and headings."),
                      ("Text", "Almarai", "A clean, friendly sans that keeps long menus easy to read.")],
       "images": [img("images/paws/color-brown-pink.jpg", "Logo in chocolate and pink", fit=True, bg="paper", ratio="1/1", cap="Testing the mark in chocolate and pink."),
                  img("images/paws/color-pink.jpg", "Logo in pink", fit=True, bg="paper", ratio="1/1", cap="A lighter, all-pink version.")]},
      {"type": "beforeafter", "title": "Reworking the menu", "label": "Weeks 5–7",
       "intro": "I set both menus in black and white first, to get the type right, then added color. The first color version was sweet but flat. The final one uses a pattern from the logo, so the menu feels like part of the brand.",
       "before": img("images/paws/menu-draft.jpg", "First menu draft", fit=True, bg="paper", ratio="4/5", cap="First color draft: a scalloped border and a single list."),
       "after": img("images/paws/menu-final.jpg", "Final menu", fit=True, bg="paper", ratio="4/5", cap="Final menu: the paw pattern frames three columns, with a sleepy-dog illustration."),
       "notes": ["Moved from one column to three, so breakfast, lunch and pastries are easier to scan.",
                 "Replaced the scalloped border with a paw-print pattern drawn from the logo.",
                 "Gave the pup menu its own bone-shaped card, so it’s fun to hand to customers."]},
      {"type": "beforeafter", "title": "The brand poster", "label": "Week 6",
       "intro": "The 24 × 36 in poster is a snapshot of the whole system: logo variations, the brand equation, typefaces, patterns, color palette, menus and applications.",
       "before": img("images/paws/brand-poster.jpg", "First brand poster", fit=True, bg="paper", ratio="2/3", cap="First version: everything on white, so it felt like a spec sheet."),
       "after": img("images/paws/poster.jpg", "Final brand poster", fit=True, bg="paper", ratio="2/3", cap="Final: the chocolate panels and butter background make the poster feel like the café."),
       "notes": ["Put each part of the system in its own chocolate panel, so the poster reads as one brand, not a list.",
                 "Added real applications, like tote bags, coffee cups and signage, to show the brand in use."]},
      {"type": "steps", "heading": "Seven weeks, from memory to menu.", "steps": [
        ("Week 1", "Strategy", "Mind maps, timeline, personas and two moodboards."),
        ("Week 2", "Explore", "100 logo marks and a type run of the name."),
        ("Week 3", "Refine", "Ten marks drawn in Illustrator and tested at every size."),
        ("Weeks 4–5", "System", "Dual lockup, menus, patterns and graphic elements."),
        ("Weeks 6–7", "Make", "A 24 × 36 in poster and physical menus.")]},
      {"type": "images", "title": "Printed and assembled", "label": "Physical deliverables", "cols": 3,
       "images": [img("images/paws/photo-menu.jpg", "Printed menu", ratio="4/3", cap="The printed main menu."),
                  img("images/paws/bone-menu.jpg", "Bone-shaped pup menu", fit=True, bg="paper", ratio="4/3", cap="The bone-shaped pup menu."),
                  img("images/paws/menus-photo.jpg", "Printed menus together", ratio="4/3", cap="Both menus, cut and printed.")]},
      {"type": "reflection", "quote": "“The bone shape only showed up after the easy ideas ran out.”", "points": [
        ("What worked", "Drawing 100 marks pushed me past the obvious paw print."),
        ("What I learned", "Designing in black and white first made the type stronger. Color is easier to add when the layout already works."),
        ("Next time", "I’d give the applications their own section, with full-size mockups of the signs, cups and patio instead of small views on the poster.")]},
    ],
  },
  {
    "slug": "splash-zone", "title": "Splash Zone", "year": "2026",
    "tags": "Typography · Installation",
    "summary": "Vinyl lettering that turns a campus bathroom into a playful, slightly uncomfortable experience.",
    "cover": img("images/splash/cover.jpg", "Blue vinyl lettering on bathroom tiles"),
    "eyebrow": "Case study · Typography installation · 2026",
    "intro": "A team installation that splashes vinyl type across a campus bathroom, turning an everyday room into a playful, slightly uncomfortable experience.",
    "facts": [("My role", "Team project: I designed and installed the piece with my group"), ("Timeline", "4 weeks · Spring 2026"),
              ("Course", "Typography III, with Katherine Hughes"), ("Tools", "Illustrator, Photoshop, Procreate, Figma")],
    "hero": [img("images/splash/install.jpg", "Splash Zone installation", ratio="1280/620")],
    "story": [
      {"type": "split", "label": "The brief", "heading": "What happens to type when you can walk into it?",
       "body": ["Typography III asked us to put type into a real space and see how the space changes its meaning. Our team walked around campus looking for places with a strong mood, or an interesting way people use them.",
                "The project shifted how I think about type: not just something you read, but something you experience with your whole body."]},
      {"type": "images", "title": "Three concepts", "label": "Week 1", "cols": 3,
       "intro": "We pitched three directions, each with its own location, moodboard and mockups.",
       "images": [img("images/splash/proposal-2.jpg", "Splash Zone concept slide", ratio="16/9", cap="Splash Zone: a ground-floor bathroom, a hazard-sign mark and wet, dripping letters."),
                  img("images/splash/proposal-4.jpg", "Don't Spiral concept slide", ratio="16/9", cap="Don’t Spiral: a round window where repeating type mimics anxious thoughts."),
                  img("images/splash/proposal-6.jpg", "Sunshine concept slide", ratio="16/9", cap="Sunshine: a warmer, uplifting piece for a sunny second-floor lounge.")]},
      {"type": "images", "title": "Planning it in phases", "label": "Week 1", "cols": 3,
       "images": [img("images/splash/proposal-3.jpg", "Splash Zone phases", ratio="16/9", cap="Splash Zone, step by step: the sign builds up across the stall doors."),
                  img("images/splash/proposal-5.jpg", "Don't Spiral phases", ratio="16/9", cap="Don’t Spiral, growing more intense the closer you get."),
                  img("images/splash/proposal-7.jpg", "Sunshine phases", ratio="16/9", cap="Sunshine, with type that catches the light through the window.")]},
      {"type": "images", "title": "Choosing Splash Zone", "label": "Week 2", "cols": 2,
       "intro": "After critique, Splash Zone won: the most playful tone, the strongest tie to its space, and the most immersive. We then tested placement, scale and vinyl at full size.",
       "images": [img("images/splash/proposal-8.jpg", "Final options slide", ratio="16/9", cap="The final options side by side."),
                  img("images/splash/mockup.jpg", "Gray paper mockup of the logo and drips", fit=True, bg="paper", ratio="16/9", cap="Week 2: a gray paper mockup of the logo and drips, tested on the wall.")]},
      {"type": "beforeafter", "title": "From mockup to wall", "label": "Weeks 2–4",
       "intro": "Our first idea was a single hazard sign. Testing it at full size showed it felt like a real sign and got ignored, so we let the letters splash across the whole room instead.",
       "before": img("images/splash/mockups.jpg", "Hazard sign mockup on a stall door", fit=True, bg="apricot", ratio="4/3", cap="The first idea: one hazard sign on a stall door."),
       "after": img("images/splash/install.jpg", "Blue vinyl Splash Zone lettering across the bathroom wall", ratio="4/3", cap="The final room: blue vinyl letters spilling across the tiles."),
       "notes": ["Went from one sign to letters scattered around the whole room, so you’re surrounded.",
                 "Switched from gray to a bright blue that reads like water on the tiles.",
                 "Placed the drips around fixtures and corners, so the type seems to react to the space."]},
      {"type": "steps", "heading": "From mood board to tile wall.", "steps": [
        ("Week 1", "Research", "Scouting campus spaces, three concepts, mood boards and mockups."),
        ("Week 2", "Test", "Chose Splash Zone; full-size mockups for placement, scale and vinyl."),
        ("Week 3", "Refine", "Improved the design and locked in the final version."),
        ("Week 4", "Install", "Installed the final vinyl in the bathroom.")]},
      {"type": "images", "title": "The installation", "label": "Final", "cols": 3,
       "images": [img("images/splash/team.jpg", "The team in the installation", ratio="4/5", cap="Our team in the finished room."),
                  img("images/splash/wall.jpg", "Mockups pinned on a hallway wall above a Dry Zone floor sign", ratio="4/5", cap="Mockups and room photos pinned up for critique, with a “Dry Zone” floor sign."),
                  img("images/splash/installed.jpg", "Blue floor tape in front of the urinal", ratio="4/5", cap="Blue floor tape and a small wall sign mark where to stand.")]},
      {"type": "reflection", "quote": "“Space changes meaning. The same letters feel funny in a bathroom and anxious in a window.”", "points": [
        ("What worked", "Testing at full size. Paper mockups on the real wall showed us what a sketch never could."),
        ("What I learned", "Where type lives is part of the design. The room shaped how people read every letter.")]},
    ],
  },
  {
    "slug": "gator-graphix", "title": "Gator Graphix", "year": "2024–2025",
    "tags": "Client work · Signs · Boat graphics",
    "summary": "Boat lettering, signs and banners for clients around Lake Winnipesaukee, designed and installed over two summers.",
    "cover": img("images/gator/lake.jpg", "Lake Winnipesaukee lettering on a wooden boat transom"),
    "eyebrow": "Case study · Client work · 2024–2025",
    "intro": "Two summers as graphic designer and manager at a sign shop in Laconia, New Hampshire, making custom boat graphics, signs, apparel and vehicle graphics for local businesses and boat owners.",
    "facts": [("My role", "Graphic designer & manager"), ("Timeline", "Summers 2024–2025"),
              ("Where", "Gator Graphix · Laconia, NH"), ("Tools", "Adobe Illustrator, large-format printers and vinyl cutters")],
    "hero": [img("images/gator/install2.jpg", "Twin Engines boat lettering", ratio="628/620"),
             img("images/gator/install3.jpg", "Gracie-Mae transom graphics", ratio="628/620")],
    "story": [
      {"type": "split", "label": "The job", "heading": "Real clients, real boats, real deadlines.",
       "body": ["Class projects have imaginary clients. At Gator Graphix every job had a real person waiting for it, often with a boat that needed to be on the water by the weekend.",
                "I met with customers one on one, turned their ideas into designs in Illustrator, then printed, cut and installed the work myself. As manager, I also kept jobs moving and the equipment running."]},
      {"type": "steps", "label": "How a job works", "heading": "From conversation to install.", "steps": [
        ("Step 1", "Listen", "Talk through the idea, size, budget and where it will live."),
        ("Step 2", "Design", "Draft options in Illustrator and refine them with the client."),
        ("Step 3", "Produce", "Print or cut the vinyl and prep the surface."),
        ("Step 4", "Install", "Apply on site, from transoms and decks to trailers."),
        ("Step 5", "Check", "Walk the client through it and fix anything before they leave.")]},
      {"type": "images", "title": "Boat graphics", "label": "On the water", "cols": 3,
       "intro": "Boat lettering has to read from the dock, survive sun and spray, and fit curves that are never quite flat.",
       "images": [img("images/gator/install1.jpg", "Weak Moment transom lettering", ratio="3/4", cap="Transom lettering, sized and spaced to read from across the water."),
                  img("images/gator/install5.jpg", "Hang On Stoopy deck graphic", ratio="3/4", cap="A script name cut in vinyl and laid onto the deck."),
                  img("images/gator/install6.jpg", "Blue boat with hull graphics", ratio="3/4", cap="“Windjammer” lettered along the hull.")]},
      {"type": "images", "title": "One idea, many surfaces", "label": "A client set", "cols": 3,
       "intro": "One customer wanted their dog on everything. I turned a photo into a clean graphic, then adapted it for the boat, the hull script and a dock box, so the set feels like one brand.",
       "images": [img("images/gator/install4.jpg", "Living the Dream script on a boat", ratio="3/4", cap="“Living the Dream!” in script along the hull."),
                  img("images/gator/install7.jpg", "Dog graphic on boat side", ratio="3/4", cap="The dog graphic on the boat."),
                  img("images/gator/chest.jpg", "Dog graphic on a dock box", ratio="3/4", cap="The same graphic on a matching dock box.")]},
      {"type": "images", "title": "Signs, apparel and vehicles", "label": "Beyond boats", "cols": 3,
       "images": [img("images/gator/install-photo.jpg", "Gold lettering on a wooden transom", ratio="4/3", cap="Gold lettering for a classic Century boat: “Lake Winnipesaukee, Alton, NH.”"),
                  img("images/gator/gath.jpg", "Gath Landscaping trailer", ratio="4/3", cap="Trailer graphics for Gath Landscaping."),
                  img("images/gator/shirt.jpg", "Koung Sushi Mart shirt", ratio="4/3", cap="A printed shirt for Koung Sushi Mart in Laconia and Concord."),
                  img("images/gator/pool.jpg", "Pool closed sign", ratio="4/3", cap="A “Pool Closed” sign for a local property."),
                  img("images/gator/signage.jpg", "Lady Liberty's shop signage", ratio="4/3", cap="Window and shop signage."),
                  img("images/gator/garden.jpg", "Long Bay Garden Club sign", fit=True, bg="paper", ratio="4/3", cap="A sign for the Long Bay Garden Club.")]},
      {"type": "reflection", "quote": "Designing for a real customer means listening first.", "points": [
        ("What worked", "Asking lots of questions up front. The fewer surprises at the proof stage, the happier the client and the faster the install."),
        ("What I learned", "Production shapes design. Knowing how vinyl cuts, stretches and weathers changed how thin I drew letters and how I spaced them."),
        ("Next time", "I’d keep a simple brand guide for repeat clients, so their logo and colors stay consistent from one job to the next.")]},
    ],
  },
  {
    "slug": "music-box", "title": "Music Box", "year": "", "hidden": True,
    "tags": "", "summary": "", "cover": None,
  },
]

VISIBLE = [p for p in PROJECTS if not p.get("hidden")]


# ---------------------------------------------------------------- layout
def head(title, desc, r, image="images/share.jpg", path=""):
    full = "Amanda Hanssen" if title == "Home" else f"{title} · Amanda Hanssen"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(full)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE_URL}/{image}">
<meta property="og:url" content="{SITE_URL}/{"" if path == "index.html" else path}">
<link rel="canonical" href="{SITE_URL}/{"" if path == "index.html" else path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{r}images/monogram.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}css/style.css">
<script src="{r}js/site.js" defer></script>
</head>
<body>
"""


def nav(r, current=""):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<li><a href="{r}{href}"{cur}>{label}</a></li>'
    return f"""<header class="wrap nav">
  <a class="brand" href="{r}index.html" aria-label="Amanda Hanssen, home"><span class="monogram" aria-hidden="true"></span></a>
  <button class="menu-btn" aria-expanded="false" aria-controls="menu">Menu</button>
  <ul class="nav-links" id="menu">
    {a("index.html#work", "Work", "work")}
    {a("personal.html", "Personal", "personal")}
    {a("about.html", "About", "about")}
    <li><a href="{r}{RESUME}" target="_blank" rel="noopener">Resume</a></li>
    <li><a class="btn" href="mailto:{EMAIL}">Get in touch</a></li>
  </ul>
</header>
"""


def footer(r):
    return f"""<footer>
  <div class="wrap">
    <div class="foot-top">
      <p class="display-xl">Let's make something <em>together.</em></p>
      <ul class="foot-links">
        <li><a href="mailto:{EMAIL}">{EMAIL}&nbsp; ↗</a></li>
        <li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn&nbsp; ↗</a></li>
        <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram&nbsp; ↗</a></li>
        <li><a href="{r}{RESUME}" target="_blank" rel="noopener">Resume (PDF)&nbsp; ↗</a></li>
      </ul>
    </div>
    <div class="foot-bottom body-s"><span>© 2026 Amanda Hanssen</span><a href="#top">Back to top&nbsp; ↑</a></div>
  </div>
</footer>
</body>
</html>
"""


def figure(i, r, extra=""):
    cls = " ".join(c for c in ["fit" if i["fit"] else "", f"on-{i['bg']}" if i["bg"] else "", extra] if c)
    style = f' style="aspect-ratio:{i["ratio"]}"' if i.get("ratio") else ""
    if i.get("maxw"):
        style = (style[:-1] + ";" if style else ' style="') + f'max-width:{i["maxw"]};margin-inline:auto"'
    bg = ' style="background:var(--apricot)"' if i.get("bg") == "apricot" else ""
    if bg and style:
        style = style[:-1] + ';background:var(--apricot)"'
    elif bg:
        style = bg
    return f'<figure class="{cls}"{style}><img src="{r}{i["src"]}" alt="{escape(i["alt"])}" loading="lazy"></figure>'


def cover(p, r):
    if p.get("cover_phones"):
        phones = "".join(f'<div class="phone"><img src="{r}{s}" alt="" loading="lazy"></div>' for s in p["cover_phones"])
        return f'<div class="cover phones" role="img" aria-label="Intertwine app screens">{phones}</div>'
    c = p["cover"]
    cls = "cover" + (" fit" if c["fit"] else "") + (f" on-{c['bg']}" if c["bg"] else "")
    return f'<div class="{cls}"><img src="{r}{c["src"]}" alt="{escape(c["alt"])}" loading="lazy"></div>'


# ---------------------------------------------------------------- pages
def page_home():
    r = ""
    feat = next(p for p in VISIBLE if p.get("featured"))
    rows = [p for p in VISIBLE if not p.get("featured")]
    html = head("Home", "Amanda Hanssen is a Communication Design student at MassArt designing brands, apps and spaces.", r)
    html += f'<div class="sky" id="top">{nav(r)}'
    html += f"""<section class="wrap hero">
  <p class="label muted eyebrow">Communication design · MassArt, Boston</p>
  <h1 class="display-xl">Designing everyday things that feel <em class="accent">personal.</em></h1>
  <div class="hero-row">
    <p class="body-l">I'm Amanda, a design student at MassArt. I make brands, apps and spaces, from a café identity to a wedding app for couples and their guests.</p>
    <!-- TODO(Amanda): pick one positioning line for Home and About: "design and marketing" or "branding and UI/UX". -->
    <div class="latest"><p class="label muted">Currently</p><p>Looking for design and marketing internships for summer 2027.</p></div>
  </div>
</section></div>
<section class="wrap">
  <a class="featured" href="work/{feat['slug']}.html" style="text-decoration:none">
    {cover(feat, r).replace('class="cover', 'style="aspect-ratio:760/480" class="cover', 1)}
    <div class="text">
      <span class="badge label">Featured</span>
      <h2 class="display-l">{feat['title']}</h2>
      <p>{escape(feat['summary'])}</p>
      <p class="body-s muted">{feat['tags']} · {feat['year']}</p>
      <span class="link">View case study&nbsp; →</span>
    </div>
  </a>
</section>
<section class="wrap" id="work">
  <div class="section-head"><h2 class="heading-m">More work</h2><span class="label muted">2024–2026</span></div>
  <div class="project-list">
"""
    for n, p in enumerate(rows, 1):
        html += f"""    <a class="row" href="work/{p['slug']}.html">
      {cover(p, r)}
      <div class="row-text">
        <p class="label"><span class="accent">{n:02d}</span>&nbsp;&nbsp;<span class="muted">{p['tags']} · {p['year']}</span></p>
        <h3 class="heading-m">{escape(p['title'])}</h3>
        <p class="row-summary">{escape(p['summary'])}</p>
      </div>
      <span class="row-arrow" aria-hidden="true">→</span>
    </a>
"""
    html += f"""  </div>
  <a class="personal-thumbs" href="personal.html" aria-label="Personal work"><img src="images/personal/givinghope.jpg" alt="Giving Hope poster" loading="lazy"><img src="images/personal/uzi3.jpg" alt="Hand-painted sneakers" loading="lazy"><img src="images/personal/bunny.jpg" alt="Strawberry Bunny character" loading="lazy"></a>
  <a class="text-row" href="personal.html"><span class="heading-s">Personal work</span><span class="muted" style="font-weight:500">Posters, sneakers and illustrations&nbsp; →</span></a>
</section>
<section class="wrap">
  <a class="about-strip" href="about.html">
    <div class="photo"><img src="images/me.jpg" alt="Amanda Hanssen" loading="lazy"></div>
    <div><h2 class="heading-m">Hi, I'm Amanda.</h2><p class="muted">Communication Design student at MassArt, between Boston and Laconia, NH.</p></div>
    <span class="link">More about me&nbsp; →</span>
  </a>
</section>
"""
    return html + footer(r)


CAPS = """<div class="dark-head"><p class="display-l" style="max-width:860px">I like projects where a brand, a screen and a real place all tell the same story.</p><p class="label light">What I do</p></div>
    <div class="caps">
      <div><span class="label light">01</span><h3 class="heading-s">Brand identity</h3><p class="body-s">Logos, type systems and print, like Paws &amp; Pastries, The Bench and Droplet.</p></div>
      <div><span class="label light">02</span><h3 class="heading-s">Editorial &amp; type</h3><p class="body-s">Magazines, layouts and type you can walk into, like VOWS and Splash Zone.</p></div>
      <div><span class="label light">03</span><h3 class="heading-s">UX/UI &amp; apps</h3><p class="body-s">Research, flows and working apps, like DreamCast and Intertwine.</p></div>
      <div><span class="label light">04</span><h3 class="heading-s">Print &amp; production</h3><p class="body-s">Signs, vinyl and printed pieces, like Gator Graphix and VOWS.</p></div>
    </div>"""


def facts_html(facts):
    return '<div class="wrap facts">' + "".join(
        f'<div><p class="label muted">{escape(k)}</p><p>{escape(v)}</p></div>' for k, v in facts) + "</div>"


def next_html(p, r):
    i = VISIBLE.index(p)
    n = VISIBLE[(i + 1) % len(VISIBLE)]
    return f"""<a class="wrap next" href="{n['slug']}.html">
  <div><p class="label muted">Next project</p><p class="display-l">{escape(n['title'])}&nbsp; →</p></div>
  {cover(n, r)}
</a>
"""


def case_top(p, r):
    html = head(p["title"], p["intro"], r, image=(p["cover"]["src"] if p.get("cover") else "images/intertwine/site-desktop.jpg"), path=f"work/{p['slug']}.html")
    html += f'<div class="sky" id="top">{nav(r, "work")}'
    html += f"""<section class="wrap cs-hero">
  <a class="back" href="{r}index.html#work">←&nbsp; All work</a>
  <p class="label accent">{p['eyebrow']}</p>
  <h1 class="display-xl">{escape(p['title'])}</h1>
  <p class="body-l measure">{escape(p['intro'])}</p>
  {f'<p class="body-s muted measure cs-note">{escape(p["note"])}</p>' if p.get("note") else ""}
  {f'<div class="btns"><a class="btn" href="{escape(p["proto"])}" target="_blank" rel="noopener">Try the prototype&nbsp; ↗</a></div>' if p.get("proto") else ""}
  {'<div class="btns">' + "".join(f'<a class="btn{"" if i == 0 else " outline"}" href="{escape(u)}" target="_blank" rel="noopener">{escape(t)}&nbsp; ↗</a>' for i, (t, u) in enumerate(p["buttons"])) + '</div>' if p.get("buttons") else ""}
</section></div>
"""
    return html + facts_html(p["facts"])


def page_case(p):
    r = "../"
    if p.get("layout") == "intertwine":
        return page_intertwine(p)
    if p.get("story"):
        return page_story(p)
    html = case_top(p, r)
    html += '<section class="wrap"><div class="media">' + "".join(figure(i, r) for i in p["hero"]) + "</div></section>\n"
    lab, title, body = p["idea"]
    html += f"""<section class="wrap split">
  <p class="label muted">{lab}</p>
  <div class="stack"><h2 class="heading-m">{escape(title)}</h2><p class="body-l">{escape(body)}</p></div>
</section>
"""
    f = p["feature"]
    html += f'<section class="wrap"><div class="section-head"><h2 class="heading-m">{escape(f["title"])}</h2><span class="label muted">{escape(f["label"])}</span></div><div class="cards">'
    for c in f["cards"]:
        if c.get("img"):
            im = dict(c["img"], ratio=f.get("ratio", "410/360"))
            html += f'<div class="card">{figure(im, r, "top" if "/web/" in im["src"] else "")}<p class="label accent">{escape(c["k"])}</p><h3 class="heading-s">{escape(c["t"])}</h3><p class="muted">{escape(c["d"])}</p></div>'
        else:
            html += f'<div class="card text{" hi" if c.get("hi") else ""}"><p class="label accent">{escape(c["k"])}</p><h3 class="heading-s">{escape(c["t"])}</h3><p class="muted">{escape(c["d"])}</p></div>'
    html += "</div></section>\n"
    g = p.get("gallery")
    if g:
        html += f'<section class="wrap"><div class="section-head"><h2 class="heading-m">{escape(g["title"])}</h2><span class="label muted">{escape(g["label"])}</span></div><div class="media">'
        html += "".join(figure(i, r, "top") for i in g["images"]) + "</div></section>\n"
    pr = p["process"]
    html += f'<section class="process"><div class="wrap"><p class="label muted">Process</p><h2 class="display-l">{escape(pr["title"])}</h2><div class="steps">'
    html += "".join(f'<div><p class="label accent">{w}</p><h3 class="heading-s">{escape(t)}</h3><p class="body-s muted">{escape(d)}</p></div>' for w, t, d in pr["steps"])
    html += "</div>"
    if pr.get("images"):
        html += '<div class="media">' + "".join(figure(i, r) for i in pr["images"]) + "</div>"
    html += "</div></section>\n"
    o = p["outcome"]
    html += f'<section class="outcome"><div class="wrap"><p class="label muted">Outcome</p><p class="display-l quote">{escape(o["quote"])}</p><p class="body-l measure">{escape(o["body"])}</p>'
    if o.get("video"):
        v = o["video"]
        html += f'<figure class="video"><video controls playsinline preload="none" poster="{r}{v["poster"]}"><source src="{r}{v["src"]}" type="video/mp4">Your browser can’t play this video.</video>'
        html += f'<figcaption class="body-s muted">{escape(v["caption"])}</figcaption></figure>'
    if o.get("images"):
        html += '<div class="media">' + "".join(figure(i, r) for i in o["images"]) + "</div>"
    html += "</div></section>\n"
    return html + next_html(p, r) + footer(r)



# ---------------------------------------------------------------- detailed case study ("story")
def cap_figure(i, r, extra=""):
    """An image with an optional caption underneath."""
    f = figure(i, r, extra)
    if i.get("cap"):
        return f'<div class="capfig">{f}<p class="body-s muted caption">{escape(i["cap"])}</p></div>'
    return f


def block_html(b, r):
    t = b["type"]
    head = ""
    if b.get("title"):
        head = f'<div class="section-head"><h2 class="heading-m">{escape(b["title"])}</h2><span class="label muted">{escape(b.get("label", ""))}</span></div>'
    intro = f'<p class="body-l measure story-intro">{escape(b["intro"])}</p>' if b.get("intro") else ""
    if t == "split":
        paras = "".join(f'<p class="body-l">{escape(x)}</p>' for x in b["body"])
        return f'<section class="wrap split"><p class="label muted">{escape(b["label"])}</p><div class="stack"><h2 class="heading-m">{escape(b["heading"])}</h2>{paras}</div></section>\n'
    if t == "images":
        cols = b.get("cols", len(b["images"]))
        figs = "".join(cap_figure(i, r) for i in b["images"])
        return f'<section class="wrap">{head}{intro}<div class="grid cols-{cols}">{figs}</div></section>\n'
    if t == "beforeafter":
        bef, aft = b["before"], b["after"]
        notes = "".join(f"<li>{escape(n)}</li>" for n in b.get("notes", []))
        return f'''<section class="wrap">{head}{intro}<div class="ba">
  <div><p class="label muted">Before</p>{cap_figure(bef, r)}</div>
  <div><p class="label accent">After</p>{cap_figure(aft, r)}</div>
</div>{f'<ul class="changes">{notes}</ul>' if notes else ""}</section>\n'''
    if t == "system":
        sw = "".join(f'<div class="swatch"><span style="background:{h}"></span><p class="body-s"><strong>{escape(n)}</strong><br><span class="muted">{escape(role)}</span></p></div>' for n, h, role in b["colors"])
        ty = "".join(f'<div class="typecard"><p class="label muted">{escape(role)}</p><p class="heading-s">{escape(name)}</p><p class="body-s muted">{escape(why)}</p></div>' for role, name, why in b["type_faces"])
        figs = "".join(cap_figure(i, r) for i in b.get("images", []))
        return f'''<section class="system"><div class="wrap">{head}{intro}
  <div class="system-row"><div><p class="label muted">Color</p><div class="swatches">{sw}</div></div>
  <div><p class="label muted">Type</p><div class="typecards">{ty}</div></div></div>
  {f'<div class="grid cols-{len(b["images"])}">{figs}</div>' if figs else ""}
</div></section>\n'''
    if t == "phones":
        figs = "".join(f'<figure><div class="phone"><img src="{r}{i["src"]}" alt="{escape(i["alt"])}" loading="lazy"></div><figcaption class="body-s muted">{escape(i.get("cap") or "")}</figcaption></figure>' for i in b["images"])
        dark = " phones-dark" if b.get("dark") else ""
        return f'<section class="wrap{dark}">{head}{intro}<div class="phone-row cols-{len(b["images"])}">{figs}</div></section>\n'
    if t == "phonepanel":
        ph = "".join(f'<div class="phone{" big" if k == 1 else ""}"><img src="{r}{i["src"]}" alt="{escape(i["alt"])}" loading="lazy"></div>' for k, i in enumerate(b["images"]))
        return f'<section class="wrap"><div class="phones-panel">{ph}</div></section>\n'
    if t == "site":
        return f'''<section class="guests"><div class="wrap">{head}{intro}<div class="site-row"><div class="shot"><img src="{r}{b["desktop"]}" alt="{b.get("who","Guest")} website on desktop" loading="lazy"></div><div class="phone"><img src="{r}{b["mobile"]}" alt="{b.get("who","Guest")} website on a phone" loading="lazy"></div></div><p class="body-s muted caption">{escape(b["cap"])}</p></div></section>\n'''
    if t == "steps":
        st = "".join(f'<div><p class="label accent">{w}</p><h3 class="heading-s">{escape(h)}</h3><p class="body-s muted">{escape(d)}</p></div>' for w, h, d in b["steps"])
        return f'<section class="process"><div class="wrap"><p class="label muted">{escape(b.get("label","Process"))}</p><h2 class="display-l">{escape(b["heading"])}</h2><div class="steps">{st}</div></div></section>\n'
    if t == "video":
        v = b
        fs = f' style="max-width:{v["maxw"]};margin-inline:auto"' if v.get("maxw") else ""
        vs = f' style="aspect-ratio:{v["ratio"]}"' if v.get("ratio") else ""
        return f'''<section class="wrap">{head}<figure class="video"{fs}><video controls playsinline preload="none" poster="{r}{v["poster"]}"{vs}><source src="{r}{v["src"]}" type="video/mp4">Your browser can’t play this video.</video><figcaption class="body-s muted">{escape(v["cap"])}</figcaption></figure></section>\n'''
    if t == "reflection":
        items = "".join(f'<div><p class="label light">{escape(k)}</p><p class="body-l">{escape(v)}</p></div>' for k, v in b["points"])
        return f'''<section class="dark reflection"><div class="wrap">
  <p class="label light">{escape(b.get("label","Reflection"))}</p>
  <p class="display-l quote hang">{escape(b["quote"])}</p>
  <div class="reflect-grid{" two" if len(b["points"]) == 2 else ""}">{items}</div>
</div></section>\n'''
    raise ValueError("unknown block " + t)


def page_story(p):
    r = "../"
    html = case_top(p, r)
    if p.get("hero"):
        html += '<section class="wrap"><div class="media">' + "".join(figure(i, r) for i in p["hero"]) + "</div></section>\n"
    for b in p["story"]:
        html += block_html(b, r)
    return html + next_html(p, r) + footer(r)


def page_intertwine(p):
    r = "../"
    I = r + "images/intertwine/"
    def ph(name, alt, cls=""):
        return f'<div class="phone {cls}"><img src="{I}{name}" alt="{escape(alt)}" loading="lazy"></div>'
    def cap(name, alt, text):
        return f'<figure>{ph(name, alt)}<figcaption class="body-s muted">{escape(text)}</figcaption></figure>'
    html = case_top(p, r)
    html += f"""<section class="wrap"><div class="phones-panel">
  {ph("o1-welcome.jpg", "Intertwine welcome screen")}{ph("o7-home.jpg", "Couple home screen", "big")}{ph("gh1-guesthome.jpg", "Guest home screen")}
</div></section>
<section class="wrap split">
  <p class="label muted">The problem</p>
  <div class="stack"><h2 class="heading-m">Wedding details live everywhere: texts, spreadsheets, websites and registries.</h2>
  <p class="body-l">Couples answer the same guest questions over and over, and guests dig through group chats for times and dress codes. Intertwine gives the couple one place to plan, and gives every guest one link with everything they need.</p></div>
</section>
<section class="wrap">
  <div class="section-head"><h2 class="heading-m">For the couple</h2><span class="label muted">iPhone app</span></div>
  <div class="phone-row">
    {cap("o54-preview.jpg", "Guest preview screen", "Preview what guests will see")}
    {cap("cg2-rsvp.jpg", "RSVP tracking screen", "Track RSVPs in real time")}
    {cap("cr1-registry.jpg", "Registry screen", "Build a registry and funds")}
    {cap("o7-home-dark.jpg", "Home screen in dark mode", "Light and dark mode")}
  </div>
</section>
<section class="guests"><div class="wrap">
  <div class="section-head"><h2 class="heading-m">For guests</h2><span class="label muted">Website · personal invite link</span></div>
  <div class="site-row">
    <div class="shot"><img src="{I}site-desktop.jpg" alt="Guest website on desktop" loading="lazy"></div>
    {ph("site-mobile.jpg", "Guest website on a phone")}
  </div>
  <div class="phone-row">
    {cap("gs1-schedule.jpg", "Schedule screen", "The schedule, event by event")}
    {cap("gw1-wear.jpg", "What to wear screen", "What to wear, with outfit ideas")}
    {cap("gd2-registry.jpg", "Guest registry screen", "“I'll get this” on the registry")}
    {cap("gh1-guesthome.jpg", "Guest home screen", "RSVP in one tap")}
  </div>
</div></section>
<section class="wrap" style="display:grid;gap:48px">
  <p class="label muted">Process</p>
  <h2 class="display-l">From site map to a working app.</h2>
  <div class="steps">
    <div><p class="label accent">Step 1</p><h3 class="heading-s">Research</h3><p class="body-s muted">How couples and guests share wedding info today.</p></div>
    <div><p class="label accent">Step 2</p><h3 class="heading-s">Site map</h3><p class="body-s muted">Every screen for both the couple and the guest.</p></div>
    <div><p class="label accent">Step 3</p><h3 class="heading-s">Brand pass</h3><p class="body-s muted">A script monogram, warm neutrals and Elido headings.</p></div>
    <div><p class="label accent">Step 4</p><h3 class="heading-s">Build</h3><p class="body-s muted">A SwiftUI iPhone app and a guest website, connected by Supabase.</p></div>
    <div><p class="label accent">Step 5</p><h3 class="heading-s">Test</h3><p class="body-s muted">A real wedding, real invites and RSVPs, then fix what broke.</p></div>
  </div>
</section>
<section class="outcome dark" style="margin-bottom:0"><div class="wrap">
  <p class="label light">Outcome</p>
  <p class="display-xl quote">One wedding, in one place.</p>
  <p class="body-l measure">The app and website are live and connected. Guests RSVP, ask questions and claim gifts on the website, and it all shows up in the couple's app.</p>
  <a class="link" style="color:var(--periwinkle);justify-self:start" href="{GUEST_SITE}" target="_blank" rel="noopener">See the live guest site&nbsp; ↗</a>
</div></section>
"""
    return html + next_html(p, r) + footer(r)


def page_personal():
    r = ""
    P = "images/personal/"
    def piece(name, title, sub="", cls=""):
        s = f'<p class="body-s muted">{sub}</p>' if sub else ""
        return f'<figure class="{cls}"><img src="{P}{name}" alt="{escape(title)}" loading="lazy"><figcaption class="heading-s">{escape(title)}</figcaption>{s}</figure>'
    html = head("Personal work", "Posters, hand-painted sneakers and handmade characters by Amanda Hanssen.", r, path="personal.html")
    html += f'<div class="sky" id="top">{nav(r, "personal")}'
    html += """<section class="wrap hero">
  <p class="label accent">Personal work</p>
  <h1 class="display-xl">Things I make for <em class="accent">fun.</em></h1>
  <p class="body-l" style="max-width:720px">Posters, hand-painted sneakers and characters, made outside of (and sometimes for) class.</p>
</section></div>
<section class="wrap">
  <div class="section-head"><h2 class="heading-m">Posters</h2><span class="label muted">Print</span></div>
  <div class="gallery">
""" + "".join([
        piece("givinghope.jpg", "Giving Hope"), piece("humans.jpg", "Humans Are Plants"), piece("skin.jpg", "Skin Blindness"),
        piece("flower.jpg", "Flower to Flower"), piece("jeg.jpg", "Jeg elsker ham mer enn meg selv"), piece("angels.jpg", "Protected by Angels, Kissed by Roses"),
        piece("calendar.jpg", "Freight type calendar", "Typography 1 · Fall 2024"), piece("keeptalking.jpg", "Please Keep Talking", cls="wide")]) + """
  </div>
</section>
<section class="dark" style="margin-bottom:0"><div class="wrap">
  <div class="section-head" style="border-top-color:rgba(255,255,255,.3)"><h2 class="heading-m">Custom sneakers</h2><span class="label light">Hand-painted</span></div>
  <div class="sneakers">
    <img src="images/personal/uzi1.jpg" alt="Painted sneaker, side view" loading="lazy">
    <img src="images/personal/uzi2.jpg" alt="Painted sneaker detail" loading="lazy">
    <img src="images/personal/uzi3.jpg" alt="Pair of painted sneakers" loading="lazy">
  </div>
  <p class="body-l" style="max-width:760px;margin-top:40px">Lil Uzi Vert Pink Tour sneakers: hand-painted Air Force 1s inspired by the tour's pink-and-black look.</p>
</div></section>
<section class="wrap" style="padding-top:clamp(56px,9vw,120px)">
  <div class="section-head"><h2 class="heading-m">Characters</h2><span class="label muted">Handmade</span></div>
  <div class="chars">
    <figure style="margin:0;display:grid;gap:10px"><img src="images/personal/bunny.jpg" alt="Strawberry Bunny" loading="lazy"><figcaption class="heading-s">Strawberry Bunny</figcaption></figure>
    <figure style="margin:0;display:grid;gap:10px"><img src="images/personal/chopper.jpg" alt="Tony Tony Chopper" loading="lazy"><figcaption class="heading-s">Tony Tony Chopper</figcaption></figure>
  </div>
</section>
"""
    return html + footer(r)


def page_about():
    r = ""
    html = head("About", "Amanda Hanssen is a Communication Design student at MassArt with a minor in the Business of Creative Industries.", r, path="about.html")
    html += f'<div class="sky" id="top">{nav(r, "about")}'
    html += f"""<section class="wrap about-intro">
  <div class="photo"><img src="images/me.jpg" alt="Amanda Hanssen"></div>
  <div class="stack" style="gap:28px">
    <p class="label muted">About</p>
    <h1 class="display-xl">Hi, I'm Amanda.</h1>
    <p class="body-l">I'm a Communication Design student at MassArt, with a minor in the Business of Creative Industries. I split my time between Boston and Laconia, New Hampshire.</p>
    <p>I’ve always loved making things people can see and touch, from signs to printed pieces. Now I’m focused on branding and UI/UX: shaping how a brand looks, and how people use it on screen.</p>
    <div class="btns"><a class="btn" href="{RESUME}" target="_blank" rel="noopener">Download resume</a><a class="btn outline" href="mailto:{EMAIL}">Get in touch</a></div>
  </div>
</section></div>
<section class="wrap details">
  <div><h2 class="label muted">Education</h2><ul>
    <li><span class="heading-s">Massachusetts College of Art and Design</span><span class="body-s muted">BFA, Communication Design · 2023–2027</span></li>
    <li><span class="heading-s">Minor</span><span class="body-s muted">Business of Creative Industries</span></li>
  </ul></div>
  <div><h2 class="label muted">Courses</h2><ul>
    <li><span class="heading-s">Graphic Design 2: Making Meaning</span><span class="body-s muted">Fall 2025 · Paws &amp; Pastries, The Bench</span></li>
    <li><span class="heading-s">Information Architecture 1</span><span class="body-s muted">Fall 2025 · DreamCast</span></li>
    <li><span class="heading-s">Typography III</span><span class="body-s muted">Spring 2026 · VOWS, Splash Zone</span></li>
    <li><span class="heading-s">Graphic Design 4</span><span class="body-s muted">Fall 2026 · Droplet</span></li>
    <li><span class="heading-s">Everyday Enhancements</span><span class="body-s muted">Fall 2026 · Intertwine</span></li>
  </ul></div>
  <div><h2 class="label muted">Experience</h2><ul>
    <li><span class="heading-s">Graphic Designer &amp; Manager</span><span class="body-s muted">Gator Graphix · Laconia, NH · 2024–2025. Custom boat graphics, signs and banners for a wide range of clients.</span></li>
    <li><span class="heading-s">Marketing &amp; Social Media Intern</span><span class="body-s muted">Lakes Region Mental Health Center · Laconia, NH · Feb–Jun 2023. Social media content, an illustrated infographic series and campaign visuals.</span></li>
    <li><span class="heading-s">Lab Monitor</span><span class="body-s muted">MassArt Academic Technology Services · Boston · 2023–now. One-on-one support and equipment troubleshooting.</span></li>
    <li><span class="heading-s">Bank Services Representative</span><span class="body-s muted">Bank of New Hampshire · Laconia, NH · Summer 2026</span></li>
  </ul></div>
</section>
<section class="dark" style="margin-bottom:0"><div class="wrap">
  """ + CAPS + """
  <p class="label light" style="margin-top:64px">Skills</p>
  <ul class="chips">""" + "".join(f"<li>{escape(s)}</li>" for s in [
        "Brand identity", "Editorial layout", "Typography", "UX/UI", "Wireframing", "User research", "Personas & journey maps",
        "Storyboarding", "Motion", "Print production", "Vinyl & large-format printing", "3D printing"]) + """</ul>
  <p class="label light" style="margin-top:40px">Tools</p>
  <ul class="chips">""" + "".join(f"<li>{escape(s)}</li>" for s in [
        "Figma", "Illustrator", "InDesign", "Photoshop", "After Effects", "Procreate", "Tinkercad",
        "SwiftUI", "HTML/CSS/JS", "Supabase"]) + """</ul>
</div></section>
"""
    return html + footer(r)


def page_404():
    r = "/"
    html = head("Page not found", "This page doesn't exist.", r)
    html += f'<div class="sky" id="top">{nav(r)}<section class="wrap hero"><h1 class="display-xl">This page wandered off.</h1><p class="body-l">Try the <a href="/index.html#work">work</a> or the <a href="/about.html">about page</a>.</p></section></div>'
    return html + footer(r)



def typeset(html):
    """Typographer's quotes, single spaces, and hung opening quotes (see the Beautiful Type Checklist)."""
    html = re.sub(r"(?<=[A-Za-z])(?:'|&#x27;)(?=[A-Za-z])", "\u2019", html)   # I'm -> I’m
    html = html.replace("&nbsp;&nbsp;", " ").replace("&nbsp; ", " ")          # no double spaces
    html = re.sub(r'class="display-l quote">(“|&quot;)', 'class="display-l quote hang">“', html)
    html = re.sub(r'class="display-xl quote">(“)', 'class="display-xl quote hang">“', html)
    return html


def main():
    out = {"index.html": page_home(), "about.html": page_about(), "personal.html": page_personal(), "404.html": page_404()}
    for p in VISIBLE:
        out[f"work/{p['slug']}.html"] = page_case(p)
    # remove pages for projects that are now hidden
    for p in PROJECTS:
        if p.get("hidden"):
            (ROOT / "work" / f"{p['slug']}.html").unlink(missing_ok=True)
    for path, html in out.items():
        html = typeset(html)
        f = ROOT / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(html, encoding="utf-8")
    print("Built", len(out), "pages:", ", ".join(out))


if __name__ == "__main__":
    main()
