# 只放大一轴后，最大符号块上的另一轴恢复全磁场

**研究推导，待复核。** 在[磁极点构造](../arrival/polemode.md#固定增边参数)中只放大 $X$ 轴。取另一根固定实轴 $Y$，它的磁窗仍有原来的高斯极限。以下证明，$Y$ 的全部普通磁窗可由 $X$ 轴的最大符号块上的 $Y$ 恢复。可在 $Y$ 的每个符号块上同时比较两份测度，误差按块的平方和计。这还给出[可逆链](instant.md#位置与异色交量)上带真实 $Y$ 符号的时间读数，不必再给 $Y$ 轴增边。

## 一轴加权

取三维最近邻、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$，假设 W，使用[纯张量联合极限](../frequency/residual.md#等式)的可积牛顿纪录。各颜色 $s^a_i$ 是单位自旋的原坐标，磁窗记为
$$
        B_a(g)=\frac{\sqrt2}{R^3\sqrt{g_R}}\sum_i g(i/R)s_i^a .
$$
取非负光滑紧支 $p$，$G(p,p)=1,\ u=G*p$。在有限偶周期图上取 $l_i$ 为 $B_X(p)$ 的权再除以其标准差。令 $0<\delta<1$，新测度为
$$
        \frac{\exp\big(\frac{1-\delta}2(\sum_i l_i s_i^X)^2\big)}
                 {\mathbb E\exp\big(\frac{1-\delta}2
                                       (\sum_i l_i s_i^X)^2\big)}
$$
乘原测度。此时对角项不再是常数，但给定各轴绝对值后不依赖任何符号。$X$ 的条件符号图用耦合
$(J_{ij}+(1-\delta)l_i l_j)|s_i^X s_j^X|$，其它轴仍各用 $J_{ij}|s_i^a s_j^a|$。以下按先热力学、再格距、最后 $\delta\downarrow0$ 的次序，期望均用新测度。

写 $F_i=\sqrt\delta\, l_i,\ M=\sum_i F_i s_i^X$，以及
$$
      H_i(h)=\frac{2\sqrt\delta}{\alpha R^3 b_R}\,h(i/R),
                  \qquad\alpha=1/\sqrt2 .
$$
则 $M$ 趋于标准正态，所有未放大颜色的磁窗趋于相互独立且与 $M$ 独立的原牛顿场。对每个实光滑紧支 $h$，
$$
       \boxed{\qquad
           \sum_i H_i(h)s_i^X s_i^Y - M B_Y(hu)
                                      \longrightarrow0 .
            \qquad}                                                  \tag{1}
$$
以上均有任意固定阶矩版本。确实，固定 $\delta$ 时按[磁极点的指数余量](../arrival/polemode.md#固定增边参数)可传递所有固定磁和张量矩。连续极限中 $X$ 场变为 $\delta^{-1/2} Z u+X^\perp$，其中 $Z$ 标准正态，$X^\perp$ 是去掉 $p$ 方向的原场；其它轴不变。无迹 $XY$ 张量读数的极限恰是 $\sqrt{\delta}\int h\,{:}XY{:}$，故得 (1)。同理对支撑在任意给定小盒内、满足 $\int h_0 u^2=1$ 的非负光滑窗 $h_0$，
$$
          \sqrt{\delta}\sum_i H_i(h_0)
                   ((s_i^X)^2-(s_i^Y)^2)-M^2\longrightarrow0 .        \tag{2}
$$
这里 $u>0$，所以 $hu$ 能遍取所有光滑紧支磁窗。

## 在另一色的全部块上同时读取

取给定绝对值后的 $X,Y$ 两份条件 FK 开边。记它们的块为 $C,D$，记 $r_i^a=|s_i^a|$，并写
$$
 \begin{aligned}
        m_C&=\sum_{i\in C} F_i r_i^X,\qquad
        C_*=\arg\max_C m_C,\qquad m_*=m_{C_*},\\
        y_D(g)&=\frac{\sqrt2}{R^3\sqrt{g_R}}
                           \sum_{i\in D}g(i/R)r_i^Y,\qquad
        q_{CD}(h)=\sum_{i\in C\cap D}H_i(h)r_i^Xr_i^Y .
 \end{aligned}
$$
平手时按预定次序选择。由 (2) 和[条件符号的最大块论证](../arrival/polemode.md#条件符号的后果)，
$$
    \mathbb E\sum_{C\ne C_*}m_C^2\to0,\qquad
               m_*-|M|\to0\quad\text{于二阶均方}.
$$
这里第一式中的和仍有一致高矩，因所有块平方和等于磁二阶矩的条件均值。因此，固定 $h$ 时有
$$
 \boxed{\qquad
      \mathbb E\sum_D\left|q_{C_*D}(h)-m_*\, y_D(hu)\right|^2
                 +\mathbb E\sum_{C\ne C_*,D} q_{CD}(h)^2
                                  \longrightarrow0 .
        \qquad}                                                      \tag{3}
$$
这直接来自 (1) 对所有块符号的正交展开，先得
$\mathbb E\sum_{C,D}|q_{CD}(h)-m_C y_D(hu)|^2\to0$，再用 $\sum_D y_D(hu)^2$ 的一致高矩及上式。

具体地，给定 $X$ 块及绝对值，再给 $C_*$ 上的 $Y$ 真坐标，能二阶均方恢复 $B_Y(g)$。取 $h=g/u$，先以固定 $\epsilon>0$ 截断，使用
$$
               \frac{\mathbf1_{m_*\ge\epsilon}}{m_*\vee\epsilon}
                           \sum_{i\in C_*} H_i(h) r_i^X s_i^Y .
$$
在保留事件上误差由 (3) 第一项除以 $\epsilon^2$ 控制，去掉事件上用 $B_Y(g)$ 的四阶矩和 $m_*$ 的极限在零无质量。最后令 $\epsilon\downarrow0$。这个读数实际只用了 $C_*$、其上 $X$ 绝对值和其上 $Y$ 真坐标。

## 沿可逆链的时间读数

给定绝对值、$Y$ 轴的开边和其它轴中 $X$ 以外的资料，按需要还可给出 $Y$ 的真符号。以 $f_i=F_i r_i^X$ 在 $X$ 条件图上作[指数时刻的链](liftchain.md#指数时刻与最大估计)。这里不预先抽取 $X$ 开边。仍用 $\mathbb E_*$ 表按绝对值资料平均未归一平稳链后除以总质量 $\mathbb E M^2$。若 $\operatorname{supp}h\subset\{p>0\}$，则每个固定 $T<\infty$ 有
$$
  \begin{aligned}
     &\mathbb E_*\sup_{0\le t\le T}
           \left|\int_0^t \frac{H_{i_s}(h)}{F_{i_s}}s_{i_s}^Y\,ds
                       - t B_Y(hu)\right|^2\to0,\\
     &\mathbb E_*\sum_D\sup_{0\le t\le T}
          \left|\int_0^t \frac{H_{i_s}(h)}{F_{i_s}}r_{i_s}^Y
                           \mathbf1_{\{i_s\in D\}}\,ds
                      -t y_D(hu)\right|^2\to0 .
  \end{aligned}                                                       \tag{4}
$$
第一式是把 (1) 代入[沿路最大值 (5)](liftchain.md#指数时刻与最大估计)，第二式是先对每个 $D$ 分用同一估计再求和，右侧由 (1) 的误差平方按 $Y$ 块符号平均给出。所用的材料仅是 $X$ 符号条件律和 (1)，与[两轴都放大时的计算](instant.md#位置与异色交量)相同。不同处在于 $B_Y(hu)$ 仍给整份牛顿场。确实链的初始偏置对静态资料是乘上 $\mathbb E[M^2\mid\mathcal B]$ 再归一，$\mathcal B$ 不读 $X$ 符号。由 (2) 和未放大颜色磁窗的联合极限，这个偏置不改变其极限磁场律。
