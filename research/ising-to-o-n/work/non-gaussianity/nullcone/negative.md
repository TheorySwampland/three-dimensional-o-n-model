# 由真实首达报告选择两枚面腿时一访的符号

**研究推导，待复核。** 沿用[真格面](face.md)的三维最近邻零场单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点、周期极限态及 W，取二荷纪录指数 $\rho<2$ 的[磁链共同子列](../tensor/apply.md#结论)。先取热力学极限再取格距极限。此处的面是单格层 $S=\{x_1=0\}$，反射为 $\theta$。格点先用偶周期图及两张相对的整面。所有首达均在入步停下，尚未支付该次停留。

## 结论

取非负非零光滑紧支体窗 $w$ 在开负侧，$k=\theta w$。按普通桥 $d\mu_{w,k}(\gamma)$ 读一条跨面桥。从 $w$ 出发读到首次到面，报告 $\omega$ 允许包含全部格步、时间和真实入点。若先达周期对面，可令测试为零。用 $p=p(\gamma)$ 表示**整条跨面桥**读完后的余表。在 $p$ 上另读一条面到面的普通桥。$V_p$ 为普通磁二点，$\mu^p$ 为相应未归一测度，面窗 $h$ 的格点磁权写作 $h_j=R^{-2}h(j/R)/\sqrt{g_R}$，体窗用 $R^{-3}$ 替换 $R^{-2}$，均按 $\sqrt2$ 倍实色读。令 $a=a_\omega$ 为依报告任意选取的实格点磁权，满足某个固定光滑非负紧支面窗 $h$ 下的条件
$$
    |a_j|\le h_j,\qquad
    \sup_\omega\left|\sqrt{g_R}\sum_j a_j f(j/R)\right|\to0
               \qquad(f\in C(S)).
                                                                    \tag{1}
$$
例如在直径趋零的每个胞中使 $\sum a_j=0$。对每一枚非负光滑紧支面窗 $v$，
$$
   \boxed{\qquad
      \limsup_R \int d\mu_{w,k}(\gamma)
             \int L_S(v)\,d\mu^p_{a,a}\le0,\qquad
      L_S(v)=\frac1{R^2b_R}\sum_{i/R\in S}v(i/R)T_i .
       \qquad}                                                       \tag{2}
$$
$a$ 的两份权由**同一份**报告决定，外面没有逐样本取正部。$T_i$ 是新桥时间。未加一访的 $V_p(a,a)$ 非负，[用多个尺度逼近终点](compress.md)将由 (2) 证明其积分趋零。

## 一枚固定腿的行

以 $u$ 表首达点，$q$ 表只扣首达前缀的余表，$d\nu(\omega)$ 表[裸前缀测度](../replica/faceprobe.md#两个窗之间的比较)。令 $\zeta$ 表续接到 $k$ 的桥。于是
$$
     d\mu_{w,k}(\gamma)=d\nu(\omega)d\mu^q_{u,k}(\zeta),
       \qquad c_\omega=V_q(u,k),\qquad
       \int c_\omega\,d\nu\longrightarrow G(w,k).
$$
单格点端 $u$ 不乘磁窗单位。令 $i/R=x$，先限 $x$ 于开正侧一座紧盒 $D$，与 $\operatorname{supp}k$ 有正距。记 $e_i$ 为位于 $i$ 的磁权 $1/\sqrt{g_R}$。对任意余表 $p$ 置
$$
       B_i^p(g,b)=\int (T_i/b_R)\,d\mu^p_{g,b},
       \quad D_i^\omega(g,b)=\int B_i^{q-T^\zeta}(g,b)\,
                                                     d\mu^q_{u,k}(\zeta).
$$
$g$ 是固定光滑紧支实面窗，$b=b_\omega$ 可任取 $|b_j|\le h_j$。写 $p_g=G*g$ 为按面元积分的势。在下式按 $R^{-3}$ 对 $i/R\in D$ 求和。则
$$
 \begin{aligned}
 D_i^\omega(g,b)
     &=\alpha p_g(x)\int V_{q-T^\zeta}(e_i,b)\,d\mu^q_{u,k}(\zeta)
                                                  +o_{L^1}(1),\\
 D_i^\omega(g,a)&=o_{L^1}(1),\\
 D_i^\omega(g,h)&=\alpha p_g(x)p_h(x)c_\omega+o_{L^1}(1).
 \end{aligned}                                                       \tag{3}
$$
一次范数用 $d\nu(\omega)R^{-3}$ 乘计数测度，故允许按 $(\omega,i)$ 取绝对值。以下可将 $h$ 放大为任意固定光滑非负包络。

### 反射的三根轴

先取 $g\ge0$。用三根互异实色 $X,Y,Z$，都带 $\sqrt2$。对任意 $b_\omega$ 用[双腿反射函数](../overlap/prefix.md#有限图的标记比较) $A_b$。它在已读侧放入前缀的裸步权、径向因子和改边作用之比，留 $X_u$ 和 $Y(b_\omega)$，再对前缀积分。活动点和面端均未扣时间。加实磁场 $\lambda Z(g)$，$\lambda>0$ 固定。它在面上，前缀的作用之比中无需改此场。以下反射内积和期望均按带此场的原图配分归一。

$A_b$ 的反射范数的上极限有与 $\lambda,b$ 无关的上界。事实上，两侧拼接后 $X$ 端互连成 $w\to k$，两端报告可从这条桥唯一读回。两份 $Y$ 面端也互连，其权可放大为 $h$，只余无标记的 $Z$ 场。与[真面终点的撤场](face.md#镜面上的终点)一样，场的配分比在这两条完整桥的测度下趋于一，带固定阶矩，见[薄窗的无时间输入](../replica/roughend.md#无时间标记的输入)。两条桥的总质量有统一上界。这个估计也允许将 $b_\omega$ 乘上 $|J(\omega,i)|\le1$，对每个 $i$ 分别使用一次。

在另一侧取
$$
         W_i=X(k)\left(\frac{Y_i Z_i}{\lambda b_R}
                         -\alpha p_g(x)\frac{Y_i}{\sqrt{g_R}}\right).
$$
有
$$
        \limsup_R\sup_{i/R\in D}\|W_i\|_{\theta,\lambda}
                                      \le C/\lambda .                \tag{4}
$$
确实，平方只在 $x,\theta x$ 各有一枚二荷或一枚普通腿。两枚 $X$ 端只能互接。按[分离磁链](../duplicate/mixed.md#混色的分离极限)，每枚二荷的 $Z$ 腿一旦接磁源，就给 $\lambda\alpha p_g(x)$，与本侧减项抵消。镜像的源相同。仅余两枚二荷都不接源的项，除掉纯场配分后给 $O(\lambda^{-2})$ 的平方。所有普通源支撑离这两点均有正距离，固定阶逐点界及磁指数截尾可用[薄窗分离估计 (3)](../replica/roughend.md#所有时间位置离开纵源时)和[同纵轴截尾](prefix.md#先把终窗取成镜面偶窗)。取任意 $x$ 的收敛子列即得一致性。

以 $A_{Jb}$ 和 $W_i$ 用反射 Cauchy。第一项的 $X$ 腿相接，$Y$ 从面端到 $i$，$Z$ 由 $i$ 接一枚磁源，系数 $\lambda$ 抵消。把后两段拼起即是一访。第二项是两条普通桥，其中新桥一端为 $e_i$。将结果按 $i$ 求和，先固定 $\lambda$ 撤场。第一项去掉符号、测试后至多用两条普通桥及新桥的 $D$ 内总时间，高矩由[双薄端的时间矩](../replica/flat.md#真时间的高矩)控制。第二项将 $i$ 求和后只需一枚体积磁端。故两项均能按完整桥的配分比集中撤场。令 $\lambda\to\infty$，再利用 $J$ 可任取，得 (3) 首行。一般 $g$ 拆成两枚光滑非负窗。

### 从点端换成光滑腿

记 (3) 首行中余下的磁行积分为 $C_i^\omega(b)$。取任意 $i,l$，在零场按上面同一反射平方，以 $X(k)Y(e_i-e_l)$ 测试并选取 $J$，得
$$
  \int |C_i^\omega(b)-C_l^\omega(b)|\,d\nu
                  \le C\|X(k)Y(e_i-e_l)\|_{\theta,0}.
$$
右边在格距极限后随 $|i-l|/R\to0$ 一致趋零，因反射平方只是互离的两对普通腿，极限为 $G(k,w)$ 乘 $Y$ 差的反射平方。可略放大 $D$ 并保留两种间隙。故允许用有限个固定光滑小窗替换全部 $e_i$，最后再缩小近似半径。

若用固定光滑磁窗 $l$ 代替 $e_i$，由[整行总变差 (1)](../overlap/margin.md#一条旧桥及终点逐项取模)可在积分中将 $V_p(l,b_\omega)$ 换成 $V_{\mathbf1}(l,b_\omega)$，即使取完 $d\mu^q_{u,k}$ 积分才对 $\omega$ 取模。该文的有限图比较用共同包络窗，其亏损趋零由[薄窗磁矩](../replica/roughend.md#无时间标记的输入)。对 $b=a$，初图项由 (1) 及分离势一致收敛而趋零。对 $b=h$ 给 $G(l,h)c_\omega$。缩回点端得到 (3) 其余两行。

## 六腿的二次型

在首达的 $q$ 上用 $z=\sqrt q(s^1+\mathrm i s^2)$，各普通腿仍用各自磁权。考虑
$$
         R_i^\omega(b,d)=\frac1{2b_R}
              \left\langle z_i^2 z(k)\bar z_u
                                  \bar z(b)\bar z(d)\right\rangle_q .
$$
它作为 $b,d$ 的实对称型至多有一个正特征值。确实按[两个独立荷源的稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，先分别对正源微分两次于 $i$、一次沿 $k$，负源一次于 $u$，置正源为零。总荷给出所需齐二次式。其稳定性使沿严格正方向的任意实平移只有实根，所以在该方向关于此型的正交补上半负。零型可略去。这里引用的闭包包含微分及边界特化，单独的[无零性定理 1.1](https://hexagonmath.org/pdf/2612.05780v1#page=1)没有直接陈述这项闭包。

按 $\bar z_u$ 所接的腿分组。若接 $z(k)$，得到 $D_i^\omega$。若接 $z_i$，另一枚 $z_i$ 接 $b$ 或 $d$，拼回一访。于是
$$
 \begin{aligned}
   R_i^\omega(b,d)&=D_i^\omega(b,d)+F_i^\omega(b,d)+F_i^\omega(d,b),\\
   F_i^\omega(b,d)&=\int (T_i^\eta/b_R)
                  V_{q-T^\eta}(k,d)\,d\mu^q_{u,b}(\eta).
 \end{aligned}                                                       \tag{5}
$$
其中 $T_i^\eta$ 是 $\eta$ 在 $i$ 的时间。两枚 $z_i$ 的选择消去分母二，与[一访切口 (5)](../traceaxis/active.md#普通链的绝对时间)的单位一致。

若 $d=a$，或 $d=g$ 且 $G(k,g)=0$，那么对 $|b|\le h$ 有
$$
                     F_i^\omega(b,d)=o_{L^1}(1).                   \tag{6}
$$
将 $b$ 放大为 $h$，把 $\eta$ 与前缀接起得 $w\to h$ 整桥。前缀未到 $D$，故 $T_i^\eta$ 是整桥该点的时间。对 $i$ 求和后，$V_{q-T^\eta}(k,d)$ 仍可用整行总变差换为初图项。所乘的时间可先截断，尾由时间高矩和 $V_{q-T^\eta}(k,|d|)$ 的一致高矩吸收，后者用固定包络端及[末图磁矩](../saturation/center.md#结论)。初图项由 (1) 或 $G(k,g)=0$ 趋零，即得 (6)。

## 选择一枚正方向

对给定面上紧区，令 $x$ 在它的正上方且高度充分小。可选一枚实光滑面窗 $g$ 使 $G(k,g)=0$ 而 $p_g(x)\ne0$。事实上面上 $p_k$ 连续，所需紧区上有正底，但 $G(x-\cdot)$ 在正投影处随高度趋零而发散，在离开一单位处有界。两者不成比例。取两枚光滑小窗的线性组合即可，允许放大固定包络。由连续性，可在每个这样的 $x$ 周围取一座紧盒 $D$，使 $|p_g|$ 有正底。

由 (3)、(5)、(6)，按各盒的 $d\nu R^{-3}$ 积分有
$$
 \begin{aligned}
    R_i^\omega(g,g)&=\alpha p_g(x)^2 c_\omega+o_{L^1}(1),&
    R_i^\omega(g,a)&=o_{L^1}(1),\\
    R_i^\omega(a,a)&=D_i^\omega(a,a)+o_{L^1}(1),&
    |D_i^\omega(a,a)|&\le D_i^\omega(h,h)\le C c_\omega+|o_{L^1}(1)|.
 \end{aligned}
$$
首行第一项也用 (3) 的末行对有号固定窗线性延拓。去掉 $R_i^\omega(g,g)<c\,c_\omega$ 或 $|R_i^\omega(g,a)|>\epsilon c_\omega$ 的部分，其 $c_\omega$ 积分趋零，$c>0$ 固定充分小，$\epsilon>0$ 固定。余下由至多一个正特征值，有
$$
                  R_i^\omega(a,a)\le
                    \frac{R_i^\omega(g,a)^2}{R_i^\omega(g,g)}
                                 \le \epsilon^2 c_\omega/c .
$$
零质量的前缀直接舍去。送 $\epsilon\downarrow0$ 得 $(D_i^\omega(a,a))_+=o_{L^1}(1)$。

最后把 $v$ 向开正侧平移并平滑在高度 $[\delta,2\delta]$ 上，固定 $\delta$ 用有限盒覆盖。所得 (2) 左边对这种体钟的上极限非正。将两枚 $a$ 都放大为 $h$ 来估计换回真面钟的绝对误差，按[薄端的时钟逼近](../replica/roughend.md#结论)在先格距、后 $\delta\downarrow0$ 的顺序下趋零。因而得到 (2)。此步没有在格面上对单个二荷取反射平方。
