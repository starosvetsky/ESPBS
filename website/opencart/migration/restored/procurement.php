<?php
namespace Opencart\Catalog\Controller\Information;

class Procurement extends \Opencart\System\Engine\Controller {
    public function index(): void {
        $this->document->setTitle('Поставка электрооборудования по спецификации в СПб — Энергостор');
        $this->document->setDescription('Комплектация объектов по ведомости и артикулам. Подбор электрооборудования, согласование аналогов и запрос сроков поставки.');
        $this->response->setOutput($this->load->view('information/procurement', [
            'header' => $this->load->controller('common/header'),
            'footer' => $this->load->controller('common/footer'),
        ]));
    }
}
