# 后验协方差抽出的两个位置至少携带一份颜色熵

**研究推导，待复核。** 在[平衡场的协方差核](kernel.md)条件下，令 $Y$ 为到 $\sigma$ 的完整报告及该时刻，$P$ 为它的通常概率。记 $m(Y)=\sum_{ij}\nu_\sigma(i,j)$。在报告和两个格点上定义概率律
$$
          Q(dY,i,j)=\frac{P(dY)\nu_\sigma(i,j)}{\mathbb E_P m}.
$$
令 $\mathfrak h(p)=-p\log p-p'\log p'$。则
$$
         \boxed{\qquad
           \liminf I_Q(Y;(i,j))\ge\mathfrak h(p).
                 \qquad}                                             \tag{1}
$$
这里用自然对数。可将互信息换为平均后验点对律相对归一化原图 $\nu_0$ 的相对熵，下界仍然成立。这个试验**在报告后**才按协方差抽两个位置。没有把它们预设为原图中的两个潜在标记，故 (1) 和[最大相关很小](budget.md#全部函数的小时间上界)尚不矛盾。

## 两个边缘

$m=\operatorname{Var}_\sigma H$ 依概率趋一且均值趋一，分别用[同形分割 (2)](kernel.md#结论)和最大相关上界。故 $Q_Y$ 与 $P$ 的全变差趋零。又 $C_{ij}$ 的漂移为 $-\sum_k C_{ik}\lambda_k C_{jk}\le0$，所以 $\mathbb E_P\nu_\sigma\le\nu_0$ 逐项成立，总质量之差趋零。于是 $Q_{ij}$ 与 $\nu_0$ 归一化后的全变差也趋零。

取一座确定的有限立方分格，覆盖 $f$ 所在的大盒。格胞编号 $a,b$，$K_{ab}$ 为 $K_f$ 在胞对上的积分。历史已知时以 $S,S^c$ 给每点染两色，记标签 $z\in\{1,0\}$，$\pi_1=p',\pi_0=p$。由同形分割，在给定 $Y$ 的 $Q$ 后验下，格胞对和两色的概率表与下表之差依概率趋零，
$$
          (a,b,z,z')\longmapsto
                     K_{ab}\pi_z\mathbf1_{\{z=z'\}} .               \tag{2}
$$
把格点按所在胞分组，$r_{az}$ 为第 $a$ 胞中该色所占的点数比例。这里计入整个胞的格点，$I$ 外可任意染色。另一方面，在乘积律 $Q_Y\otimes Q_{ij}$ 下，给定 $Y$ 后的对应概率表，与
$$
          (a,b,z,z')\longmapsto K_{ab}r_{az}r_{bz'}                 \tag{3}
$$
的 $\ell^1$ 距离至多 $o(1)+\Delta$，其中 $\Delta$ 是将 $K_f$ 在每对胞上换成常数平均值的 $L^1$ 误差。确实对固定分格用[原图矩形界 (1)](kernel.md#结论)，允许任意选定的两色集合。格胞边缘舍入误差趋零。再在积分里作常数替换即可，$\Delta$ 随分格变细趋零。这里没有要求每个胞内的颜色比例本身收敛。

## 一份有界试验

固定 $\delta,\eta>0$，用正测试
$$
          L(Y,i,j)=\eta+
          \frac{\mathbf1_{\{z=z'\}}\pi_z}
                        {(r_{az}+\delta)(r_{bz}+\delta)} .
$$
在 (3) 下期望至多 $1+\eta$。在 (2) 下对数期望至少为
$\mathfrak h(p)-2\log(1+2\delta)$，因为每个胞上
$$
        \sum_z\pi_z\log(r_{az}+\delta)
                       \le\sum_z\pi_z\log\pi_z+\log(1+2\delta) .
$$
$L$ 和 $\log L$ 均有界，因此把两张表换回真实条件概率，再用相对熵变分下界，
$$
 \begin{aligned}
   \liminf I_Q(Y;(i,j))
     &\ge\liminf\left(\mathbb E_Q\log L
                     -\log\mathbb E_{Q_Y\otimes Q_{ij}} L\right)\\
     &\ge\mathfrak h(p)-2\log(1+2\delta)
                         -\log(1+\eta+(\eta+\delta^{-2})\Delta).
 \end{aligned}
$$
先细分，再送 $\delta,\eta\downarrow0$ 得 (1)。若把乘积律中的 $Q_{ij}$ 换成固定的归一化原图点对律，论证完全相同。

## 一个方差版本

仍固定分格，取 $y_i=\mathbf1_{\{i\in S\}}-r_{a1}$。在每个格胞内系数之和为零。用 (3) 的同一近似，按原图计算的 $\operatorname{Var}H_y\le\Delta+o(1)$，误差对历史一致。按后验计算则由 (2) 有
$$
       \operatorname{Var}_\sigma H_y
          =pp'+\sum_{a,b}K_{ab}(p'-r_{a1})(p'-r_{b1})
                      +o_{\Pr}(1)\ge pp'+o_{\Pr}(1) .
$$
末步用 $K_f$ 正半定。因此取分格充分慢地加细，可在先验方差趋零的方向上得到至少 $pp'$ 的后验方差。这是[零场现象](mode.md#先验方差趋零的方向)在平衡纵场下的显式版本。
