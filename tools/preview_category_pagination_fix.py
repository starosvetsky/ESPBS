"""Print a unified diff for an OpenCart category controller, without writing it."""
import difflib
import sys
from pathlib import Path

MARKER = "$product_total = $this->model_catalog_product->getTotalProducts($filter_data);"

def patch(source):
    if source.count(MARKER) != 1 or 'energostor-category-page-boundary' in source:
        raise ValueError('Expected exactly one unpatched product total')
    return source.replace(MARKER, MARKER + r"""

			// energostor-category-page-boundary
			if ($page > 1 && $limit > 0 && $page - 1 >= ceil($product_total / $limit)) {
				return new \Opencart\System\Engine\Action('error/not_found');
			}""")

if __name__ == '__main__':
    source = Path(sys.argv[1]).read_text(encoding='utf-8')
    sys.stdout.writelines(difflib.unified_diff(
        source.splitlines(keepends=True), patch(source).splitlines(keepends=True),
        fromfile='category.php', tofile='category.php'))
