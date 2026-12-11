"""汉化 cargo 的进度状态标签（status("Compiling", ...) 等）。"""
import pathlib
import re

ZH = {
"Running": "运行", "Removing": "删除", "Fixed": "已修复", "Adding": "添加",
"Migrating": "迁移", "Updating": "更新", "Generated": "已生成", "Fresh": "已是最新",
"Finished": "已完成", "Ignored": "已忽略", "Installing": "安装中", "Installed": "已安装",
"Summary": "汇总", "Creating": "创建", "Executable": "可执行文件", "Downloaded": "已下载",
"Timing": "计时", "Skipping": "跳过", "Owner": "所有者", "Logout": "注销",
"Merging": "合并", "Replacing": "替换", "Replaced": "已替换", "Locking": "锁定",
"Vendoring": "vendor 同步", "Resolving": "解析", "Fixing": "修复", "Blocking": "阻塞等待",
"Opening": "打开", "Downloading": "下载", "Dirty": "有未提交改动", "Documenting": "生成文档",
"Scraping": "抓取", "Checking": "检查", "Compiling": "编译", "Updated": "已更新",
"Packaging": "打包", "Packaged": "已打包", "Archiving": "归档", "Verifying": "校验",
"Uploading": "上传", "Uploaded": "已上传", "Published": "已发布", "Unyank": "取消 yank",
"Yank": "yank", "Unpacking": "解包", "Credential": "凭据", "Login": "登录",
}

pat = re.compile(r'status(?:_with_color)?\(\s*"([A-Za-z][A-Za-z ]{1,24})"')
n = 0
for f in pathlib.Path("src").rglob("*.rs"):
    s = f.read_text(encoding="utf-8")
    def rep(m):
        global n
        word = m.group(1)
        if word in ZH:
            n += 1
            return m.group(0).replace('"' + word + '"', '"' + ZH[word] + '"')
        return m.group(0)
    new = pat.sub(rep, s)
    if new != s:
        f.write_text(new, encoding="utf-8")
print("状态标签替换:", n)
