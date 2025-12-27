# X 敏感内容切换器

一款Chrome浏览器扩展，用于一键切换X(Twitter)中的敏感内容/成人内容设置。

## 功能特性

- 一键开启/关闭X中的敏感内容显示
- 实时显示当前设置状态
- 快速跳转到设置页面
- 简洁美观的深色主题界面

## 安装方法

### 1. 准备图标文件

由于浏览器扩展需要PNG格式的图标，请将 `icons/icon.svg` 转换为以下尺寸的PNG文件：

```
icons/
├── icon16.png   (16x16像素)
├── icon32.png   (32x32像素)
├── icon48.png   (48x48像素)
└── icon128.png  (128x128像素)
```

你可以使用以下工具转换：
- 在线工具: https://cloudconvert.com/svg-to-png
- 或使用任何图像编辑软件

### 2. 加载到Chrome

1. 打开Chrome浏览器
2. 访问 `chrome://extensions/`
3. 开启右上角的"开发者模式"
4. 点击"加载已解压的扩展程序"
5. 选择 `x-sensitive-toggle` 文件夹

## 使用方法

### 方式一：在设置页面使用（推荐）

1. 点击扩展图标打开弹出窗口
2. 点击"打开设置页面"按钮
3. 自动跳转到X的隐私设置页面
4. 再次点击扩展图标，使用"开启"或"关闭"按钮切换设置
5. 页面会自动刷新以应用更改

### 方式二：在任意X页面使用

在浏览X的任何页面时，点击扩展图标即可切换敏感内容设置。

## 技术说明

- **Manifest Version**: 3
- **权限**: storage, tabs
- **支持的网站**: twitter.com, x.com
- **API**: 使用X的内部API `/i/api/1.1/account/settings.json`

## 注意事项

1. 需要登录X账号才能使用
2. 切换设置后页面会自动刷新
3. 某些情况下可能需要手动刷新页面

## 文件结构

```
x-sensitive-toggle/
├── manifest.json      # 扩展配置文件
├── popup.html         # 弹出窗口HTML
├── popup.js           # 弹出窗口逻辑
├── content.js         # 内容脚本（与X页面交互）
├── background.js      # 后台服务
├── icons/             # 图标文件夹
│   └── icon.svg       # SVG图标源文件
└── README.md          # 说明文档
```

## 开发者

此扩展仅用于个人学习和研究目的。
