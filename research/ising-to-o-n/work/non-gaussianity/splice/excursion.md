# 首达中段的四壳矩与两外臂的密度比

**研究推导，待复核。** 在[末步首达的两条路](../continuation/response/bridge.md)中，三、四分量普通盒和的上增长指数满足
$$
 \boxed{\qquad x=\limsup_{R\to\infty}\frac{\log X_R}{\log R}
                      >1+\frac{13}{2000} .\qquad}                    \tag{1}
$$
还可在每个充分大的 $U$ 上取
$$
                   \max_{1\le r\le U}r^2 g_r\ge U^{1/502}.
                                                                      \tag{2}
$$
关键是将中段远游的四阶矩直接与**带有一根普通腿的二荷平方**合并。于普通二点幂 $\lambda=2$，按游程计价的衰减幂由 $1/6$ 提至 $1/4$。任意固定有限 $N\ge3$ 的二荷加权游程也有一项改进，见 (6)。这两项都不假设磁场四点满足 Wick 式。

## 设定

三维最近邻单位球面零场铁磁模型。取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，采用[该温度的偶周期热力学极限](../../continuity/sphere.md)。不作阈值等价假设。用 $z=s^1+\mathrm i s^2$，
$$
 G(i,j)=\langle z_i\bar z_j\rangle,\quad g_r=G(0,re_1),\quad
 X_R=\sum_{i\in Q_R}G(0,i),\quad a^2=X_R/R^3.
$$
距离和盒子用最大模。固定 $R$，桥在充分大偶周期图上读，先取热力学上、下极限，再送 $R$。取[游程稿](../continuation/excursion.md#设置和结论)的非负窗 $w,f$、留盒事件 $\mathcal C$。在所需固定倍数盒内假设
$$
        G(w,i),G(f,i)\lesssim a,\qquad
        G(i,j)\lesssim A(1+|i-j|)^{-\lambda},
              \quad 19/10<\lambda\le2,\quad A\ge1.
$$
常数不依赖 $A,R$。普通桥 $\mu_{wf}$ 取[绝对时间](../traceaxis/active.md#普通链的绝对时间)，未除总质量。$u_h$ 是从低侧首次到达高度 $h$ 的入步，$I_t$ 为位置，$\zeta$ 为总时长。记
$$
  q(t,s)=1-T_{[0,t]}-T_{[s,\zeta]},\qquad
  d(t,s)=\max_{t\le v\le s}|I_v-I_t|.
$$
取正二进数 $1\le L\le D$。限于 $t<u_h<s$，$|I_t-I_s|\in[L,2L)$，$d(t,s)\in[D,2D)$，对下面的 $U_q$ 作 $dt\,ds$ 积分，再对 $\mathbf1_{\mathcal C}\,d\mu_{wf}$ 积分，对整数 $h$ 求和除以 $R$，所得记作 $F_{LD}$。对于 $q=q(t,s),\ i=I_t,\ j=I_s$ 和含实际半径的余图读数，写
$$
       r=q_iq_j,\qquad
       K_{m,q}=\langle z_i^m\bar z_j^m\rangle_q,\quad
       g=G_q(i,j),\quad U_q=K_{2,q}/r^2 .
$$
这里 $U_q$ 只用于异点。

## 一份四阶矩的两种插值

固定 $i,j$，在 $t,s$ 切开。先读 $w\to i,f\to j$ 两条外臂，保留末停留，记同表测度为 $\Pi_{ij}$，$q$ 为给定两臂后的余表。令 $R_q$ 是余图上 $i\to j$ 到过离 $i$ 至少 $D$ 处的普通桥质量，故 $0\le R_q\le g$。由[四壳比较 (1)](../continuation/planes/amplitude.md#同表两臂下远游的四阶矩)和[两臂矩](../continuation/response/all.md#两臂以后的二荷矩)，对所有 $N\ge3$ 有
$$
 \begin{aligned}
   \int R_q^4\,d\Pi_{ij}&\lesssim a^2 A^6 D^{8-6\lambda},\\
   \int U_q\,d\Pi_{ij}&\lesssim a^2 A^2 L^{-2\lambda},\\
   \int U_q^{5/2}\,d\Pi_{ij}&\lesssim a^2 A^3 L^{-3\lambda}.
 \end{aligned}                                                       \tag{3}
$$
第一行在 $D\ge32L$ 时，四壳合并后的六根长线各付一次 $A$。否则 $g^4\le r K_{2,q}$，用第二行及 $D^{8-4\lambda}\ge1$ 即可。第二行用[直达线 (6)、(8)](../replica/through.md#两处剩余半径也可除去)，第三行用[逆幂矩](../continuation/planes/amplitude.md#全部游程档)。两根平滑腿均以 $a$ 计。

先设 $N=3,4$。由[两外段 (4)、(5)](../stair/outer.md#不截中段的一个额外因子)，
$$
     U_q^2 g\le K_{3,q}/r^3,\qquad
     \int U_q^2g\,d\Pi_{ij}\lesssim a^2 A^3 L^{-3\lambda}.
$$
保留 $R_q$ 的四阶矩，有
$$
 U_qR_q\le (U_q^2g)^{1/5}U_q^{3/5}(R_q^4)^{1/5}.
$$
对同一双外臂律作 Hölder。对任何给定的 $t,s$，满足条件的高度至多 $2D$ 个，$i,j$ 至多 $O(R^3L^3)$ 对。因此
$$
     F_{LD}\lesssim \frac{X_R}{R} A^3
                         D^{(13-6\lambda)/5} L^{3-9\lambda/5}.
$$
当 $D\ge32L$，另用[在中段删一步 (3)、(4)](../continuation/excursion.md#对高度求和)。故
$$
 \boxed{\quad
 F_{LD}\lesssim \frac{X_R}{R} A^3
   \min\left\{D^{(13-6\lambda)/5}L^{3-9\lambda/5},
                       D^{3-2\lambda}L^{3-\lambda}\right\}.
 \quad}                                                              \tag{4}
$$
在 $D<32L$，第一项至多为第二项的固定倍数。两项分别随 $L$ 递减、递增，在 $L=D^{1-1/(2\lambda)}$ 相等。置
$$
          \tau(\lambda)=3\lambda-\tfrac{13}2+\tfrac{3}{2\lambda}.
$$
当 $\tau(\lambda)>0$ 时，对 $M\ge1$ 有
$$
 \boxed{\qquad
    \sum_{D\ge M}\sum_{L\le D}F_{LD}
       \lesssim_\lambda \frac{X_R}{R}\, A^3 M^{-\tau(\lambda)} .
 \qquad}                                                              \tag{5}
$$

对一般固定 $N\ge3$，改用
$$
    U_qR_q=(U_q^{5/2})^{1/6}U_q^{7/12}(R_q^4)^{1/4}.
$$
以 $A=1$ 写出结果。由 (3) 及[另一次与远游一阶矩的插值 (6)](../continuation/planes/amplitude.md#全部游程档)得
$$
 F_{LD}\lesssim \frac{X_R}{R}\min\left\{
       D^{3-3\lambda/2} L^{3-5\lambda/3},
       D^{3-26\lambda/15} L^{3-6\lambda/5}\right\}.
$$
仍只需在 $D\ge32L$ 证明第二项。两项在 $L=\sqrt D$ 相等。故 $\lambda>27/14$ 时
$$
 \boxed{\qquad
     \sum_{D\ge M}\sum_{L\le D} F_{LD}
       \lesssim_\lambda \frac{X_R}{R}\,
                   M^{-(7\lambda/3-9/2)} .
 \qquad}                                                               \tag{6}
$$
在 $\lambda=2$ 时这是 $1/6$，原四壳稿给出 $1/87$。对 $N\ge5$，从 (6) 到对数密度比尚须[方向配分的异点导数比较](../continuation/energy/radial.md#二荷幂比较需要什么)。[D’Ambrosio 引理 3.3](https://hexagonmath.org/pdf/2612.07484v1#page=15)只在 $N\le4$ 使用两块的四点比较。[全分量的零场累积量符号](https://hexagonmath.org/pdf/2612.05780v1#page=2)和[体窗二次倾斜](https://arxiv.org/pdf/2612.26587v1#page=31)约束同一非负窗，未给出这里需要的两星之间导数界。

## 首达下界

以下取 $N=3,4$。采用[末步首达两窗](../continuation/response/bridge.md#假设和桥的质量)及其中的宽纪录。$b_y$ 是留盒且最后一步首次到达 $y$ 所在高度的原图 $w\to y$ 桥质量，$\mathcal D_R$ 为该文的中央域，$S_R=\sum_{y\in\mathcal D_R} b_y^2$。$b_y$ 与二荷轴值分别使用。

反设 $x\le1+13/2000$。取 $e>13/2000$ 充分接近，$\lambda=2-e$，则二点幂界可取 $A=1$，$X_R\lesssim R^{1+e}$。在 $e=13/2000$ 时 $\tau(\lambda)>0.23294$，取 $\tau=2329/10000$。沿留盒路径，在首次到达目标高度 $h$ 以后，留出到首次离开以首达点为心、半径 $m-1$ 的盒为止的中段。令 $L_m$ 为两外段同表相对独立的对数密度。由[外段公式 (1)](../stair/outer.md#先扣两外段)，同点项非正，异点项至多为 $C U_q$。外段之间的任一对时间都有 $d(t,s)\ge m/2$。由 (5)，按高度平均、留盒时 $L_m>1$ 的未归一质量至多为 $C R^e m^{-\tau}$。取
$$
                         m=\lceil C_0 R^{e/\tau}\rceil
$$
及充分大的 $C_0$，仍有正底的平均质量满足 $L_m\le1$。因此[中段四阶矩 (3)、(4)](../continuation/response/bridge.md#留出一段路后的四阶矩)原样给出
$$
      S_R\gtrsim R^{\,1-e(5/3+(8+4e)/(3\tau))}.                    \tag{7}
$$
具体地，裸前缀总质量为 $B$，则 $R\lesssim(m^2a B)^{3/4}(R^3a^2 m^{2-2\lambda})^{1/4}$，且 $S_R\gtrsim R^{-3} B^2$。用 $R^3a^2\lesssim R^{1+e}$ 即为 (7)。

## 与保留末步的上界合并

上界按[末步限制 (4) 及三种尺度](../continuation/decay/first.md#代回三种距离)，只改分档参数为
$$
                \alpha=317/1000,\qquad \beta=579/1000 .
$$
所需吸收条件 $1+(2-e)\alpha<(3-2e)\beta$ 成立。允许任意小的 $R$ 正幂损失，$S_R$ 的上界指数为下列数的最大值，
$$
 \begin{gathered}
 1+e+(3-2\lambda)/5,\quad 4/5+e,\quad
 u_1,\quad u_2,\quad (30u_3-7(1+e))/23,\\
 u_1=1+5e/2+\alpha(3-5\lambda/3),\\
 u_2=9/16+7\beta/16+5e/2+\alpha(1/4+11e/8),\\
 u_3=1+e+\alpha(3-6\lambda/5)+\beta(-7+26e)/15 .
 \end{gathered}
$$
这里末项来自 $S_R\lesssim R^{u_3}(S_R/R^{1+e})^{7/30}$ 的移项。在 $e=13/2000$，上界诸幂均小于 $0.91415$，(7) 的下界幂大于 $0.91450$。稍增 $e$ 仍矛盾，故得 (1)。

## 有限区间

反设有任意大的 $U$ 不满足 (2)，置 $A=1+U^{1/502}$。沿用[最末一个宽纪录](../continuation/response/envelope.md#有限区间中的纪录)的选择，得 $R\le U$，$R\ge U^{1-2/502-o(1)}$。于是 $\lambda=2$ 和此 $A$ 可用，$X_R\lesssim RA$。由 (5) 取 $m=\lceil C_0 A^{16}\rceil=o(R)$，同一首达下界给
$$
 \begin{aligned}
  R&\lesssim (m^2 a B)^{3/4}(R^3a^2 A^2 m^{-2})^{1/4},\\
  S_R&\gtrsim R A^{-3}m^{-8/3}\gtrsim R A^{-137/3}.
 \end{aligned}
$$
仍直接用[有限区间上界](../continuation/response/envelope.md#上界中每次使用包络的代价) $S_R\lesssim_\zeta R^{9/10+\zeta} A^{25/6}$。合并得
$$
                    R^{1/10}\lesssim_\zeta R^\zeta A^{299/6}.
$$
但 $A\le R^{1/500+o(1)}$，且 $299/3000<1/10$，矛盾。这证明 (2)。

两项增长结论都不控制二荷盒和的下增长。即使在额外假设下普通上指数等于二荷上指数，(1) 与[非高斯性需要的 $p\ge9/8$](../continuation/energy/window.md#对全部磁标度极限的限制)仍有间距。
