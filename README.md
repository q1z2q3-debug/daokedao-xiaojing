# 润泽说 道可道之孝经

今文《孝经》十八章通释读本。一章一页，每章十二节：导读、经文、字义句读、今译、章旨、注家、分寸与边界、义理、时代之问、跨典、存疑、双卡与图。

- 站点：https://q1z2q3-debug.github.io/daokedao-xiaojing/
- 底本：今文《孝经》十八章（唐玄宗注、邢昺疏本，参阮元《校勘记》）
- 参校：《古文孝经》孔安国传、朱熹《孝经刊误》、皮锡瑞《孝经郑注疏》

## 体例

一章一页，一页十二节；图以手写 SVG 内嵌，全书零外链、零脚本。详见 `book/体例.md`。

## 目录

| 章 | 章题 | 段 |
|---|---|---|
| XJ001 | 开宗明义 | 总纲 |
| XJ002 | 天子 | 五孝 |
| XJ003 | 诸侯 | 五孝 |
| XJ004 | 卿大夫 | 五孝 |
| XJ005 | 士 | 五孝 |
| XJ006 | 庶人 | 五孝 |
| XJ007 | 三才 | 教化 |
| XJ008 | 孝治 | 教化 |
| XJ009 | 圣治 | 教化 |
| XJ010 | 纪孝行 | 纪行 |
| XJ011 | 五刑 | 纪行 |
| XJ012 | 广要道 | 三广 |
| XJ013 | 广至德 | 三广 |
| XJ014 | 广扬名 | 三广 |
| XJ015 | 谏诤 | 谏争 |
| XJ016 | 感应 | 谏争 |
| XJ017 | 事君 | 事君 |
| XJ018 | 丧亲 | 丧亲 |

## 构建

```bash
python3 scripts/build_site.py   # book/XJ###-*.md → docs/ch/xj###.html（内联 SVG、重写 sitemap）
python3 scripts/build_book.py   # 卷首 book.html 与目录 index.html
```

`book/XJ###-*.md` 是唯一内容源；`docs/` 为产物，不改产物只改源。

## 图

`assets/fig/xj<章次><序号>.svg`，760×540，纸墨五色（墨 `#25211D`、赭 `#994433`、青 `#3C6E71`、黄 `#B98A2E`、朱 `#C0492E`）。

## 版本

版本号见 `VERSION`；改动记于 `CHANGELOG.md`。被否决的稿撤出正式文档，移入 `archive/` 另存并标存疑。

## 安卓安装包

`dist/daokedao-xiaojing-v0.1.5.apk`：零权限 WebView 阅读器，十八章与十八图全部内嵌，字体内置，断网可读。工程在 `dist/apk-xiaojing/`（资产不入库，可重跑）：

```
python3 scripts/build_apk_assets.py && cd dist/apk-xiaojing && ./build_apk.sh
```

图标由 `scripts/make_icon.py` 以纸底、朱框、墨字「孝」生成五档 mipmap 与前景层；`scripts/check_apk_links.py` 解包核断链（须 0）。
