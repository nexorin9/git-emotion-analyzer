"""
GitHub API Commit Fetcher

提供从 GitHub API 获取 commit 历史的功能。
"""

import requests
from datetime import datetime
from typing import List, Optional, Dict, Any
import time


class GitHubAPI:
    """GitHub API 客户端，封装 requests 库"""

    BASE_URL = "https://api.github.com"
    DEFAULT_PER_PAGE = 100

    def __init__(self, token: Optional[str] = None):
        """
        初始化 GitHub API 客户端

        Args:
            token: GitHub Personal Access Token（可选，提高 API 限制）
        """
        self.token = token
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/vnd.github.v3+json",
        })
        if token:
            self.session.headers.update({
                "Authorization": f"token {token}"
            })

    def get_commits(
        self,
        owner: str,
        repo: str,
        since: Optional[str] = None,
        until: Optional[str] = None,
        per_page: int = DEFAULT_PER_PAGE
    ) -> List[Dict[str, Any]]:
        """
        获取仓库的 commit 历史

        Args:
            owner: GitHub 用户名
            repo: 仓库名称
            since: 开始日期（YYYY-MM-DD 格式）
            until: 结束日期（YYYY-MM-DD 格式）
            per_page: 每页返回的 commit 数量（最大 100）

        Returns:
            commit 列表

        Raises:
            requests.exceptions.RequestException: API 请求失败
        """
        url = f"{self.BASE_URL}/repos/{owner}/{repo}/commits"
        params = {"per_page": per_page}

        if since:
            params["since"] = f"{since}T00:00:00Z"
        if until:
            params["until"] = f"{until}T23:59:59Z"

        commits = []
        page = 1

        while True:
            params["page"] = page
            response = self._request(url, params=params)

            if not response:
                break

            commits.extend(response)
            page += 1

            # 检查是否还有更多数据
            if len(response) < per_page:
                break

            # 避免触发 API 速率限制
            time.sleep(0.1)

        return commits

    def _request(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        max_retries: int = 3
    ) -> Optional[List[Dict[str, Any]]]:
        """
        发送 HTTP 请求，支持重试和错误处理

        Args:
            url: 请求 URL
            params: 请求参数
            max_retries: 最大重试次数

        Returns:
            响应数据（JSON 解析后），失败返回 None
        """
        for attempt in range(max_retries):
            try:
                response = self.session.get(url, params=params, timeout=30)
                response.raise_for_status()

                # 处理 422 Unprocessable Entity（无效参数）
                if response.status_code == 422:
                    return []

                return response.json()

            except requests.exceptions.HTTPError as e:
                status_code = e.response.status_code

                # 处理常见 HTTP 错误
                if status_code == 404:
                    print(f"仓库不存在: {owner}/{repo}")
                    return []
                elif status_code == 422:
                    print(f"请求参数无效")
                    return []
                elif status_code == 429:
                    # 速率限制，等待后重试
                    retry_after = int(e.response.headers.get("Retry-After", 60))
                    print(f"API 速率限制，等待 {retry_after} 秒...")
                    time.sleep(retry_after)
                    continue
                else:
                    print(f"HTTP 错误 {status_code}: {e}")
                    return []

            except requests.exceptions.RequestException as e:
                print(f"请求失败: {e}")
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)
                else:
                    return []

        return []

    def get_commit(self, owner: str, repo: str, sha: str) -> Optional[Dict[str, Any]]:
        """
        获取单个 commit 的详细信息

        Args:
            owner: GitHub 用户名
            repo: 仓库名称
            sha: commit SHA

        Returns:
            commit 详细信息，失败返回 None
        """
        url = f"{self.BASE_URL}/repos/{owner}/{repo}/commits/{sha}"
        response = self._request(url)

        return response

    def get_commit_stats(self, owner: str, repo: str, sha: str) -> Optional[Dict[str, Any]]:
        """
        获取 commit 的统计数据（添加/删除的行数）

        Args:
            owner: GitHub 用户名
            repo: 仓库名称
            sha: commit SHA

        Returns:
            统计数据，失败返回 None
        """
        url = f"{self.BASE_URL}/repos/{owner}/{repo}/commits/{sha}"
        response = self._request(url)

        if response:
            stats = response.get("stats", {})
            files = response.get("files", [])

            return {
                "additions": stats.get("additions", 0),
                "deletions": stats.get("deletions", 0),
                "total": stats.get("total", 0),
                "files_count": len(files)
            }

        return None