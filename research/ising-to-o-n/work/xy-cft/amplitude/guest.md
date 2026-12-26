# 普通端至纵场的真路在中间标记以后的两侧首达

**研究推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，假设[非零全格距磁极限](../normalization.md)。在全格保留全部普通边。非负第一轴场 $h$ 支在第三坐标为 $\pm N$ 的两张平面上，可仅在其中一部分点取非零值，先取有限支撑。用最大范数，$x,a\in Q_{\lfloor N/100\rfloor}$，$A=|a-x|\ge1$。设
$$
          W=W_{\lfloor N/16\rfloor},\qquad A\le S\le N/1000,\qquad
                              W\le\epsilon_0 a_S
$$
其中 $W_r$ 是全正外边界的中心磁化，$a_r^2=g_r$ 是全格零场复二点轴值，$b_r^2$ 是二荷轴值，$d_r=b_r/g_r$，$\Gamma_r=r^3 b_r$。$\mu_{ah,h}$ 是[单份实色横向路](../arm/vacuum.md#记号与抽路)，从 $a$ 到全部场腿，质量为 $m_a=\langle X_a\rangle_h$。

在 $x$ 的时间切口 $v$ 沿两侧读至距 $x$ 为 $A$ 的首次到达，记此前实际时间之小者为 $S(v)$。设
$$
          q=2\Delta,\qquad \alpha=D_2-q,\qquad
          V(t)=\int\!\!\int_{\{x_v=x\}}
                \mathbf1_{\{S(v)\le t\Gamma_A\}}\,dv\,d\mu_{ah,h}.
$$
以下把贴近标记的晚返部分单独估计。给 $100A\le L\le S/10$，从 $a$ 一侧开始读，首次到达距 $x$ 为 $L$ 的位置以后的 $x$ 处实际时间记为 $T_x^{\rm late}$。则
$$
 \boxed{\qquad
        \int T_x^{\rm late}d\mu_{ah,h}
          \lesssim W b_A\left[\sqrt{b_L/b_A}
                           +\log(2S)\sqrt{b_S/b_A}\right].
 \qquad}                                                            \tag{1}
$$

## 先读短臂

在所计的 $x$ 处切开时间，将通向 $a$ 的一臂反读，两臂以同号正腿出发，另一臂接场。第一臂读到距 $x$ 为 $\lfloor A/4\rfloor$，出口 $z$，带场前缀传递权为 $d\nu$，余振幅为 $p$。$A<8$ 时不读前缀，取 $z=x$。在余图记 $m_p,G_p,C_p$ 为磁化、点积和复荷矩，均含振幅。只为本文约定 $B_p$ 为**撤场**的余振幅复二点，$p$ 不变。于是
$$
 \int T_x^{\rm late}\,d\mu_{ah,h}
        \lesssim\int m_p(x)\,
             \mu_{za}^{p,0}\{\text{到达 }x+\partial Q_L\}\,d\nu,
$$
右侧普通桥已在撤场的全格计算。确实先读完 $z\to a$，剩余场腿总量至多 $m_p(x)$。对 $z\to a$ 逐路撤场，余下有限图补齐到全格时，普通桥总质量不减，所有留在 $x+Q_{L-1}$ 的步列质量却不增，故离盒质量不减。这一步没有使用对外出步列的逐条增边比较。

按[局部镜像的推远](first.md#保留小盒削弱的镜像)，离盒质量至多
$$
            \sum_{r,\nu'} B_p(z,w_{r,\nu'}),
        \qquad r=L,\lceil3L/2\rceil,\ldots ,
$$
$\nu'$ 为六个带号坐标方向。镜像 $w$ 距 $x$ 为 $r$ 的固定倍数，并可使它距两个场面均至少 $N/16$。在第三方向用距 $x$ 为 $\lfloor4r/5\rfloor$ 或 $\lfloor19r/20\rfloor$ 的镜面。可能靠近其中一张场面时 $r\ge0.45 N$，两种镜像相隔至少 $0.13 N$，足以选取，有界小尺度可另行放大常数。令
$$
           J(w)=\int B_p(z,w)m_p(x)\,d\nu .
$$
始终有 $J(w)\lesssim W g_r$，因为 $m_p(x)\le W$，而 $d\nu$ 按[前缀配分比](../arm/vacuum.md#记号与抽路)可增至撤场的前缀权，接回 $w$ 即得。

## 镜像可以远于场面

在原场图上保持实际场端 $\star$，令
$$
           J'(w)=\int G_p(z,w)m_p(x)\,d\nu .
$$
有 $J\le J'$。由[双份 Ginibre](../../infrared/charged.md#证明)和复 Wick，
$$
 \begin{aligned}
   J'(w)^2
     &\le \int C_p(z+x-w)\,d\nu
                       \int C_p(z-x-w)\,d\nu\\
     &\le C(2x-w)\left[J'(w)+W\int G_p(z,x)\,d\nu\right].
 \end{aligned}
$$
第一行各场端由净荷补足，第二行中 $C(2x-w)$ 为未削弱场图复矩。确实在第一因子从一枚 $x$ 朝向 $w$ 或场腿读相同前缀，不会先遇终端。第二因子用 $m_p(w)\le W$。按
$G_p(z,x)=2\langle Y_zY_x\rangle_p+C_p(z+x)$，后项积回前缀给 $U_x=C(2x)$，前项积回给到过半径 $\lfloor A/4\rfloor$ 的实路，撤场后用同点触面。故
$$
            \int G_p(z,x)\,d\nu\lesssim b_A+W^2d_S\lesssim b_A.
$$
这里用了[内区同号矩 (1)](face.md)。

置 $j=\min(r,S)$。即使 $w$ 在内区之外，仍有
$$
                        C(2x-w)\lesssim W b_j .
$$
事实上用[一枚中间点 (3)–(5)](face.md#通过一个中间端换位)，取 $v=x+j e_1$，$K(x,v)\gtrsim g_j$，$K(x,w)\lesssim g_j$，
$B_x(v,w)\lesssim b_j g_j$，$B_x(h,v)\lesssim W b_j$。于是 $B_x(h,w)\lesssim W b_j$。其余项 $U_x m_w\lesssim W^3d_S\lesssim W b_j$。只在最后用了 $w$ 到两张场面的间隔。

故 $J(w)\lesssim W\sqrt{b_j b_A}$。$r\le S$ 的各层按几何级数求和，$S<r\le S^3$ 只有 $O(\log(2S))$ 层，更远用 $J(w)\lesssim Wg_r$ 直接求和即得 (1)。各估计对场强和两张面内的支撑大小一致。可先取有限图穷竭上极限，再取平面场的覆盖或强场极限。反射只用于撤场的普通桥。

在全平移不变的齐次场，若把标记前缀限为未触及场腿，则积分 $C(2x-w)$ 的等式改为上界；上式本身仍需 $h$ 不在前段出口以前出现的条件或相应筛选。这里仅陈述两面几何的结论。
