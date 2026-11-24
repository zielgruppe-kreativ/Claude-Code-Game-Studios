<?php
// PROTOTYPE - NOT FOR PRODUCTION
// Schnittstelle der Highscore-Liste.
//   POST api.php                              Eintrag aus dem Spiel (JSON) -> Platz + Top-Liste
//   GET  api.php                              Top-Liste (ohne E-Mails)
//   GET  api.php?aktion=export&token=...      alle Einträge mit E-Mail als CSV
//   POST api.php?aktion=loeschen&token=...    Body {"email": "..."}: Eintrag einer Person löschen
require __DIR__ . '/lib.php';
$cfg = require __DIR__ . '/config.php';

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

// CORS: nur die eingetragenen Seiten (gleiche Domain braucht keinen Eintrag)
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '' && in_array($origin, $cfg['allowed_origins'], true)) {
    header('Access-Control-Allow-Origin: ' . $origin);
    header('Vary: Origin');
    header('Access-Control-Allow-Methods: GET, POST');
    header('Access-Control-Allow-Headers: Content-Type');
}
if (($_SERVER['REQUEST_METHOD'] ?? '') === 'OPTIONS') { http_response_code(204); exit; }

function antwort(int $code, array $body): void { http_response_code($code); echo json_encode($body, JSON_UNESCAPED_UNICODE); exit; }

try {
    $db = hs_db($cfg);
    $aktion = $_GET['aktion'] ?? '';
    $method = $_SERVER['REQUEST_METHOD'] ?? 'GET';

    if ($aktion === 'export') {
        if (!hs_admin_ok($cfg, (string)($_GET['token'] ?? ''))) antwort(403, ['ok' => false, 'error' => 'Kein Zugriff.']);
        header('Content-Type: text/csv; charset=utf-8');
        header('Content-Disposition: attachment; filename="highscore-' . date('Y-m-d') . '.csv"');
        echo hs_export_csv($db, $cfg['game_id']);
        exit;
    }
    if ($aktion === 'loeschen') {
        if ($method !== 'POST' || !hs_admin_ok($cfg, (string)($_GET['token'] ?? ''))) antwort(403, ['ok' => false, 'error' => 'Kein Zugriff.']);
        $in = json_decode(file_get_contents('php://input'), true);
        $n = hs_delete($db, $cfg['game_id'], (string)($in['email'] ?? ''));
        antwort(200, ['ok' => true, 'deleted' => $n]);
    }
    if ($method === 'GET') {
        antwort(200, ['ok' => true, 'total' => hs_count($db, $cfg['game_id']), 'top' => hs_top($db, $cfg['game_id'], $cfg['top_size'])]);
    }
    if ($method !== 'POST') antwort(405, ['ok' => false, 'error' => 'Nicht erlaubt.']);

    $raw = file_get_contents('php://input');
    if (strlen($raw) > 4096) antwort(413, ['ok' => false, 'error' => 'Zu groß.']);
    [$e, $err] = hs_validate($cfg, json_decode($raw, true));
    if ($err) antwort(422, ['ok' => false, 'error' => $err]);
    if (hs_rate_limited($db, $cfg, $_SERVER['REMOTE_ADDR'] ?? '', time())) antwort(429, ['ok' => false, 'error' => 'Zu viele Einträge – bitte später nochmal.']);
    antwort(200, hs_submit($db, $cfg, $e, gmdate('Y-m-d\TH:i:s\Z')));
} catch (Throwable $t) {
    error_log('highscore: ' . $t->getMessage());
    antwort(500, ['ok' => false, 'error' => 'Serverfehler.']);
}
