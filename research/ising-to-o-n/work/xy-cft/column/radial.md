# 一层磁窗任意非负径向级数的低能谱权

**原格条件推导，待复核。** 采用[面场与矩](plane.md)及[大荷投影](projection.md)的三维最近邻临界自由柱。假设 W 和齐次磁化上界 $M(h_s)\lesssim a_s$，$h_s=1/(s^3a_s)$。取无界曲率纪录 $R,T$，$q\asymp T$、$E\le C_0q/R$。在一层上选任意满足 $\max f_i\le C_1/R^2$ 的概率表。设
$$
    Z_f=\sum_i f_i z_i,\qquad F=Z_f^q\sum_{k\ge0} c_k |Z_f|^{2k},
             \quad c_k\ge0,\qquad 0<\|F\psi_0\|_2<\infty .
$$

## 结论

对任意 $0<\nu<(D_2-\Delta)/6$ 一致有
$$
        \boxed{\qquad
       \|\Pi(E)F\psi_0\|_2\le (C_\nu T^{-\nu})^q\|F\psi_0\|_2 .
                   \qquad}                                         \tag{1}
$$
例如[单层真实场的第 $q$ 谐波](field.md)对这种分散的 $f$ 可以用**任意** $\eta$。这里归一化用该谐波的真空二范数。当 $\eta$ 远过面场的自然剂量时，这个范数可能极大。因而 (1) 本身不给两张任意强场层之间的角曲率上界。

## 有限个反号对

设 $F_k=Z_f^{q+k}\bar Z_f^k$，$D_j=\|Z_f\|_{L^j(\pi)}$。如[单硬层比较](projection.md#只读一张硬层)，用 $\langle\cdot\rangle_v$ 表距此层 $R$ 处全正时的期望，$w=W_{\lfloor\lfloor R/2\rfloor/8\rfloor}$。有
$$
 \begin{aligned}
     \langle F_k\rangle_v
         &\le {q+k\choose q}\,\langle Z_f^q\rangle_v
                                  \langle |Z_f|^{2k}\rangle_v,\\
     \langle |Z_f|^{2k}\rangle_v
         &\le\sum_{j=0}^k {k\choose j}^2
                       w^{2j}\mathbb E_\pi |Z_f|^{2k-2j}
          \le (D_{2q+4k}+w)^{2k}.                                \tag{2}
 \end{aligned}
$$
第一行因[实色单腿展开](../../large-charge/fieldpair.md#实场下的单腿抽取)中同号腿不直连，故至少有 $q$ 枚正腿实际接到场。选择这 $q$ 枚先抽出，在余图对其余腿使用 Ginibre 恢复原图。第二行先按两种符号各有几枚腿接到场分类，选出各 $j$ 枚。先抽这 $2j$ 条路，每条到场的质量至多 $w$。留给其余标签的只有互配，每组指定配偶可撤场，放开互配约束后在零场用 Ginibre 恢复原图。此步先以非负有限场固定时间 $R$ 的层，再取全正极限，故撤场后为同一真空律。最后用各阶范数递增和二项式平方。

取 $r=\lfloor R/\sqrt q\rfloor$，$s\asymp R/T^{1/3}$ 为[改善单臂](projection.md#用有限场改善单臂)中的小固定倍。则 $w\le\epsilon_0a_s$。取 $\nu<\nu'<(D_2-\Delta)/6$，由[分片同号估计 (7)](projection.md#把全部标签放在同一层)与[整层范数下界](norm.md)，
$$
     \langle Z_f^q\rangle_v^{1/q}/D_{2q+4k}\le C T^{-\nu'},
                \qquad w/D_{2q+4k}\le C T^{-\sigma}
$$
其中 $\sigma>0$ 固定。令 $K=\lceil q\log^2(2q)\rceil$。对 $k<K$，由 $\|F_k\psi_0\|_2=D_{2q+4k}^{q+2k}$、单硬层比较及 (2)，
$$
 \begin{aligned}
     \frac{\|\Pi(E)F_k\psi_0\|_2}{\|F_k\psi_0\|_2}
       &\le e^{RE}{q+k\choose q}(C T^{-\nu'})^q
                         \exp(Ck T^{-\sigma})\\
       &\le (C_\nu T^{-\nu})^q .
 \end{aligned}
$$
这里二项式至多为 $[C\log^2(2q)]^q$，可在 $\nu'-\nu$ 中吸收。

## 所有更高项一同估计

先截断为有限多项式，高阶部分 $F_>=\sum_{k\ge K}c_k F_k$。对任一非负函数 $g$，
$$
                     \langle g\rangle_v\le e^{C T}\mathbb E_\pi g .
                                                                        \tag{3}
$$
事实上在时间零固定角表，距它 $R$ 处的全正密度在这张表也全正时最大。先用有限正场近似全正事件，按[任意角度的比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)对其非负 Fourier 展开逐项应用，再取极限。两张全正层的联合密度相对真实单层边缘密度乘积至多为 $\exp(2\log(2)t_R)$，见[对齐归一化 (4)](../../lee/spectrum.md#对齐边界的精确归一化)。$t_R$ 此处是同一横截面、间隔 $R$ 时的曲率，由[短柱分片](../../lee/spectrum.md#较短柱体与纪录半径)有 $t_R\lesssim T$。

令 $X=|Z_f|,\ p=q+2K$。则 $|F_>|=X^p G(X)$，其中 $G\ge0$ 不减。若高阶部分非零，有
$$
    \frac{\mathbb E_\pi |F_>|}{\|F_>\psi_0\|_2}
             \le \frac{\mathbb E_\pi X^p}{(\mathbb E_\pi X^{2p})^{1/2}}
             \le e^{-cp}.
$$
首步因按 $X^p$ 加权以后再用 $X^p$ 加权，只会提高 $G$ 的平均，再用 Cauchy 即可。次步是[两阶严格分离 (5)](plane.md#两个矩阶的严格分离)，$p\lesssim R\log^2(2R)\le R^2$ 对充分大 $R$ 成立。故由单硬层的模上界及 (3)，
$$
      \|\Pi(E)F_>\psi_0\|_2\le e^{RE+CT-cp}\|F_>\psi_0\|_2 .
$$
只在这最后一步使用单层各阶范数上界，实际只需 (5) 中相应矩阶的齐次输入。

因为各项有同一相位且系数非负，$c_k\|F_k\psi_0\|_2$ 和 $\|F_>\psi_0\|_2$ 各自至多为完整范数。对 $K+1$ 项用三角不等式，$K+1$ 可吸收入 $C_\nu^q$ 中。最后在真空 $L^2$ 中撤掉截断即得 (1)。
