# 只用两片观测后的自旋协方差检验屏蔽

在[单点响应](response.md)的三维临界自由 XY 中工作，保留固定半径 $0<r<u<v$ 和格表 $A,H$。现在可以不向任一侧钉入真实端角。只考察同一份真实样本在两套高斯观测下的条件二点。以下为研究推导，待复核。

## 一个截断的二重积分

记 $X=(s_i/\sqrt{c_a})_{i\in H}$、$Z=(s_j/\sqrt{c_a})_{j\in A}$，$c_a=b^2L^3$。$Z$ 可只取 $A$ 朝外的第一格层，此时给定 $Z$ 与给定整个 $A$ 对预测 $X$ 等价。分别读取
$$
       Y_s=sX+W_s,\qquad U_l=lZ+W'_l,\qquad s,l\ge0
$$
的两条路径。$W,W'$ 相互独立且独立于自旋。$s,l$ 都有各自的单位 Brownian 运动。记
$$
 \begin{aligned}
   x_{s,l}&=\mathbb E[X\mid Y_s,U_l],&
   z_{s,l}&=\mathbb E[Z\mid Y_s,U_l],\\
   C_{s,l}&=\operatorname{Cov}(X,Z\mid Y_s,U_l),&
   B_a(t)&=\int_t^\infty\int_0^\infty
                      \|C_{s,l}\|_{\rm HS}^2\,dl\,ds .
 \end{aligned}
$$
$C_{s,l}$ 用实坐标，即两个端点自旋各取两个分量，$\|\cdot\|_{\rm HS}^2$ 是全部矩阵元的平方和。所有精度共用同一份真自旋及两条噪声路径。固定数值的报告只在这两片上产生外场，间隙没有观测。

**定量结论。** 对 $0<\delta\le1/4$，
$$
 \boxed{\qquad
       \mathbb E[1\wedge V_a(t)]
                 \le \Pr(B_a(t)>\delta)+128\delta .
       \qquad}                                                      \tag{1}
$$
$V_a$ 是[真实单端能量](response.md)。
因此只需对每组半径及任意 $\delta>0$ 有
$$
                \lim_{t\to\infty}\limsup_{a\downarrow0}
                      \Pr(B_a(t)>\delta)=0                           \tag{2}
$$
就得到同一次序的单端总变差趋零，进而得到[有号屏蔽 (S)](kernel.md)。这个充分方向不需要连续标度律。格点上尚未证实 (2)。

由下文的单个均值鞅等距和 [Itô 等式 (4)](response.md#比值过程)，有
$$
           \mathbb E B_a(t)=\mathbb E V_a(t)
                      =2 I(A:H\mid Y_t).
$$
仅凭期望相等不能得到 (1)。这里允许罕见报告在未截断二重积分中贡献很大。无须证明无噪分离核有一致的相对熵。

## 各给出对侧的整条路径

先固定有限上限 $S>t$、$T>0$，把积分矩形改为 $[t,S]\times[0,T]$，记相应二重积分为 $B_{S,T}$。在固定 $s$ 下，$x_{s,l}$ 是给出 $Y_s$ 后随 $U$ 增加的鞅。混合高斯公式对 $U_l$ 求梯度给出 $C_{s,l}$，故
$$
       d_l x_{s,l}=C_{s,l}(dU_l-z_{s,l}\,dl).
$$
此式先在给定 $Y_s$ 的事件域下用。Brownian 桥没有额外信息，所减的条件漂移使右侧为鞅增量。也可对正的积分似然和均值分子直接用商法则。由鞅等距，
$\mathbb E|x_{s,T}-x_{s,0}|^2=\int_0^T\mathbb E\|C_{s,l}\|_{\rm HS}^2\,dl$，令 $T\to\infty$ 后积分 $s$ 即得上一节的期望等式。

为同时控制所有 $s$，改用一次给出整条 $Y$ 到 $S$ 的事件域。创新 Brownian 运动变成
$$
 G_l=U_l-\int_0^l z_{S,w}\,dw .
$$
相反，给出整条 $U$ 到 $T$ 后，另一套创新为
$$
 F_s=Y_s-\int_0^s x_{w,T}\,dw .
$$
两者无须独立。在矩形上定义
$$
          D_{s,l}=x_{s,T}-x_{s,l},\qquad
          E_{s,l}=z_{S,l}-z_{s,l}.
$$
于是有两条耦合等式
$$
 \begin{aligned}
 D_{s,l}&=\int_l^T C_{s,w}\,dG_w
                    +\int_l^T C_{s,w} E_{s,w}\,dw ,\\
 E_{s,l}&=\int_s^S C_{w,l}^{\mathsf T}\,dF_w
                    +\int_s^S C_{w,l}^{\mathsf T}D_{w,l}\,dw .
 \end{aligned}                                                       \tag{3}
$$
这些等式也可在各自扩大的事件域中直接使用 Itô 公式，扩张只改变了条件漂移。每条随机积分只沿它自己的一个时间参数。有限矩形上条件均值是报告值和精度的光滑函数，且对固定格表一致有界。故可用普通参数积分的可测版本，或用 (3) 两边相减取连续版本。

## 由两份一参停时控制尾部

置
$$
  d^2=\int_t^S\sup_{0\le l\le T}|D_{s,l}|^2 ds,\qquad
  e^2=\int_0^T\sup_{t\le s\le S}|E_{s,l}|^2 dl.
$$
把 (3) 中的随机积分分别以同一范数计，记作 $n_1,n_2$。在每条记录上用 Cauchy，
$$
             d\le n_1+\sqrt{B_{S,T}}\, e,\qquad
             e\le n_2+\sqrt{B_{S,T}}\, d .
$$
在 $B_{S,T}\le\delta\le 1/4$ 时，这给 $d^2\le 4(n_1^2+n_2^2)$，用两式组成的二阶矩阵的逆算子范数至多二。

在 $G$ 的事件域中选第一个使
$$
            \int_0^l\int_t^S\|C_{s,w}\|_{\rm HS}^2\,ds\,dw
$$
超过 $\delta$ 的时刻作为停时，若始终未超过则取 $T$。由于 $Y$ 已给到 $S$，这是合法的一参停时。用停后的正向鞅 $M_{s,l}=\int_0^l C_{s,w}\,dG_w$，在 $B_{S,T}\le\delta$ 上每个反向差至多 $2\sup_l|M_{s,l}|$。由 Doob 二阶不等式再对 $s$ 积分，
$$
       \mathbb E[\mathbf1_{\{B_{S,T}\le\delta\}} n_1^2]\le16\delta .
$$
在 $F$ 的事件域中从 $s=t$ 起另作一次停时，同样得到 $n_2$ 的界。于是
$$
       \mathbb E\left[1\wedge\int_t^S |x_{s,T}-x_{s,0}|^2\,ds\right]
                 \le \Pr(B_a(t)>\delta)+128\delta .
$$
先固定 $S$ 送 $T\to\infty$，条件均值鞅恢复给定 $Z$ 的均值。再送 $S\to\infty$ 即得 (1)。这种做法只要求两份创新各自在自己的扩大事件域中成立，没有对二维随机积分的最大函数作假设。
