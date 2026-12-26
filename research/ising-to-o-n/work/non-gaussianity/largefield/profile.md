# 补偿场下的主模和余重叠

**研究推导，待复核。** 用[补偿磁场](../duplicate/approach.md#参数)的设定和记号。三维零场最近邻球面，固定有限 $N\ge3$，在偶周期磁化率端点先取该温度的偶周期热力学极限，假定 W，沿可积二荷纪录及主磁窗的共同子列。设 $\eta^N\mathbb E e^{U+q_*B}\le C_*$，$q_*\to1$，且
$$
  1/2\le q\le q_* ,\quad q_*-q\ge\delta s,\quad
  s=1-q\ge\tau=\eta^2,\qquad \epsilon=\sqrt{\tau/s}.
$$
这里 $\delta>0$ 固定，$u=\eta h$ 位于给定紧集。记 $Q$ 为权
$e^{qW+s h\cdot(M+M')-s|h|^2}/J_q(h)$ 定的实图，$j_q(u)=s^{N/2}J_q(h)$。写
$$
 X_i=\sqrt{s}(Y_i-v_i h),\qquad V=(X_v+X'_v)/2,\qquad P=I-vv^{\mathsf T}.
$$
$v$ 是单层协方差的正单位主向量。撇号代表第二层。

## 结论

对实对称空间矩阵 $R$ 记
$$
 Z(R)=\sum_{ij}R_{ij}X_i (X'_j)^{\mathsf T},\qquad T(R)=Z(PRP).
$$
允许 $R$ 随图而变，要求 $\sum_j|R_{ij}| v_j\le v_i$。特别可取任意有界格点权的对角阵。设 $G$ 是协方差 $I_N/2$ 的中心高斯。对固定多项式 $F,H$ 有
$$
 \boxed{\quad
  \mathbb E_Q F(V)H(T(R))=
     (\mathbb E F(G))\,\mathbb E_Q H(T(R))
                +O_{F,H}((s+\epsilon)^c) .\quad}                    \tag{1}
$$
$c>0$ 可只依赖固定参数。若读数只用同一组正交色轴上的对角元，(1) 也允许 $H$ 同时依赖固定多个 $R$，此时 $c$ 还依赖所取矩阵数。

这些读数有一致小指数矩。$R\succeq0$ 时，余矩阵 $T(R)$ 任意极限半正定。特别 $s B=\operatorname{tr} T(I)$。在 $s,\epsilon\to0$ 的任一极限中，$V$ 与整个 $T(I)$ 独立。结论在给定 $u$ 处成立，允许 $u$ 随图而变，不必将补偿场积分。

## 余矩阵和弱列

在 $Q$ 的两层起始律上各先加 $h\cdot M$。用 $D_i=Y_i-v_i h$ 写剩下的相互作用，它是 $q\sum_i D_i\cdot D'_i$，差一个常数。若换成 $D^{\mathsf T} A D'$，$A$ 是实矩阵，分子可用 $\|A\| I$ 的分子上控，算子范数用普通欧氏结构。事实上第 $k$ 项是共同 $k$ 阶矩张量与其经 $A^{\otimes k}$ 作用后的内积，除以 $k!$。若 $A$ 在主模块仍为 $qI$ 并保持其正交补，可只对余块作此估计，按两块的次数分开即可。

因此对任意实收缩 $R$，各 $Z(R),T(R)$ 元有一致小指数矩。因为在指数中加任一元的 $t$ 倍，所用范数至多 $q+s|t|$，可用 $J_{q+s|t|}(h)/J_q(h)$ 上控，见[补偿图的界 (2)](../duplicate/approach.md#结论)。当 $R$ 实对称时，将 $T(R)$ 的反对称部分用范数一的实反对称色矩阵 $L$ 测试。对应余块的范数至多 $\sqrt{q^2+s^2t^2}$，于是
$$
    \mathbb E_Q e^{t L:T(R)}
        \le \mathbb E_Q \exp(Cs t^2\operatorname{tr}T(I))
        \le 1+O(s t^2)
$$
对小 $t$ 成立，第一步用两块展开对非负标量系数的单调性。冒号是矩阵元的内积。故该部的二次均值为 $O(s)$。若 $0\preceq R\preceq I$，则对单位色轴 $a$ 有
$$
              \mathbb E_Q e^{-(q/s)a^{\mathsf T} T(R)a}\le1
$$
因为新余块为 $q(I-PRP\otimes aa^{\mathsf T})$ 的限制。负部的一次均值至多 $s/q$，由可数稠密轴即得极限半正定。

对任意确定实单位空间列 $w$，还可用
$$
    \|w^{\mathsf T}X-(w^{\mathsf T}v)V\|_{L^k(Q)}
                    \lesssim_k (s+\epsilon)^c                         \tag{2}
$$
及第二层同式。二次矩的中心部分对正负两列分别用[有号投影 (1)](../harmonic/center.md#结论)，至多 $C(s+\epsilon)$。均值也可控制。在[补偿图的正概率限制 (7)](../duplicate/approach.md#同一场的竖边展开)的证明中，用 $Pw$ 作测试，在辅助场 $a$ 下 $w^{\mathsf T}P(Y-va)$ 一致紧，故可把限制改为 $|w^{\mathsf T}PX|\le C\sqrt{s}$。这仍有一致正概率。因此其均值为 $O(\sqrt{s+\epsilon})$，主模之差用该文的差模式界。高阶矩用[中心化单腿 (3)](center.md#同一图或两份独立图上的重叠)和 $V$ 的小指数平方矩插值。例如对 $k\ge2$ 在 $2$ 和 $2k$ 之间插值会使指数依赖 $k$。下文需要固定的正幂时总是在一次矩代换一项，其余因子用 Cauchy 即可，因而可取二次矩给出的幂。

## 多个色轴的补偿

先读固定一组正交色轴上固定多个 $R_l$ 的对角观测。将 $R_l$ 逐元拆成正负两部，故可取逐元非负，$R_l v\le v$。由对称性 $\|R_l\|\le1$。取一组小实系数 $b=(b_{la})$，置
$$
 A_a=\sum_l b_{la} R_l,\qquad
 d_a=v^{\mathsf T}A_a v,\qquad
 K_b(u)= j_q(u)\mathbb E_Q
     \exp\!\left(\sum_{la} b_{la} Z(R_l)_{aa}\right).
$$
$K_b$ 在固定小复多圆盘内全纯且一致有界，对实参数还有一致正底，由指数矩和 Jensen。这里 $u$ 可取任意固定紧集。

先证对任意轴 $a$ 及固定有界实 $t$，
$$
                K_b(u+\epsilon t e_a)-K_b(u)=O(\epsilon^c)          \tag{3}
$$
在缩小的复多圆盘内一致。为此先限制在实开盒上，满足每个 $l$ 都有
$b_{la}>b_{lj}>0$ 对 $j\ne a$。把指数写回原图，跨层色轴 $j$ 的矩阵是 $qI+s A_j$，两层共同外场是 $s(I-A_j)v h_j$。故任一边都沿 $a$ 占优，且 $(I-A_a)v$ 非负。由[实铁磁图锥定理](../../continuity/cone-source.md#实铁磁图)，固定其它实场，关于 $x=u_a^2$ 有
$$
                 \log K_b(u)=c_0+c_1 x+
                                  \sum_m\log(1+\gamma_m x),
                     \qquad\gamma_m\ge0 .
$$
补偿常数只加仿射项。可先在有限图使用，再按固定观测窗通过极限。此式在固定紧区间有界，故在任一固定紧区间的一阶导数也一致有界。确实在 $0,1,2$ 取二阶差，得 $\sum_m\log((1+\gamma_m)^2/(1+2\gamma_m))\le C$，从而 $\sum_m\gamma_m^2\le C'$。再用弦斜率即可。故在该实开盒上 (3) 有 $O(\epsilon)$。

对每个实参数依次用两常数定理。具体地，在复圆盘中删去该坐标实开区间内一条定长闭线段。内边界上为小量，外边界上有一致界，线段调和测度在更小闭圆盘中有正下界。用在差的模之对数上即可把该参数放到缩小的复圆盘内，只损失固定幂。对所有参数逐个施行，得到 (3)。每根色轴都可独自选初始实盒，最后取共同小复多圆盘。因此 (3) 对任意有界实向量 $t$ 的平移 $\epsilon t$ 都成立，按坐标逐次相加即可。

## 混合矩的分离

用 $K_b$ 在 $u$ 处的被积式表示平移后的积分，额外因子精确为
$$
    \exp\!\left(
      2\sum_a t_a \big\langle (I-A_a)v,(X^a+(X')^a)/2\big\rangle
                   -\sum_a (1-d_a)t_a^2
         \right).
$$
小实 $b$ 下，由 (2) 和 Cauchy，在积分中可将内积换为 $(1-d_a)V_a$，误差 $O(\sqrt{s+\epsilon})$。这里两种线性式都有一致指数矩，来自[单腿界](center.md#同一图或两份独立图上的重叠)、(2) 及主模界。取 $t_a=y_a/(2(1-d_a))$，由 (3) 得
$$
 \mathbb E_Q \exp\!\left(\sum b_{la}Z(R_l)_{aa}+ y\cdot V\right)
     = m(b)\exp\!\left(\sum_a\frac{y_a^2}{4(1-d_a)}\right)
           + O((s+\epsilon)^c),                                    \tag{4}
$$
$m(b)=K_b(u)/j_q(u)$。对小实 $b,y$ 成立，故再次用两常数定理，改小 $c$ 后可取任意固定阶导数在原点的值。

记 $r_l=v^{\mathsf T}R_l v$。在任意固定阶矩中按 (2) 和差模式界可替换
$$
                Z(R_l)_{aa}=T(R_l)_{aa}+r_l V_a^2
                                 +O_{L^1}(\sqrt{s+\epsilon}),
$$
即使乘了其它固定次幂也有同阶误差，每次只需将一根弱列放在二次矩。于是可把 (4) 当作关于 $b$ 的形式幂级数，对两边施行 $\exp(-\sum_a d_a\partial_{y_a}^2)$。固定系数只涉及有限项，左边得到余重叠和 $V$ 的联合矩母函数。右边指数是
$$
      \prod_a(1-d_a)^{1/2}\,
         \mathbb E\exp\!\left(\sum_a d_a G_a^2+y\cdot G\right).
$$
施行该算子后右边成为 $m(b)\prod_a(1-d_a)^{1/2}\,\mathbb E e^{y\cdot G}$。把 $y=0$ 的式子代回即得对角版本的 (1)。

最后对单一 $R$，将 $T(R)$ 与任意固定实对称色矩阵配对，再用其特征基读数。对称部分的所有混合矩由极化恢复。反对称部分已有二次矩界，可直接用 Cauchy 去掉。这就证明 (1)。

## 对压强的含义

若 $s,\epsilon\to0$，沿子列 $sB\Rightarrow H_0$、$j_q(u)\to j$，则 $H_0\ge0$。对每个固定 $r\ge1$ 有
$$
             j_{1-rs}(u)\longrightarrow j\,\mathbb E e^{-(r-1)H_0}.
                                                                    \tag{5}
$$
事实上比值精确为 $r^{N/2}\mathbb E_Q e^{-(r-1)\operatorname{tr} Z(I)}$。对固定 $r>1$ 的任意固定次幂，可按同一比值公式及补偿图的上下界控制其积分。以 (1) 取限，主模给 $r^{-N/2}$ 正好抵消。压强在这个比例区间的变化因而直接测量非负余量的拉普拉斯变换。仅凭 (1) 和 (5) 仍不排除 $H_0$ 有正部，也不排除跨许多比例区间的累积超额。
