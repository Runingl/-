# 前端同步指南

## 1. 新闻删除功能

### 接口信息
- **接口地址**：`DELETE /api/news/delete`
- **请求头**：`Content-Type: application/json`, `Authorization: Bearer {token}`
- **请求体**：
  ```json
  {
    "newsId": 1
  }
  ```
- **响应**：
  ```json
  {
    "code": 200,
    "message": "删除新闻成功",
    "data": {
      "success": true,
      "message": "新闻删除成功"
    }
  }
  ```

### 前端实现
1. 在新闻列表页面添加删除按钮
2. 点击删除按钮时，弹出确认对话框
3. 确认后发送删除请求
4. 处理响应，显示成功或失败消息
5. 更新新闻列表

### 示例代码
```javascript
// 删除新闻
async function deleteNews(newsId) {
  if (!confirm('确定要删除这条新闻吗？')) {
    return;
  }
  
  const token = localStorage.getItem('token');
  try {
    const response = await fetch('/api/news/delete', {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify({ newsId })
    });
    
    const data = await response.json();
    if (data.code === 200) {
      alert('删除成功');
      // 更新新闻列表
      await loadNewsList();
    } else {
      alert('删除失败: ' + data.message);
    }
  } catch (error) {
    console.error('删除新闻失败:', error);
    alert('删除失败，请稍后重试');
  }
}
```

## 2. 新闻修改功能

### 接口信息
- **接口地址**：`PUT /api/news/update`
- **请求头**：`Content-Type: application/json`, `Authorization: Bearer {token}`
- **请求体**：
  ```json
  {
    "newsId": 1,
    "title": "新标题",
    "description": "新描述",
    "content": "新内容",
    "image": "新图片URL",
    "author": "新作者",
    "categoryId": 1
  }
  ```
- **响应**：
  ```json
  {
    "code": 200,
    "message": "修改新闻成功",
    "data": {
      "id": 1,
      "title": "新标题",
      "categoryId": 1,
      "publishTime": "2026-04-06T17:26:52"
    }
  }
  ```

### 前端实现
1. 在新闻详情页面添加编辑按钮
2. 点击编辑按钮时，显示编辑表单，填充当前新闻信息
3. 提交表单时发送修改请求
4. 处理响应，显示成功或失败消息
5. 更新新闻详情

### 示例代码
```javascript
// 修改新闻
async function updateNews(newsData) {
  const token = localStorage.getItem('token');
  try {
    const response = await fetch('/api/news/update', {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify(newsData)
    });
    
    const data = await response.json();
    if (data.code === 200) {
      alert('修改成功');
      // 更新新闻详情
      await loadNewsDetail(newsData.newsId);
    } else {
      alert('修改失败: ' + data.message);
    }
  } catch (error) {
    console.error('修改新闻失败:', error);
    alert('修改失败，请稍后重试');
  }
}
```

## 3. 新闻查询功能

### 接口信息
- **接口地址**：`GET /api/news/search?keyword=关键词&categoryId=1&page=1&pageSize=10`
- **响应**：
  ```json
  {
    "code": 200,
    "message": "搜索新闻成功",
    "data": {
      "list": [
        {
          "id": 1,
          "title": "新闻标题",
          "description": "新闻描述",
          "image": "图片URL",
          "author": "作者",
          "categoryId": 1,
          "views": 100,
          "publishTime": "2026-04-06T17:26:52"
        }
      ],
      "total": 100,
      "hasMore": true
    }
  }
  ```

### 前端实现
1. 在新闻列表页面添加搜索框和分类选择器
2. 输入关键词或选择分类后，点击搜索按钮
3. 发送搜索请求
4. 处理响应，显示搜索结果
5. 实现分页功能

### 示例代码
```javascript
// 搜索新闻
async function searchNews(keyword, categoryId, page = 1, pageSize = 10) {
  try {
    const params = new URLSearchParams({
      keyword,
      page,
      pageSize
    });
    
    if (categoryId) {
      params.append('categoryId', categoryId);
    }
    
    const response = await fetch(`/api/news/search?${params}`);
    const data = await response.json();
    
    if (data.code === 200) {
      return data.data;
    } else {
      console.error('搜索失败:', data.message);
      return { list: [], total: 0, hasMore: false };
    }
  } catch (error) {
    console.error('搜索新闻失败:', error);
    return { list: [], total: 0, hasMore: false };
  }
}
```

## 4. 角色权限管理

### 接口信息

#### 角色管理
- `GET /api/role/list` - 获取角色列表
- `GET /api/role/detail` - 获取角色详情
- `POST /api/role/create` - 创建角色
- `PUT /api/role/update` - 修改角色
- `DELETE /api/role/delete` - 删除角色

#### 权限管理
- `GET /api/role/permission/list` - 获取权限列表
- `GET /api/role/permission/detail` - 获取权限详情
- `POST /api/role/permission/create` - 创建权限
- `PUT /api/role/permission/update` - 修改权限
- `DELETE /api/role/permission/delete` - 删除权限

#### 角色权限管理
- `POST /api/role/permission/add` - 为角色添加权限
- `POST /api/role/permission/remove` - 为角色移除权限

#### 用户角色管理
- `POST /api/role/user/add` - 为用户添加角色
- `POST /api/role/user/remove` - 为用户移除角色
- `GET /api/role/user/roles` - 获取用户的角色
- `GET /api/role/user/permissions` - 获取用户的权限

### 前端实现
1. 创建角色管理页面，包含角色列表、创建、编辑、删除功能
2. 创建权限管理页面，包含权限列表、创建、编辑、删除功能
3. 创建角色权限关联页面，为角色分配权限
4. 创建用户角色关联页面，为用户分配角色
5. 在需要权限控制的功能中，检查用户是否有相应权限

### 示例代码
```javascript
// 获取用户权限
async function getUserPermissions() {
  const token = localStorage.getItem('token');
  const userId = localStorage.getItem('userId');
  
  try {
    const response = await fetch(`/api/role/user/permissions?user_id=${userId}`, {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    });
    
    const data = await response.json();
    if (data.code === 200) {
      return data.data.permissions;
    } else {
      console.error('获取权限失败:', data.message);
      return [];
    }
  } catch (error) {
    console.error('获取权限失败:', error);
    return [];
  }
}

// 检查用户是否有指定权限
function checkPermission(permissions, permissionCode) {
  return permissions.some(p => p.code === permissionCode);
}

// 使用权限控制
async function initPage() {
  const permissions = await getUserPermissions();
  
  // 检查是否有删除新闻的权限
  if (checkPermission(permissions, 'news:delete')) {
    // 显示删除按钮
    document.getElementById('delete-button').style.display = 'block';
  }
  
  // 检查是否有修改新闻的权限
  if (checkPermission(permissions, 'news:update')) {
    // 显示编辑按钮
    document.getElementById('edit-button').style.display = 'block';
  }
}
```

## 5. 修复乱码问题

### 问题原因
后端响应中中文显示为乱码，这是因为后端在序列化 JSON 时使用了 `ensure_ascii=True`，导致中文被编码为 Unicode 转义序列。

### 解决方案
后端已经修复了这个问题，将 `json.dumps` 中的 `ensure_ascii` 参数设置为 `False`，现在后端响应中的中文可以正确显示。

### 前端验证
前端不需要做任何修改，只需确保在处理后端响应时使用正确的编码方式。

## 6. 测试步骤

1. **测试新闻删除功能**：
   - 登录系统
   - 进入新闻列表页面
   - 点击删除按钮
   - 确认删除
   - 验证新闻是否被删除

2. **测试新闻修改功能**：
   - 登录系统
   - 进入新闻详情页面
   - 点击编辑按钮
   - 修改新闻内容
   - 提交修改
   - 验证新闻是否被修改

3. **测试新闻查询功能**：
   - 进入新闻列表页面
   - 输入关键词
   - 点击搜索按钮
   - 验证搜索结果是否正确

4. **测试角色权限管理**：
   - 登录系统
   - 进入角色管理页面
   - 创建角色
   - 进入权限管理页面
   - 创建权限
   - 为角色分配权限
   - 为用户分配角色
   - 验证用户是否具有相应权限

## 7. 注意事项

1. **权限控制**：在前端实现中，需要根据用户的权限动态显示或隐藏相应的功能按钮，确保用户只能访问其有权限的功能。

2. **错误处理**：在调用 API 时，需要添加适当的错误处理，确保系统在遇到错误时能够优雅地处理，而不是崩溃。

3. **数据验证**：在提交表单前，需要对用户输入进行验证，确保数据的合法性。

4. **用户体验**：在执行操作时，需要添加适当的加载状态和反馈信息，提高用户体验。

5. **安全性**：在传输敏感数据时，需要确保使用 HTTPS 协议，防止数据被窃取。

## 总结

前端需要集成以下功能：
1. 新闻删除功能
2. 新闻修改功能
3. 新闻查询功能
4. 角色权限管理

这些功能的集成将使前端系统更加完整，能够满足更多的业务需求。同时，通过角色权限管理，可以实现更精细的权限控制，提高系统的安全性。
