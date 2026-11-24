<?php
// PROTOTYPE - NOT FOR PRODUCTION
// Highscore-Logik ohne HTTP: Datenbank, Prüfen, Eintragen, Rangliste, Export, Löschen.
// Wird von api.php und index.php genutzt und von test/test.php geprüft.
// Wertung: jedes eingetragene Spiel ist ein eigener Eintrag (eine Person kann mehrfach in der Liste stehen).

/** Öffnet die SQLite-Datei und legt die Tabellen an, falls es sie noch nicht gibt. */
function hs_db(array $cfg): PDO {
    $dir = dirname($cfg['db_file']);
    if (!is_dir($dir)) mkdir($dir, 0700, true);
    $db = new PDO('sqlite:' . $cfg['db_file'], null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
    $db->exec('PRAGMA journal_mode = WAL');
    $db->exec('PRAGMA busy_timeout = 3000');
    $db->exec('CREATE TABLE IF NOT EXISTS entries (
        id INTEGER PRIMARY KEY,       -- steigt mit jedem Eintrag: bei Gleichstand steht der frühere vorn
        game TEXT NOT NULL,
        email TEXT NOT NULL,          -- klein geschrieben; nie öffentlich
        name TEXT NOT NULL,
        score INTEGER NOT NULL,
        goals INTEGER NOT NULL,
        best_streak INTEGER NOT NULL,
        consent_at TEXT NOT NULL,     -- Zeitpunkt der Einwilligung (UTC, ISO 8601)
        created_at TEXT NOT NULL)     -- Zeitpunkt des Eintrags (UTC, ISO 8601)');
    $db->exec('CREATE INDEX IF NOT EXISTS entries_rank ON entries (game, score DESC, id ASC)');
    $db->exec('CREATE INDEX IF NOT EXISTS entries_email ON entries (game, email)');
    $db->exec('CREATE TABLE IF NOT EXISTS hits (ip_hash TEXT NOT NULL, at INTEGER NOT NULL)');
    hs_migrate($db);
    return $db;
}

/** Übernimmt einmalig die Einträge der früheren Tabelle "scores" (bester Wert je E-Mail). */
function hs_migrate(PDO $db): void {
    $old = $db->query("SELECT COUNT(*) FROM sqlite_master WHERE type = 'table' AND name = 'scores'")->fetchColumn();
    if (!$old) return;
    $db->beginTransaction();
    $db->exec('INSERT INTO entries (game, email, name, score, goals, best_streak, consent_at, created_at)
               SELECT game, email, name, score, goals, best_streak, consent_at, best_at FROM scores ORDER BY best_at');
    $db->exec('DROP TABLE scores');
    $db->commit();
}

/** Höchste mögliche Punktzahl für eine Anzahl Tore: jedes Tor perfekt, im Winkel und in einer Serie. */
function hs_max_score(array $cfg, int $goals): int {
    $per = $cfg['points_goal'] + $cfg['points_perfect'] + $cfg['points_corner'];
    return $goals * $per + $cfg['points_streak'] * intdiv($goals * ($goals - 1), 2);
}

/** Name aufräumen: Steuerzeichen raus, Leerraum zusammenfassen, höchstens 40 Zeichen. */
function hs_clean_name(string $s): string {
    $s = preg_replace('/\s+/u', ' ', $s) ?? '';                 // Umbrüche und Tabs werden zu Leerzeichen
    $s = trim(preg_replace('/[\x00-\x1F\x7F]/u', '', $s) ?? '');  // übrige Steuerzeichen fallen weg
    return mb_substr($s, 0, 40);
}

/**
 * Prüft einen Eintrag aus dem Spiel. Gibt [daten, null] oder [null, fehlertext] zurück.
 * Erwartet: name, email, score, goals, bestStreak, consent, game.
 */
function hs_validate(array $cfg, $in): array {
    if (!is_array($in)) return [null, 'Ungültige Anfrage.'];
    if (($in['game'] ?? '') !== $cfg['game_id']) return [null, 'Falsches Spiel.'];
    if (($in['consent'] ?? false) !== true) return [null, 'Einwilligung fehlt.'];
    $name = hs_clean_name((string)($in['name'] ?? ''));
    if ($name === '') return [null, 'Name fehlt.'];
    $email = mb_strtolower(trim((string)($in['email'] ?? '')));
    if (strlen($email) > 120 || !filter_var($email, FILTER_VALIDATE_EMAIL)) return [null, 'E-Mail-Adresse ungültig.'];
    foreach (['score', 'goals', 'bestStreak'] as $k) {
        if (!isset($in[$k]) || !is_int($in[$k]) || $in[$k] < 0) return [null, 'Ungültige Werte.'];
    }
    $goals = $in['goals'];
    if ($goals > $cfg['max_goals'] || $in['bestStreak'] > $goals) return [null, 'Ungültige Werte.'];
    if ($in['score'] > hs_max_score($cfg, $goals)) return [null, 'Ungültige Werte.'];
    return [['name' => $name, 'email' => $email, 'score' => $in['score'], 'goals' => $goals,
             'best_streak' => $in['bestStreak']], null];
}

/** true, wenn dieser Anschluss im Zeitfenster schon zu viele Einträge geschickt hat. Merkt sich den Aufruf. */
function hs_rate_limited(PDO $db, array $cfg, string $ip, int $now): bool {
    $h = hash('sha256', $cfg['game_id'] . '|' . $ip);   // die IP selbst wird nicht gespeichert
    $db->prepare('DELETE FROM hits WHERE at < ?')->execute([$now - $cfg['rate_window_s']]);
    $q = $db->prepare('SELECT COUNT(*) FROM hits WHERE ip_hash = ?'); $q->execute([$h]);
    if ((int)$q->fetchColumn() >= $cfg['rate_max']) return true;
    $db->prepare('INSERT INTO hits (ip_hash, at) VALUES (?, ?)')->execute([$h, $now]);
    return false;
}

/** Platz eines Eintrags: besser ist mehr Punkte, bei Gleichstand der frühere Eintrag. */
function hs_rank(PDO $db, string $game, int $score, int $id): int {
    $q = $db->prepare('SELECT COUNT(*) FROM entries WHERE game = ? AND (score > ? OR (score = ? AND id < ?))');
    $q->execute([$game, $score, $score, $id]);
    return (int)$q->fetchColumn() + 1;
}

/** Die besten n Einträge mit Datum (UTC, ISO 8601), ohne E-Mail-Adressen. */
function hs_top(PDO $db, string $game, int $n, int $offset = 0): array {
    $q = $db->prepare('SELECT name, score, goals, created_at FROM entries WHERE game = ? ORDER BY score DESC, id ASC LIMIT ? OFFSET ?');
    $q->bindValue(1, $game); $q->bindValue(2, $n, PDO::PARAM_INT); $q->bindValue(3, $offset, PDO::PARAM_INT); $q->execute();
    $out = []; $r = $offset;
    foreach ($q->fetchAll(PDO::FETCH_ASSOC) as $row) {
        $out[] = ['rank' => ++$r, 'name' => $row['name'], 'score' => (int)$row['score'], 'goals' => (int)$row['goals'],'date' => $row['created_at']]; // keine E-Mail: öffentlich
    }
    return $out;
}

/** Anzahl verschiedener Personen (E-Mail-Adressen). */
function hs_players(PDO $db, string $game): int {
    $q = $db->prepare('SELECT COUNT(DISTINCT email) FROM entries WHERE game = ?'); $q->execute([$game]);
    return (int)$q->fetchColumn();
}

function hs_count(PDO $db, string $game): int {
    $q = $db->prepare('SELECT COUNT(*) FROM entries WHERE game = ?'); $q->execute([$game]);
    return (int)$q->fetchColumn();
}

/**
 * Trägt ein geprüftes Spiel als eigenen Eintrag ein.
 * Gibt Platz dieses Spiels, Anzahl Einträge, Punkte, persönlichen Bestwert (je E-Mail), ob er verbessert
 * wurde, und die Top-Liste zurück.
 */
function hs_submit(PDO $db, array $cfg, array $e, string $now): array {
    $game = $cfg['game_id'];
    $db->beginTransaction();
    $q = $db->prepare('SELECT MAX(score) FROM entries WHERE game = ? AND email = ?'); $q->execute([$game, $e['email']]);
    $prev = $q->fetchColumn();
    $db->prepare('INSERT INTO entries (game, email, name, score, goals, best_streak, consent_at, created_at)
                  VALUES (?, ?, ?, ?, ?, ?, ?, ?)')
       ->execute([$game, $e['email'], $e['name'], $e['score'], $e['goals'], $e['best_streak'], $now, $now]);
    $id = (int)$db->lastInsertId();
    $db->commit();
    $improved = $prev === null || $prev === false || $e['score'] > (int)$prev;
    return ['ok' => true, 'rank' => hs_rank($db, $game, $e['score'], $id), 'total' => hs_count($db, $game),
            'score' => $e['score'], 'date' => $now,
            'best' => $improved ? $e['score'] : (int)$prev, 'improved' => $improved,
            'top' => hs_top($db, $game, $cfg['top_size'])];
}

/** Alle Einträge mit E-Mail als CSV (für Gewinnspiel/Benachrichtigung). Nur mit Admin-Schlüssel. */
function hs_export_csv(PDO $db, string $game): string {
    $q = $db->prepare('SELECT name, email, score, goals, best_streak, created_at, consent_at
                       FROM entries WHERE game = ? ORDER BY score DESC, id ASC');
    $q->execute([$game]);
    $f = fopen('php://temp', 'r+');
    fputcsv($f, ['Platz', 'Name', 'E-Mail', 'Punkte', 'Tore', 'Beste Serie', 'Eingetragen am (UTC)', 'Einwilligung (UTC)'], ';');
    $r = 0;
    foreach ($q->fetchAll(PDO::FETCH_NUM) as $row) {
        // Formel-Einschleusung in Tabellenprogrammen verhindern
        $row = array_map(fn($v) => is_string($v) && preg_match('/^[=+\-@]/', $v) ? "'" . $v : $v, $row);
        fputcsv($f, array_merge([++$r], $row), ';');
    }
    rewind($f);
    return "\xEF\xBB\xBF" . stream_get_contents($f);   // BOM, damit Excel Umlaute richtig zeigt
}

/** Löscht alle Einträge einer E-Mail-Adresse (Löschanfrage). Gibt die Anzahl gelöschter Einträge zurück. */
function hs_delete(PDO $db, string $game, string $email): int {
    $q = $db->prepare('DELETE FROM entries WHERE game = ? AND email = ?');
    $q->execute([$game, mb_strtolower(trim($email))]);
    return $q->rowCount();
}

/** Prüft den Admin-Schlüssel zeitkonstant; ohne gesetzten Schlüssel ist alles gesperrt. */
function hs_admin_ok(array $cfg, string $token): bool {
    return strlen($cfg['admin_token']) >= 20 && hash_equals($cfg['admin_token'], $token);
}

/** Datum für die Anzeige: ISO-UTC -> "24.11.2026" in der Zeitzone der Seite. */
function hs_date(string $iso, string $tz = 'Europe/Berlin'): string {
    try { return (new DateTime($iso))->setTimezone(new DateTimeZone($tz))->format('d.m.Y'); }
    catch (Throwable $t) { return ''; }
}
