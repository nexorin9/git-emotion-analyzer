"""
Visualizer

生成情绪时间线图表。
"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
from typing import List, Dict, Any, Optional
import os


class Visualizer:
    """可视化工具，生成情绪时间线图表"""

    def __init__(self, style: str = 'seaborn-v0_8-darkgrid'):
        """
        初始化可视化工具

        Args:
            style: matplotlib 样式
        """
        try:
            plt.style.use(style)
        except:
            # 如果样式不存在，使用默认样式
            pass

        self.colors = {
            'anger': '#FF4444',
            'disgust': '#FF8800',
            'fear': '#FFCC00',
            'joy': '#44FF44',
            'neutral': '#888888',
            'sadness': '#4444FF',
            'surprise': '#FF44FF'
        }

    def plot_emotion_timeline(
        self,
        emotion_results: List[Dict[str, Any]],
        output_path: Optional[str] = None,
        figsize: tuple = (12, 6)
    ) -> plt.Figure:
        """
        绘制情绪时间线图表

        Args:
            emotion_results: 情绪分析结果列表
            output_path: 输出图片路径（可选）
            figsize: 图表大小

        Returns:
            matplotlib Figure 对象
        """
        if not emotion_results:
            print("警告: 没有情绪分析结果，无法绘制图表")
            return None

        # 提取时间线数据
        timeline = emotion_results

        # 按日期排序
        timeline.sort(key=lambda x: x['date'])

        # 准备数据
        dates = [datetime.strptime(item['date'], '%Y-%m-%d') for item in timeline]
        commits = [item['commits'] for item in timeline]
        emotions = [item['dominant_emotion'] for item in timeline]

        # 创建图表
        fig, ax1 = plt.subplots(figsize=figsize)

        # 绘制提交数量（柱状图）
        color = '#4C72B0'
        ax1.set_xlabel('Date')
        ax1.set_ylabel('Commits', color=color)
        ax1.bar(dates, commits, color=color, alpha=0.6, label='Commits')

        ax1.tick_params(axis='y', labelcolor=color)

        # 创建第二个 y 轴用于情绪
        ax2 = ax1.twinx()
        ax2.set_ylabel('Dominant Emotion', color='darkred')

        # 为每个情绪分配颜色
        emotion_colors = [self.colors.get(em, '#888888') for em in emotions]

        # 绘制情绪（散点图）
        ax2.scatter(dates, range(len(dates)), c=emotion_colors, alpha=0.7, s=100, label='Emotion')

        # 设置 x 轴日期格式
        ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        ax1.xaxis.set_major_locator(mdates.AutoDateLocator())

        # 旋转日期标签
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha='right')

        # 标题
        title = 'Commit Emotion Timeline'
        if len(timeline) > 0:
            start_date = timeline[0]['date']
            end_date = timeline[-1]['date']
            title += f'\n({start_date} to {end_date})'

        plt.title(title, pad=20)

        # 合并图例
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()
        ax2.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

        # 调整布局
        plt.tight_layout()

        # 保存或显示
        if output_path:
            # 确保输出目录存在
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir)

            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"图表已保存到: {output_path}")

        return fig

    def plot_emotion_distribution(
        self,
        emotion_results: List[Dict[str, Any]],
        output_path: Optional[str] = None,
        figsize: tuple = (10, 6)
    ) -> plt.Figure:
        """
        绘制情绪分布饼图

        Args:
            emotion_results: 情绪分析结果列表
            output_path: 输出图片路径（可选）
            figsize: 图表大小

        Returns:
            matplotlib Figure 对象
        """
        if not emotion_results:
            print("警告: 没有情绪分析结果，无法绘制图表")
            return None

        # 统计情绪分布
        emotion_counts = {}
        for result in emotion_results:
            emotion = result.get('emotion', 'unknown')
            emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1

        # 创建图表
        fig, ax = plt.subplots(figsize=figsize)

        # 准备数据
        labels = list(emotion_counts.keys())
        sizes = list(emotion_counts.values())
        colors = [self.colors.get(em, '#888888') for em in labels]

        # 绘制饼图
        wedges, texts, autotexts = ax.pie(
            sizes,
            labels=labels,
            colors=colors,
            autopct='%1.1f%%',
            startangle=90,
            textprops={'fontsize': 10}
        )

        # 设置标签大小
        for text in texts:
            text.set_fontsize(11)
        for autotext in autotexts:
            autotext.set_fontsize(10)
            autotext.set_color('white')

        # 添加标题
        ax.set_title('Emotion Distribution', pad=20)

        # 确保输出目录存在
        if output_path:
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir)

            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"图表已保存到: {output_path}")

        return fig

    def plot_emotion_timeline_with_scores(
        self,
        emotion_results: List[Dict[str, Any]],
        output_path: Optional[str] = None,
        figsize: tuple = (14, 8)
    ) -> plt.Figure:
        """
        绘制情绪时间线图表（包含所有情绪分数）

        Args:
            emotion_results: 情绪分析结果列表
            output_path: 输出图片路径（可选）
            figsize: 图表大小

        Returns:
            matplotlib Figure 对象
        """
        if not emotion_results:
            print("警告: 没有情绪分析结果，无法绘制图表")
            return None

        # 按日期排序
        timeline = sorted(emotion_results, key=lambda x: x['date'])

        # 准备数据
        dates = [datetime.strptime(item['date'], '%Y-%m-%d') for item in timeline]

        # 创建图表
        fig, ax = plt.subplots(figsize=figsize)

        # 为每个情绪绘制折线图
        emotions = ['anger', 'disgust', 'fear', 'joy', 'neutral', 'sadness', 'surprise']

        for emotion in emotions:
            scores = []
            for item in timeline:
                dist = item.get('emotion_distribution', {})
                scores.append(dist.get(emotion, 0.0))

            ax.plot(dates, scores, marker='o', label=emotion, linewidth=2, markersize=4)

        # 设置图表属性
        ax.set_xlabel('Date')
        ax.set_ylabel('Emotion Score')
        ax.set_title('Emotion Timeline with Scores', pad=20)
        ax.legend(loc='upper left', bbox_to_anchor=(1.02, 1))

        # 设置 x 轴日期格式
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        ax.xaxis.set_major_locator(mdates.AutoDateLocator())

        # 旋转日期标签
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')

        # 添加网格
        ax.grid(True, alpha=0.3)

        # 调整布局
        plt.tight_layout()

        # 保存或显示
        if output_path:
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir)

            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"图表已保存到: {output_path}")

        return fig

    def plot_commit_frequency(
        self,
        frequency: Dict[str, int],
        output_path: Optional[str] = None,
        figsize: tuple = (12, 6)
    ) -> plt.Figure:
        """
        绘制提交频率图表

        Args:
            frequency: {日期: 提交次数} 字典
            output_path: 输出图片路径（可选）
            figsize: 图表大小

        Returns:
            matplotlib Figure 对象
        """
        if not frequency:
            print("警告: 没有频率数据，无法绘制图表")
            return None

        # 按日期排序
        sorted_dates = sorted(frequency.items(), key=lambda x: x[0])

        dates = [datetime.strptime(date, '%Y-%m-%d') for date, _ in sorted_dates]
        counts = [count for _, count in sorted_dates]

        # 创建图表
        fig, ax = plt.subplots(figsize=figsize)

        # 绘制折线图
        ax.plot(dates, counts, marker='o', linewidth=2, markersize=4, color='#4C72B0')

        # 设置图表属性
        ax.set_xlabel('Date')
        ax.set_ylabel('Commits')
        ax.set_title('Commit Frequency Over Time', pad=20)

        # 设置 x 轴日期格式
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        ax.xaxis.set_major_locator(mdates.AutoDateLocator())

        # 旋转日期标签
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')

        # 添加网格
        ax.grid(True, alpha=0.3)

        # 调整布局
        plt.tight_layout()

        # 保存或显示
        if output_path:
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir)

            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"图表已保存到: {output_path}")

        return fig

    def generate_all_plots(
        self,
        emotion_results: List[Dict[str, Any]],
        output_dir: str = 'plots'
    ):
        """
        生成所有图表

        Args:
            emotion_results: 情绪分析结果列表
            output_dir: 输出目录
        """
        if not emotion_results:
            print("警告: 没有情绪分析结果，无法生成图表")
            return

        # 确保输出目录存在
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # 生成情绪时间线
        timeline_path = os.path.join(output_dir, 'emotion_timeline.png')
        self.plot_emotion_timeline(emotion_results, timeline_path)

        # 生成情绪分布
        dist_path = os.path.join(output_dir, 'emotion_distribution.png')
        self.plot_emotion_distribution(emotion_results, dist_path)

        # 生成情绪时间线（带分数）
        scores_path = os.path.join(output_dir, 'emotion_timeline_scores.png')
        self.plot_emotion_timeline_with_scores(emotion_results, scores_path)

        print(f"所有图表已生成到目录: {output_dir}")