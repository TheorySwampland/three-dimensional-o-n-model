# 冻结符号上可用的非负场与两个约束集

研究推导，待复核。取有限连通的自由格图 $B$，最大度六，$0<r_i\le1$ 固定。以 $m_i(t,H)$ 表示耦合 $J_{ij}=t r_i r_j$、场表 $H\ge0$ 的单位 Ising 均值。$G_t$ 是其零场二点。$t$ 在正紧区间，$0<d<1$。考虑
$$
 \begin{aligned}
    K(t,d)&=\max\left\{\sum_i H_i:m_i(t,H)\le d\quad(i\in B)\right\},\\
    L(t)&=\max\left\{\sum_i H_i:G_t H\le\mathbf1\right\}.
 \end{aligned}
$$
两个最大值中均保留 $H_i\ge0$，不预设源点的位置。前者限制**每个**位置的实际磁化，后者只用零场线性响应。

## 比较和导数

有
$$
     \boxed{\qquad
       d L(t)\le K(t,d)\le
                \frac{d}{\sqrt{1-d^2}}\,L\big(t(1-d^2)\big).
              \qquad}                                                \tag{1}
$$
确实 $m(t,H)\le G_t H$，可将[截断二点 (1)](shield.md#先揭示要保护的点)中的鬼分支公式用于由零到 $H$ 的积分。反向用[逐边降温 (1)–(2)](cooling.md)，所有边均可保留原强度的 $1-d^2$ 倍。另有
$\operatorname{arctanh}d\le K\le |B|\operatorname{arctanh}d$，下界只在一处加场，上界用 $m_i\ge\tanh H_i$。极大值均能取到。

$K$ 局部 Lipschitz，且在其可微点满足
$$
     \boxed{\qquad
       K\le d\,\partial_d K
                \le\frac{K-2d^2t\,\partial_t K}{1-d^2},\qquad
                       \partial_t K\le0 .
              \qquad}                                                \tag{2}
$$
更具体地，在任一可微点取任一极大表 $H$，在此表上的截断二点矩阵记为 $C$，$m=m(t,H)$。存在非负表 $p$，令 $v=Cp$，则
$$
 \boxed{\begin{aligned}
   v_i\ge1,\qquad & H_i>0\ \Longrightarrow\ v_i=1,\qquad
                       p_i>0\ \Longrightarrow\ m_i=d,\\
   \partial_d K &=\sum_i p_i,\qquad
   -\partial_t K=\sum_{\{i,j\}} r_i r_j W_{ij},\\
     W_{ij}&=\sum_x p_x\,\partial_{J_{ij}} m_x
                         \ \ge\ |m_j v_i-m_i v_j|.
 \end{aligned}}                                                       \tag{3}
$$
因此若只取一个紧含于 $t>0,\ 0<d<1$ 的固定非退化矩形，可在其中选定 $(t,d)$ 及极大表，使
$$
       \sum_i p_i +\sum_{\{i,j\}} r_i r_j
                v_i v_j |m_i/v_i-m_j/v_j|\le C K\log(2|B|).
                                                                    \tag{4}
$$
这一步不使用有序性。确实对 $\log K$ 分别按两个变量积分，使用上述上下界、单调性及 (3) 即可。

### 证明

限制在固定参数小邻域，上支撑盒 $0\le H_i\le\operatorname{arctanh} d$ 有界。凡是 $m_i$ 达到某个固定正下界时，沿场尺度的导数 $(CH)_i$ 在此集合上一致为正。事实上 $C_{ij}>0$，由鬼分支为空的事件和无场图连通性即得，且 $H$ 不能全零，再用紧性。此处常数可依赖有限图。故在参数微小变动后，先将原可行表统一乘以 $1-C_B(|\Delta d|+|\Delta t|)$ 即仍可行，证明局部 Lipschitz 性。

在可微点同时变化 $H,t,d$，约束
$m_i(t,H)\le d$、$-H_i\le0$ 下，目标 $\sum H_i-K(t,d)$ 总不超过零且在所选点取等。对其梯度用乘子法，增加 $d$ 并给每个 $H_i$ 加较小的正数是使所有活动约束严格变好的方向。因此存在非负乘子 $p_i,q_i$ 分别对应上述两组约束，在不活动处为零，且
$$
       1=(Cp)_i-q_i,\quad
       \partial_d K=\sum_i p_i,\quad
       -\partial_t K=\sum_i p_i\partial_t m_i .
$$
也可直接用有限维分离，若目标梯度不在活动约束梯度的非负锥内，取使目标严格增加的线性化可行方向，再加小倍上述严格方向，便与极大性矛盾。

单边导数对每个 $x$ 有
$$
     \partial_{J_{ij}}m_x
                   \ge |C_{xi}m_j-C_{xj}m_i|.
$$
用[双流切换](../resample/hot.md#删去高磁化点后的整个行和)，将场接到鬼点 $g$。两份流取源 $xijg$ 与空，除以两份无源配分。$x$ 连 $i$ 时的质量是 $\langle\sigma_x\sigma_i\rangle m_j$，连 $j$ 交换指标，连 $g$ 时为 $m_x\langle\sigma_i\sigma_j\rangle$。所有质量减去第三种等于单边导数。$x$ 连 $g$ 时前两种指标相等，余下部分上其差绝对值至多一。再消去 $m_xm_i m_j$ 得所称公式。$x=i,j$ 时也可直接代入。乘上 $p_x$ 再求和证明 (3)。

截断二点随非负场增加逐项不增，见[正钉扎比较](../../../ising-to-o-n/work/continuity/scalar-variance/field.md#正钉扎的代价)。故
$K=H^\mathsf T v=p^\mathsf T C H\le p^\mathsf T m=d\partial_d K$。反向把[非齐次磁化微分式](cooling.md#用一张磁化表得整张零场行和)乘 $p_i$ 后求和，使用 $m_i\le d$、$\sum_i p_i m_i^3=d^3\partial_d K$ 即得 (2)。

## 真零场桥上不常访问的点

取 $\beta\le t(1-d^2)$。对任意非零可行表 $H$，定义
$$
                 a_i=H_i/m_i,\qquad 0\le a_i\le C_d .
$$
在 $\beta$ 图上取[两种桥](../resample/length.md#结论)之一。存在 $c,C>0$，只依赖 $d$ 和所用正紧区间，满足
$$
    \boxed{\qquad
       G_\beta(x,y)\,
        \mathbb E_{x,y}^{r}\exp\left(c\sum_{i\in\gamma} a_i\right)
                                    \le C .
            \qquad}                                                 \tag{5}
$$
这里计入首尾及全部重访。尤其允许场表有零项，起点和终点无需施场。这个估计从逐边降温的行和得出，不在指数中付任何高磁化点的费用。

证明要处理相邻位置可能恰有一个未施场的情形。令 $b_{ij}=\tanh(\beta r_i r_j)$ 于边上，其余为零。由 Griffiths，
$$
     G_\beta(x,j)\ge b_{ij}G_\beta(x,i),\qquad
                            m_i\ge b_{ij}m_j .
$$
故以 $a'_i=(H_i+\sum_j b_{ij}H_j)/m_i$，
$$
     G_\beta\operatorname{diag}(a')m
                  \le 7G_\beta H\le C_d m,\qquad
     a'_i\ge a_i,\qquad a'_i\ge b_{ij}^2 a_j .
$$
最后一项在 $a_i=0$ 时仍然有用。写 $D=\operatorname{diag}(\sqrt{a'})$。由正向量上的行和估计，$\|D G_\beta D\|\le C_d$，先限制到 $a'_i>0$，用向量 $D m$ 即可。置 $A_{ij}=\beta r_i r_j(a_i+a_j)$ 于每条边，两方向对称。因 $\beta r_i r_j\le C b_{ij}$，可写 $A=D U D$，其中 $U$ 的元素一致有界且每行至多六个非零项，两个端点都无场时相应元素取零。因此
$$
                     \|G_\beta^{1/2} A G_\beta^{1/2}\|\le C_d .
$$
按[标记每条有向步的求和 (5)](../resample/length.md#统一的分段核)展开沿路的 $\prod_{ij\in\gamma}(1+\lambda(a_i+a_j))$。取定 $k$ 步的总贡献至多为 $7^{k+1}\lambda^k[G_\beta(A G_\beta)^k]_{xy}$，故可取固定小 $\lambda$ 后求和。因 $a_i$ 一致有界，乘积至少是适当小 $c$ 的上述指数，零步另付一个常数。这证明 (5)。

最后取 $\beta\in\mathcal D_N$、$m_*(\beta)=0$、$N\ge2$。在 $Q_{2R}$ 用实际 $\beta$ 及任意确定外自旋抽一根轴的绝对值表；取 $Q_R$ 内相距至少 $R$ 的两点。对每张记录允许选一张可行表，例如选 (4) 的参数和表，所用矩形满足 $\beta\le t(1-d^2)$。选择只须可测，不许先读桥。对某个 $\eta>0$，
$$
      \Pr\left(\sum_{i\in\gamma} H_i/m_i> R^{1-\eta}\right)
                                             \le C e^{-cR^{1-\eta}}.   \tag{6}
$$
确实由[全分量任意外界的逆矩](../resample/determinant.md#无磁化发散点)，$\log\mathbb E G_\beta(x,y)^{-1/2}\le C R^{1-\delta}$，取 $0<\eta<\delta$，对 (5) 的条件尾界取平方根再平均即可。参数选取若需统一可测版本，可先在矩形内取独立均匀点；按 (3) 积分，(4) 的常数放大后可取成功率至少一半，再独立重抽至成功。固定参数的极大表可在紧可行集中依次最小化坐标选出，(3) 中的乘子有界且可同样选取。此处连续性来自同一缩放修正，允许同时在正振幅范围内变动记录。

(3) 和 (6) 限制的是同一份记录上的两项读数。前者把总场最大的选择与热响应联系起来，后者说明对这种选择，长桥上的场相对当地磁化的平均必须为负幂小量。尚未得到极大表在典型格点或典型桥上所能放置的总场下界。
