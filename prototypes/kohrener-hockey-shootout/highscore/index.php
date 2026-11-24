<?php
// PROTOTYPE - NOT FOR PRODUCTION
// Öffentliche Bestenliste. Einbetten per <iframe src=".../highscore/?eingebettet=1">.
require __DIR__ . '/lib.php';
$cfg = require __DIR__ . '/config.php';
$p = $cfg['page']; $c = $p['colors'];
$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
$embed = isset($_GET['eingebettet']);
try {
    $db = hs_db($cfg);
    $rows = hs_top($db, $cfg['game_id'], $cfg['page_size']);
    $total = hs_players($db, $cfg['game_id']);
    $error = false;
} catch (Throwable $t) {
    error_log('highscore page: ' . $t->getMessage());
    $rows = []; $total = 0; $error = true;
}
header('Content-Type: text/html; charset=utf-8');
header('X-Content-Type-Options: nosniff');
?><!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="<?= $h($c['bg']) ?>">
<?php if ($p['refresh_s'] > 0): ?><meta http-equiv="refresh" content="<?= (int)$p['refresh_s'] ?>"><?php endif; ?>
<title><?= $h($p['title']) ?></title>
<style>
  :root { --navy: <?= $h($c['navy']) ?>; --sky: <?= $h($c['sky']) ?>; --green: <?= $h($c['green']) ?>; --bg: <?= $h($c['bg']) ?>; }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: 'Trebuchet MS', 'Segoe UI', Arial, sans-serif; color: #fff; font-variant-numeric: tabular-nums;
    background: <?= $embed ? 'transparent' : 'radial-gradient(ellipse at top, #2c4f92 0%, var(--bg) 70%)' ?>; min-height: 100vh; }
  main { max-width: 640px; margin: 0 auto; padding: <?= $embed ? '8px' : '28px 16px 40px' ?>; }
  header { text-align: center; margin-bottom: 20px; }
  .logo { background: #fff; border-radius: 14px; padding: 10px 18px; display: inline-block; margin-bottom: 14px; }
  .logo img { display: block; height: 64px; width: auto; }
  h1 { margin: 0; font-size: 34px; letter-spacing: 0.5px; }
  .sub { color: #bfe9ff; margin-top: 4px; font-size: 17px; }
  .card { background: rgba(255,255,255,0.97); color: var(--navy); border-radius: 16px; overflow: hidden;
    box-shadow: 0 14px 40px rgba(0,0,0,0.4); border-top: 6px solid var(--sky); }
  table { width: 100%; border-collapse: collapse; }
  th, td { padding: 11px 14px; text-align: left; }
  th { font-size: 13px; text-transform: uppercase; letter-spacing: 0.6px; color: #5a6f99; border-bottom: 2px solid #e4ecf8; }
  td { border-bottom: 1px solid #edf2fa; font-size: 17px; }
  tr:last-child td { border-bottom: 0; }
  td.num, th.num { text-align: right; }
  td.rank { width: 64px; font-weight: bold; }
  td.name { font-weight: bold; overflow-wrap: anywhere; }
  td.score { font-weight: bold; font-size: 19px; }
  td.date { color: #5a6f99; font-size: 14px; white-space: nowrap; }
  .medal { display: inline-grid; place-items: center; width: 30px; height: 30px; border-radius: 50%; color: #fff; font-size: 15px; }
  .m1 { background: #e0a800; } .m2 { background: #9aa7bd; } .m3 { background: #c07a3a; }
  .empty { padding: 28px; text-align: center; color: #5a6f99; }
  .foot { display: flex; gap: 12px; justify-content: center; align-items: center; flex-wrap: wrap; margin-top: 18px; font-size: 14px; color: #bfe9ff; }
  .play { background: #d7262e; color: #fff; text-decoration: none; font-weight: bold; padding: 11px 22px; border-radius: 10px; border: 2px solid #fff; font-size: 17px; }
  .foot a.plain { color: #bfe9ff; }
  @media (max-width: 420px) { th, td { padding: 9px 8px; } td { font-size: 15px; } h1 { font-size: 28px; } td.goals, th.goals { display: none; } td.date { font-size: 12px; } }
</style>
</head>
<body>
<main>
<?php if (!$embed): ?>
  <header>
    <?php if ($p['logo']): ?><div class="logo"><img src="<?= $h($p['logo']) ?>" alt=""></div><?php endif; ?>
    <h1><?= $h($p['heading']) ?></h1>
    <div class="sub"><?= $h($p['subtitle']) ?></div>
  </header>
<?php endif; ?>
  <div class="card">
  <?php if ($error): ?>
    <div class="empty">Die Bestenliste ist gerade nicht erreichbar.</div>
  <?php elseif (!$rows): ?>
    <div class="empty"><?= $h($p['empty_text']) ?></div>
  <?php else: ?>
    <table>
      <thead><tr><th><?= $h($p['col_rank']) ?></th><th><?= $h($p['col_name']) ?></th>
        <th class="date"><?= $h($p['col_date']) ?></th><th class="num goals"><?= $h($p['col_goals']) ?></th><th class="num"><?= $h($p['col_score']) ?></th></tr></thead>
      <tbody>
      <?php foreach ($rows as $r): ?>
        <tr>
          <td class="rank"><?= $r['rank'] <= 3 ? '<span class="medal m' . $r['rank'] . '">' . $r['rank'] . '</span>' : $r['rank'] . '.' ?></td>
          <td class="name"><?= $h($r['name']) ?></td>
          <td class="date"><?= $h(hs_date($r['date'], $p['timezone'] ?? 'Europe/Berlin')) ?></td>
          <td class="num goals"><?= (int)$r['goals'] ?></td>
          <td class="num score"><?= number_format($r['score'], 0, ',', '.') ?></td>
        </tr>
      <?php endforeach; ?>
      </tbody>
    </table>
  <?php endif; ?>
  </div>
  <div class="foot">
    <?php if ($p['game_url'] && !$embed): ?><a class="play" href="<?= $h($p['game_url']) ?>"><?= $h($p['play_text']) ?></a><?php endif; ?>
    <span><?= number_format($total, 0, ',', '.') ?> Teilnehmende</span>
    <?php if ($p['privacy_url']): ?><a class="plain" href="<?= $h($p['privacy_url']) ?>" target="_blank" rel="noopener"><?= $h($p['privacy_text']) ?></a><?php endif; ?>
  </div>
</main>
</body>
</html>
