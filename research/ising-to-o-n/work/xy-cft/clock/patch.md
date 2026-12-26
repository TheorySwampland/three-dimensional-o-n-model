# 同层多片的混合密度与共同条件律

**条件有限图定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[标准柱曲率 H](../../os/vector/twist.md)一致有界。对一批改边片同时作 Bernoulli 插值，可以在一份共同图上计算各片的有符号密度差，并用[面上全部四臂的指数矩 (4)](../density/forest.md#给定远处真角)控制条件计数。以下给出精确的余项。若每片的最细改动有界，就不需要逐片的反向似然比假设。对完整大面的目标估计，最细改动和相邻分辨率之间仍有问题。

## 图的混合

取有限原格子图，允许删弱边，取直径 $O(R)$ 的改动区以及外面的真角表 $Y$，两者相距至少 $c_0R$。选定互不相交的边集 $P_1,\ldots,P_k$ 作为改动片，$\omega_i=0,1$ 表分别保留原强度或加至指定更高强度，仍不超过原格耦合。$p_\omega(y)$ 表对应自由律下 $Y$ 的密度。取一道额外切口 $J$ 如[共同参考](../density/forest.md#给定远处真角)，切出改动区连同下述一切检验环带，$Y$ 在另一侧，记 $q(y)$ 为再删去 $J$ 后的边缘，已与 $\omega$ 无关。取 $C_0\ge1$ 充分大使 $p_\omega(y)\le C_0 q(y)$。

令 $\pi_t$ 为参数 $t$ 的独立 Bernoulli 乘积，$0\le t\le1$。定义
$$
 Z_t(y)=\sum_\omega\pi_t(\omega)p_\omega(y),\qquad
 H_t(y)=\log\frac{C_0 q(y)}{Z_t(y)} .
$$
以 $E_t[\cdot\mid y]$ 表先按 $\pi_t$ 取图、再按该图取自旋及两色 FK 开闭、最后给出 $Y=y$ 的条件平均。此时图的权重正比于 $\pi_t(\omega)p_\omega(y)$。固定 $\omega_{-i}$ 时用符号 $-,+$ 表 $\omega_i=0,1$。有
$$
              H'_t(y)=\frac{1}{Z_t(y)}
                       \sum_i E_{\pi_{t,-i}}[p_-(y)-p_+(y)] .       \tag{1}
$$
在每一张图中，允许不同片的事件读同一份开闭。对每片 $i$ 将增广样本空间分成 $G_{ij}$ 和一枚余项 $U_i$。设有非负变量 $V_i$ 和系数 $c_{ij}\in[0,C_1]$，使
$$
 \begin{aligned}
 p_-(y,G_{ij})&\le e^{c_{ij}}p_+(y,G_{ij}),\\
                   \sum_j c_{ij}\mathbf1_{G_{ij}}&\le V_i .
 \end{aligned}                                                     \tag{2}
$$
记号 $p_\omega(y,G)$ 表带事件的未归一密度。无需对不同片的 $G_{ij}$ 作联合密度比较。假设有 $a>0,M\ge1$ 使每张图都满足
$$
 E_\omega\left[e^{a\sum_i V_i}\mid y\right]\le
                            M\frac{C_0q(y)}{p_\omega(y)} .
$$
令
$$
 B_t(y)=\frac{1}{Z_t(y)}\sum_i E_{\pi_{t,-i}}
                      [p_-(y,U_i)-p_+(y,U_i)]_+ .
$$
则 $C$ 只依赖 $C_1,a$ 时有
$$
 \boxed{\qquad
       H_1(y)\le C\left(H_0(y)+\log M+\int_0^1 B_t(y)\,dt\right).
       \qquad}                                                     \tag{3}
$$

事实上，若 $x\le e^c z$，$x,z\ge0$，$0\le c\le C_1$，则
$$
                (x-z)_+\le e^{C_1} c\,[(1-t)x+t z].
$$
应用于 (2) 并在 (1) 中求和，同一片两个端点带回 $\omega_i$ 的两项概率，得
$$
            H'_t\le e^{C_1}E_t\left[\sum_i V_i\mid y\right]+ B_t .
$$
条件指数矩按上述图权重求和，右端的 $p_\omega$ 消掉，故 Jensen 给条件均值至多为 $(H_t+\log M)/a$。乘积分因子后得 (3)。该论证在两端都没有 $1/t$ 或 $1/(1-t)$ 项。

若 $B_t=0$，缩小 $\epsilon>0$ 使 $\epsilon C\le1$ 即得
$$
       \int \left(\frac{p_{\boldsymbol0}}{p_{\boldsymbol1}}\right)^\epsilon
                         p_{\boldsymbol0}\,dy \le (C_0M)^{C\epsilon}.
                                                                    \tag{4}
$$
确实 $\log(p_{\boldsymbol0}/p_{\boldsymbol1})=H_1-H_0\le H_1$，而 $e^{H_0}$ 在 $p_{\boldsymbol0}$ 下均值为 $C_0$。任意共同随机通道后 (4) 保持，因左端是关于 $p_{\boldsymbol1}$ 的 $1+\epsilon$ 阶矩。

## 逐片选择能读完真角的颜色

设 $P_i$ 的端点都在 $x_i+Q_{r_i}$，$x_i$ 在面上。取 $W=\lfloor cR\rfloor$，$c$ 固定充分小，检验的外半径为 $W$。取内半径
$$
                  W/4\asymp t_{i0}>t_{i1}>\cdots>t_{iL_i}\asymp K r_i
$$
按二进下降，$K\ge4$ 固定，先限 $K r_i\le W/8$。记 $D_{ij}$ 为对应环带中两色各有至少两枚不同穿越簇，完全按本带的诱导子图判断。取
$$
      G_{ij}=D_{ij}^c\cap\bigcap_{l<j}D_{il},\qquad
                             U_i=\bigcap_{l=0}^{L_i}D_{il}.
$$
令 $\alpha=2\gamma>1$，其中 $\gamma$ 取自[小接线严格幂](../smoothing/pin.md)。由[两张记录逐项比较](../risk/affinity.md#同时记录所用尺度)，(2) 成立，且
$$
 c_{ij}=C(r_i/t_{ij})^\alpha,\qquad
 V_i=C'(r_i/W)^\alpha+
                   C'\sum_{j\ge1}(r_i/t_{ij})^\alpha \mathbf1_{D_{i,j-1}} .
                                                                    \tag{5}
$$
具体地，在半径 $t_{ij}$ 的内沿及外部读出两色开闭，并读出一色真值。若另一色的穿越簇至多一枚，则这色的外部诱导子图中同时碰内沿和 $Y$ 的簇也至多一枚，可以给它和内部簇加真号而用[无标号比较 (1)](../risk/uncolored.md)。先尝试第一种颜色，再尝试第二种颜色。两种读法均可判断全部先前失败和当前颜色选择，且在成功时恢复 $Y$。故分别比较再相加。此处对其余片只固定图，不固定那些片的成功事件。

若只用**一道**内沿 $t_i=K r_i$，取 $G_{i0}=D_{i0}^c$，$U_i=D_{i0}$，$V_i=C K^{-\alpha}$，此时可用 $\log M\le Ca k K^{-\alpha}$。若使用 (5) 的全部内沿，需核对放大后的面上计数。例如一层中心是间距 $r$ 的面格，在内沿 $t\gg r$ 的半径内可有 $C(t/r)^2$ 个中心，不能无代价地直接对放大后的整族用[面上指数矩](../density/forest.md#一处的穿越)。

## 最细改动

若每片的总增边强度至多一个固定数 $D$，则 $U_i$ 也能作为 (2) 中的一个额外成功项，系数 $2D$。事件 $U_i$ 只读本片所改边以外的开闭，故给定真角后该事件的生成核相同。对全部自旋的密度比逐点至多 $e^{2D}$，积分即可。在 $V_i$ 上只需再加 $2D\mathbf1_{D_{iL_i}}$。例如只用一道内沿 $K r$，由[面上计数 (4)](../density/forest.md#给定远处真角)，(3)、(4) 成立，$\log M\le C_D(1+kK^{-\alpha})$，$\epsilon$ 可依赖 $D,K$ 与固定几何。若只检查一批各尺度重数均有界的环带，亦可对这些环带合用一次四臂计数。

完整面的最细改动虽可取单边，但此时 $kK^{-\alpha}$ 可能随面格数增长。若取宏观片来减少首项，则全失败部分失去固定的 $D$。把每个 $U_i$ 里的密度差再拆成更细的插值可以保留其符号，但 (1) 中的 $Z_t$ 仍为父片的混合，子片的共同图权重会改变。此处尚未将后一项一致地吸收到 (3) 中。

## 改动支撑占的维数不超过两倍小接线幂

仍假设 H，取 $0\le d\le\alpha=2\gamma$，以 $C_*$ 固定几何。若只在直径 $C_*R$ 且距 $Y$ 至少 $c_0R$ 的一组原格键上改动，任意半径 $u\ge1$ 的盒内至多有 $C_* u^d$ 枚改动键，则
$$
 \boxed{\quad
     \log\frac{p_{\boldsymbol0}(y)}{p_{\boldsymbol1}(y)}
               \le C\log\frac{C' q(y)}{p_{\boldsymbol0}(y)},
       \qquad
       \int\left(\frac{p_{\boldsymbol0}}{p_{\boldsymbol1}}\right)^\epsilon
                              p_{\boldsymbol0}\,dy\le C .
       \quad}                                                       \tag{6}
$$
这里要求如前存在一份共同参考 $q$。$C,C',\epsilon>0$ 与格半径、改动键数无关。特别可改动一条线段上的所有横键。全局真实边缘作分母，在删弱后的自由图下取矩。以下只证加回边的方向，反方向已有[正向删边 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)。

在 (5) 中一键为一片，$x_i$ 取该键一端，$r_i=1$，终项按有界增量处理。$R$ 有界时直接用有限能量。以下令 $W$ 充分大，使用同一串二进内半径 $s$，从 $[W/8,W/4]$ 到固定常数 $K$。写 $D_{i,s}$ 为相应失败。由相邻半径之比固定，仅需处理
$$
         \sum_i V_i\le C\left(k W^{-\alpha}
                    +\sum_s s^{-\alpha}\sum_i\mathbf1_{D_{i,s}}\right).
$$
首项有界。为每个 $s$ 取边长 $s$ 的格盒分割，在每个占用盒中取一枚已用中心 $x$，记所成中心族为 $I_s$。任意半径 $u\ge s$ 的盒中至多有 $C(u/s)^3$ 个中心，但原先的改动键计数本身未必给出 $C(u/s)^d$。于是对代表点使用权重
$$
     w_{x,s}=s^{-\alpha}\#\{i:x_i\text{ 落在 }x\text{ 所代表的盒中}\}.
$$
每个权重一致有界，且任意半径 $u\ge s$ 的盒中该档权重总和至多 $C s^{-\alpha}u^d\le C(u/s)^d$。

只看新环带 $x+Q_{\lfloor W/2\rfloor}\setminus(x+Q_{3s-1})$，以 $E_{x,s}$ 表两色各有两枚不同穿越簇，宽度比不足 $32$ 时置为恒真。代表盒内每个 $D_{i,s}$ 都蕴含 $E_{x,s}$，因为新环带包含在旧环带中，旧穿越必有一段穿过新带，各色不同簇不能在子图中合并。因此
$$
            \sum_i V_i\le C\left(1+\sum_s\sum_{x\in I_s}
                                             w_{x,s}\mathbf1_{E_{x,s}}\right).
$$
这里[面上指数矩 (1)](../density/forest.md#一处的穿越)对有界非负权仍成立，只需将该处每档计数条件改为权重和条件。确实对充分小 $\lambda>0$，展开指数时每个选中指标带因子 $e^{\lambda w}-1\le C\lambda w$。对指定 $m$ 个不同指标仍用[同一棵树 (2)、(3)](../density/forest.md#不同尺度的最小生成树)，根点及逐子点求和都多出本点的 $w$，遂可逐处使用权重和条件。求和所需 $d<4\gamma$ 已满足。故对删去 $J$ 后的自由律，右端有一致的小指数矩。在原图给定 $Y$ 后使用[该文 (4)](../density/forest.md#给定远处真角)，便得到 (2) 后所需的条件指数矩，$a,M$ 均可固定。取 (3)、(4) 即证 (6)。这一步允许 $d=\alpha$，因为只需权重一致有界，没有逐档另取 Hölder。
