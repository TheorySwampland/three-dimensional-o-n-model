# 方环散度的形状导数与平滑选态

**研究定理，推导待复核。** 沿用[恒源折点的方环构造](facet.md#一份分片仿射的势)，假设 $g$ 在 $h>0$ 有折点，左右斜率 $b_-<b_+$。$u$ 是该页的分片仿射函数，记
$$
   b_0=(b_-+b_+)/2,\qquad
   f=b_0\Delta u,\qquad H=h\nabla u,\qquad p=h u .
$$
以下只移动一小片散度，不加实源倾斜。

取区间 $I\Subset(1/2,1)$、$J\Subset(-1,1)$，写 $U=I\times I\times J$。选 $0\le\xi\in C_c^\infty(U)$，
$$
      C_\xi=\int_{I\times J}\xi(s,s,z)\,ds\,dz>0,\quad
      X=\xi(e_y-e_x),\qquad \Phi_\varepsilon=\mathrm{id}+\varepsilon X.
$$
$\varepsilon$ 在本页是无量纲形变参数。小参数下这是全空间微分同胚。在 $U$ 内，$u=\min(x,y)$，$f$ 限于对角面 $x=y$，相对 $ds\,dz$ 为 $-2b_0$。以 $(\Phi_\varepsilon)_\# f$ 表测度推前，另可用支撑半径 $\delta_\varepsilon=o(|\varepsilon|)$ 的非负光滑单位积分核卷积。记任一种结果为 $f_\varepsilon$。

## 结论

两种 $f_\varepsilon$ 都是紧支中性测度，支撑在共同紧集并满足共同面积增长界，且弱收敛至 $f$。有
$$
  \boxed{\quad
    D_t(f_\varepsilon)
       =D_t(f)-h(b_+-b_-)C_\xi|\varepsilon|+o(|\varepsilon|).
       \quad}                                                      \tag{1}
$$
取 $U$ 内满足 $y<x$ 及 $\xi(x,x,z)>0$ 的开区 $U_r$。对任何非负 $\varphi\in C_c^\infty(U_r)$，$\int\varphi=1$，任取相应极小场 $v_\varepsilon$ 均有
$$
    \boxed{\quad
          \lim_{\varepsilon\downarrow0}\langle\varphi e_y,v_\varepsilon\rangle
                     = b_- ,\qquad
          \lim_{\varepsilon\uparrow0}\langle\varphi e_y,v_\varepsilon\rangle
                     = b_+ .
           \quad}                                                   \tag{2}
$$
在 $x<y$ 且 $\xi(y,y,z)>0$ 的开区内，沿 $e_x$ 有相反的选择。卷积版本每个 $\varepsilon\ne0$ 的极小场都由[正则散度唯一性](renormalize.md)唯一给出。故只用平滑的无倾斜散度逼近同一个 $f$，实际响应也可有两个不同极限。

## 任一极小场在两侧的迹

对 $f$ 的极小场 $v$，由[共同校准](calibration.md#共同校准)，在 $U$ 内一定有
$$
         v=
          \begin{cases}
              B_r(x,z)e_y,& y<x,\\
              B_u(y,z)e_x,& x<y .
          \end{cases}                                              \tag{3}
$$
两系数在 $[b_-,b_+]$ 内。确实在每一侧方向已定，开片内部无散度，故剩下的一个分量沿该方向不变。用 Fubini 和一维分布导数为零即可。对 $U$ 内测试分片积分即得
$$
                 B_r(s,z)+B_u(s,z)=2b_0
                 \quad\text{在 }I\times J\text{ 几乎处处}.
$$
因此试形变的一阶项
$$
 \begin{aligned}
   \mathcal L(v)
       &=\int \big[ H\cdot D X\,v-G(H)\operatorname{div}X\big]\\
       &=h\int_{I\times J}
                    (B_r(s,z)-B_u(s,z))\,\xi(s,s,z)\,ds\,dz .
 \end{aligned}                                                      \tag{4}
$$
第二式用 $G(H)$ 在 $U$ 是常数，另在下三角形先积分 $\partial_y\xi$、上三角形先积分 $-\partial_x\xi$。其最小和最大可能值为 $\mp h(b_+-b_-)C_\xi$，按[方环无散改动](facet.md#方环上的无散改动)可在相关的 $r,z$ 上分别取 $k=\mp(b_+-b_-)/2$。为了试算导数，也可任意逼近这些值而保持 $B_r,B_u$ 在开区间内。

## 固定参考域计算

记 $M_\varepsilon=D\Phi_\varepsilon$，$j_\varepsilon=\det M_\varepsilon>0$。对参考域的场 $w$，其流量推前满足
$$
          v(\Phi_\varepsilon(x))
              =j_\varepsilon(x)^{-1} M_\varepsilon(x) w(x).
$$
由对测试函数的链式法则，$\operatorname{div}v=(\Phi_\varepsilon)_\#\operatorname{div}w$。其费用为
$$
             \mathcal E_\varepsilon(w)=
              \int j_\varepsilon A(j_\varepsilon^{-1}M_\varepsilon w).
$$
在未卷积的情形，以 (4) 最后一段开区间内的试场为 $w$。在 $X$ 的支撑内 $A$ 于 $w$ 可微且导数为 $H$，因为 $a$ 在对应半径邻域为斜率 $h$ 的仿射函数。域外不变。微分可由局部 Lipschitz 性支配，得
$$
                 \mathcal E_\varepsilon(w)
                       =D_t(f)+\varepsilon\mathcal L(w)+o_w(|\varepsilon|).
$$
按符号选逼近 (4) 两端的试场即给 (1) 的上界。卷积时把推前场也作同一卷积，Jensen 使费用不增。

对下界，将实际极小场拉回得到 $w_\varepsilon$。所有场在 $L^2$ 一致有界，因上界和全局二次下界。两种 $f_\varepsilon$ 的面积增长界、弱收敛由 $\Phi_\varepsilon$ 及其逆的一致 Lipschitz 性和卷积即得。在任一子列可取弱聚点 $v$，拉回前后弱聚点相同，由紧支光滑测试上的强收敛即可。$v$ 的散度是 $f$，由上界及弱下半连续性必为 $f$ 的极小场。

在 $\mathcal E_\varepsilon$ 中统一用 $H$ 给 Fenchel 下界，
$$
 \begin{aligned}
      D_t(f_\varepsilon)
           &\ge \int[H\cdot M_\varepsilon w_\varepsilon
                                           -j_\varepsilon G(H)]\\
           &=D_t(f)+\varepsilon\mathcal L(w_\varepsilon)
                                      +O(\varepsilon^2+\delta_\varepsilon).
 \end{aligned}                                                       \tag{5}
$$
无卷积时取 $\delta_\varepsilon=0$。这里 $\int H\cdot w_\varepsilon=-\int p\,d((\Phi_\varepsilon^{-1})_\# f_\varepsilon)$，可先卷积紧支 Lipschitz 函数 $p$ 后取极限。与 $-\int p\,df$ 的差至多 $C\delta_\varepsilon|f|(\mathbb R^3)$，因推前、卷积后再拉回，每单位质量的位移至多 $C\delta_\varepsilon$。常数项用 $H\cdot v-G(H)=A(v)$。

$\mathcal L$ 对弱 $L^2$ 连续。结合 (4)、(5) 及上界得 (1)。同时正向形变下任意极限的 $\mathcal L(v)$ 取 (4) 的最小值，反向取最大值。于是对 $\xi(s,s,z)>0$ 的几乎处处 $(s,z)$，$B_r$ 必分别为 $b_-$ 和 $b_+$，$B_u$ 相反。由 (3) 得 (2)。

## 用真实点阵读取

取[互离单位荷的实现](../current/transport.md#只用单位荷实现任意面积增长极限)。对未卷积的两张散度表 $f_\varepsilon,f$，正、负总质量分别相同，因为变换是双射。两份可取相同单位荷数，只改变位置。在卷积版本，也可让所有表中正负点数相同。具体在 Jordan 分解的正负两份上分别推前再卷积，沿用各自总质量作整数分配，即使两份支撑相交，面积界和同一小盒中的空位数仍由两份原总变差共同控制。因而点乘子和真空归一在配分比中完全相消。先固定 $\varepsilon$，对两份未归一配分取对数比除以 $L^3$，依[点阵定理](../current/transport.md#结论)得到 $D_t(f)-D_t(f_\varepsilon)$。再除以 $|\varepsilon|$ 送零即得 $h(b_+-b_-)C_\xi$。

对平滑版本，先在每个固定 $\varepsilon\ne0$ 用[唯一极小场的真实读数](renormalize.md#原点阵的读数)，再取单侧 $\varepsilon\to0$，得到测试 $\varphi e_y$ 的磁通依概率及所有次矩分别趋于 (2) 的两个值。此处没有在原格微分点的位置，也没有交换形变参数和长波极限。
