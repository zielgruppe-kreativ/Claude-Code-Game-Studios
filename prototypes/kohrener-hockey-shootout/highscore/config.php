<?php
// PROTOTYPE - NOT FOR PRODUCTION
// Einstellungen der Highscore-Liste. Vor dem Hochladen anpassen: admin_token und allowed_origins.
// Anleitung: LIESMICH.md
// Geheime oder serverspezifische Werte gehören in config.local.php neben dieser Datei:
//   <?php return ['admin_token' => '...'];
// Was dort steht, überschreibt die Werte hier.
$local = is_file(__DIR__ . '/config.local.php') ? require __DIR__ . '/config.local.php' : [];
return array_replace([
    // muss zu CONTENT.highscore.gameId in config.js passen
    'game_id' => 'kohrener-hockey-shootout',

    // SQLite-Datei. Am besten außerhalb des Web-Ordners ablegen, z. B. __DIR__ . '/../../highscore-daten/scores.sqlite'.
    // Der Ordner daten/ hier ist per .htaccess gesperrt, falls es nicht anders geht.
    'db_file' => __DIR__ . '/daten/scores.sqlite',

    // Geheimer Schlüssel für Export (CSV mit E-Mails) und Löschen, mindestens 20 Zeichen.
    // NICHT hier eintragen, sondern in config.local.php (wird nicht ins Repository übernommen, siehe unten).
    // Leer = Export und Löschen sind abgeschaltet.
    'admin_token' => '',

    // Von welchen Seiten das Spiel senden darf (CORS). Leer = nur von derselben Domain wie dieser Ordner.
    // Beispiel: ['https://www.kohrener.de', 'https://spiel.kohrener.de']
    'allowed_origins' => ['https://show7.zielgruppe-kreativ.com'],

    // Liste
    'top_size' => 10,          // so viele Plätze bekommt das Spiel zurück
    'page_size' => 50,         // so viele Plätze zeigt die Bestenliste-Seite

    // Plausibilität: höchstens so viele Punkte sind mit so vielen Toren möglich.
    // Gleiche Werte wie in config.js (pointsGoal, pointsStreak, pointsPerfect, pointsCorner).
    'points_goal' => 100,
    'points_streak' => 25,
    'points_perfect' => 100,
    'points_corner' => 50,
    'max_goals' => 500,

    // Schutz gegen Massen-Einträge: höchstens so viele Einträge je Anschluss in diesem Zeitraum
    'rate_max' => 20,
    'rate_window_s' => 600,

    // Bestenliste-Seite (index.php)
    'page' => [
        'title' => 'Kohrener Hockey-Shootout – Bestenliste',
        'heading' => 'Bestenliste',
        'subtitle' => 'Kohrener Hockey-Shootout',
        'logo' => '../assets/logo.png',     // relativ zu diesem Ordner, leer = kein Logo
        'game_url' => '../index.html',      // Link „Jetzt spielen“, leer = kein Link
        'play_text' => 'Jetzt spielen',
        'empty_text' => 'Noch keine Einträge – sei die oder der Erste!',
        'col_rank' => 'Platz', 'col_name' => 'Name', 'col_score' => 'Punkte', 'col_goals' => 'Tore', 'col_date' => 'Datum',
        'timezone' => 'Europe/Berlin',      // für das angezeigte Datum
        'privacy_url' => '',                // Link „Datenschutz“, leer = kein Link
        'privacy_text' => 'Datenschutz',
        'refresh_s' => 60,                  // Seite lädt sich so oft neu (0 = nie)
        'colors' => ['navy' => '#1d3f8f', 'sky' => '#2fb4e9', 'green' => '#7dc242', 'bg' => '#0b1a3f'],
    ],
], is_array($local) ? $local : []);
