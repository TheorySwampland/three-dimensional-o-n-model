# 从许多小盒的微弱实倾斜读取归一化预测之和

**条件定理，研究推导待复核。** 沿用[盒壁阵列](self.md)的假设、$F,Q_n,U_n,B_n,a_n,X_n,l_n$。固定 $n,k$，取以 $l_n i$ 为心的 $Q_n$ 平移，$i\in I\subset[0,k)^3\cap\mathbb Z^3$，允许整体再作平移。各自的 $U_n,B_n$ 记作 $U_i,B_i$。$\mathcal G$ 是这些小盒以外的全部真角，也允许在未选索引处一并放置其余小盒，只给所有这些盒以外的真角。每个 $U_i$ 涉及的格点除本盒外都已给定。于是给定 $\mathcal G$ 后各 $U_i$ 条件独立，条件均值分别是 $B_i$。

取实数 $\theta$，$|\theta|\le C k^{-11/8}$。记
$$
            V_i=\operatorname{Var}(U_i\mid\mathcal G),\qquad
                         \sigma_n^2=E V_i .
$$
则 $k\to\infty$ 时
$$
 \boxed{\quad
   \log E\left[e^{\theta\sum_{i\in I}U_i}\mid\mathcal G\right]
        =\theta\sum_{i\in I} B_i+\tfrac12\theta^2 |I|\sigma_n^2+H,
                     \qquad E e^{p|H|}\to1
                   \quad(0<p<\infty).
    \quad}                                                          \tag{1}
$$
常数与 $n\ge2r$ 无关。若 $k^{3/2}|\theta|a_n$ 一致有界，则
$$
 \left\|
 \frac{E[e^{\theta\sum U_i}\mid\mathcal G]}{E e^{\theta\sum U_i}}
               -\frac{e^{\theta\sum B_i}}{E e^{\theta\sum B_i}}
      \right\|_1\to0 .                                               \tag{2}
$$
虽 $k^3\theta^2$ 可增长，左端的两种倾斜在盒外记录上仍有同一极限。只在左边第一项对原始固定范围读数加场。

## 单盒的对数余项

令 $L_i=1+\log E[e^{c U_i^2}\mid\mathcal G]$，其中 $c>0$ 充分小。此量只读格半径 $n+r+1$ 内的真角。无论在全格或在同心、半径 $256 l_n$ 的自由盒中，都有
$$
                         E e^{L_i}\le C .
$$
这是因为内盒的 Gibbs 条件核相同，而[权平方和的亚高斯界](../smoothing/weight.md#结论)在两个原始图中均可使用。条件于 $\mathcal G$ 的 $U_i/\sqrt{L_i}$ 在同一小参数下有一致平方指数矩，直接对 $E[e^{c U_i^2}\mid\mathcal G]$ 取 $1/L_i$ 次幂即可。故 $V_i\le C L_i$，且
$$
   \log E[e^{\theta U_i}\mid\mathcal G]
     =\theta B_i+\tfrac12\theta^2 V_i+H_i,\quad
           |H_i|\le C \min(\theta^2 L_i,|\theta|^3 L_i^{3/2}).        \tag{3}
$$
确实对有统一平方指数矩的实变量，减均值后的对数矩母函数在实轴上由参数平方控制，在 $[-1,1]$ 中三阶导数也有一致上界。前者用小参数展开及大参数配方，后者由指数积分和 Jensen 分母下界。

对任意 $p>0$ 及 $s=k^{1/4}$，
$$
              E\exp\left(p\theta^2\sum_i L_i
                               \mathbf1_{\{L_i>s\}}\right)\to1 .     \tag{4}
$$
将指标按坐标模固定大整数分色，使同色所用自由参考盒充分分离。对每一色把指数乘积分成各自的一加非负余项，展开所有子表。只对出现余项的位置作[多盒删边](../smoothing/sum.md#两个比较)，在自由参考积外每个位置付一次常数。每份余项的期望至多 $C e^{-s/2}$，因为 $p\theta^2$ 即使乘以颜色数仍小于 $1/2$。故和至多 $(1+C e^{-s/2})^{k^3}$，再按颜色 Hölder 即得 (4)。在 $L_i\le s$ 部分，全部 (3) 余项的绝对值和至多 $Ck^3|\theta|^3s^{3/2}=O(k^{-3/4})$。故 (3) 的误差总和满足 (1) 中的要求。

## 条件方差的可加误差

记 $W_i=V_i\mathbf1_{\{L_i\le s\}}-E[V_i\mathbf1_{\{L_i\le s\}}]$。每个 $W_i$ 在全格有一致二阶矩，支撑半径至多 $n+r+1$，由[任意块最大相关](../../continuity/maximal.md#结论)得
$$
            |E W_i W_j|\le C(1+|i-j|)^{-1}.
$$
在指标边长 $k$ 的阵列中行和至多 $C k^2$。故 $W_i/k$ 在全格有一致的权二阶界，并且单项本身有界，因 $s\le k$。由[平方和提升](../smoothing/weight.md#结论)有
$$
          E\exp\left(c'\left|k^{-5/2}\sum_{i\in I} W_i\right|^2\right)
                          \le C .
$$
由于 $\theta^2 k^{5/2}=O(k^{-1/4})$，这个中心化和乘 $\theta^2$ 以全部固定指数矩趋零。$L_i>s$ 的补项用 (4)，其期望项同样由 Jensen 控制。这证明了 (1)。

当 $k^{3/2}|\theta|a_n$ 有界时，由[整张预测的指数矩 (2)](self.md#设置)，$\theta\sum B_i$ 有全部固定指数矩的一致上界。由 (1) 先去掉确定的二次项，剩余两份未归一化密度的一阶差由 Cauchy 趋零。$E e^{\theta\sum B_i}\ge1$，故归一化后仍有 (2)。
