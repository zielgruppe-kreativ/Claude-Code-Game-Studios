<?php
// PROTOTYPE - NOT FOR PRODUCTION
// Tests der Highscore-Logik (lib.php). Aufruf: php highscore/test/test.php
// Jeder Test bekommt eine eigene, leere Datenbank im Temp-Ordner.
require __DIR__ . '/../lib.php';

$fails = 0; $count = 0;
function check(string $name, bool $ok): void {
    global $fails, $count; $count++;
    echo ($ok ? '  ok   ' : '  FAIL ') . $name . "\n";
    if (!$ok) $fails++;
}
function fresh(): array {
    $cfg = require __DIR__ . '/../config.php';
    $cfg['db_file'] = sys_get_temp_dir() . '/hs-test-' . bin2hex(random_bytes(6)) . '.sqlite';
    $cfg['rate_max'] = 3; $cfg['rate_window_s'] = 600; $cfg['admin_token'] = str_repeat('x', 24);
    return [$cfg, hs_db($cfg)];
}
function entry(array $o = []): array {
    return array_merge(['name' => 'Anna', 'email' => 'anna@example.com', 'score' => 350, 'goals' => 2,
        'bestStreak' => 2, 'consent' => true, 'game' => 'kohrener-hockey-shootout'], $o);
}
function valid(array $cfg, array $o = []): array { [$e, $err] = hs_validate($cfg, entry($o)); return $e; }

echo "Prüfen\n";
[$cfg] = fresh();
check('gültiger Eintrag wird angenommen', hs_validate($cfg, entry())[1] === null);
check('ohne Einwilligung abgelehnt', hs_validate($cfg, entry(['consent' => false]))[1] !== null);
check('Einwilligung als Text "true" abgelehnt', hs_validate($cfg, entry(['consent' => 'true']))[1] !== null);
check('falsches Spiel abgelehnt', hs_validate($cfg, entry(['game' => 'anderes']))[1] !== null);
check('leerer Name abgelehnt', hs_validate($cfg, entry(['name' => "  \t "]))[1] !== null);
check('ungültige E-Mail abgelehnt', hs_validate($cfg, entry(['email' => 'anna@']))[1] !== null);
check('Punkte als Text abgelehnt', hs_validate($cfg, entry(['score' => '350']))[1] !== null);
check('negative Punkte abgelehnt', hs_validate($cfg, entry(['score' => -1]))[1] !== null);
check('Serie länger als Tore abgelehnt', hs_validate($cfg, entry(['bestStreak' => 3]))[1] !== null);
// 2 Tore: höchstens 2 * 250 + 25 * 1 = 525
check('Höchstpunktzahl für 2 Tore = 525', hs_max_score($cfg, 2) === 525);
check('525 Punkte mit 2 Toren angenommen', hs_validate($cfg, entry(['score' => 525]))[1] === null);
check('526 Punkte mit 2 Toren abgelehnt', hs_validate($cfg, entry(['score' => 526]))[1] !== null);
check('Punkte ohne Tore abgelehnt', hs_validate($cfg, entry(['score' => 100, 'goals' => 0, 'bestStreak' => 0]))[1] !== null);
check('0 Punkte, 0 Tore angenommen', hs_validate($cfg, entry(['score' => 0, 'goals' => 0, 'bestStreak' => 0]))[1] === null);
$e = valid($cfg, ['name' => "  Max\x07  Muster\nmann  ", 'email' => ' Max@Example.COM ']);
check('Name aufgeräumt', $e['name'] === 'Max Muster mann');
check('E-Mail klein geschrieben', $e['email'] === 'max@example.com');
check('Name auf 40 Zeichen gekürzt', mb_strlen(valid($cfg, ['name' => str_repeat('ü', 60)])['name']) === 40);

echo "Eintragen und Rangliste (jedes Spiel ein Eintrag)\n";
[$cfg, $db] = fresh();
$r = hs_submit($db, $cfg, valid($cfg, ['score' => 300]), '2026-11-24T10:00:00Z');
check('erster Eintrag: Platz 1 von 1, verbessert', $r['rank'] === 1 && $r['total'] === 1 && $r['improved'] && $r['best'] === 300);
$r = hs_submit($db, $cfg, valid($cfg, ['name' => 'Ben', 'email' => 'ben@example.com', 'score' => 500]), '2026-11-24T10:01:00Z');
check('mehr Punkte: Platz 1 von 2', $r['rank'] === 1 && $r['total'] === 2);
$r = hs_submit($db, $cfg, valid($cfg, ['score' => 200]), '2026-11-24T10:02:00Z');
check('weiteres Spiel derselben Person: eigener Eintrag', $r['total'] === 3 && $r['rank'] === 3 && $r['score'] === 200);
check('schlechteres Spiel: Bestwert bleibt 300, nicht verbessert', $r['best'] === 300 && !$r['improved']);
$r = hs_submit($db, $cfg, valid($cfg, ['email' => 'ANNA@example.com', 'score' => 525]), '2026-11-24T10:03:00Z');
check('gleiche E-Mail anders geschrieben zählt zum selben Bestwert', $r['improved'] && $r['best'] === 525 && $r['rank'] === 1);
check('dieselbe Person kann mehrfach in der Top-Liste stehen', count(array_filter($r['top'], fn($t) => $t['name'] === 'Anna')) === 3);
check('Top-Liste ohne E-Mail', !array_key_exists('email', $r['top'][0]));
check('Top-Liste mit Datum', $r['top'][0]['date'] === '2026-11-24T10:03:00Z');
$r = hs_submit($db, $cfg, valid($cfg, ['name' => 'Cem', 'email' => 'cem@example.com', 'score' => 500]), '2026-11-24T10:04:00Z');
check('Gleichstand: der frühere Eintrag steht vorn (Ben vor Cem)', $r['rank'] === 3 && $r['top'][1]['name'] === 'Ben');
check('Teilnehmende zählen Personen, nicht Spiele', hs_players($db, $cfg['game_id']) === 3 && hs_count($db, $cfg['game_id']) === 5);
check('Datum für die Anzeige in deutscher Zeit', hs_date('2026-11-24T23:30:00Z') === '25.11.2026');
check('ungültiges Datum ergibt leeren Text', hs_date('kein datum') === '');

echo "Übernahme alter Einträge\n";
[$cfg, $db] = fresh();
$db->exec("CREATE TABLE scores (game TEXT, email TEXT, name TEXT, score INTEGER, goals INTEGER, best_streak INTEGER,
           plays INTEGER, consent_at TEXT, best_at TEXT, created_at TEXT, updated_at TEXT)");
$db->exec("INSERT INTO scores VALUES ('kohrener-hockey-shootout', 'alt@example.com', 'Alt', 400, 2, 2, 3,
           '2026-11-20T09:00:00Z', '2026-11-20T09:00:00Z', '2026-11-19T09:00:00Z', '2026-11-20T09:00:00Z')");
$db = hs_db($cfg);
$top = hs_top($db, $cfg['game_id'], 10);
check('alter Bestwert ist als Eintrag mit seinem Datum da', count($top) === 1 && $top[0]['name'] === 'Alt' && $top[0]['date'] === '2026-11-20T09:00:00Z');
check('alte Tabelle ist entfernt', !$db->query("SELECT COUNT(*) FROM sqlite_master WHERE name = 'scores'")->fetchColumn());
$db = hs_db($cfg);
check('zweites Öffnen übernimmt nichts doppelt', hs_count($db, $cfg['game_id']) === 1);

echo "Schutz\n";
[$cfg, $db] = fresh();
$t = 1000;
check('1. bis 3. Eintrag erlaubt', !hs_rate_limited($db, $cfg, '1.2.3.4', $t) && !hs_rate_limited($db, $cfg, '1.2.3.4', $t) && !hs_rate_limited($db, $cfg, '1.2.3.4', $t));
check('4. Eintrag im Zeitfenster gesperrt', hs_rate_limited($db, $cfg, '1.2.3.4', $t + 1));
check('anderer Anschluss nicht betroffen', !hs_rate_limited($db, $cfg, '5.6.7.8', $t + 1));
check('nach dem Zeitfenster wieder erlaubt', !hs_rate_limited($db, $cfg, '1.2.3.4', $t + 601));
check('IP wird nicht im Klartext gespeichert', (int)$db->query("SELECT COUNT(*) FROM hits WHERE ip_hash LIKE '%1.2.3.4%'")->fetchColumn() === 0);
check('ohne Admin-Schlüssel kein Zugriff', !hs_admin_ok(['admin_token' => ''], ''));
check('kurzer Admin-Schlüssel gilt nicht', !hs_admin_ok(['admin_token' => 'kurz'], 'kurz'));
check('richtiger Admin-Schlüssel', hs_admin_ok($cfg, str_repeat('x', 24)));
check('falscher Admin-Schlüssel', !hs_admin_ok($cfg, str_repeat('y', 24)));

echo "Export und Löschen\n";
[$cfg, $db] = fresh();
hs_submit($db, $cfg, valid($cfg, ['name' => '=HYPERLINK("x")', 'score' => 100, 'goals' => 1, 'bestStreak' => 1]), '2026-11-24T10:00:00Z');
hs_submit($db, $cfg, valid($cfg, ['name' => 'Ben', 'email' => 'ben@example.com', 'score' => 250, 'goals' => 1, 'bestStreak' => 1]), '2026-11-24T10:01:00Z');
$csv = hs_export_csv($db, $cfg['game_id']);
check('CSV enthält E-Mails und Kopfzeile', strpos($csv, 'ben@example.com') !== false && strpos($csv, 'Platz;Name;E-Mail') !== false);
check('CSV entschärft Formeln', strpos($csv, "'=HYPERLINK") !== false);
hs_submit($db, $cfg, valid($cfg, ['name' => 'Ben', 'email' => 'ben@example.com', 'score' => 100, 'goals' => 1, 'bestStreak' => 1]), '2026-11-24T10:02:00Z');
check('CSV hat eine Zeile je Spiel', substr_count(hs_export_csv($db, $cfg['game_id']), "\n") === 4);
check('Löschen per E-Mail entfernt alle Spiele der Person', hs_delete($db, $cfg['game_id'], ' BEN@example.com ') === 2 && hs_count($db, $cfg['game_id']) === 1);

echo "\n" . ($count - $fails) . " von $count Tests bestanden\n";
exit($fails ? 1 : 0);
