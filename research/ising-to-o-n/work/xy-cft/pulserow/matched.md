# 同一个标记段在两种放置中的总增量

**研究推导，待复核。** 用[共同中段的几何和对偶 (4)](segment.md#从两盘分别传递)。在两种水平放置 $lpr,\tilde l p\tilde r$ 中，允许同一组中段形状 $m\le n$，要求它们只改动同一侧。写 $U_m\subset U_n$ 为本次运动的外部，$B$ 为不动外部和尾部之并，$Y=B\vee Z_0$，$Z_0$ 是固定两臂。不同放置用上标 $1,2$。则
$$
                \boxed{\quad
         c(U_m^1,U_n^1;Y^1)=c(U_m^2,U_n^2;Y^2)<\infty .
                     \quad}                                         \tag{1}
$$
该结论对全部等末端片段和允许的任意中间形状成立。全过程不要求光边各自有同样的无穷远仿射背景，也无须先把中段切成两只不同的矩形。

## 只变换一次标架

在每个放置中，以第一个标记盘的运动 $M_l^{-1}$ 撤去前缀。若动下侧，再以 $(q,x,v)\mapsto(a-q,x,a-v)$ 交换两轨，反酉时有限矩阵取复共轭。这些操作均保持互信息。于是本侧两个旧外部成为 $\mathcal F(\Gamma_-(g_b))$，$b=1,2$，两个新外部成为 $\mathcal F(\Gamma_-(g_b+f))$，其中 $f=n_i-m_i\ge0$ 为一份共同增量，$i$ 为所动的一侧。确实 $M_l$ 在 $q=0$ 上把 $x$ 平移 $e_l(0)$，把 $v$ 加上仿射函数 $2b_l x+R b_l^2+c_l$，在 $q=a$ 上用 $e_l(a)$ 和 $2b_l x-R b_l^2+c_l$。撤去时在标记内恰好留下原来的 $m_i,n_i$，在外面留下各自的 Lipschitz 背景。整个横轴上有
$$
        g_1=g_2=m_i\quad\text{于 }(0,T),\qquad
                \operatorname{supp} f\Subset(0,T),
$$
其中 $T=e_p(0)$ 或 $e_p(a)$。经过变换的 $g_b$ 可在远处有一次增长。

以下 $U_b,U_b^+$ 代表变换后的两份旧、新外部，$Y_b$ 代表变换后的测试端。由中段对偶，存在**同一**旧中段代数 $A$，满足
$$
             U_b\vee Y_b=A',\qquad Y_b\subset (U_b^+)' .            \tag{2}
$$
这就是[共同开口 (3)](opening.md#共同开口的费用)。下面先在一个平坦区间内完成 (1)，再作有限次提升的逼近。

## 一次任意横宽的平台上升

固定标记内一个紧区间 $K\Subset(0,T)$，先固定一个允许的参考形状 $j$。只考虑 $m\le n\le j$，另一侧均与 $j$ 相同，本侧在 $K$ 外也同 $j$ 相同。可将 $K$ 放在一个稍大紧区间 $K_1\Subset(0,T)$ 内。有 $\beta_*>0$，仅取决于这两种放置、$K_1$ 和 $j$，使以下比较成立。设 $0<\beta\le\beta_*$，$0\le f\le\beta$，且 $\operatorname{supp} f$ 在一只开区间 $I$ 内，$\overline I\subset J$，$\overline J\subset K_1$，$g_b=c$ 于 $\overline J$ 的邻域。要证此时 (1) 成立；$\beta_*$ 的选取不限制 $I$ 的宽度，也不要求其与 $J$ 的间隙有预先给定的比例。

用 $F_\rho(q,x,v)=(\rho q,x,c+v/\rho)$。先说明可以选择足够小的 $\rho_0>0$，使对
$$
       P_*=J\times(0,4\rho_0\beta),\qquad
       P_*^-=J\times(-4\rho_0\beta,0),\qquad
       T_*=\mathcal F(F_{\rho_0}\operatorname{dev}P_*)
$$
有
$$
           U_b\vee Y_b\subset T_*',\qquad
        \mathcal F(F_{\rho_0}\operatorname{dev}P_*^-)\subset U_b .     \tag{3}
$$
核对与 $Y_b$ 的分离。先在标记轨点上看高度。参考形状在 $K_1$ 的轨点同另一轨、整尾及两臂闭包严格类空，对固定两种放置有共同余量。对臂用[闭包的严格分离](segment.md#中段形状)。对另一轨用严格间隙，对尾用[尾点平方不等式](seam.md#几何与三个等式)及离开端点的正距。这些不等式在未撤标架的坐标中对紧横段成立，横向去无穷时有平方项。取 $\beta_*$ 足够小，轨点高度加 $4\beta_*$ 后仍成立，故可对两种放置共用。比较任意 $c=m_i(x)\le j_i(x)$ 时，同外臂、尾平面点及另一轨比较的间隔平方随本侧高度下降只增不减，因为它们都满足 $q\ge0$。因此 $q=0,x\in\overline J,c\le v\le c+4\beta$ 的整张面板仍符合分离条件。

在 $F_{\rho_0}\operatorname{dev}P_*$ 内横坐标仍在 $J$，且 $0<q<4\rho_0^2\beta$，$c<v<c+4\beta$。选 $\rho_0$ 足够小，严格余量保持。撤标架前后横坐标仅相差一个关于 $q$ 的仿射量，故尾部无穷远的平方控制也保持。与另一轨的类空性给出在其内侧，与闭尾的类空性给出和整个尾部发展类空。与本侧旧外部的分离及负片的包含用 $\overline J$ 的平坦余量，与[平台几何 (3)](plateau.md#一块完全在平面内的开口)相同，允许远处线性增长，由平方项吸收。这就证明 (3)。此处 $\rho_0$ 可依赖具体平台的高度和横向余量。

设 $L_*$ 同时上盖四份新旧剖面的 Lipschitz 常数，减小 $\rho_0$ 使 $\rho_0 L_*<1$。取
$$
 \begin{aligned}
        X_* &=\mathcal F(F_{\rho_0}\operatorname{dev}
                         (I\times(0,2\rho_0\beta))),\\
        G_\rho&=\{(x,z):0<z<\rho f(x)/(1-\rho^2 L_*^2/4)\},\\
        X_\rho&=\mathcal F(F_\rho\operatorname{dev}G_\rho),
                                      \qquad 0<\rho\le\rho_0 .
 \end{aligned}
$$
可有 $X_\rho\subset X_*\subset A$。前一包含可再减小 $\rho_0$，因为撤去 $F_{\rho_0}$ 后两光坐标均在 $(0,2\rho_0\beta)$ 内，而横坐标在离 $I^c$ 有固定正距的 $\operatorname{supp} f$ 内。此时整只影盘在矩形中。后一包含来自 (2)、(3)。由[任意固定比例的薄口 (2)](plateau.md#平面框的任意固定比例)，
$$
                            c(U_b,A';X_*)<\infty .                  \tag{4}
$$

在 $v$ 上先减去 $c$，即得[斜图开口 (6)–(7)](opening.md#沿背景取一张倾斜图)的几何，取 $g=g_b-c$。该证明只用 $g$ 在改动邻域为零及 $g,g+f$ 的 Lipschitz 上界。按[图传播](../armmotion/graph.md)及[直缝删除](../cofinal/exact.md#切开任意有限条直线)，
$$
                 U_b^+\subset U_b\vee X_\rho
                            \subset T_{b,\rho}\cdot U_b^+,
                          \qquad T_{b,\rho}\to1\text{ 强}.
                                                                    \tag{5}
$$
明确地，证明中 $m=w/32$ 改取 $2\beta$，两光坐标上的平移仍取 $2m\rho^2,\,4m(1+L_*^2)\rho^2$。不再使用任何放大横宽的条件。

最后在 $F_\rho^{-1}$ 中比较 $I(\Phi:U_b)$，$\Phi:M_d\to X_\rho$。同一读数的值在 $\mathcal R(I\times(0,2\rho\beta))$ 内，两份旧背景变成 $\rho(g_b-c)$。固定 $H>0$，取 $P=J\times(0,H), P^-=J\times(-H,0)$。对小 $\rho$，$P$ 和 $P^-$ 分别在两种旧切口的正、负侧。确实背景在 $\overline J$ 邻域为零，外面由 $\rho C(1+|x|)$ 上盖绝对值，在 $\overline J$ 与变动部分有正距时被横向平方项除以 $H$ 支配。故两份旧外部撤回后都在 $\mathcal R(P^-),\mathcal R(P)'$ 之间。用[固定框的线性费用](plateau.md#平面框的任意固定比例)，
$$
         \sup_{\Phi:M_d\to X_\rho}
                 |I(\Phi:U_1)-I(\Phi:U_2)|\le C_{I,J,H}\rho\beta .
$$
于是在 (2)、(4)、(5) 上用[同一有限输出的开口比较 (5)](opening.md#共同开口的费用)即证 (1)。该处只须共同矩阵逼近、条件对称性和弱上盖连续性，均已在[物理开集](physical.md#开区中的共同有限输出)上有效。整个比较先固定平台，再送 $\rho$ 到零。

## 公共低平台上的两批阶梯

回到任意 $m\le j$，只变一侧，欲证 (1) 对 $n=j$ 成立。固定严格内部紧区间 $K=[a_0,b_0]$，内部包含 $\operatorname{supp}(j_i-m_i)$。在 $K$ 内所有同一侧的变化，只要其上端不超过 $j$ 且在 $K$ 外与 $j$ 相同，两种放置均有共同常数 $C$ 使
$$
              c(U_u^b,U_v^b;Y^b)
                          \le C\int_K (v_i-u_i),
                      \qquad u\le v\le j,\quad b=1,2.               \tag{6}
$$
用[含有界臂的局部界 (12)](../screening/rail.md#测量端另含远离标记点的有限臂)，最大轨取 $j$，在未移标架的坐标上施用。两侧的横坐标各只平移一个固定量，差值中的仿射项相消。每点都有所需余量，取有限子盖，以非负 Lipschitz 单位分解将 $v_i-u_i$ 分块，逐块相加。所有中间形状仍不超过 $j$，(6) 不依赖它们的斜率。

选常数 $c_0<\inf_K m_i$。对充分小 $\eta>0$，令 $l_\eta=m_i$ 于 $K$ 外及 $K$ 内距端点至多 $\eta$ 处，在距端点至少 $2\eta$ 处取 $c_0$，中间用 $m_i,c_0$ 的 Lipschitz 凸组合。取另一 Lipschitz 截断 $\chi_\eta$，支在距端点至少 $3\eta$ 处，在距端点至少 $4\eta$ 处等于一，值在 $[0,1]$。对 $u=m_i,j_i$ 分别置 $w=\chi_\eta(u-c_0)$ 于 $K$，外面为零。令 $0<\beta<\beta_*$，从 $l_\eta$ 开始，依次加入
$$
                  r_j(w)=\min\{\beta,\,2(w-j\beta-\beta/2)_+\},
                               \qquad j=0,1,\ldots .
$$
此式中 $j$ 只作为整数下标。超过 $\|w\|_\infty/\beta$ 后各项为零。对每一步，增量闭支撑在 $\{w\ge j\beta+\beta/2\}$ 中，故其邻域内 $l_\eta=c_0$ 且前面各项都为 $\beta$。这些项恰构成一平台。若触及多个平台分支，因紧性及严格余量只涉及有限个，可按分支分别加入。于是可对每步用上一节的结论，不必再细分横向宽度。

所有已加项之和均不超过 $w$，最后的和与 $w$ 之差至多 $\beta/2$。这可写 $w=j\beta+s$，$0\le s<\beta$，除 $j$ 个完整项外只剩 $(2s-\beta)_+$。故所得两份末形状 $m^\circ,j^\circ$ 分别不超过 $m,j$，满足
$$
      \int_K(m_i-m_i^\circ)+\int_K(j_i-j_i^\circ)
                         \le C_K(\eta+\beta) .
$$
$C_K$ 可依赖固定剖面和 $c_0$。其余所有变化仍在同一允许形状族内，因为只从参考形状降低，端点邻域不动。将另一侧原样附在 $l_\eta$ 上得共同起点 $l^\circ$。按链式，$c(U_{l^\circ}^b,U_{m^\circ}^b;Y^b)$ 与 $c(U_{l^\circ}^b,U_{j^\circ}^b;Y^b)$ 这两项各自不依赖放置。由 (6) 可在有限量中相减，得
$$
       c(U_m^b,U_j^b;Y^b)
            =c(U_{l^\circ}^b,U_{j^\circ}^b;Y^b)
             -c(U_{l^\circ}^b,U_{m^\circ}^b;Y^b)
             +O_K(\eta+\beta).
$$
送 $\eta,\beta\downarrow0$ 得 (1)。从同一低平台起步使两端都能由下方逼近，不需要对抬升链中的台阶数量给一致界。与 [Ising 的单段细分](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Variation/Subdivide.lean#L49)相比，本文先允许每一步有自己的固定宽高比，因此没有用窄开口的第二层极限。
