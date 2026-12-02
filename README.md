# pairwise-tab-shortcut-focus

## 领域

应用开发

## 主题

标签快捷键与焦点归属

## 说明

焦点按标签作用域、快捷键按全局优先、关闭按相邻接管。

## 目录

- `desktop/__init__.py`
- `desktop/tabfocus.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_tabfocus.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
