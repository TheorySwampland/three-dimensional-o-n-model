# 有序 GG 的任意非中性选相实验

**研究推导，待复核。** 利用[相距任意远的实际荷团](scatter.md)，去掉[用每团独立的选相期望](compare.md#用每团独立的选相期望)中关于规范侧点数和逐点极限的附加要求。仍需原格单位荷的有序条件。第一步还给出无需第二次放大的固定尺度变分律。

## 含任意总荷的一份表

在[逐层单侧真空及条件 (H)](packet.md#结论)下，取原齐次 GG，$t_N\to t$，$\epsilon=d5^{-N}$。单团 $Q$ 为任何非必然中性的有限整数格表。对每个充分细的固定层以[不变投影 (1)–(2)](isolated.md#固定层的操作)作选相。具体地，$l=\sum_x Q(x)$，$\mathscr U_l$ 是不变相位，令
$$
          z_N^+(Q)=\mathbb E\!\left[
                     \exp(i\sum_x Q(x)\theta_x)\overline{\mathscr U_l}
                                   \right]
               =\frac{\mathcal A_N(Q)}
                          {\prod_{x:Q(x)\ne0}\mathcal Z_{Q(x),N}}>0 .
$$
单点取 $a^{\rm bare}_{l,N}=z_N^+(l\delta_0)=A_{l,N}/\mathcal Z_{l,N}$，$a^{\rm bare}_{0,N}=1$。归一真实磁通概率记为 $\Pr_{N,Q,\infty}$。每个固定层先送体积，再把一枚反荷 $-l$ 送至无穷远，其裸配分除以 $a^{\rm bare}_{l,N}$ 恰给 $z_N^+(Q)$。无选相的周期格只使用中性表。

令 $N,L\to\infty$ 任意联动。设
$$
    \|Q\|_1\le M L^2,\quad\operatorname{supp}Q\subset B_{ML},\qquad
    \rho_{N,L}=L^{-2}\sum_x Q(x)\delta_{x/L}
                                        \rightharpoonup\rho .
$$
用[确定乘子 $R^J_N$](finite.md#一个只读自身-coulomb-场的换算)及[单团泛函 $\mathcal F$](decompose.md#归一和结论)，写
$$
        V(F)=L^{-3}J_N(F(\cdot/L)),\qquad
        \Xi^+_{N,Q}=
             e^{R^J_N(Q)}z_N^+(Q)\operatorname{Law}_{N,Q,\infty}(V).
$$
则有
$$
 \boxed{\quad
  \begin{aligned}
    \lim L^{-3}\log\int e^{L^3 v(F)}\,d\Xi^+_{N,Q}
            &=\max_v\{v(F)-\mathcal F_{1,\rho}(v)\},\\
    \limsup L^{-3}\log\Xi^+_{N,Q}(K)&\le-\inf_K\mathcal F_{1,\rho},\\
    \liminf L^{-3}\log\Xi^+_{N,Q}(O)&\ge-\inf_O\mathcal F_{1,\rho}.
  \end{aligned}\quad}                                               \tag{1}
$$
在强缓增分布空间读闭集 $K$ 和开集 $O$，$F$ 为实 Schwartz 一形式。允许实倾斜，也可用 $R_N^0$ 与 $\mathcal E^0_\rho$ 这一对[质量无关的乘子及费用](finite.md#单团费用)，其中仅乘子与 $t$ 无关。特别
$$
         -L^{-3}\big[R^J_N(Q)+\log z_N^+(Q)\big]
                             \longrightarrow c_{1,\rho}
                                      =\min_v\mathcal F_{1,\rho}(v).
                                                                    \tag{2}
$$
该式对满足前两项界的全部格表有一致读法，右端代入 $\rho_{N,L}$ 即可。确实由[最小值的连续性](decompose.md#固定放大因子)及测度球的弱星紧性，任一违例列都可抽出与 (2) 矛盾的子列。

## 扣掉无穷远的反荷

令 $b=\rho(\mathbb R^3)$，有 $l/L^2\to b$，允许 $b=0$。先证
$$
       L^{-3}\left[R^J_N(l\delta_0)+\log a^{\rm bare}_{l,N}\right]
                                             \longrightarrow0 .    \tag{3}
$$
取两个相反的 $l,-l$，在每个固定层将物理距离选到至少 $L^2$，并使两点裸配分相对 $(a^{\rm bare}_{l,N})^2$ 的误差不超过 $1/L$。这是可行的，因为每个整数的[平台](isolated.md#固定层的操作)都严格正。由[任意远距式 (1)](scatter.md#结论)对这两个单团取零窗，(3) 左端的两倍趋于 $-2c_{1,b\delta_0}$。而 $c_{1,b\delta_0}=0$。例如在 $b\ne0$ 时由[单点极小场](packet.md#单点的唯一极小场)，也可直接看 $\nabla J(U_{b\delta_0})$ 是平方可积径向梯度，与无散变分正交，故 $u=0$ 为极小解。$b=0$ 时立即成立。此论证对有界或缓慢增长的 $l$ 同样有效，未使用大整数振幅公式去控制它们。

对 $q_y=Q-l\delta_y$ 使用两团 (1)，只保留主团读数。其余一团的费用极小值为零，所以对任意 $|y|/L\to\infty$ 的列，
$$
       \frac{e^{R^J_N(Q)} z_N(q_y)}{a^{\rm bare}_{l,N}}
                                      \operatorname{Law}_{q_y}(V)
$$
已经有 (1) 的结论，因 (3) 恰好处理了少乘的 $e^{R^J_N(l\delta_0)}$。$l=0$ 时就是中性表。

按[单簇反荷的对角传递](isolated.md#单簇大荷)，对每个固定 $N,L$，在给定有限批紧支窗上，上式的有限维测度和实指数矩随 $|y|\to\infty$ 收敛至 $\Xi^+_{N,Q}$ 的相应值。紧支实窗取 $|y|\ge L^2$ 达到相对误差 $1/L$。有限窗开下界在目标内取一只闭球，使目标点严格在球内。对该闭球选取同样远的位置，使有限位置球质量至多为目标开集质量加 $e^{-L^4}$。利用有限位置列在球内部的开下界即可。对任一在平移紧支窗族上的违例列也可逐项选取这样的 $y$。故[远窗一致估计](scatter.md#棋盘上界)仍成立。由[强拓扑传递](../failure/tail.md#角频率与强拓扑)得 (1)。这里只用固定层既有正律的收敛，未要求反荷对任何增长表有共同的混合速度。

## 选相团比的固定尺度公式

现在取任意有限个团 $Q_i$，各团满足上节同样的界，$\rho_{i,N,L}\rightharpoonup\rho_i$，在 $x/L$ 坐标下支撑于互离的固定紧集。令 $Q=\sum_i Q_i$，$\rho=\sum_i\rho_i$。无中性约束。考虑实际选相测度
$$
        \Xi^\circ=
               \frac{z_N^+(Q)}{\prod_i z_N^+(Q_i)}
                                \operatorname{Law}_{N,Q,\infty}(V).
$$
也可将 $z_N^+$ 全部换为 $\mathcal A_N$，因点乘子直接相消。则在 (1) 的三式中用 $\Xi^\circ$ 时，费用为
$$
      \boxed{\quad
          \mathcal G_{1,\rho}(v)+\mathcal D_1(\rho_1,\ldots,\rho_k).
            \quad}                                                  \tag{4}
$$
确实按 (1)–(2)，原费用改为
$$
     \mathcal F_{1,\rho}(v)-\sum_i c_{1,\rho_i}
               +\lim L^{-3}\left[R_N^J(Q)-\sum_i R_N^J(Q_i)\right].
$$
最后的极限正是[不同团的交叉积分 (6)](finite.md#一个只读自身-coulomb-场的换算)。按[互离团费用的定义](interaction.md#结论)，即得 (4)。各团内部的自能可以比 $L^3$ 大任意多，整个证明没有对单独的 $\log z_N^+(Q_i)/L^3$ 作下界。

## 对两侧有序流的推论

在[两侧的实际比例](compare.md#两份实际归一律)下，还要求本页的 GG 选相条件 (H)。在 XY 用零整体角正边界态，在 GG 用上述不变投影。给任意支在互离紧集 $K_i$ 的实测度 $\mu_i$，只要求两边的实际格表均有面积阶总变差且
$$
      L^{-2}\sum_x Q_i(x)\delta_{x/(T_a L)}
                                      \rightharpoonup\mu_i
$$
按先内后外的逐次读法，归一位置在 $K_i$ 的趋零邻域。这里 $a=\mathrm X,\mathrm G$，$T_{\rm X}=T$、$T_{\rm G}=T\sigma_{\rm X}/\sigma_{\rm G}$。用[每团的选相期望之比](compare.md#用每团独立的选相期望)乘各自全表概率，读
$$
          V_a(F)=(T_a L^3)^{-1}X(F(\cdot/(T_a L))),\qquad
          s=L^3/T .
$$
在 $s$ 速度下两侧均有 (1) 形式的开闭集及实窗结论，共同费用为
$$
    \boxed{\qquad
       \frac1{\sigma_{\rm X}}\left[
                  \frac12\|v-U_{\sum_i\mu_i}\|_2^2+
             \sum_{i<j}\iint
                    \frac{d\mu_i(x)\,d\mu_j(y)}{4\pi|x-y|}\right].
        \qquad}                                                     \tag{5}
$$
限余场平方可积且 $\operatorname{div}v=\sum_i\mu_i$。用各自带荷配分完全归一时只去掉第二项。此时一团即可容纳任意紧支非中性实测度。每团可全部使用互异位置的整数单位荷，按[小格放置](compare.md#单位荷实现和一个数值)，去掉中性约束后逐格取整更直接。

XY 侧由[原选相证明](compare.md#用每团独立的选相期望)。GG 对每个固定 $T$ 抽出内聚点 $\nu_{i,T}$，先应用 (4) 于第一重坐标 $x/L$。换成 $y=x/(\tau L)$，$\tau=T_{\rm G}$，速度换成 $L^3/\tau$。由[第一重坐标换算](decompose.md#回到第一重坐标)，$U_{\rho_i}(\tau y)=\tau^{-2}U_{\nu_{i,T}}(y)$，$v$ 也按同样规则变换，$c_{1,\rho_i}$ 乘 $\tau$ 即为 $c_{\tau,\nu_{i,T}}$。交叉积分乘 $\tau$ 后为 $\int\Delta A_\tau(U_{\nu_{i,T}})$。所以此时费用正是
$$
      \mathcal G_{\tau,\sum_i\nu_{i,T}}(v)
                            +\mathcal D_\tau(\nu_{1,T},\ldots,\nu_{k,T}).
$$
由[任意带号源的极限 (2)](interaction.md#结论)，送 $T$ 并除以 $\tau/T$ 得 (5)。每一步允许实窗倾斜，按[内聚点取法](compare.md#两份实际归一律)处理内极限不唯一的情形。这里删去了规范侧先固定有限宏观点的要求，保留了逐次取极限及单位荷平台的要求。
