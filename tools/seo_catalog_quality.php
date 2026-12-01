<?php
// Read-only aggregate audit. No customer fields or connection secrets emitted.
require '/opt/energostor-next/upload/config.php';
mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$db=new mysqli(DB_HOSTNAME,DB_USERNAME,DB_PASSWORD,DB_DATABASE,(int)DB_PORT);
$db->set_charset('utf8mb4');
$db->query('START TRANSACTION READ ONLY');
$queries=[
 'products'=>'SELECT COUNT(*) n FROM '.DB_PREFIX.'product',
 'enabled_products'=>'SELECT COUNT(*) n FROM '.DB_PREFIX.'product WHERE status=1',
 'without_image'=>"SELECT COUNT(*) n FROM ".DB_PREFIX."product WHERE image IS NULL OR TRIM(image)=''",
 'without_manufacturer'=>'SELECT COUNT(*) n FROM '.DB_PREFIX.'product p LEFT JOIN '.DB_PREFIX.'manufacturer m ON p.manufacturer_id=m.manufacturer_id WHERE m.manufacturer_id IS NULL',
 'without_category'=>'SELECT COUNT(*) n FROM '.DB_PREFIX.'product p WHERE NOT EXISTS(SELECT 1 FROM '.DB_PREFIX.'product_to_category c WHERE c.product_id=p.product_id)',
 'without_attributes'=>'SELECT COUNT(*) n FROM '.DB_PREFIX.'product p WHERE NOT EXISTS(SELECT 1 FROM '.DB_PREFIX.'product_attribute a WHERE a.product_id=p.product_id)',
 'blank_names'=>"SELECT COUNT(DISTINCT product_id) n FROM ".DB_PREFIX."product_description WHERE TRIM(name)=''",
 'blank_descriptions'=>"SELECT COUNT(DISTINCT product_id) n FROM ".DB_PREFIX."product_description WHERE TRIM(description)=''",
 'blank_meta_titles'=>"SELECT COUNT(DISTINCT product_id) n FROM ".DB_PREFIX."product_description WHERE TRIM(meta_title)=''",
 'blank_meta_descriptions'=>"SELECT COUNT(DISTINCT product_id) n FROM ".DB_PREFIX."product_description WHERE TRIM(meta_description)=''",
];
$out=['checked_utc'=>gmdate('c'),'scope'=>'All product rows; description blanks are stored-field checks, not rendered page quality. No automatic changes.','unavailable'=>['duplicate_brand_mpn_groups: no confirmed mpn column; map schema first'],'metrics'=>[]];
foreach($queries as $key=>$sql) $out['metrics'][$key]=(int)$db->query($sql)->fetch_assoc()['n'];
$db->rollback();
echo json_encode($out,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE).PHP_EOL;
