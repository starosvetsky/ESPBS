<?php
// Schema names only; never export credentials or customer/order rows.
require '/opt/energostor-next/upload/config.php';
mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$db=new mysqli(DB_HOSTNAME,DB_USERNAME,DB_PASSWORD,DB_DATABASE,(int)DB_PORT);
$out=[];
$sql="SELECT TABLE_NAME,COLUMN_NAME,DATA_TYPE FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND (TABLE_NAME LIKE '".$db->real_escape_string(DB_PREFIX)."product%' OR TABLE_NAME LIKE '%espbs%' OR TABLE_NAME LIKE '%enrich%') ORDER BY TABLE_NAME,ORDINAL_POSITION";
foreach($db->query($sql) as $r)$out[$r['TABLE_NAME']][]=['column'=>$r['COLUMN_NAME'],'type'=>$r['DATA_TYPE']];
$out['_aggregate_image_rows']=(int)$db->query('SELECT COUNT(*) n FROM '.DB_PREFIX.'product_image')->fetch_assoc()['n'];
$out['_code_types']=$db->query('SELECT code,COUNT(*) n FROM '.DB_PREFIX.'product_code GROUP BY code')->fetch_all(MYSQLI_ASSOC);
echo json_encode($out,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE).PHP_EOL;
