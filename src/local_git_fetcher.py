"""
Local Git Fetcher

提供从本地 Git 仓库获取 commit 历史的功能。
"""

from git import Repo
from datetime import datetime
from typing import List, Dict, Any, Optional
import os


class LocalGitFetcher:
    """本地 Git 仓库 fetcher，使用 GitPython 获取 commit 历史"""

    def __init__(self, repo_path: str):
        """
        初始化本地 Git 仓库 fetcher

        Args:
            repo_path: 本地 Git 仓库路径
        """
        if not os.path.exists(repo_path):
            raise FileNotFoundError(f"仓库路径不存在: {repo_path}")

        self.repo_path = repo_path
        self.repo = Repo(repo_path)

    def get_commits(
        self,
        since: Optional[str] = None,
        until: Optional[str] = None,
        per_page: int = 100
    ) -> List[Dict[str, Any]]:
        """
        获取本地仓库的 commit 历史

        Args:
            since: 开始日期（YYYY-MM-DD 格式）
            until: 结束日期（YYYY-MM-DD 格式）
            per_page: 每页返回的 commit 数量（仅用于分页）

        Returns:
            commit 列表
        """
        commits = []

        # 获取所有 commits
        git_commits = list(self.repo.iter_commits())

        # 过滤时间范围
        for commit in git_commits:
            commit_date = commit.committed_date

            # 转换为 datetime
            dt = datetime.fromtimestamp(commit_date)

            # 检查时间范围
            if since:
                try:
                    since_dt = datetime.strptime(since, '%Y-%m-%d')
                    if dt < since_dt:
                        continue
                except ValueError:
                    pass

            if until:
                try:
                    until_dt = datetime.strptime(until, '%Y-%m-%d')
                    if dt > until_dt:
                        continue
                except ValueError:
                    pass

            # 转换为 GitHub API 格式
            commit_data = self._convert_commit(commit)
            commits.append(commit_data)

            # 分页限制（仅用于限制返回数量）
            if per_page and len(commits) >= per_page:
                break

        return commits

    def _convert_commit(self, commit) -> Dict[str, Any]:
        """
        将 GitPython commit 转换为 GitHub API 格式

        Args:
            commit: GitPython commit 对象

        Returns:
            commit 数据字典
        """
        author = commit.author
        committer = commit.committer

        return {
            'sha': commit.hexsha,
            'commit': {
                'message': commit.message.strip(),
                'author': {
                    'name': author.name,
                    'email': author.email,
                    'date': datetime.fromtimestamp(commit.authored_date).isoformat() + 'Z'
                },
                'committer': {
                    'name': committer.name,
                    'email': committer.email,
                    'date': datetime.fromtimestamp(commit.committed_date).isoformat() + 'Z'
                }
            },
            'html_url': commit.url if hasattr(commit, 'url') else '',
            'stats': {
                'additions': commit.stats.insertions,
                'deletions': commit.stats.deletions,
                'total': commit.stats.total
            },
            'files': [
                {
                    'sha': file.hexsha,
                    'filename': file.filename,
                    'additions': file.added,
                    'deletions': file.deleted,
                    'changes': file.changed
                }
                for file in commit.stats.files.values()
            ]
        }

    def get_commit(self, sha: str) -> Optional[Dict[str, Any]]:
        """
        获取单个 commit 的详细信息

        Args:
            sha: commit SHA

        Returns:
            commit 详细信息，失败返回 None
        """
        try:
            commit = self.repo.commit(sha)
            return self._convert_commit(commit)
        except Exception:
            return None

    def get_commit_stats(self, sha: str) -> Optional[Dict[str, Any]]:
        """
        获取 commit 的统计数据

        Args:
            sha: commit SHA

        Returns:
            统计数据，失败返回 None
        """
        try:
            commit = self.repo.commit(sha)
            return {
                'additions': commit.stats.insertions,
                'deletions': commit.stats.deletions,
                'total': commit.stats.total,
                'files_count': len(commit.stats.files)
            }
        except Exception:
            return None

    def get_branches(self) -> List[str]:
        """
        获取所有分支

        Returns:
            分支名称列表
        """
        return [branch.name for branch in self.repo.heads]

    def get_tags(self) -> List[str]:
        """
        获取所有标签

        Returns:
            标签名称列表
        """
        return [tag.name for tag in self.repo.tags]

    def get_commit_count(self) -> int:
        """
        获取总 commit 数量

        Returns:
            commit 总数
        """
        return sum(1 for _ in self.repo.iter_commits())

    def get_last_commit_date(self) -> Optional[str]:
        """
        获取最后提交日期

        Returns:
            最后提交日期字符串，失败返回 None
        """
        try:
            commit = list(self.repo.iter_commits())[-1]
            return datetime.fromtimestamp(commit.committed_date).isoformat() + 'Z'
        except Exception:
            return None

    def get_first_commit_date(self) -> Optional[str]:
        """
        获取首次提交日期

        Returns:
            首次提交日期字符串，失败返回 None
        """
        try:
            commit = list(self.repo.iter_commits())[0]
            return datetime.fromtimestamp(commit.committed_date).isoformat() + 'Z'
        except Exception:
            return None

    def get_author_info(self) -> Dict[str, Any]:
        """
        获取仓库作者信息

        Returns:
            作者信息字典
        """
        try:
            remote_url = self.repo.remote().url if self.repo.remotes else ''
            return {
                'name': self.repo.bare and 'Bare repository' or 'Repository',
                'email': 'local',
                'url': remote_url
            }
        except Exception:
            return {
                'name': 'Local repository',
                'email': 'local',
                'url': self.repo_path
            }