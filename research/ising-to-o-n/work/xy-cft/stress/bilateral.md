# 仅用一圈低能板界恢复全部重叠磁窗

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。给定非零全格距磁场极限，$1/2<\Delta<1$，假设两种一圈的全部立方像满足[低能板界 (H)](time.md)。则[径向磁壳](dress.md)与任意有限个归一磁窗有下面的严格幂次估计。因而再给磁场共形性、$B>0$ 和[单轴反射取等 (R)](fixed.md#两个测试)，就有[固定一圈](fixed.md)与任意重叠光滑磁窗的完整单应力极限和 [Ward 等式](diagonal.md#非零性与-ward)。连同[多槽分离核及全部差商](time.md#逐槽的共形律)，这一版本不需压强余项有界、标准柱曲率、(P) 或 (Z)。

记 $a$ 为格距，$M$ 为二幂，$u=aM$，$V_M$ 包含最内球，选一圈所在的平面为时间零层，中心为 $x$。把磁窗写成
$$
          \Phi_a(f_i)= a^3 z(a)\sum_{y\in a\mathbb Z^3} f_i(y)\cdot s_{y/a}.
$$
固定 $\Delta<\Delta'<1$，每个实窗的支撑在一个半径 $r_i\le1$ 的球内，$|f_i|\le r_i^{-3+\Delta'}$，允许硬截断及重叠。全部支撑至 $x$ 的距离至少为 $r$，且 $a\le r\le\min r_i$，距离统一可用最大范数。任取固定 $0<\omega<1$。则
$$
  \boxed{\quad
   \left|E\left[V_M(x)\prod_i\Phi_a(f_i)\right]\right|
       \le C_{\sigma,\omega} (u/r)^\sigma,\qquad
       r\ge u^{1-\omega},\qquad 0<\sigma<10/9 .
  \quad}                                                             \tag{1}
$$
常数还可依赖固定磁窗数及 $\Delta'$。下文取 $u$ 充分小。若所有支撑的时间坐标已离开活动点至少 $c r$，则只须 $u/r$ 充分小，不必有 $r\ge u^{1-\omega}$。

## 时间分离时的两次小孔误差

取 $D=r/a$，$\mu=M/D=u/r$，及[整片外部乘子的交换式](passage.md)中的 $d,b,\eta,Q,U_b$。按时间正负分成 $F_+,F_-$ 两份乘积，后者作时间反射转到正侧。令 $\psi_\pm$ 为两个磁准备在平面上的条件期望。由[小孔估计 (2)–(3)](landing.md#有固定格点留白的准备)，
$$
      \|e^{c'DH}\psi_\pm\|\le C,\qquad
      \|\psi_\pm-Y_\pm\mathbf1\|\le C_q(d/D)^q,\qquad
      \|Y_\pm\|_\infty\le C (D/d)^\rho ,
                                                                    \tag{2}
$$
其中 $q<1$ 可任意接近一，$\rho>0$ 任意。两个乘子 $Y_\pm$ 都只读空间方窗 $Q_{2d}^{\rm sp}$ 以外的真自旋。空侧取 $\mathbf1$。按真整层的 Markov 性，所求期望恰为
$$
       \langle e^{wH}\psi_+, S e^{wH}\psi_-\rangle ,
           \qquad w=16M,\quad S=B_w(V_M).
$$
在两端都插入 $Q=P_{4/b}$，由 (2) 第一式和 $S$ 的常数范数，误差为 $O(e^{-c''D/b})$。所得就是
$\langle Q\psi_+,U_b Q\psi_-\rangle$。这里两侧测试皆为实值。

在交换式的定义中取 $\chi$ 实偶，$|\chi|\le1$，在 $[-1/2,1/2]$ 上为一。设
$$
       \zeta_\pm=(Y_\pm)_b\mathbf1=\chi(bH)Y_\pm\mathbf1,\qquad
       \xi_\pm=Q\psi_\pm-\zeta_\pm .
$$
由 (2)，$\|\zeta_\pm\|\le C$，$\|\xi_\pm\|\le C_q(d/D)^q$。这些向量都在 $Q$ 内。由[交换 (1) 与真空幂次 (2)](passage.md)，
$$
      \|Q U_b\zeta_\pm\|\le
                C (D/d)^\rho\big[(M/b)^{5/2}+\mu^3\big].
$$
因 $V_M$ 时间反射为偶，$U_b$ 自伴。展开两端，凡有一份 $\zeta$ 就用此式，剩下唯一一项为两个 $\xi$，只须用 $U_b$ 的一致范数。因此
$$
 \left|E[V_M F_+\theta F_-]\right|
     \le C\left[(d/D)^{2q}+(D/d)^\rho(M/b)^{5/2}
                                +(D/d)^\rho\mu^3+ e^{-c''D/b}\right].
                                                                    \tag{3}
$$
若只替换一端，第一项的指数会少一半。取 $d\asymp D\mu^{5/9}$，$b=d\mu^\eta$，前两幂分别为 $10q/9$ 和 $10/9-5\eta/2-5\rho/9$。按 $\sigma<10/9$ 选择 $q,\eta,\rho$ 即得时间分离的结论。

## 时间投影相同的磁窗

允许支撑在各个时刻。将 $V_M$ 的中心沿时间移 $r w$，保持原窗及其截断不动。按[一枚壳的粗解析图](dress.md#一枚壳和远磁腿)及[沿一条直线的外推](four.md#空象限及两种投影同时退化)，对任何逐窗再截断，移动后的实际配对 $K(w)$ 都有固定小复盘 $|w|\le R$ 上的多项式 $P$，满足
$$
       |P(w)|\le C u^{-N},\qquad
       |P(w)-K(w)|\le C u^{-N}e^{-c r/a}
                                 \quad(w\in(a/r)\mathbb Z).          \tag{4}
$$
这里只使用粗图，未在复时间两侧预设 (Z)。确实逐格点的多项式可先乘窗系数再求和。粗图的权 $W_0$ 是内配对核之积以及所有部分匹配的和，按[磁腿的积分估计](strip.md#积分后的结论)，各匹配边的两端球权合计可由 $C r_i^{3-\Delta'}r_j^{3-\Delta'}$ 控制，恰由窗的上界抵消。单壳 $V_M$ 与所引另一归一化的比例至多再付 $u$ 的固定负幂。

以下选 $0<\varepsilon<1/10$ 充分小，$R<1/4$。在 $(0,R/8)$ 内预置多于磁窗数的若干个两两不交闭区间
$$
                         [\varepsilon t_j/2,2t_j].
$$
将每个窗按相对时间 $(y_3-x_3)/r$ 落入哪一个区间，或都未落入，分成有限份。对任一乘积，总有一个 $j$ 没有使用。于是当 $w$ 位于 $[\varepsilon t_j,t_j]$ 及其稍宽邻域时，各支撑与新中心的时间投影至少相差 $c_\varepsilon r$。若同一份跨越过去与未来，就按此空区间再拆成两份。所需项数只与固定窗数有关。

故对实格点的这一段，(3) 给 $C_\varepsilon (u/r)^\tau$，取 $\sigma<\tau<10/9$。由 (4) 的 Cauchy 导数界，用邻近 $l$ 个格点作局部插值，$l>(N+2)/\omega$。误差 $C u^{-N}(a/r)^l\le C u^2$，因 $a/r\le u^\omega$。于是 $P$ 在整个区间有同幂次上界。以 $\varepsilon t_j$ 为心、半径 $(1-\varepsilon)t_j$ 的盘挖掉该区间，零点看外边的调和测度至多 $C\sqrt\varepsilon$，由同一[平方根映射](four.md#空象限及两种投影同时退化)。外边上 $u^{-N}\le(u/r)^{-N/\omega}$。故两常数定理给零点处 $C (u/r)^\sigma$，只须 $\varepsilon$ 按 $\sigma,\tau,N,\omega$ 充分小。回到实际格点并合并有限个乘积即证 (1)。

## 恢复接触

在[单圈逐壳比较](strip.md#积分后的结论)中，冻结一条近腿的测试为其在中心的常值，误差为 $O(u^{1-\Delta'-\epsilon})$。若还有另一腿在 $C u^{1-\omega}$ 内，按同页 (2)，代价至多 $C u^{(1-\omega)(3-\Delta')-\Delta'-\epsilon}$。取 $\epsilon,\omega>0$ 足够小，两幂都严格为正。冻结后对这一项也可用原估计，因为冻结的常数在同一球中有同一上界。

其余部分将外腿最近半径按二幂 $r$ 划分，截在一。指定一枚腿在半径 $C r$ 内作最近壳代表，更早标号的腿按无此壳截断，后续的腿按不进入内球截断，即为逐窗独立限制的有限项。按 (1) 至少有 $r^{3-\Delta'}$ 可提取。冻结的近腿与一圈合并为 $z(a)c_M V_M$ 乘固定系数，$z(a)c_M\le C u^{-\Delta'}$。于是取 $\Delta'<\sigma<1$，总费用至多
$$
            C u^{-\Delta'}\sum_{u^{1-\omega}\lesssim r\le1}
                    (u/r)^\sigma r^{3-\Delta'}
                     \le C' u^{\sigma-\Delta'} .
$$
无外腿时内部反号给零，最内球同理。各级误差可和。由固定正删半径处的收敛和[标准接触识别](two.md#恢复一枚近磁窗)，得到所称完整极限及 Ward 等式。这里的估计只要求磁窗制备的端点，尚未从 (H) 得到任意向量的算子检验 (Z)。
