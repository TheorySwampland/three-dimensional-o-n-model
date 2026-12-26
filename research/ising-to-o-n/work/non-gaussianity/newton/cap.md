# 在一份固定高度截断起点响应

**研究推导，待复核。** 沿用[从体窗走向单点](forward.md)的三维零场最近邻球面模型、偶周期磁化率端点、极限次序及记号，固定有限整数 $N\ge3$。只在起点响应低于一份磁窗单位时才观察它的下降。与[看活动点和起点之比](../returnpath/logarithm.md)不同，这里桥从窗出发，单点 $y$ 在整条路的末端。以下给出
$$
          \boxed{\qquad 25p\ge 9+12x,\qquad
                   x=2\ \Longrightarrow\ p\ge33/25 .\qquad}        \tag{1}
$$
还可去掉[此前的逐尺度包络界 (8)](forward.md#逐尺度与计数)中的对数。与该界的 $p\ge x/2+6/19$ 对比，(1) 在 $x\le2$ 时均较强。本页不用[双角比较中的子窗](filter.md)或 W。

## 截断后的下降

在 $X_R\le C_0 R^3 g_R$ 的充分大二进半径，记 $A=\sqrt{X_R/R^3}$，$B_D=\max_{l\le D}(l/D)^2 b_l$。取 $y=0$ 和 $F=\mathbf1_{Q_R}/(R^3 A)$。从 $F$ 走至 $y$，在留盒的角桥上观察
$$
                \min\{G_r(y,F),A\}.
$$
这里 $r$ 是当前平面平方振幅。这个截断仍在留盒的未归一桥积分中给出至少 $c A^2$ 的初值。确实记给定初始振幅 $a$ 后的留盒质量为 $w$，则 $w\le G_a(y,F)$ 且 $\mathbb E_a w\ge c_0 A$，可取 $0<c_0\le1$。[六面出盒估计](forward.md#单个尺度)只用于后式。由 $\mathbb E_a[w\mathbf1_{\{w\ge c_0 A/2\}}]\ge c_0A/2$ 得所需下界。末值如前至多付 $C B_R$。

按[原切口 (4)](forward.md#单个尺度)，在 $k\ne y$ 的真实停留内读角图变量
$$
    t=r_k,\quad g=G_r(k,y),\quad h=G_r(k,F),\quad m=G_r(y,F),\qquad
    C_{ab}=\widehat{z_k^{a+b}\bar z_y^{\,a}\bar z_F^{\,b}},
             \quad J=C_{11},\quad K=C_{20}.
$$
只须在 $m\le A$ 时上控变化率，因为截断函数沿路径绝对连续。除显式窗腿外，须积分的项仍为 $Jg/t^2$，其中 $g$ 是续段质量。

由[整数荷的双角比较](../slow/angle.md#有限图)有
$$
          g^4\le K,\qquad J^2g^2\le C_{21} h,\qquad
                          g^2 h^2\le Jm.
$$
后两项各先固定一根窗腿，取和、差荷后用 Cauchy 求和。实际半径多余的因子至多一。将中式平方再乘末式，约去 $Jh^2$，得 $J^3g^6\le C_{21}^2 m$。若 $h=0$ 则 $J=0$，其余零值亦直接。于是
$$
 \boxed{\qquad
 \mathbf1_{\{m\le A\}}\frac{Jg}{t^2}
    \le A^{1/10}
      \left(\frac J{t^2}\right)^{7/10}
      \left(\frac K{t^2}\right)^{1/10}
      \left(\frac{C_{21}}{t^3}\right)^{1/5}.
             \qquad}                                                \tag{2}
$$
确实 $Jg=J^{7/10}(g^4)^{1/10}(J^3g^6)^{1/10}$。逆幂只须二次，右侧总共给了 $11/5$ 次。

## 合计

写 $D=|k-y|_\infty\wedge R,\ B=B_R,\ L=B_D,\ u=G(k,y)$。$d\Lambda_k$ 为前段 $F\to k$ 和当前振幅的测度。由[积回前段 (5)–(7)](forward.md#物理表上的几种同号腿)，三份单表分别给 $B L,\ A L^3/u,\ B L^3/u$。所以 (2) 的积分至多
$$
 \begin{aligned}
     C A^{1/10}(B L)^{7/10}
           (A L^3/u)^{1/10}(B L^3/u)^{1/5}
       &= C A^{1/5}B^{9/10} L^{8/5}u^{-3/10}\\
       &\lesssim A^{-2/5}B^{9/10} L^{8/5}(D/R)^{3/10}.
 \end{aligned}
$$
这里 $u\gtrsim(R/D)A^2$。显式窗腿和 $k=y$ 两项按原证合计仍至多 $C B_R$。故有
$$
 \begin{aligned}
    A^2&\lesssim B_R+A^{-2/5} B_R^{9/10}
                \sum_{\substack{D\le R\\ D\ {\rm 二进}}}
                       D^3(D/R)^{3/10}B_D^{8/5}\\
       &\lesssim B_R+R^3 A^{-2/5} B_R^{5/2} .                     \tag{3}
 \end{aligned}
$$
在 $B_D\le (R/D)^2 B_R$ 后尚留 $(D/R)^{1/10}$。若第二项达到左侧固定比例，则 $B_R\gtrsim R^{-6/5}A^{24/25}$。若第一项达到，则 $B_R\gtrsim A^2$，因 $A\gtrsim R^{-1}$ 亦有同一结论。等价地
$$
      \boxed{\qquad R^3 B_R\gtrsim R^{9/25} X_R^{12/25} .\qquad}    \tag{4}
$$

取[磁历史纪录子列](axis.md#指数)和 $p\ge1$，(4) 即给 (1)。若要在每个满足 $X_R\le C_0 R^3g_R$ 的尺度使用真实 $b_R$，[从包络到真值](count.md#逐尺度下界)还须在右侧乘 $(X_R/R^2)^2[\log(2R)]^{-C}$。当 $x=2$，同页[纪录计数 (2)](count.md#在同一批磁尺度上计数)中的 $19/11$ 可降到 $42/25$，相同平坦度要求下仍成立。相应地[相对能量 (1)](energy.md#一张确定窗与一条普通桥)及[先平滑的版本](neighborhood.md#先作空间平均仍需大能量)允许任意 $\xi<4/21$，因为 $(2-\rho)/\rho\to4/21$ 于 $\rho\downarrow42/25$。本页未得到可积二荷纪录。
