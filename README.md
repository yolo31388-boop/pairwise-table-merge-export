# pairwise-table-merge-export

## 领域

应用开发

## 主题

表格合并单元格导出

## 说明

合并按区域、表头按层级、数值按类型。

## 目录

- `web/__init__.py`
- `web/mergeexport.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_mergeexport.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
