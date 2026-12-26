# 同场附加路只需放过多数分层小盒

**原格推导，待复核。** 取[全正一荷的次一次费用](aperture.md)中的 W、H、有限图、$\mu,h,x,F,L,\Lambda_L(r)$、$2\Delta=q$ 与全部几何记号。把选阶参数 $A$ 的上限去掉。

## 结论

对任意 $A>2-q,\ E>A,\ 0<\delta<A-(2-q)$，有
$$
 \boxed{\qquad
            m_h(x)\le C\,[K^E+K^{-\delta}\Lambda_L(r)]\,
                                           \frac{G(x,F)}{a_s},
             \qquad K_0\le K\le s/s_0,\quad r=\lfloor s/K\rfloor .
 \qquad}                                                            \tag{1}
$$
特别对任意固定 $\rho>1/2$、$\theta>0$，
$$
 \boxed{\qquad
             m_{Q_s}(x)\le C_{\rho,\theta}
                          \Lambda_{\le\theta s}^{\,\rho}\,
                                      \frac{G(x,F)}{a_s} .
 \qquad}                                                            \tag{2}
$$
上式指 $Q_s$ 全硬钉正，允许 $x$ 有实际振幅。与[此前的 (2)](aperture.md#结论)一样，图在 $Q_{4s}$ 内完整，$x\notin Q_{3s}$，$F$ 是 $Q_{3s}$ 上均匀概率。将 $A$ 取得充分大，$E$ 及 $\delta$ 取到各自门槛附近，就有 $E/(E+\delta)<\rho$，故 (1) 仍按[相同的取档](aperture.md#合计)推出 (2)。

只需改动[保留完整小盒](aperture.md#保留完整小盒)那一步。取 $0<\eta<1/6$ 充分小，照该页 (3)–(9) 为每座较大的格块 $D$ 取 $U_D,k$，$d=\lfloor sK^{-\eta}\rfloor$。阶数上限 $m$ 可以依赖 $A,\eta$，选在 $K_0$ 以前。仍有
$$
                 F_k=C_h(kU_D)\ge a_d^k K^{-Ak}.
                                                                    \tag{3}
$$
$U_D$ 的各次出现按不同标签独立求和。

## 沿一枚真路选盒

对给定的一条从 $x$ 到场的实际路，在 $3s/2$ 与 $2s$ 之间取间距 $10r$ 的整数半径。各取实际路首次到达相应半径的点，再确定一座含该点的 $J$ 及它所属的 $D$，具体并列规则任取。所得盒彼此不同，至少 $cK$ 座。每个 $D$ 中选出的盒表记为 $\mathcal J_D$，可以依赖整条真路。因为所取半径有间隔，盒心 $\xi_J$ 满足
$$
      \#\{J\in\mathcal J_D:|\xi_J-z|_\infty\le l\}
                         \lesssim 1+l/r,\qquad z\in\mathbb Z^3.     \tag{4}
$$
下面先固定整条真路，按扣去它的实际用时后的图再读附加路。

丢弃 $|\mathcal J_D|<K^{1/2}$ 的 $D$。至多丢去 $C K^{3\eta+1/2}$ 座 $J$，因而仍至少有 $c'K$ 座。对余下任一 $D$，在真路满足该格块的 $\mathcal A_D=\{\widehat F_k\ge F_k/2\}$ 时，把 $\widehat F_k$ 展成附加路的未归一测度 $\widehat\nu$。其中各附加路都从 $U_D$ 到场。令 $N$ 为有至少一条附加路碰到 $L'J$ 的所选盒数。要证
$$
               \widehat\nu\{N>|\mathcal J_D|/2\}\le F_k/4 .         \tag{5}
$$
即使真路在此格块不满足 $\mathcal A_D$，(5) 作为绝对上界仍成立。

## 在当前余图上的多次访问

固定一枚起点 $u\in D^+$，取任意进一步削弱的图，从 $u$ 到场的单条实色横路记为 $\mu'_u$，$N'$ 是它碰到的 $L'J$ 的个数，$J\in\mathcal J_D$。对每个固定正整数 $n$ 有
$$
                \int (N')^n\,d\mu'_u
                              \le C_n a_r(1+\log K)^n .            \tag{6}
$$

按[首次到达共同自由点](../pressure/ghost.md#在共同自由点停下)，可在增广图上给到 $\star$ 的普通桥计数。距 $u$ 不到 $2r$ 的目标由 (4) 只有固定个数，当前桥质量至多 $m_h(u)\lesssim a_s$。其余按 $l\le|\xi_J-u|_\infty<2l$ 分组，$l=2^j r$，$j\ge1$，至 $l=O(d)$ 为止。

在同一组内取 $n$ 个目标，允许重复。由[普通桥多次访问 (1)](../report/route.md#多次访问估计)及该页 (5) 对单个普通端的附加因子，同时访问的质量至多
$$
      C_n a_l(r/l)^{2\gamma}
          \prod_{\{i,j\}\in\mathscr T}
             \left(\frac{r}{r\vee|\xi_{J_i}-\xi_{J_j}|_\infty}
                                                     \right)^{2\gamma}.
$$
$\mathscr T$ 取最小生成树。$\star$ 在各目标的小固定倍 $l$ 邻域之外，$u$ 自身同量级邻域仅有原格边，场支距此处至少固定倍 $s$，故只保留 $u$ 给出的一份 $a_l$。$L'$ 固定，半径从 $r$ 增至 $L'r$ 只改常数。重复时合并后再接回零距离的边。

对所有带标签的树求和作上界。每次去掉一片叶子时，固定其父节点，该叶子的一行和由 (4) 至多为 $C\sum_{j\ge0} 2^{j(1-2\gamma)}<\infty$。根有 $O(l/r)$ 种选择，吸入 $(r/l)^{2\gamma}$。所以该组内的 $n$ 次矩至多 $C_n a_l\lesssim C_n a_r$，取 $L^n$ 三角即得 (6)。整个证明在固定真路以后作，未对所有可能的随机表取并。

$k=0$ 时 (5) 成立。若 $k\ge1$，在 $N>|\mathcal J_D|/2$ 时有一条附加路至少碰到 $K^{1/2}/(2k)$ 个目标。指定这条先读，(6) 用于它，其余路总量至多 $F_{k-1}$。由[选阶的相邻比 (7)](aperture.md#取阶及其实际配对)，
$$
 \frac{\widehat\nu\{N>|\mathcal J_D|/2\}}{F_k}
       \le C_{n,m}K^{-n/2}(1+\log K)^n a_r\frac{F_{k-1}}{F_k}
       \le C'_{n,m} K^{-n/2+A+1}(1+\log K)^n .
$$
这里 $a_r/a_d\lesssim K$。取 $n>2(A+2)$、再取 $K_0$ 足够大，即得 (5)。

## 每座盒分别改换次序

若真路满足全部 $\mathcal A_D$，对每个保留的 $D$，由 (5) 得
$$
 \sum_{J\in\mathcal J_D}\frac1{F_k}\,
     \widehat\nu\{\text{全部附加路避开 }L'J\}
                       \ge |\mathcal J_D|/8 .
$$
确实余下的附加路配置质量至少 $F_k/4$，每份给至少一半的所选目标。合计、对真路积分，再把左边的入选要求放宽成真路触及 $J$，得
$$
      c K \mu\left(\bigcap_D\mathcal A_D\right)
         \le\sum_D\sum_{J\text{ 属于 }D}
             \frac1{F_k}\int\mu^p\{\text{路碰 }J\}\,d\nu_J .
$$
$\nu_J$ 是改成先读附加路、保留它们全避开 $L'J$ 的未归一测度，$p$ 是其余振幅。这里已经放开真路上的其余全部筛选，而且每座 $J$ 各用自己的保护事件。接下来的右侧估计完全用[真实一访后的求和 (11)](aperture.md#保留完整小盒)的证明。对每个格块得 $\Lambda_L(r)S_D a_d K^{-A}/g_r$ 的常数倍。加回 (9) 的例外，按该文末节合计，即得 (1)。
