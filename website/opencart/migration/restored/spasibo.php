<?php
namespace Opencart\Catalog\Controller\Information;

class Spasibo extends \Opencart\System\Engine\Controller {
    public function index(): void {
        $this->document->setTitle('Спасибо за обращение! — Энергостор');
        $this->document->addStyle('/energostor-theme/assets/css/spasibo.css?v=5', 'stylesheet', 'all');
        $this->response->addHeader('X-Robots-Tag: noindex, follow');
        $this->response->setOutput($this->load->view('information/spasibo', [
            'header' => $this->load->controller('common/header'),
            'footer' => $this->load->controller('common/footer'),
        ]));
    }
}
