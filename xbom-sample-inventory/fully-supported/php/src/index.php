<?php
require_once __DIR__ . '/vendor/autoload.php';

use Monolog\Logger;
use Monolog\Handler\StreamHandler;
use GuzzleHttp\Client;
use Symfony\Component\Yaml\Yaml;

$logger = new Logger('xbom-php-sample');
$logger->pushHandler(new StreamHandler('php://stdout', Logger::INFO));
$logger->info('PHP Sample Application initialized');

$client = new Client();
$config = Yaml::parse("app:
  name: xbom-php
  version: 1.0.0");
echo "Loaded config: " . $config['app']['name'] . "\n";
