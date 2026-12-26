# 按空间平均控制弱磁区里的真实场路

**原格条件推导，待复核。** 三维最近邻铁磁 XY，$\beta_\chi$，全格零场取自由穷竭。记 $X_t,u_t,g_t,b_t,\Gamma_t$ 如[停后真实时间](volume.md)。对某个固定 $3/2<\rho<3$，在一枚充分大的半径 $t$ 要求
$$
        B_t\le C_0 b_t,\qquad
        B_d=\max_{1\le i\le d}(i/d)^\rho b_i,\qquad
        \lambda_d=d^3 B_d .                                        \tag{1}
$$
若 $X_l/X_t\lesssim(l/t)^{1+\eta}$ 于 $l\le t$，则由[普通到二荷纪录 (1)](../winding/record.md#两方向的纪录传递)，取 $3-\eta<\rho<3$ 即可。允许取 $t$ 为二进半径的固定倍数。

$\Omega$ 是边长 $t$ 的立方格块。有限原格删弱图在 $\Omega$ 的 $Lt$ 邻域完整，$L$ 充分大。加任意非负纵场 $h$，给定
$$
              \max_{i\in\Omega} m_i\le f,\qquad
                   0<f\le\epsilon_0\sqrt{g_t}.                     \tag{2}
$$
$m_i$ 是磁化。$\mu_{yz,h}$ 是真实横向路，总质量为 $K(y,z)=\langle Y_yY_z\rangle_h$，端点按权双线性延拓。$\mu_{yh,h}$ 的终点是全场，总质量 $m_y$。$\mu_{hh,h}$ 同时指定两端为全场，**不除以总质量**。$T_i$ 为绝对时间，$T_D=\sum_{i\in D}T_i$。

## 结论

对任意立方格块 $D\subseteq\Omega$，边长 $d$，任意 $y\in\Omega$，有
$$
 \boxed{\begin{aligned}
    \int T_D\,d\mu_{yh,h}&\le C f\lambda_d,\\
    \int T_D\,d\mu_{hh,h}&\le C (f^2/u_d)\lambda_d .
 \end{aligned}}                                                    \tag{3}
$$
对每个固定 $p\ge1$，在 (2) 的 $\epsilon_0$ 可依赖 $p$ 时，还有
$$
          \int T_D^p\,d\mu_{yh,h}\le C_p f\lambda_d^p,\qquad
          \int T_D^p\,d\mu_{hh,h}\le C_p\lambda_d^p .
                                                                    \tag{4}
$$
$y$ 不必在 $D$ 内。常数不依赖 $h$、$f$ 或外部删弱。没有要求全格距极限、柱曲率上界、层内平移不变或整个外部全正时磁化仍小。思路用[平面层的插值](../amplitude/layer.md#层内分格与吸收)及[空间内区的分格](../amplitude/interior.md)。这里令每个二荷的费用依赖它自己的位置，使其在分离标记平均中可以单独求和。

## 一个位置的费用

记 $C(P)=\langle z^P\rangle_h$，$C_0$ 表撤场。同向场可接到一枚共同的自由点 $\star$，荷不平衡时由它补齐。$G$ 为本图撤场点积，$F$ 为 $D$ 上均匀概率。固定 $D$ 时，写
$$
   u=u_d,\quad b=B_d,\quad e=f/\sqrt u,\quad
   I_i(v,w)=\tfrac12\int T_i\,d\mu_{vw,h},\qquad
   R_i=I_i(F,h)/f,\quad J_i=b+e R_i,\quad U_i=C(2i) .
$$
由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)及[六面扣除](../column/pair.md#普通行下界)，在 $\Omega$ 内 $G(i,j)\gtrsim G_\infty(i-j)$。因此 $G(i,F)\asymp u$ 对 $i\in D$ 成立，因 $D$ 在 $i$ 的某个八分体内含一个边长至少 $d/3$ 的角盒，且 $X_{\lfloor d/3\rfloor}\asymp X_d$。小 $d$ 用对角项。由[滑动红外](../../infrared/scale.md)，$g_t\lesssim u$，故 $e\le C\epsilon_0$。由[横向核下界](../arm/vacuum.md#记号与抽路)，$K(i,F)\gtrsim u$。于是[一次换腿](../arm/transfer.md#有限图的换腿)给
$$
                     U_i=I_i(h,h)\lesssim e^2 R_i .                \tag{5}
$$

以下固定大整数 $L_1$，$d$ 足够大。置 $l=\lfloor d/L_1\rfloor$、$a=\lfloor l/32\rfloor$、$M=g_a$，故
$$
                   f^2\le C\epsilon_0^2 M,\qquad M\lesssim_{L_1}u .
$$
以下常数可依赖 $L_1$。不要求 $M\gtrsim u$。若 $z\in\Omega$、$|z-i|_\infty\ge a$，$i\in D$，则
$$
 \begin{split}
       I_i(z,F)&\lesssim u b,\qquad
       I_i(z,h)\lesssim f[b+(M/u) R_i],\\
       C(2i-z)&\lesssim f[b+(M/u) R_i],\qquad
       C(2i-F)\lesssim f R_i .                                     \tag{6}
 \end{split}
$$
第一式逐路撤场，以[近腿上界 (1)](../../embedding/association/residence-power.md#结论)对 $F$ 平均。具体地，记 $D'=|z-i|_\infty\ge a$。对 $w\in D$、$1\le|w-i|_\infty\le D'$，全格 $C_0(2i-z-w)\lesssim u_{D'}B_{|w-i|_\infty}$，$u_{D'}\lesssim u$，且 $\sum_{w\ne i} B_{|w-i|_\infty}\lesssim d^3 b$，因 $\rho<3$。更远的 $w$ 亦付 $C u b$，$w=i$ 付 $C u$，而 $d^3b\gtrsim1$。第二式用[中间端换位 (3)](../amplitude/face.md#通过一个中间端换位)取中间端 $F$，$K(i,z)\le C M$。第三、四式用该文 (4) 及 (5)，第三式的附加项 $f U_i$ 可吸收到 $C f(M/u)R_i$。

若 $z,w\in\Omega$ 均与 $i$ 至少相距 $a$，则
$$
          C(2i-z-w)\lesssim M J_i,\qquad
                    C(2i-z-F)\lesssim u J_i .                      \tag{7}
$$
按[场腿分类](../amplitude/source.md#把二荷窗的矩带入正场)，两枚 $i$ 腿都直配时恢复全格零场，第一项用[逐腿反射 (1)](../../large-charge/pointmirror.md)付 $C M b$，第二项用 (6) 第一式的零场证明。仅一枚直配时，先抽 $i$ 到普通腿及 $i$ 到场的两条路，另一普通腿只能接场，付 $f$。故第一项的这部分至多 $C f[I_i(z,h)+I_i(w,h)]\lesssim M(b+e^2 R_i)$，第二项将 $I_i(w,h)$ 改为 $f R_i$。没有直配时付 $f^2 U_i$。这就给出 (7)。另外 $\star$ 与普通点的二点至多 $f$，任意两个相距至少 $a$ 的普通点间的带场点积至多 $C M$，由撤场及 $f^2\lesssim M$。

## 两个位置的费用

取 $i,j\in D$ 相距至少 $l$。另外 $z,w\in\Omega$ 与这两点、相互之间均至少相距 $a$。定义
$$
   P_{ij}=\int T_i T_j\,d\mu_{hh,h},\quad
   S_{ij}=\int T_i T_j\,d\mu_{Fh,h},\quad
   V_{ij}=J_i J_j+P_{ij}+(f/u)S_{ij}.
$$
断言
$$
 \boxed{\qquad
      C(2i-2j)\lesssim V_{ij},\qquad
      C(2i-2j+w-z)\lesssim M V_{ij}.
       \qquad}                                                    \tag{8}
$$
若直接对第二项使用六点差向交换，可能需要除以一个很小的跨中心二点。以下用真实配偶避免这个分母。

首式由[同一条场路上的两处标记 (5)](../amplitude/layer.md#一条场路穿过多个标记)。实际直配 $ij$ 有两条时付撤场值 $C b^2$，有一条时把两处接回成同一条场路付 $C P_{ij}$，没有时付 $U_i U_j$。计数中所有标签都区分，抽掉指定路径后，剩余**完整的荷矩**由 Ginibre 上盖。两处接合的换算可直接用该文的真实切口，不要求单独的实际直配质量随振幅单调。

还需要
$$
             C(2i-2j-F)\lesssim f C(2i-2j)
                         +S_{ij}+ f R_i U_j .                       \tag{9}
$$
$F$ 腿若接场，先抽它，余下至多原图 $C(2i-2j)$。否则它接到 $i$。若另有 $ij$ 直配，剩余 $j$ 腿接场，三段按 $F,i,j,h$ 顺次接回，按同一双标记切口付 $C S_{ij}$。若无 $ij$ 直配，$i$ 的另一腿接场，余下两条 $j$ 臂付 $U_j$，用 (6) 最后一式。$F$ 落在某个中心也按指定标签读，两个切口 $i,j$ 保持相异。

将 $F$ 放到实际的 $z$ 上，用下式，
$$
                      f C(2i-2j-z)\lesssim M V_{ij}.                \tag{10}
$$
给第一表补正的 $\star$，第二表取 $i-v$，其中 $v\sim F$。差向表为 $i-2j+\star-z+v$，从 $z$ 读到 $v,i,\star$，由[差向交换 (3)](../../large-charge/dipole.md#输入和交换)，
$$
 \begin{split}
    C(2i-2j-z) C(i-F)
     \le {}& C(2i-2j-F)\, C(i-z)\\
            &+ C(i-2j)\,C(2i-z-F)\\
            &+ C(2i-2j)\,C(i-z-F).
 \end{split}
$$
最后一项中的 $C(i-z-F)$ 仍由正的 $\star$ 补齐，普通配对上界为 $C f(u+M)\lesssim f u$。左边的 $C(i-F)\ge G(i,F)\gtrsim u$。把右侧乘 $f/u$。第一项用 (9) 及 $C(i-z)\lesssim M$，注意 $e^2 R_i U_j\lesssim J_iJ_j$。第二项由 (6)–(7) 至多
$$
       C f^2 [b+(M/u)R_j] J_i\lesssim M J_i J_j .
$$
第三项至多 $C f^2 V_{ij}$。合并即得 (10)。

现按 $C(2i-2j+w-z)$ 中 $ij$ 的直配条数分类。

* 两条时，先抽这两条，逐路撤场得 $C b^2$，余下 $w,z$ 付 $C M$。
* 一条时，$i,j$ 的余腿若分别接 $z,w$，全部直配，撤场后由[六点逐腿反射 (2)](../../large-charge/pointmirror.md)付 $C M b^2$。若两枚余腿都接场，先抽 $w,z$ 的互配或两条场腿，付 $C M$，剩余由原图 $C(2i-2j)$ 上盖。若只有 $i$ 的余腿直配到 $z$，则 $w$ 接场。先抽 $w$ 这一条，余下用 (10)。另一种方向对称。
* 没有时，$w,z$ 直配的项至多 $C M U_i U_j$。其余各项按 $i,z$ 是否直配及 $j,w$ 是否直配，至多
  $$
        C [C(2i-z)+f U_i]\,[C(w-2j)+f U_j] .
  $$
  这是按分组先抽有关路径，另一份放开配偶再用 Ginibre。由 (5)–(6) 及 $f^2\lesssim M\lesssim u$，上式至多 $C M J_iJ_j$。其中含 $R_iR_j$ 的系数用 $f^2(M/u)^2\lesssim M e^2$。

故 (8) 成立。


## 分离表的空间平均

以下取充分大的固定偶数 $m$。定义全体子盒的两个无量纲量，
$$
     P_k=\sup_D\frac{\int T_D^k\,d\mu_{hh,h}}{\lambda_d^k},
       \qquad
     Q_k=\sup_{D,y\in\Omega}
               \frac{\int T_D^k\,d\mu_{yh,h}}{f\lambda_d^k}.
$$
固定有限图这些量有限，可以在最后吸收。令 $\epsilon=C_2\epsilon_0$，常数固定使所有子盒均有 $e\le\epsilon\le1$，置
$$
            W=1+\epsilon Q_1+\sqrt{P_2}+\epsilon\sqrt{Q_2}.
$$
在当前 $D$ 内取独立均匀样本。由定义及 (5)，
$$
 \begin{aligned}
   P_1&\lesssim\epsilon^2 Q_1,\\
   \operatorname{Av}_i R_i&\lesssim b Q_1,\qquad
                 \operatorname{Av}_i J_i\lesssim b W,\\
   \operatorname{Av}_{i,j} V_{ij}&\lesssim b^2 W^2.                  \tag{11}
 \end{aligned}
$$
末式在定义 $V_{ij}$ 时允许 $i=j$，不需在对角用 (8)。确实 $P_{ij}$ 的和是该盒的二次时间矩，$S_{ij}$ 同理，系数 $f/u$ 乘回后是 $e^2 Q_2$ 的量级。

取 $m$ 个带标记的点 $x_i\in D$，互距至少 $l$。各点带二荷 $2\sigma_i$，$\sigma_i=\pm1$。考虑两类中性表 $P$，一类只有这 $m$ 枚二荷，另一类另有两枚普通腿 $y,\star$，符号相反，$y$ 到各中心至少相距 $l$。后一类在原图的 $C$ 中省略 $\star$。断言按带分离指标、**不重归一**的平均，
$$
 \begin{aligned}
       \operatorname{Av} C(P)&\lesssim_m (b W)^m
                                       &&\text{第一类},\\
       \operatorname{Av} C(P)&\lesssim_m f b^m W^{m-1}(1+Q_1+W)
                                       &&\text{第二类}.
 \end{aligned}                                                      \tag{12}
$$
常数另依赖 $L_1$。给出[有限表辅助偶极递推](../../large-charge/onefar.md#固定倍率和多标记比较)用于 (12) 时的细节。

* 在每个双荷中心 $x_i$ 取一个辅助点 $v_i=x_i\pm a e_1$ 在 $D$ 内。任意部分偶极 $x_i-v_i$、取向任意，其和的矩至少 $c_m M^{\#\text{偶极}}$。确实可以先撤场，单个偶极至少 $c M$，跨中心二点至多 $M$。按[双份乘积](../../infrared/charged.md#证明)逐个加入，反向项用普通 Wick 给出相应上界。辅助点与本中心、任意其它中心及其辅助点的距离都至少为 $a$。
* 对待展开的表，必要时共轭，指定正二荷 $2x_i$，以 $x_i-v_i$ 及所有负二荷处的 $v_j-x_j$ 作第二表。差向开迹从 $x_i$ 的一条余腿出发，翻至负标签，按[带全部接收点的交换](../../large-charge/dipole.md#把所有可能接收的双荷放进第二份流)取两份输出。首份至少少一枚二荷，第二份至多两枚。若第二份含两枚，必为异号且各有一枚反号辅助标签。按所引递推对这类表再用这两枚偶极作背景。从正二荷到负二荷时，第二份正是 (8) 的六点项，第一份只余普通标签。到其余负标签时每份至多一枚二荷。只有一枚二荷时，和真空交换一次抽出它的两个伙伴，其余普通点用 Wick。原来的 $y,\star$ 始终各只出现在一个输出因子中。
* 在这个展开中，中心 $x_i$ 的二荷恰由一个末项接收。它可能在首份被拆成普通腿，但此时在第二份仍为二荷，其他二荷同理。故每个末项乘积中，二荷中心分成若干单点与互不相交的二元组。一个二元组由 (8) 的六点项收费。单点由 (7) 或 (6) 的含场三点收费。普通腿的费用各为 $\sqrt M$，$\star$ 唯一一腿的费用为 $f/\sqrt M$。同中心的异号普通标签只能在中心和辅助点两处，辅助点重复出现的普通标签同号，故普通配对上界有效。每添入一个背景偶极，多出两枚普通标签的费用 $M$，可由分母消去。

因此除去普通腿公因子，单中心 $i$ 付 $J_i$，二元组 $i,j$ 付 $V_{ij}$。若 $\star$ 在单中心的三点中，按 (6) 特别付 $C(b+R_i)$ 代替 $J_i$，至多发生一次。剩余上界均非负，且各组只依赖本组的中心位置，所有普通伙伴的影响已经由距离统一控制。现在可以放开分离限制，分别在各组按 (11) 平均，得到 (12)。特别是把一个带场六点项留作一组费用后，它的两个位置没有在另一个费用中再作为二荷使用。

## 真实时间的高矩及吸收

对 $\mu_{hh,h}$、$\mu_{yh,h}$ 分别沿单条真实路选 $m$ 枚互异标记。切开后交替给双荷，首尾场端恢复为纵场腿，第二类的 $y$ 端用一枚反号普通腿。各段复腿内积为正数，放开指定配偶得到上述两类带号表，见[两场端的切口 (6)](../amplitude/layer.md#一条场路穿过多个标记)及[单场端的切口](../amplitude/planar.md#场路的固定阶矩)。在第二类，因 $m$ 偶数，双荷符号平衡，余下确为 $y$ 及补的一枚 $\star$。这些切口是有限图恒等式，不使用平移不变。

若按 $T_i/T_D$ 独立抽取 $m$ 枚标记有至少一半概率满足 (12) 的分离要求，$T_D^m$ 由两倍的分离项之和上盖。否则 $D$ 中某座边长 $\lceil d/L_1\rceil$ 的子盒承载至少 $c_m T_D$。确实标记之间或与 $y$ 过近，至少一处 $l$ 邻域的时间占比达到固定常数。按边长 $\lceil d/L_1\rceil$ 覆盖并在边缘平移，所需盒数至多 $C L_1^3$，每个 $l$ 邻域只遇到固定个盒。于是由 (12)，
$$
 \begin{aligned}
   P_m&\le C_{m,L_1} W^m
                  +C_m L_1^3(2/L_1)^{(3-\rho)m}P_m,\\
   Q_m&\le C_{m,L_1} W^{m-1}(1+Q_1+W)
                  +C_m L_1^3(2/L_1)^{(3-\rho)m}Q_m .
 \end{aligned}                                                      \tag{13}
$$
这里 $\lambda_r/\lambda_d\le(r/d)^{3-\rho}$ 于 $r\le d$。第二类的 $y$ 在子盒分格时不动，始终在 $\Omega$ 中。对有界 $d$，第一类用 $T_i\le1$ 及 $\int T_i\,d\mu_{hh,h}=2U_i\le2$，第二类直接用总质量 $m_y\le f$，可并入首项。

先选 $m$ 使 $(3-\rho)m>3$，再取 $L_1$ 足够大吸收 (13) 的末项。因为 $m_y\le f$，有 $Q_1\le Q_m^{1/m}$，$Q_2\le Q_m^{2/m}$，故
$$
                  Q_m^{1/m}\lesssim_m W,\qquad
                  P_m^{1/m}\lesssim_m W .
$$
第二个量不以场路总质量为单位。由 (11) 与插值，
$$
     P_2\le P_1^{(m-2)/(m-1)}P_m^{1/(m-1)}
              \lesssim_m \epsilon^{2(m-2)/(m-1)} W^2 .
$$
代回 $W$ 的定义，取 $\epsilon_0$ 充分小即得 $W\lesssim1$。再回到 (5) 对每个 $D$ 使用该盒自己的 $f^2/u_d$，得 (3)。令 $m$ 充分大再插值到给定的 $p$，得 (4)。

## 任意弱根与确定的小例外集

设 $x$ 在完整邻域外，$G$ 仍为本图撤场点积。取 $D=\Omega$，令 $F$ 为其均匀概率。任意 $R\ge1$，存在一组由原图和场确定的位置 $E\subseteq\Omega$，使
$$
 \boxed{\quad
       |E|\le C |\Omega|/R,\qquad
       \int T_{\Omega\setminus E}\,d\mu_{xh,h}
            \lesssim R\,\frac{f\,G(x,F)}{g_t}\,\Gamma_t .
       \quad}                                                      \tag{14}
$$
取 $E=\{i:I_i(F,h)>R f b_t\}$，由 (3)、(1) 给体积界。由[中间端换位 (3)](../amplitude/face.md#通过一个中间端换位)，
$$
    I_i(x,h)\lesssim
        \frac f{g_t} I_i(x,F)+
                  \frac{G(x,i)}{g_t} I_i(F,h).
$$
第一项在整个 $\Omega$ 上求和，按[逐路撤场](../arm/vacuum.md#记号与抽路)和[单弱端相对矩 (1)](../../non-gaussianity/interiorbox/envelope.md#任意阶相对矩的全尺度平滑版)至多为 $C f G(x,F)\Gamma_t/g_t$。第二项在 $E$ 外直接用定义及 $\sum_iG(x,i)=|\Omega|G(x,F)$。因此得到 (14)。该小集可在普通桥上按[任意自选小集](../virial/adaptive.md)支付。
