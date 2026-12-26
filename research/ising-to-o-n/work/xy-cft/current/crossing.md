# 反向删图若失败，原图中必须同时有许多条出界圈

**有限图推导，待复核。** 仍用[正势预解式](flow.md)的 $N,X,V,Y,G$。原图无背景，半径全一，$G$ 的行和至多 $C_0 X$。令 $T$ 为准许删除的点集，$v$ 为支在 $T\cap V$ 上的势，$0\le v\le1$。令 $0\le f\le Y$，$|b|\le Y$ 且 $b$ 支在 $\{v=1\}$。定义
$$
 \begin{aligned}
    D&=\frac{G_{-T}(f,f)-G(f-b,f-b)}{NX},\\
    \epsilon_*&=\frac1N\sum_{i,j\in V}
                \frac{G_{ij}}X\,\frac{\sqrt{L^0_{ij;YY}}}{X}.
 \end{aligned}
$$
这里 $L^0$ 是[初始有向缺损](background.md#状态和结论)，$\epsilon_*$ 与[固定剂量估计](../separated/stability.md#结论)相同。在[二点无接触的四点 Wick 子列](../separated/stability.md#三维无接触的-wick-子列)上它趋零。以下先只取有限图。

## 外部半径的费用

对 $i\notin T$ 取任意非负系数 $w_i$，满足对外面任一半径表 $0\le p\le1$，
$$
   \frac{G_{-T}(f,f)-G_{-T,p}(f,f)}{NX}
                 \le \sum_{i\notin T} w_i(1-p_i^2).                \tag{1}
$$
删图以后读实际端点半径。$T$ 内置 $w_i=0$。例如令 $m_i=G_{-T}(i,f)$，则总可用
$$
                 w_i=\frac{2f_i m_i+\sum_{j\notin T}J_{ij}m_i m_j}{NX}.
$$
确实先补回窗端的半径，再补边。沿恢复边的插值，$G(f,f)$ 对 $J_{ij}$ 的导数至多为当前的 $G(i,f)G(j,f)$。这是对 $z_a\bar z_b$ 插入 $\cos(\theta_i-\theta_j)$ 后用复四点配对上界，再减去无关项所得。当前两项均由删图后全半径的值上界，且 $1-p_i p_j\le (1-p_i^2)+(1-p_j^2)$。三维最近邻图还可在补边时用[同号荷的单点费用](../zero/sparse.md#单边费用只读临界图的一点)，具体系数见[外部半径估计](../zero/exterior.md#两图与有向核)。

## 同时的下尾

只在**初图**双份真空的 $\alpha$ 层作配对并取单纯形时间。对每一枚圈 $\gamma$，以 $T(\gamma)$ 表它在所有点的时间表。令
$$
    a_\gamma=v\cdot T(\gamma)/X,\qquad
    d_\gamma=w\cdot T(\gamma),\qquad
    Z_\lambda=\sum_\gamma a_\gamma(1-e^{-\lambda d_\gamma}).
$$
因两表支撑不交，求和只需同时到达它们的圈。对 $D\ge d>0$，有常数 $c,C>0$ 只依赖 $C_0,d$，使 $0<\epsilon_*<1$ 时，取 $L=c\log(1/\epsilon_*)$，有
$$
   \boxed{\quad
      \mathbb P\big\{\text{存在 }0<\lambda\le L:
                                  Z_\lambda\le c\lambda\big\}
                   \le C\epsilon_*^c .
               \quad}                                               \tag{2}
$$
三个常数 $c$ 可分别取不同正值。若 $\epsilon_*=0$ 则用任意更大的正误差。特别是由 $\sum_\gamma a_\gamma\mathbf1_{\{d_\gamma>0\}}$ 的期望仅为 $o(\log(1/\epsilon_*))$ 就足以排除 $D$ 有固定正下界。亦可只检查 (2) 左侧在某个固定或允许增长的剂量有较大的概率。

**证明。** 取 $s=4/d$，按[全部时钟](clock.md)执行。若 $\Delta=\sum_i w_i(1-p_i(s)^2)$，则由 (1) 及[背景下界](background.md#状态和结论)，
$$
             \widetilde K_s(f,f)\ge G_{-T}(f,f)-NX\Delta .
$$
在[预解式配方](flow.md#只在原图估计出界)中取 $y=b$ 得
$X f^{\mathsf T} Q_s f\le G(f-b,f-b)+NX/s$。故 $\Delta\le d/2$ 使得
$\widetilde K_s(f,f)-X f^{\mathsf T}Q_s f\ge dNX/4$。用[定量误差 (1)](../separated/stability.md#结论)，其过程时间可取 $2s$，再对 $f$ 用 Cauchy，得到
$$
       \mathbb E e^{-\lambda\Delta}
            \le e^{-\lambda d/2}+C\epsilon_*^{c_0},
                \qquad c_0>0,\quad\lambda>0 .
$$
底图不连通时可先加趋零的正边，或对各分支分别使用该误差证明。所需初图概率可沿固定重数用连续性，再由有限图指数上界放开重数。

在给定初表后，使用[原始长度上的 Poisson 提议](flow.md#只在原图估计出界)。各圈独立地以概率 $1-e^{-2s a_\gamma}$ 被选中。给定这个选择，$\Delta$ 就是选中各圈的 $d_\gamma$ 之和，因余量只可能在 $T$ 中被扣去。故
$$
 \begin{aligned}
    \mathbb E[e^{-\lambda\Delta}\mid\text{初表}]
      &=\prod_\gamma\big[
            e^{-\lambda d_\gamma}
             +(1-e^{-\lambda d_\gamma})e^{-2s a_\gamma}\big]\\
      &\ge e^{-2s Z_\lambda}.
 \end{aligned}                                                      \tag{3}
$$
最后一步是逐圈的加权算术几何平均。取 $L=(2c_0/d)\log(1/\epsilon_*)$，由两界夹住
$$
       \Pr\{Z_L\le Ld/(8s)\}
          \le (1+C)e^{-Ld/4}.
$$
且 $Z_\lambda/\lambda$ 随剂量不增，故一个事件便给出 (2)。

## 删去大圈以后

记
$$
                  U=\frac1{X^2}\sum_{i,j}v_i v_j G_{ij}^2.
$$
精确有
$$
         \mathbb E\sum_\gamma a_\gamma^2
          =\frac U2-\frac1{2X^2}\sum_i v_i^2\,\mathbb E l_i^2
          \ \le\ \frac U2,                                         \tag{4}
$$
$l_i$ 为初表该点的余长。确实两个原副本独立，$2\alpha_i=\theta_i+\theta'_i$，故
$\mathbb E[\cos2\alpha_i\cos2\alpha_j]=G_{ij}^2/2$。给定无色配对与时间，每个圈独立公平取两色，该点余长再按反正弦分配，余长的色差方差为 $l_i^2/2$。这是[实色时间的构造](../zero/component.md#共同重图)，第二角可以直接求和。由此得到 (4)。

特别若 $U$ 有界、$D\ge d>0$ 且 $\epsilon_*\to0$，去掉任意 $o(L^2)$ 枚圈，乃至看过初表以后再指定，余下的 $Z_L$ 仍以趋一概率至少是 $c' L$。这是因为 $k$ 枚圈的总贡献至多为 $\sqrt{k\sum a_\gamma^2}$。也可把所有 $a_\gamma\ge H/L$ 者一并去掉，只损失至多 $L\sum a_\gamma^2/H$，其中 $H$ 可任意慢地趋于无穷。对一般 $U$，同样的结论分别取 $kU=o(L^2)$ 和 $HU^{-1}\to\infty$。这给出反向删图存在正差时对许多小圈的必要条件。无接触性本身不保证 $U$ 有界。
