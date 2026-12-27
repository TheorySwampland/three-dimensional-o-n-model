# 一近一远的普通桥把三荷纪录传给二荷

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取原温度周期热力学极限 $\pi$。先送体积，不用磁四点 Wick 假设 W。记
$$
   z_x=s_x^1+\mathrm i s_x^2,\qquad
   (g_R,b_R^2,k_R)=\big(\pi[z_0^j\bar z_{Re_1}^{\,j}]\big)_{j=1}^3,
             \qquad d_R=b_R/g_R.
$$
下文 $d_R$ 只表二荷和磁二点的比。二荷纪录指数为 $\rho$ 时，指 $b_t\lesssim (R/t)^\rho b_R$ 于 $1\le t\le R$，常数对所选半径一致。

## 结论

在 $N=3,4$ 的[最小二荷增长](../fock/row.md)
$$
                        p=\limsup_R\log_R(R^3 b_R)=9/8
$$
下，对任意 $45/8<\sigma<6$ 和 $\sigma/3<\rho<2$，有**正对数下密度**的二进半径 $R$ 同时满足
$$
 \boxed{\begin{aligned}
      k_t&\lesssim (R/t)^\sigma k_R,\qquad
          b_t\lesssim (R/t)^\rho b_R &&(1\le t\le R),\\
      \pi[z_0^3\bar z_f^3]&\asymp \sqrt{k_R}\,g_R^{3/2}.
 \end{aligned}}                                                     \tag{1}
$$
这里 $f$ 是 $cR\le|i|\le CR$ 上的非负概率窗，$f_i\lesssim R^{-3}$。密度按二进指数计。特别能取 $\rho<19/10$，从而可用[换臂高矩](string.md)的内向指数。使用该处有关旧路的结论还要满足相应的外向与可用区域条件。

对于全部固定有限 $N\ge3$，下文给出能单独取用的一近一远比较，并在最后以 (6) 代替最小二荷增长假设。取 $3/2<\rho_0<3$，$R=L^J$ 和 $r=L^i\le R$ 均为指数 $\rho_0$ 的二荷纪录，$L$ 为充分大二次幂。假定 $R$ 上有 (1) 末行。取 $0<\sigma<6,\ \nu>6$，先取偶数 $m$ 充分大，再取 $L$ 充分大。记 $r_j=L^j$，在任意一份固定指数 $0<\rho'<\infty$ 和固定常数下将满足二荷纪录的档标好，$E_i$ 为 $(0,i]$ 的其余档数。设 $K_i$ 是满足
$$
             k_{r_j}\le K_i L^{\sigma(i-j)-\nu(E_i-E_j)}
                                    \qquad(0\le j\le i)             \tag{2}
$$
的任一数。则
$$
 \boxed{\qquad
          k_R\lesssim_m K_i
                \left(\frac{b_R}{b_r}\right)^2
                \left(\frac{g_R}{g_r}\right)^{1-1/m}.
          \qquad}                                                  \tag{3}
$$
常数还可读固定的纪录参数和 $L$。与[反射传播的比值](../axispair/ratio.md#两尺度上界)相比，这里用了真实三荷的磁投影及内向高矩，得到实际磁二点比的任意接近一次的幂。

## 第三枚标签带走一根远腿

取 $F,W$ 为在 $4r e_1,4R e_1$ 附近半径 $r/4,R/4$ 的均匀概率窗，分别除以 $\sqrt{g_r},\sqrt{g_R}$。二阶磁矩有界，见[普通增长 (1)](../twoplane/regular.md#结论)。用 $C(P)$ 表平衡角表的矩，$x$ 取 $Q_r$ 中任一点。对两份表 $3x-3W$ 与 $2x-2F$，冻结两枚 $x$，按[单标签交换 (3)](../../xy-cft/endpoint/groups.md#只指定一枚时)移动余下一枚 $x$。可交换的另一标签只能取自 $-3W$，故
$$
          C(3x-3W)\,C(2x-2F)
                    \le9 C(2x-2W)\, C(3x-W-2F).
$$
按 (1) 末行，左边第一项 $\gtrsim\sqrt{k_R}$，对平移后的每个窗适用。另由[两团界 (1)](../onset/pin.md#结论)，
$$
       C(2x-2F)\gtrsim b_r,\qquad C(2x-2W)\lesssim b_R .
$$
第一式只保留 $F$ 中两处相隔正比 $r$ 的位置。下文可把 $F,W$ 同时向第一坐标更远平移固定倍数，以留同侧空带。由此
$$
      \sqrt{k_R}\lesssim\frac{b_R}{b_r}
                    \frac1{r^3}\sum_{x\in Q_r} C(3x-W-2F).        \tag{4}
$$

## 先让桥的一端留在远处

在大偶周期图上取实际普通桥 $\mu_{FW}$，在其末图开一根实轴的 Ising 簇。沿用[余图上的两色](../axispair/visibility.md#余图上的两色)的记号，此处只用其中一色。$T_x$ 为桥的实际时间，$y_x$ 是带末图半径和 $\sqrt2$ 的实轴绝对值，$D_x$ 为所属开块，$v_D(F)=\sum_{j\in D}y_j F_j$。置
$$
         Y_x=T_x y_x v_{D_x}(F),\qquad
                   H=\frac1{r^3}\sum_{x\in Q_r} Y_x.
$$
以 $\mathbb E_*$ 表**未归一**的桥及随后取样。有
$$
      \mathbb E_*Y_x=\tfrac16 C(3x-W-2F),\qquad
      \lim_{\rm vol}\mathbb E_*1=G(F,W)\lesssim\sqrt{g_R/g_r}.
$$
第一式按[单次切口 (4)–(5)](../replica/vanishing.md#一条普通桥上的非负读数)将 $T_x$ 处桥拆开，连同余图实轴的 $x\to F$ 共三条同根桥，真实三荷给全部 $3!$ 种标签排列。第二式在 $R\gg r$ 时用远距上界 $C g_R$ 及两窗总权，$R/r$ 有界时用 Cauchy 和轴值的固定倍率比较。

有
$$
                  \limsup_{\rm vol}\mathbb E_* H^m\lesssim_m K_i^{m/2}.
                                                                    \tag{5}
$$
给出分格细节。单点 $Y_x^m$ 的未归一积分有定数上界。用 $T_x\le1$ 和符号平均的 Jensen 后回到真实图，放开磁腿配对，只须 $F+W$ 的第 $m+2$ 阶矩。若 $d=r_j$ 是好档，边长 $d$ 的一胞内标记 $x_1,\ldots,x_m$ 互距至少 $d/L$，则
$$
       \limsup_{\rm vol}\mathbb E_*\prod_{l=1}^m Y_{x_l}
                  \lesssim_{m,L} k_{1\vee\lfloor c_L d\rfloor}^{m/2}.
$$
事实上保留各簇内的偶数性后放开配法，主桥按时序切开，标记中心各有三腿且没有同中心自配。普通窗腿全用 $F+W$ 上控，可在中心盒前留正比 $d$ 的空带，因此适用[全部分量的分离三荷 (1)](../axispair/exterior.md#分离上界)。这一处不要求 $F+W$ 的空间直径为 $O(d)$，反射时只须该窗一侧的固定阶普通磁矩。

按边长 $r_j$ 的嵌套格胞分割 $Q_r$。把各胞内对 $H$ 贡献的第 $m$ 次幂积分相加、取体积上极限，再除以 $K_i^{m/2}$，记作 $Z_j$。取 $\delta=m(3-\sigma/2)-3>0$。则
$$
 \begin{aligned}
    Z_0&\lesssim L^{-\delta i-\nu m E_i/2},\\
    Z_j&\le(54m^2)^m Z_{j-1}
             +C_{m,L}L^{-\delta(i-j)-\nu m(E_i-E_j)/2}
                                 &&(j\text{ 好}),\\
    Z_j&\le L^{3m-3} Z_{j-1}      &&(j\text{ 坏}).
 \end{aligned}
$$
确实好档按[三荷分格](../axispair/visibility.md#按标记分格)抽 $m$ 次，近对过多则有一子胞承载至少 $(54m^2)^{-1}$ 比例，否则付分离上界。对内缩的轴值用 (2) 于 $j-a$ 与零的较大者，$a$ 是满足 $L^{-a}\le c_L$ 的固定整数，坏档惩罚只会更多。坏档仅用凸性。取 $(54m^2)^m<L^\delta/2$，由 $\nu>6$，迭代至 $i$ 得 $Z_i\lesssim1$，故有 (5)。

在 (4) 用 Hölder 及 (5)，还剩总桥质量的 $1-1/m$ 次幂，得
$$
       \sqrt{k_R}\lesssim_m
          \frac{b_R}{b_r}\sqrt{K_i}
                          (g_R/g_r)^{(1-1/m)/2}.
$$
平方即 (3)。若将 $W$ 在主桥质量处也先换成 $F+W$，就没有这一项增益。

## 把二荷比也计入纪录

下列选法比 (1) 所需稍一般。置 $\rho_0=5/2$，
$$
   B(t)=\max_{1\le l\le t}(l/t)^{5/2} b_l,\qquad
   D(t)=\min\left(1,\min_{1\le v\le t}\frac{B(v)}{g_v}\right).
$$
在 $B(t)\lesssim b_t$ 的二进尺度上，由[单向比较 (1)](../twoplane/regular.md#结论)及 $b_t\lesssim g_t$ 得 $D(t)\asymp d_t$。设存在 $\kappa<\sigma<6$ 和无穷多个 $t$ 使
$$
                     k_t D(t)\ge t^{-\kappa}.                      \tag{6}
$$
则对 $\max(3/2,\sigma/3)<\rho<2$，(1) 成立于正对数上密度的一批二进 $R$。若 (6) 在所有充分大 $t$ 成立，则有正对数下密度。

在 (3) 先取 $m$ 充分大使 $(3-1/m)\rho>\sigma$，再取 $L$。固定 $\nu>6$，取 $\rho'$ 充分大。标好条件为 $r_j^{\rho'} b_{r_j}$ 在 $0,\ldots,j$ 达到历史最大值，这给出对所有内尺度的纪录，常数可依 $L,\rho'$。将 (6) 的 $t$ 向下取整到 $r_J$，则 $k_{r_J}D(r_J)\gtrsim_L L^{-\kappa J}$，由轴向单调及 $D$ 的定义。故 $b_{r_J}\gtrsim_L L^{-\kappa J/3}$，这里用[同号对数凹](../../phase-diagram/charge.md)的 $k_t\lesssim b_t^3$。如[内档选择](../axispair/selection.md#只惩罚极少的内档)，$E_J\le \kappa J/(3\rho')+O_L(1)$。

设
$$
            P_j=\sigma j+\log_L(k_{r_j}D(r_j))-\nu E_j .
$$
当 $\nu\kappa/(3\rho')<\sigma-\kappa$ 时，在所选 $J$ 上 $P_J$ 至少线性增长，且每步上升至多 $\sigma$。取其严格刷新历史最大值处，以下将该下标重记为 $J$，$R=L^J$。这些下标已有所称密度。对任意 $j\le J$，
$$
     k_{r_j}\le k_R\frac{D(R)}{D(r_j)}
                          L^{\sigma(J-j)-\nu(E_J-E_j)} .
$$
先舍去比值，按[两尺度上界 (1)](../axispair/ratio.md#两尺度上界)取 $\rho_0>(\sigma-1)/2$，得 $R$ 为 $\rho_0$ 二荷纪录。因此[全部分量的真实投影](../axispair/exterior.md#真三荷的可见性)给 (1) 末行。三荷纪录也已由轴向单调性取得。

令 $i$ 使 $r_i^\rho b_{r_i}$ 在 $0,\ldots,J$ 最大，$r=r_i$。这是 $\rho$ 二荷纪录，故亦满足 $\rho_0$ 的要求。所有 $j\le i$ 的 $D(r_j)$ 都不小于 $D(r)$，所以在 (2) 可取
$$
          K_i=k_R(R/r)^\sigma D(R)/D(r).
$$
将它代入 (3)，利用 $D(R)/D(r)\asymp d_R/d_r\lesssim1$，得
$$
       (b_r/b_R)^{3-1/m}
                  \lesssim (R/r)^\sigma (d_R/d_r)^{1/m}
                  \lesssim (R/r)^\sigma .
$$
因 $(3-1/m)\rho>\sigma$，由 $i$ 的极大性和轴向单调性立得 (1) 的二荷纪录。

最后，在 $N=3,4$ 且 $p=9/8$ 时，[三荷的全尺度幂 (1)](../fock/row.md)给 $k_t=t^{-45/8+o(1)}$、$b_t/g_t=t^{o(1)}$。因此 $D(t)\ge t^{-o(1)}$，任取 $45/8<\kappa<\sigma$ 即有 (6)，证明本页首项。没有将三荷的单位 $\sqrt{k_R}$ 与上界单位 $b_R^2/\sqrt{g_R}$ 作下比较。
