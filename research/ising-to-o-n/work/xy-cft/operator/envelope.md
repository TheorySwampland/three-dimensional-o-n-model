# 二荷纪录上的正场磁矩

**研究推导，待复核。** 三维最近邻铁磁 XY 在自由态的磁化率端点 $\beta_\chi$。下文不假设磁场有全格距极限。用零场点单位
$$
    g_l=\langle z_0\bar z_{le_1}\rangle,\qquad
    a_l=\sqrt{g_l},\qquad b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle,
                  \qquad d_l=b_l/g_l ,
$$
其中 $z_x=e^{\mathrm i\theta_x}$。设 $s$ 是二进半径，满足
$$
      b_l\le C_0 b_s (s/l)^{\rho_0}\quad(1\le l\le s),
              \qquad 1<\rho_0<3/2 .                                \tag{1}
$$
由[纪录传递 (2)](../winding/record.md)及[固定倍率 (6)](../../non-gaussianity/twoplane/envelope.md)，$X_s=\sum_{x\in Q_s}G_0(0,x)\asymp s^3g_s$，$g_l/g_s\lesssim(s/l)^{\rho_0}$，且 $s$ 的每个固定倍率上两个点单位分别可比。常数允许依赖 $C_0,\rho_0$。固定 $\rho_0<\rho<3/2$，写
$$
             B_l=b_s(s/l)^\rho,\qquad
    D(l)=\sqrt{g_{\lfloor l/4\rfloor}},\qquad \Gamma_l=l^3 B_l .
$$
下标为零的轴值取一，距离均用最大范数。记 $m=\langle z_0\rangle_h>0$、$U=\langle z_0^2\rangle_h$、$G(x,y)=\langle z_x\bar z_y\rangle_h$ 为齐次纵场 $h$ 下的全格读数。$G_0$ 仍指零场。场可接至共同自由点 $\star$，用 $C(P)$ 表示增广图上的复荷矩。

## 结论

存在固定 $\epsilon_0>0$，当 $m\le\epsilon_0a_s$ 时有
$$
 \boxed{\quad
   U\lesssim m^2d_s,\qquad
   k_l:=\langle z_0^2\bar z_{le_1}^2\rangle_h\lesssim B_l^2,\qquad
   \langle z_x^2\bar z_y\rangle_h\lesssim m B_l\quad (|x-y|\ge l).
 \quad}                                                            \tag{2}
$$
其中 $1\le l\le s$。若还有 $m\ge c_*a_s$，则 $U\asymp_{c_*} b_s$。

任取固定数目的普通端及真二荷端，给每一中心选距离 $d_i$，不超过到最近其它中心的距离，下截一、上截 $s$，允许再缩短。表中各点的符号任意。有逐腿上界
$$
       0\le C(P)\lesssim \prod_{\rm 普通}D(d_i)
                                    \prod_{\rm 二荷} B_{d_i}.        \tag{3}
$$
此外若净荷为一，只有一枚普通端 $y$，其余 $k$ 枚均为二荷，全部中心互距至少 $l$，则
$$
                C(P)\lesssim_k m B_l^k .                            \tag{4}
$$
(4) 可把一枚二荷与 $y$ 的间距下限降至 $t\le l$，将相应的一份 $B_l$ 换成 $B_t$，同时右侧至多再乘 $C D(t)/D(l)$。这些上界适用于固定场下充分大的等边周期盒，常数可放大固定倍数。后续作物理矩上界时允许任意余振幅。

## 正场下的逐腿递推

先令 $Z=1+\max_{l\le s}\sqrt{k_l}/B_l$。暂在 (3) 右侧把每枚二荷的费用改为 $Z B_{d_i}$。先取净荷零。采用[首个倍增距离 (2)–(5)](../../non-gaussianity/twoplane/envelope.md)及[逐腿递推 (8)–(10)](../../large-charge/tensorhardy.md)，说明所需的改动。

* 普通腿的跨中心比较以 $G(x,y)\le G_0(x,y)+m^2$ 和 $D(s)^2\ge g_s\ge m^2$ 即得。对长双荷中心 $x_i$，按该文在 $d_i/64$ 以内向小处搜索二进 $r_i$，取 $A_i=g_{r_i}$，使 $g_{r_i/16}\le C_* A_i,\ A_i\ge L D(d_i)^2$，$L$ 随端数预先取大。并有
  $$
            B_{r_i}\,D(d_i)/\sqrt{A_i}\lesssim B_{d_i}.
  $$
  这用连续失败 $j$ 次后 $A_i$ 增长至少 $C_*^j$，而 $B$ 增长至多 $C16^{j\rho}$，取 $C_*>16^{2\rho}$。有界短距离可拆作普通腿，因为 $B_l$ 此时有常数下界。对 $x_i-v_i$ 取沿轴距离 $r_i$ 的辅助偶极，其值介于 $A_i$ 与 $2A_i$。任意组偶极分母可直接用零场下界及 Ginibre。
* 若两伙伴 $u,v$ 距 $x_i$ 都至少 $r_i$，将[轴点链 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)中的 $g(|w-x_i|)$ 换成 $J_w=g_{|w-x_i|}+m^2$，则
  $$
               C(2x_i-u-v)
                 \lesssim Z B_{r_i}\sqrt{J_u J_v}.                 \tag{5}
  $$
  确实反射的单腿平方范数在所需的轴距上由 $J_w$ 上盖，双荷一侧由 $k_{r_i}$ 上盖，面对角面用 $k_{r_i/2}$ 的同阶上盖。中继点分母至少 $A_i$。同向重合轴点一项用 $k_{r_i}\lesssim G(0,r_i e_1)^2$，对 $k_{r_i}$ 的两个上界取几何平均。普通 Wick、四标签式及六标签式均在共同自由点图上使用。特别两枚带辅助腿的异号双荷按该文 (9) 各自反射，$g_{4r_i}\gtrsim A_i$ 由对数凸性，得到共付 $C Z^2 B_{r_i} B_{r_j}\sqrt{A_i A_j}$。
* 因此该文递推的带辅助腿双荷付 $Z B_{r_i}$，裸双荷付 $Z B_{r_i}D(d_i)/\sqrt{A_i}$。后一项用同址固定腿留在第一表中成为孤腿时的 $D(d_i)$，其余各步与[从标签交换到逐腿权](../../large-charge/tensorhardy.md#从标签交换到逐腿权)相同。特别不能在 (5) 中把远处两个 $J$ 都放大成 $A_i$。
* 允许净荷不平衡时，把整表与其平移共轭表放在相距趋于无穷的两处，保留原来的全部距离截断。由正场的[分团极限](../pulse/exchange.md#固定数目标签的上界)两表矩趋于原矩的平方，给出相同上盖。这里先固定 $s,h$ 及原表位置。该分团极限也使固定端数的全格上盖在充分大周期盒中统一成立，方法是取位置子列令每个相对位移固定或趋于无穷，各有限团保留原距离上限。

## 中性二荷与一枚场腿

先在原格用[弱场层的反射 (2)](../amplitude/layer.md#层内的初步比较)于轴距 $s$，得到 $U\lesssim\epsilon_0 Z b_s$。用两端接全场的实色路 $\mu_{hh}$，绝对时间 $T_x$ 和 $T_F=\sum_{x\in F}T_x$。对边长 $l\le s$ 的格盒，任意充分大的固定偶数 $p$，
$$
 \int T_F\,d\mu_{hh}=2|F|U,\qquad
            \int T_F^p\,d\mu_{hh}\lesssim_p (Z\Gamma_l)^p .          \tag{6}
$$
此处与下文均指先取体积上极限。确实对分离 $p$ 点用[交替标记 (6)](../amplitude/layer.md#一条场路穿过多个标记)及暂取 $Z$ 的 (3)，小格集中项用该文分格。三维子格个数为 $O(L^3)$，而 $\Gamma_{l/L}/\Gamma_l=L^{-(3-\rho)}$，故 $p(3-\rho)>3$ 即可用充分大的固定 $L$ 吸收。一般边长用固定倍覆盖。以一阶和 $p$ 阶插值，在距原点 $l/4$ 内的两座相互分离的体窗上平均该文 (5)，由同侧反射缩短得
$$
        k_l\le C B_l^2+C\epsilon_0^{(p-2)/(p-1)} Z^2B_l^2 .
$$
左边的轴距 $l$ 至少是两窗点间的一范数。右边零场项用 (1)，末项 $U^2$ 也已计入。先选 $\epsilon_0$ 足够小就有 $Z\lesssim1$，证明 (3) 和 (6) 中可去 $Z$。

再令 $J=1+\sup_{l\le s,\ |x-y|\ge l} C(2x-y-\star)/(m B_l)$。在 (4) 中补一枚负 $\star$ 腿，将全部距离截短至 $l$，普通腿 $y$ 付 $D(l)$，$\star$ 付 $Jm/D(l)$。对允许一对较近的例外，$y$ 及那枚二荷都改用距离 $t$。仍付同一份 $\star$。说明在此取价下，上面的递推逐步成立。

* 普通孤腿的权至少 $D(l)$，故与 $\star$ 直接互配足够。带辅助点的普通费用 $\sqrt{A_i}$ 亦然。
* 只余一枚二荷时若伙伴为 $\star,w$，令 $v_i$ 为其本地辅助点。给 $w$ 所属的普通费用记 $D_w$。若是自家辅助点，直接用 $J$ 的定义。否则用[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，
  $$
      A_i C(2x_i-w-\star)
        \le G(x_i,w) C(2x_i-v_i-\star)+m C(2x_i-w-v_i)
        \lesssim Jm B_{r_i}\sqrt{A_i}\,D_w .
  $$
  最后一步用 (5) 和普通腿的跨中心上界。因此除以 $A_i$ 后足以由 $B_{r_i}D_w$ 乘 $\star$ 的费用支付。全部交换只有一枚 $\star$，另一份偶极表中没有这枚标签。

所以 (4) 暂时多付一次 $J$，包括一对较近的版本。对一端为 $y$、另一端接全场的真实单路 $\mu_{yh}$，同[场路的固定阶矩](../amplitude/planar.md#场路的固定阶矩)，交替切开 $k$ 枚标记，要求各标记还远离 $y$。三维分格给
$$
   \int T_F^k\,d\mu_{yh}\lesssim_k Jm\Gamma_l^k,\qquad
   \int T_F\,d\mu_{yh}\lesssim_k J^{1/k}m\Gamma_l                    \tag{7}
$$
对充分大固定 $k$。只需普通的 (4) 版本。以 $y$ 距 $x$ 至少 $l$，在 $x$ 附近选同样的首个倍增距离 $r_i$，原截断 $d_i=l$。在距离 $[r_i,2r_i]$ 的三维环中取 $w$。由[一枚标记的实际配偶](../amplitude/planar.md#返回一个标记)和平移、(7)，
$$
 \operatorname{Av}_w C(2x-w-\star)
       \lesssim U m+ C r_i^{-3}\int T_{Q_{2r_i}}\,d\mu_{0h}
       \lesssim_k (1+J^{1/k})m B_{r_i}.
$$
在上一项同号三角中取 $w$ 代替 $v_i$、$y$ 代替外腿。分母仍至少 $c A_i$，$G(x,y)\lesssim D(l)^2$，(5) 的两普通费用至多为 $C\sqrt{A_i}D(l)$。平均、除以 $A_i$，用 $B_{r_i}D(l)/\sqrt{A_i}\lesssim B_l$，得到 $J\lesssim1+J^{1/k}$。有界小 $l$ 可由普通 Wick 的 $C m$ 上盖。这就证明 (4)、(7) 可去 $J$。在轴距 $s$ 用
$U G(0,se_1)\le2m C(2\cdot0-se_1-\star)$ 完成 (2)。

## 一次局部下界

若另一二进半径 $r$ 满足 (1) 中的同一历史条件，且 $m\lesssim a_r$，则在任意固定倍率内
$$
                \langle z_x z_y\rangle_h\lesssim U/d_r
                       \qquad (|x-y|\asymp r).                      \tag{8}
$$
所用常数依赖固定倍率及 $m/a_r$ 的上界。直接用[带背景一访、二访的局部比较 (4)](../amplitude/split.md#一个局部比较)。其所需分离三点下界由[合格壳 (1)](../../embedding/association/harmonic-bridge.md)给出，可在该文取 $\lambda=1/2$。普通行和由 $X_{Cr}\lesssim_C r^3 g_r$，无需所有内档都满足 (1)。

若 $m\ge c_* a_s$，在 (8) 取 $r=s$ 及 $|x-y|=A s$，其中 $A$ 是充分大固定数。由纵向协方差非负及 $2K_h(x,y)\le G_0(x,y)\lesssim g_s/A$，
$\langle z_x z_y\rangle_h\ge m^2-K_h(x,y)\ge m^2/2$，故 $U\gtrsim_{c_*} b_s$。此下界的论证只要求 $c_*a_s\le m\le C_*a_s$，上端常数不必小。

全部结论只在指定半径上成立。特别没有用 (2) 断言满足 $m\asymp a_s$ 的小场就有 $hms^3$ 的正下界。
