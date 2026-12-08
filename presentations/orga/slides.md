---
theme: apple-basic
colorSchema: light
title: DHSN-Craft - Projektpräsentation Orga
class: mc-title-slide text-center
transition: mc-blocks
fonts:
  sans: Space Grotesk
  mono: JetBrains Mono
  custom: Pixelify Sans
  weights: '400,500,600,700'
---

# DHSN-Craft

<img src="/dhsn-craft-logo.png" alt="DHSN-Craft Logo" class="w-24 h-24 mx-auto mb-3 object-contain" />

<div class="mc-card mc-card-green max-w-2xl mx-auto mt-1">
  <div class="text-xl font-600">
    Abschlusspräsentation - Team Organisation, Leitung und Infrastruktur
  </div>
</div>

<div class="flex flex-wrap justify-center gap-3 mt-5">
  <span class="mc-badge mc-badge-green">Softwareprojekt CS24-1</span>
  <span class="mc-badge">DHSN Leipzig</span>
  <span class="mc-badge">09.12.2026</span>
</div>

<div class="mt-5 text-base opacity-80">
  Jässin Aouani, Lucas Hummitzsch, Rick Omonsky
</div>

<!--
Sprecher: Lucas
Begrüßung, kurze Vorstellung des Projekts DHSN-Craft und des Orga-Teams (als erstes der sechs Teams).
-->

---
class: mc-lucas
---

# Gliederung

1. Einleitung
2. Auftrag und Rolle im Projekt
3. Arbeitsweise und Werkzeuge
4. Infrastruktur und Betrieb
5. Reporting
6. Ergebnisse, offene Punkte und Ausblick

<!--
Sprecher: Lucas
Kurzer Überblick über die Struktur der Orga-Präsentation und die Aufteilung auf die drei Teammitglieder.
-->

---
layout: section
class: mc-lucas
---

# Einleitung

<!--
Sprecher: Lucas
Überleitung von der Gliederung in Punkt 1: Motivation des Projekts und Wahl von Minecraft Bedrock.
-->

---
class: mc-lucas
---

# Einleitung: Warum das Projekt?

<div class="grid grid-cols-12 gap-6 mt-4 items-center">
<div class="col-span-7">

- Virtueller Nachbau der DHSN Leipzig als interaktives Minecraft-Erlebnis
- Campus, Räume und Labore erkunden, Dozierende als NPCs treffen
- Studiengänge spielerisch über Quests und Minispiele kennenlernen
- Ziel: Bekanntheitsgrad steigern und Studieninteressierte erreichen

</div>
<div class="col-span-5">
  <div class="mc-card mc-card-gold p-2">
    <img src="/dhsn-campus-screenshot.jpg" alt="DHSN Leipzig Campus in Minecraft" class="w-full h-auto object-cover" />
    <div class="text-xs text-center opacity-75 mt-1.5">Nachgebauter DHSN-Campus in Minecraft Bedrock</div>
  </div>
</div>
</div>

<!--
Sprecher: Lucas
Motivation des Gesamtprojekts: Die DHSN am Standort Leipzig virtuell erlebbar machen, Hemmschwellen abbauen und bei Studieninteressierten sowie z. B. am Tag der offenen Tür Interesse wecken.
-->

---
class: mc-lucas
---

# Einleitung: Warum Minecraft Bedrock?

<div class="grid grid-cols-5 gap-3 mt-3">
  <div class="mc-team-tile text-center">
    <div class="mc-team-name">Windows</div>
    <div class="mc-team-meta">Nativ</div>
  </div>
  <div class="mc-team-tile text-center">
    <div class="mc-team-name">Android</div>
    <div class="mc-team-meta">Nativ</div>
  </div>
  <div class="mc-team-tile text-center">
    <div class="mc-team-name">iOS</div>
    <div class="mc-team-meta">Nativ</div>
  </div>
  <div class="mc-team-tile text-center">
    <div class="mc-team-name">ChromeOS</div>
    <div class="mc-team-meta">Nativ</div>
  </div>
  <div class="mc-team-tile text-center">
    <div class="mc-team-name">Linux</div>
    <div class="mc-team-meta">Workaround</div>
  </div>
</div>

<div class="grid grid-cols-2 gap-5 mt-4">
<div class="mc-card mc-card-green">
<div class="mc-card-title">Zielgruppe & Einstieg</div>

- Hohe Bekanntheit bei Studieninteressierten
- Niedrige Einstiegshürde ohne technisches Vorwissen
- Vorhandene Erfahrung in der Seminargruppe

</div>
<div class="mc-card mc-card-dirt">
<div class="mc-card-title">Verteilung als Add-on</div>

- Eigenständiges Paket (`.mcworld` und `.mctemplate`)
- Keine manuelle Modloader-Installation nötig

</div>
</div>

<div class="flex items-center justify-center gap-3 mt-4 text-sm">
  <span class="mc-badge mc-badge-green">1. Download (.mcworld / .mctemplate)</span>
  <span class="font-bold">-&gt;</span>
  <span class="mc-badge">2. Direktimport in Bedrock</span>
  <span class="font-bold">-&gt;</span>
  <span class="mc-badge mc-badge-green">3. Sofort spielbar</span>
</div>

<!--
Sprecher: Lucas
Begründung der Technologiewahl: Ursprünglich bestand die Wahl zwischen Luanti (ehemals Minetest) und Minecraft. Die Entscheidung fiel auf Minecraft Bedrock, weil es in der Zielgruppe deutlich verbreiteter ist. Im Gegensatz zur Java-Edition läuft Bedrock auf Desktop und Mobilgeräten; ein Add-on lässt sich ohne manuelle Modloader-Installation direkt importieren.
-->

---
layout: section
class: mc-lucas
---

# Auftrag und Rolle im Projekt

<!--
Sprecher: Lucas
Überleitung zu Punkt 2: Einordnung in die 6 Teams und Abgrenzung von Team Organisation und Querschnittsaufgabe RI.
-->

---
class: mc-lucas
---

# Auftrag und Rolle: Projektstruktur

6 Teams mit insgesamt 20 Teilnehmenden:

<div class="grid grid-cols-3 gap-4 mt-4">
  <div class="mc-team-tile is-orga">
    <div class="mc-team-name">Organisation</div>
    <div class="mc-team-meta">3 Personen<br/>Leitung, Infrastruktur, RI</div>
  </div>
  <div class="mc-team-tile">
    <div class="mc-team-name">Inhalt / Story Design</div>
    <div class="mc-team-meta">3 Personen<br/>Quests, Dialoge, Handlung</div>
  </div>
  <div class="mc-team-tile">
    <div class="mc-team-name">Recherche</div>
    <div class="mc-team-meta">3 Personen<br/>Studiengänge, Publishing</div>
  </div>
  <div class="mc-team-tile">
    <div class="mc-team-name">Bauen</div>
    <div class="mc-team-meta">3 Personen<br/>Campus-Nachbau</div>
  </div>
  <div class="mc-team-tile">
    <div class="mc-team-name">Asset-Design</div>
    <div class="mc-team-meta">4 Personen<br/>Modelle, Texturen, Sounds</div>
  </div>
  <div class="mc-team-tile">
    <div class="mc-team-name">Implementierung</div>
    <div class="mc-team-meta">4 Personen<br/>Code, Quests, Logik</div>
  </div>
</div>

<!--
Sprecher: Lucas
Einordnung unseres Teams in die Gesamtstruktur der Seminargruppe CS24-1. Alle Fachteams arbeiten eigenständig an ihrem Produktteil.
-->

---
class: mc-lucas
---

# Auftrag und Rolle: Team Organisation & RI

<div class="grid grid-cols-2 gap-6 mt-4">
<div class="mc-card mc-card-green">
<div class="mc-card-title">Aufgabenpaket Team Organisation</div>

- Entscheidungen herbeiführen und dokumentieren
- Werkzeuge, Richtlinien und Entwicklungs-Server bereitstellen
- Export und Bereitstellung des Bedrock-Add-ons zum Download
- Teams beim Einhalten von Meilensteinen und Deadlines unterstützen

</div>
<div class="mc-card mc-card-dirt">
<div class="mc-card-title">Querschnittsaufgabe RI</div>

- Gesamtüberblick über Arbeitspakete, Schnittstellen, Abhängigkeiten und Risiken
- Moderation und Integration, ohne fachliche Anforderungen der anderen Teams selbst zu schreiben

</div>
</div>

<!--
Sprecher: Lucas
Abgrenzung der Rolle: Das Orga-/RI-Team gibt den organisatorischen Rahmen vor und hält Schnittstellen zwischen den sechs Teams zusammen, übernimmt aber nicht die fachliche Detailarbeit der anderen Teams.
-->

---
layout: section
class: mc-rick
---

# Arbeitsweise und Werkzeuge

<!-- Rick -->

---
class: mc-rick
---

# Agile Arbeitsweise

- Warum agil?
  - Anforderungen wuchsen mit dem Produkt
  - 6 Teams brauchten regelmäßige, vorzeigbare Zwischenstände
- Unsere Umsetzung
  - Elemente aus Scrum: Sprints, Backlog, Planung
  - Vorgaben nur an Schnittstellen
  - Freie Taktung pro Team (Sprint oder Kanban)

<!--
Sprecher: Rick

Vorgaben: Einheitlich waren nur Board-Felder, Issue-Format, Review und Abgaberhythmus.

Sprint-Retrospektive hat sich z. B. nicht durchgesetzt.

Loser Wochenrhythmus, manche Reports nach Sprint, manche nach Kalenderwoche.
-->

---
class: mc-rick
---

# Dokumentation

<div class="grid grid-cols-12 gap-6 mt-4 items-center">
<div class="col-span-7">

- Zentrale Projektdokumentation in Markdown (`.mdx`)
     - Richtlinien
     - Notizen aus Arbeitspaketen
     - <Link to="reporting" title="Status-" /> und Testberichte (+ Vorlagen)
- Werkzeug: Docusaurus
     - generiert HTML aus den Markdown-Dateien
     - freie Software (MIT)
     - React-Komponenten für interaktive Inhalte (z. B. Release-Vergleich)
     - automatisches Deployment über GitHub Pages <!-- mehr dazu bei Jässin -->

</div>
<div class="col-span-5">
  <AnimatedImageList
    :images="[
      { src: '/guidelines.png', caption: 'Richtlinien' },
      { src: '/team-notes.png', caption: 'Team-Notizen' },
    ]"
  />
</div>
</div>

<!--
Sprecher: Rick
-->

---
class: mc-rick
---

# Project Board

<div class="grid grid-cols-12 gap-6 mt-4 items-center">
<div class="col-span-7">

- Ein zentrales Board für alle 6 Teams
- Drei Ansichten:
    - Backlog: alle Issues, nach Team gefiltert
    - Planning: Gruppierung nach Sprint
    - Team-Sprint: aktives Board pro Team
- Auto-Add: Issue-Formular verknüpft neue Tickets direkt mit dem Board
- Felder: Assigned Team, Status, Story Points, Sprint

</div>
<div class="col-span-5">
  <AnimatedImageList
    :images="[
      { src: '/board.png', caption: 'Backlog der Orga' },
    ]"
  />
</div>
</div>

<!--
Sprecher: Rick
Neue Issues landen über das Issue-Formular automatisch auf Project #3. 

- Backlog sammeln
- Planning für Sprint-Planung
- Team-Sprint für aktuellen Stand

Grenze: GitHub Projects kann Issues aus vielen Repos sammeln, aber Abhängigkeiten und Parent/Sub-Issues nicht sauber repoübergreifend abbilden. Deshalb gab es pro Quest-Meilenstein manuelle Tracking-Tickets.
-->

---
class: mc-rick
---

# GitHub allgemein

> Metadaten und Hyperlinks für Übersicht ohne feste Struktur

<div class="grid grid-cols-12 gap-6 mt-4 items-start">
<div class="col-span-7">

- Teilweise Konventionen, teils konfigurierbare Einstellungen
    - Pull Requests: Squash-Merge -> nachvollziehbares Git-Log
    - Issue Templates
    - Dependency-Analysis: Dependabot
- Einschränkungen in der Arbeit zwischen Repositories
    - Board
    - Tracking-Tickets

</div>
<div class="col-span-5">
  <AnimatedImageList
    :images="[
      { src: '/tracking-ticket.png', caption: 'Tracking-Ticket' },
      { src: '/issue-templates.png', caption: 'Issue Templates' },
    ]"
  />
</div>
</div>

<!--
Sprecher: Rick
GitHub ist bei uns mehr als Ablage: Issue Forms erzwingen WHAT, HOW und TEST, das Formular hängt das Ticket automatisch ins Board, und die Kennung TEAM#Issue-ID verbindet Doku, Commit und PR. Das PR-Template und der Review sichern die Qualität, Squash-Merge hält das Git-Log lesbar. Conventional Commits und Dependabot sind kleine Regeln mit großer Wirkung.

Das Quality Gate ist nicht nur Konvention: Ein aktives Ruleset auf main verlangt einen Approval, erlaubt nur Squash-Merges und verlangt die Required Status Checks. Damit kommt kein PR am Review vorbei.

Beispiel für die Kette: Aus einem Issue wird ein Branch, ein PR, ein Review und am Ende ein Release. Diese Kette ist für alle sechs Teams gleich, unabhängig davon, ob jemand Code, Assets oder Doku ändert.
-->

---
layout: section
class: mc-jaessin
---

# Infrastruktur und Betrieb

<!-- Jässin -->

---
class: mc-jaessin
---

# Arbeit in einer GitHub-Organisation

- Repositories für verschiedene Zwecke (Planung, Assets, ...)
- Unterteilung der Mitglieder in "Teams"
- Einfache Publikation von Inhalten (Pages, Releases)


<div class="mc-card mc-card-gold text-center py-2 px-4">
  <div class="flex">
    <img src="/gh-org.png" alt="GH Organization" class="h-60 mx-auto mb-3 object-contain" />
    <img src="/gh-teams.png" alt="GH Teams" class="h-60 mx-auto mb-3 object-contain" />
  </div>
</div>

---
class: mc-jaessin
---

# Releases und Actions

<div class="mc-card mc-card-gold text-center py-2 px-4 mb-4">
  <div class="flex">
    <img src="/gh-releases.png" alt="GH Releases" class="h-60 mx-auto mb-3 object-contain" />
    <img src="/gh-actions.png" alt="GH Actions" class="h-60 mx-auto mb-3 object-contain" />
  </div>
</div>

- Versionskontrolle und Überblick mithilfe von Releases
- GitHub Action Workflows zur Automatisierung

---
class: mc-jaessin
---

# Der Minecraft-Server

<div class="flex gap-x-6">
  <ul>
    <li>VPS (Virtual Private Server)</li>
    <li>Betriebssystem: Ubuntu Server</li>
    <li>Minecraft in Form eines Docker-Containers</li>
    <li>Bash-Scripts für Backups und Releases</li>
    <li>GitHub Action Workflows zur Automatisierung (<code>gh</code>-CLI)</li>
  </ul>
  <div class="mc-card mc-card-gold text-center py-2 px-4 mb-4">
    <div class="flex">
      <img src="/server-cmd.png" alt="Server CMD" class="h-85 mx-auto mb-3 object-contain" />
    </div>
  </div>
</div>

---
class: mc-jaessin
---

# Der Minecraft-Server

<div class="flex gap-x-6 justify-between">
  <ul> 
    <li>Port für MC-Bedrock: 19132</li>
    <li>DNS-Record mit der Server-IP</li>
    <li>Firewallrichtlinie beim VPS-Anbieter</li>
  </ul>
  <div class="mc-card mc-card-gold text-center py-2 px-4 mb-4">
    <div class="">
      <img src="/mc-config.png" alt="MC Config" class="h-42 mx-auto mb-3 object-contain" />
    </div>
  </div>
</div>

<div class="mc-card mc-card-gold text-center py-1 px-4 mb-2">
  <div class="">
    <img src="/firewall.png" alt="Firewall" class="h-35 mx-auto mb-3 object-contain" />
  </div>
</div>

---
class: mc-jaessin
---

# CI/CD (Automatisierung)

<div class="mc-card mc-card-gold text-center py-1 px-4 mb-2">
  <div class="">
    <img src="/ci-flow.png" alt="CI/CD-Flow" class="h-90 mx-auto mb-3 object-contain" />
  </div>
</div>

---
class: mc-jaessin
---

# Action Workflows

```yml
name: Export Status Report PDF

on:
  workflow_dispatch:
    inputs:
      # [...]

permissions:
  contents: write

jobs:
  export-pdf:
    runs-on: ubuntu-latest

    steps:
      - name: Check out repository
        uses: actions/checkout@v7
        # [...]
```

---
layout: section
class: mc-lucas
---

# Reporting

<!--
Sprecher: Lucas
Überleitung zu Punkt 5: Wie das wöchentliche Reporting und die laufende Abstimmung im Projekt organisiert waren.
-->

---
class: mc-lucas
routeAlias: reporting
---

# Reporting

<div class="grid grid-cols-2 gap-5 mt-1">
<div class="mc-card mc-card-green py-3 px-4">
<div class="mc-card-title text-base mb-1.5">Wöchentliche Statusberichte (KW 44 bis KW 49)</div>

- Vorlage von Word/Opal in Markdown (`.mdx`) überführt für versionierte Pflege per PR
- Vorbefüllung aus GitHub Issues (CLI/Skill) und automatischer PDF-Export (`Wochenbericht_1.pdf` bis `6.pdf`)
- Wöchentliche Konsolidierung als RI-Gesamtbericht

</div>
<div class="mc-card mc-card-dirt py-3 px-4">
<div class="mc-card-title text-base mb-1.5">Laufende Abstimmung</div>

- Regelmäßige gemeinsame Meetings und direkte Rücksprachen mit den Teams
- Aktives Nachhaken bei fehlenden Zuarbeiten, Blockern und offenen Schnittstellen

</div>
</div>

<div class="mc-card mt-2.5 py-1.5 px-3 flex justify-center">

```mermaid {scale: 0.72}
flowchart LR
  A["GitHub Issues & Team-PRs"] --> B["CLI-Vorbefüllung (.mdx)"]
  B --> C["RI-Konsolidierung"]
  C --> D["PDF-Export"]
  D --> E["Versand an Betreuerin"]
```

</div>

<!--
Sprecher: Lucas
Vorstellen, wie das wöchentliche Reporting funktioniert hat: Team-Updates am Wochenende, RI-Konsolidierung und PDF-Export für die Betreuerin sowie direktes Nachsteuern bei Blockern (z. B. fehlenden Zuarbeiten oder kritischen Bugs).
-->

---
layout: section
class: mc-lucas
---

# Ergebnisse, offene Punkte und Ausblick

<!--
Sprecher: Lucas
Überleitung zu Punkt 6: Lessons Learned, verbleibende Aufgaben bis zum Release und Fazit.
-->

---
class: mc-lucas
---

# Ergebnisse: Herausforderungen und Lessons Learned

<div class="mc-card mc-card-gold mt-4">

- **GitHub Projects funktional zu einfach:** Eingeschränktes Cross-Repo-Linking erforderte manuelle Tracking-Tickets; künftig mächtigeren Issue-Tracker wählen
- **Uneinheitliche Dokumentationsstruktur:** Bei ca. 3 Monaten Laufzeit schwer vollständig zu vereinheitlichen; manche Teams pflegten eigene Dokus
- **Frühere Klärung der Lizenzierung:** Open-Source-Lizenz, Fremdassets und DHSN-Inhalte künftig bereits zu Projektbeginn rechtlich prüfen

</div>

<!--
Sprecher: Lucas
Ehrliche Reflexion über die größten organisatorischen Hürden während der Projektlaufzeit und was wir bei einem nächsten Projekt anders aufsetzen würden.
-->

---
class: mc-lucas
---

# Offene Punkte und weiteres Vorgehen

<div class="mb-4 mt-1">
  <span class="mc-badge mc-badge-green">Ansprechpartner nach Projektabschluss: Lucas Hummitzsch und Rick Omonsky</span>
</div>

<div class="grid grid-cols-2 gap-5 mt-3">
<div class="mc-card mc-card-green">
<div class="mc-card-title">Zum Projektabschluss umgesetzt</div>

- Wöchentliche Statusberichte (KW 44 bis KW 49) und Gameplay-Tests abgeschlossen
- Spielbares Bedrock-Add-on und Projektdokumentation finalisiert
- Logo (ohne Creeper) und `intro_music.ogg` rechtssicher ausgetauscht

</div>
<div class="mc-card mc-card-dirt">
<div class="mc-card-title">Ausblick: Öffentliches Release</div>

- MIT-Zustimmungen aller Contributors per Commit abschließen
- In-Game-Credits und separates Release-Repository bereitstellen
- Rechtliche Abstimmung mit Justiziariat (DHSN) und Mojang klären

</div>
</div>

<!--
Sprecher: Lucas
Transparenter Blick auf die verbleibenden Restaufgaben nach dem Präsentationstermin am 09.12., insbesondere für ein sauberes öffentliches Release.
Hinweis zu den Credits: In-Game-Credits wurden zwar abgestimmt, aber zeitlich bis zum 09.12. bewusst nicht mehr ins Add-on geschoben und werden stattdessen für das öffentliche Release nachgeholt.
Rechtliches / Minecraft-Veröffentlichung (aus Issue #97 & #142):
- Pflicht-Disclaimer auf jeder Download-Seite: "NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT."
- Branding: "Minecraft" nur im Sekundärtitel; keine offiziellen Logos, geschützte Fonts oder Creeper-Gesicht in Icons/Bannern (Logo ohne Creeper bereits umgesetzt).
- Assets & Lizenz: Keine Mojang-Originaldateien; alle Assets selbst erstellt oder rechtssicher lizenziert (intro_music.ogg bereits durch frei lizenzierte Datei ersetzt) + MIT-Zustimmung aller Contributors per Commit.
- Hochschul-Marketing ("Constructed promotions"): Reine Semesterarbeit/Prüfung ist erlaubt; offizielles DHSN-Marketing (dhsn.de, Social Media, Tag der offenen Tür) ist ohne schriftliche Mojang-Erlaubnis untersagt. Dafür muss die DHSN (Justiziariat / Öffentlichkeitsarbeit) eine formelle Partnership-/License-Anfrage bei Mojang stellen und die DHSN-Marke freigeben.
-->

---
class: mc-lucas
---

# Weitere Ideen und Fazit

<div class="grid grid-cols-2 gap-6 mt-4">
<div class="mc-card mc-card-dirt">
<div class="mc-card-title">Weitere Ideen</div>

- Registrierung und Veröffentlichung auf gängigen Add-on-Plattformen
- Bereitstellung zum Download auf der eigenen Projekt-Website
- Spielbare Präsentation beim Tag der offenen Tür der DHSN Leipzig

</div>
<div class="mc-card mc-card-green">
<div class="mc-card-title">Fazit</div>

- Zusammenarbeit über alle 6 Teams hinweg lief sehr gut
- Hohe Motivation in der Seminargruppe und sichtbare Fortschritte bis zum lauffähigen Produkt

</div>
</div>

<!--
Sprecher: Lucas
Positiver Abschluss und Ausblick auf die weitere Nutzung von DHSN-Craft über das Modul hinaus.
-->

---
class: mc-title-slide text-center
---

<img src="/dhsn-craft-logo.png" alt="DHSN-Craft Logo" class="w-16 h-16 mx-auto mb-2 object-contain" />

# Vielen Dank!

<div class="grid grid-cols-3 gap-4 max-w-2xl mx-auto mt-2">
  <div class="mc-card mc-card-green py-3 px-4">
    <div class="mc-card-title text-lg mb-1">6 Teams</div>
    <div class="text-xs opacity-80">20 Studierende aus CS24-1</div>
  </div>
  <div class="mc-card mc-card-gold py-3 px-4">
    <div class="mc-card-title text-lg mb-1">6 Wochen</div>
    <div class="text-xs opacity-80">Von der Idee zum Add-on</div>
  </div>
  <div class="mc-card mc-card-dirt py-3 px-4">
    <div class="mc-card-title text-lg mb-1">Open Source</div>
    <div class="text-xs font-mono opacity-80">github.com/cs24-sopr</div>
  </div>
</div>

<div class="flex flex-wrap justify-center gap-3 mt-6">
  <span class="mc-badge mc-badge-green">Fragen &amp; Diskussion</span>
  <span class="mc-badge">Weiter mit Team Inhalt / Story Design -&gt;</span>
</div>

<!--
Sprecher: Lucas
Kurze Verabschiedung, Einladung zu Rückfragen und direkte Überleitung an das nächste Team (Inhalt / Story Design).
-->
