"""
Cache Manager

提供缓存功能，避免重复请求和分析。
"""

import json
import os
import hashlib
import pickle
from typing import Any, Optional
from datetime import datetime, timedelta


class CacheManager:
    """缓存管理器，提供文件缓存功能"""

    def __init__(self, cache_dir: str = '.cache'):
        """
        初始化缓存管理器

        Args:
            cache_dir: 缓存目录
        """
        self.cache_dir = cache_dir
        self._ensure_cache_dir()

    def _ensure_cache_dir(self):
        """确保缓存目录存在"""
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)

    def _get_cache_key(self, data: Any, prefix: str = '') -> str:
        """
        生成缓存键

        Args:
            data: 要缓存的数据
            prefix: 键前缀

        Returns:
            缓存键
        """
        if isinstance(data, str):
            data_str = data
        else:
            data_str = json.dumps(data, sort_keys=True)

        key = hashlib.md5(data_str.encode()).hexdigest()
        return f"{prefix}_{key}" if prefix else key

    def get(self, key: str) -> Optional[Any]:
        """
        从缓存获取数据

        Args:
            key: 缓存键

        Returns:
            缓存的数据，不存在返回 None
        """
        cache_file = os.path.join(self.cache_dir, f"{key}.cache")

        if not os.path.exists(cache_file):
            return None

        try:
            with open(cache_file, 'rb') as f:
                cached_data = pickle.load(f)

            # 检查缓存是否过期
            if self._is_expired(cached_data):
                os.remove(cache_file)
                return None

            return cached_data

        except Exception as e:
            print(f"读取缓存失败: {e}")
            return None

    def set(self, key: str, data: Any, ttl: Optional[int] = None):
        """
        保存数据到缓存

        Args:
            key: 缓存键
            data: 要缓存的数据
            ttl: 过期时间（秒），None 表示永不过期
        """
        cache_file = os.path.join(self.cache_dir, f"{key}.cache")

        try:
            cached_data = {
                'data': data,
                'timestamp': datetime.now().isoformat(),
                'ttl': ttl
            }

            with open(cache_file, 'wb') as f:
                pickle.dump(cached_data, f)

        except Exception as e:
            print(f"写入缓存失败: {e}")

    def _is_expired(self, cached_data: dict) -> bool:
        """
        检查缓存是否过期

        Args:
            cached_data: 缓存数据

        Returns:
            是否过期
        """
        if not cached_data or 'timestamp' not in cached_data:
            return True

        timestamp = datetime.fromisoformat(cached_data['timestamp'])
        ttl = cached_data.get('ttl')

        if ttl is None:
            return False

        # 检查是否超过 TTL
        if datetime.now() - timestamp > timedelta(seconds=ttl):
            return True

        return False

    def clear(self, pattern: Optional[str] = None):
        """
        清除缓存

        Args:
            pattern: 清除模式（None 表示清除所有）
        """
        if not os.path.exists(self.cache_dir):
            return

        try:
            for filename in os.listdir(self.cache_dir):
                if pattern and not filename.startswith(pattern):
                    continue

                file_path = os.path.join(self.cache_dir, filename)
                if os.path.isfile(file_path):
                    os.remove(file_path)

            print(f"缓存已清除（模式: {pattern or '全部'}）")

        except Exception as e:
            print(f"清除缓存失败: {e}")

    def clear_all(self):
        """清除所有缓存"""
        self.clear()

    def get_stats(self) -> dict:
        """
        获取缓存统计信息

        Returns:
            统计信息字典
        """
        if not os.path.exists(self.cache_dir):
            return {'total_files': 0, 'total_size': 0}

        try:
            files = os.listdir(self.cache_dir)
            total_size = 0

            for filename in files:
                file_path = os.path.join(self.cache_dir, filename)
                if os.path.isfile(file_path):
                    total_size += os.path.getsize(file_path)

            return {
                'total_files': len(files),
                'total_size': total_size,
                'cache_dir': self.cache_dir
            }

        except Exception as e:
            print(f"获取缓存统计失败: {e}")
            return {'total_files': 0, 'total_size': 0}


class CommitCache(CacheManager):
    """Commit 数据缓存"""

    def __init__(self, cache_dir: str = '.cache'):
        super().__init__(cache_dir)

    def get_commits(self, owner: str, repo: str, since: Optional[str] = None,
                    until: Optional[str] = None) -> Optional[list]:
        """
        获取 commit 缓存

        Args:
            owner: GitHub 用户名
            repo: 仓库名称
            since: 开始日期
            until: 结束日期

        Returns:
            缓存的 commits，不存在返回 None
        """
        key = self._get_cache_key(
            {'owner': owner, 'repo': repo, 'since': since, 'until': until},
            'commits'
        )
        return self.get(key)

    def set_commits(self, owner: str, repo: str, commits: list, ttl: int = 86400):
        """
        保存 commits 到缓存

        Args:
            owner: GitHub 用户名
            repo: 仓库名称
            commits: commits 数据
            ttl: 过期时间（秒）
        """
        key = self._get_cache_key(
            {'owner': owner, 'repo': repo, 'since': None, 'until': None},
            'commits'
        )
        self.set(key, commits, ttl=ttl)


class ModelCache(CacheManager):
    """模型分析结果缓存"""

    def __init__(self, cache_dir: str = '.cache'):
        super().__init__(cache_dir)

    def get_emotion(self, message: str) -> Optional[dict]:
        """
        获取情绪分析缓存

        Args:
            message: commit 消息

        Returns:
            缓存的情绪分析结果，不存在返回 None
        """
        key = self._get_cache_key(message, 'emotion')
        return self.get(key)

    def set_emotion(self, message: str, result: dict, ttl: int = 86400):
        """
        保存情绪分析结果到缓存

        Args:
            message: commit 消息
            result: 情绪分析结果
            ttl: 过期时间（秒）
        """
        key = self._get_cache_key(message, 'emotion')
        self.set(key, result, ttl=ttl)