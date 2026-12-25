# 周期稀薄弱区可使所有自由二点指数下降

研究推导，待复核。采用[整面折叠](../../../ising-to-o-n/work/sector/fold.md)、[触面边数](../../../ising-to-o-n/work/infrared/count.md)和[磁化起点的严格幂](../xy/endpoint.md)。与[单个磁窗的弱区](island.md)相比，改用有限盒穿界和，得到三维全格上处处的指数衰减。这里温度可直接取磁化起点，也允许没有假设温带。

## 结论

三维最近邻 XY，取固定 $1<p<3/2$ 使全格自由点积满足 $G_{\beta_c}(x)\lesssim (1+|x|_\infty)^{-p}$。固定 $0<\eta<p-1$，$c<\eta(p-1)$ 且 $c>0$。对每个充分大整数 $R$，可选一个 $R\mathbb Z^3$ 周期的 $0\le\alpha_v\le1$，及 $0<s_R<\beta_\chi$ 且 $s_R\to\beta_\chi$。写 $S=\{v:\alpha_v<1\}$，则
$$
 \boxed{\begin{aligned}
     &|S\cap[0,R)^3|\le R^{2-c},\\
     &\sup_{w\in\mathbb Z^3,\ R^\epsilon\le L\le R}
              |S\cap(w+Q_L)|/L^2\longrightarrow0
                                \qquad(\epsilon>0),\\
     &|\alpha_v-\alpha_w|\le |v-w|_\infty/K_R,
             \qquad K_R=\lceil\exp(\sqrt{\log R})\rceil .
 \end{aligned}}                                                    \tag{1}
$$
这里及以下均在格点上取盒。令
$$
   \rho_v=\beta_c^{\alpha_v}s_R^{1-\alpha_v},\qquad
                       J_{vw}=\sqrt{\rho_v\rho_w} \quad(v\sim w).
$$
此非齐次图的全格自由点积满足
$$
 \boxed{\qquad G_J(x,y)\le
           \exp\{-a (\log R)\lfloor |x-y|_\infty/(4R)\rfloor\}
                    \qquad(x,y\in\mathbb Z^3) ,\qquad}              \tag{2}
$$
其中 $a>0$ 不依赖 $R$。在保持弱区形状的条件下，背景参数 $\beta_c$ 换为任意较小的参数，(2) 仍成立。小盒内的点数条件 (1) 只取到一个周期的尺度，不能对 $L\gg R$ 也要求 $o(L^2)$。

## 一个盒子的一张面

取
$$
       B=[-R,2R-1]^3,\qquad A=[0,R-1]^3,\qquad h=\lceil R^\eta\rceil .
$$
每个 $x\in A$ 到 $B$ 各面的距离都不小于 $R$。选择 $B$ 的一张面 $P$，在其外平移 $h$ 步，作过点镜面。到镜面的距离记为 $d_v$，$B$ 位于同一开半空间。

在足够大的关于镜面对称的自由盒中以 $\beta_c$ 做[折叠参数 (2)](../../../ising-to-o-n/work/sector/fold.md#有限图的折叠参数)。只在 $B$ 内记录由触面迹访问的点集 $D$。记 $G_{B\setminus D}$ 为在盒内把与 $D$ 相接的全部键删去的自由二点，删去的点仍作孤点。对不同的 $v,w\in B$，该量逐样本不大于折叠后的 $F_t(v,w)$。事实上若任一端在 $D$，左侧为零，否则两端均有 $t=1$，且逐键强度至多为折叠强度。令外盒穷竭时对有限点集 $D$ 的律取子列，则
$$
    \mathbb E G_{B\setminus D}(v,w)
       \le G_{\beta_c}(v-w)-G_{\beta_c}(v-\vartheta w),              \tag{3}
$$
$\vartheta$ 是该镜面反射。

特别地，$x\in A,z\in P$ 时，右侧至多 $C h R^{-p-1}$。事实上两项的法向距离都至少 $R$，且相差 $2h$。对法向作逐步差分，任一阶距 $n$ 到 $n+1$ 的横向核之差半正定，故核的绝对值至多轴向差 $g(n)-g(n+1)\le C n^{-1}g(\lfloor n/2\rfloor)$，见[折叠后的轴向差](../../../ising-to-o-n/work/sector/fold.md#二点函数与平方泡图的直接推论)。所以
$$
        \sup_{x\in A}\mathbb E\sum_{z\in P}G_{B\setminus D}(x,z)
                        \le C R^{-(p-1-\eta)} .                      \tag{4}
$$

还要控制 $D$ 的量。在取子列前用[触面边数的期望及上尾](../../../ising-to-o-n/work/infrared/count.md)。因 $d_v\ge h\ge2$，每一访问至少有一支触面迹内边副本相接。对 $B$ 内任一边长 $1\le l\le 4R$ 的块 $T$ 或其与 $B$ 的交，取所涉相邻内边集 $E$，有
$$
 \begin{aligned}
     |D\cap T|&\le2M(E),\\
     \mathbb E M(E)
        &\le C l^2\sum_{j\ge h-1}j^{-p}
           \le C l^2 h^{1-p},\\
     \Pr\big(|D\cap T|>C_1 l^2 h^{1-p}+u l^{3-p}\big)
        &\le C_2 e^{-c_2 u}\qquad(u>0).
 \end{aligned}                                                      \tag{5}
$$
第二式按每支底边 $e=ij$ 的均数 $2\beta_c G(i,\vartheta j)$，先增到全格再用严格幂。第三式中平方和 $B_l\le C l^{3-2p}$。只保留最后的尾界后可传给子列。即使 $T$ 贴着盒壁，计数中也用较大对称盒的内边。

## 同时照顾每个起点

设 $a_0=(p-1-\eta)/2>0$。每一面取 $m$ 份独立的 $D$，$m a_0>4$，六面的所有点取并，记为 $D_0$。对一张面和一个起点，由 (4) 和单调性，
$$
       \Pr\left(\sum_{z\in P}G_{B\setminus D_0}(x,z)>R^{-a_0}\right)
                        \le (C R^{-a_0})^m .
$$
对 $6R^3$ 种选择求和仍趋零。与此同时，在 (5) 中取 $u=C_3\log R$，对所有整数中心、边长在 $[1,4R]$ 且碰 $B$ 的立方块求和。选充分大 $C_3$ 后，可取一份确定的 $D_0$，使所有面和起点通过上述检验，并同时有
$$
     |D_0\cap T|\le C\big(l^2 h^{1-p}+l^{3-p}\log R\big).           \tag{6}
$$
令 $D_*=D_0+R\mathbb Z^3$。同一盒中可能有额外的点被删去，所以对每个 $x$ 都可用包含它的 $A+Rk$ 及相应 $B_x=B+Rk$ 作检验。这一步只用增删边的单调性，无须期望图本身周期。因 $l\le R$ 时至多碰常数个 $D_0$ 副本，(6) 在全格上对这些 $l$ 仍成立。

## 恢复成正强度

先固定 $0<s<\beta_\chi$，设
$$
        \alpha_v=\min\{1,\ (\operatorname{dist}_\infty(v,D_*)/K_R-1)_+\}.
$$
$D_*$ 非空，因为齐次参数没有小于一的穿界检验。集合 $S$ 至多膨胀 $C K_R^3$ 倍，(6) 用于稍加宽的块即可得到 (1)。取 $s_R=s$ 形成 $J$。先把 $D_*$ 上所有 $\rho$ 降为零，检验式仍成立。再逐点恢复 $D_*\cap B_x$ 上的 $\rho_v$ 到 $s$。

核对每次恢复的代价。$v+Q_{K_R}$ 在盒内的部分始终逐键不超过 $s$。若 $|x-z|_\infty\ge R$，则 $x,z$ 至少有一端 $y$ 离 $v$ 不小于 $R/2$。从 $v$ 或任一邻点 $w$ 到 $y$，在 $v+Q_{\lfloor K_R/2\rfloor}$ 与 $B_x$ 的交用[首次越界 (6)](../../../ising-to-o-n/work/infrared/scale.md#首次越界与临界下界)，其内区自由点积由齐次 $s$ 的指数衰减控制，外段最多为一。故在整段恢复过程中 $G(w,y)\le C_s e^{-c_s K_R}$。而 $G(x,z)$ 对任一受影响键的导数至多两种端点配对的二点积之和，见[两腿配对](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)。由此每次恢复使 $G(x,z)$ 增加至多 $C'_s e^{-c_s K_R}$。包括孤点在内都只需沿实际键强积分。对盒内至多 $O(R^3)$ 个中心和面上 $O(R^2)$ 个终点求和，总误差小于任意负幂。

对固定 $s$ 以上结论均对充分大 $R$ 成立。取一列 $s\uparrow\beta_\chi$ 并逐段放慢，便可选 $s_R\to\beta_\chi$ 使在每个 $B_x$ 中都有
$$
    \frac12\sum_{v\in B_x,\ w\notin B_x,\ v\sim w}
                  J_{vw}G_{J,B_x}(x,v)\le C R^{-a_0}\le R^{-a}
$$
其中 $0<a<a_0$。外出一步相对 $x$ 的距离不超过 $2R$。在全格反复用首次越界，走前 $\lfloor |x-y|_\infty/(4R)\rfloor$ 步时目标仍在当前检验盒外，故有 (2)。

## 对阈值问题的意义

即使先把背景取到 $\beta_c$，这些图的每点易感度都有限。若有假设温带，则固定任意 $\beta\in(\beta_\chi,\beta_c]$，便能以小于周期倒数一个幂次的体积分数把背景 $\beta$ 拉回指数衰减，且每条键的强度至少为 $\beta_\chi-o(1)$。反之，若能证明对每个 $\beta>\beta_\chi$，这种稀薄的周期削弱在充分大周期上仍有无穷磁化率，甚至能只排除 (2) 的质量下界，就可排除中间温带。尚未得到这样的稳定性结论。这里的弱区允许有强的空间相关性，不能当成独立删点。
