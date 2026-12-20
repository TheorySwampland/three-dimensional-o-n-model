# 只对荷二作单向比较时，高斯性迫使两个指数都落在端点

三维零场最近邻铁磁 XY，$\beta=\beta_\chi$，先取自由盒热力学极限，记 $z_x=e^{\mathrm i\theta_x}$。距离是最大范数，$Q_R=[-R,R]^3\cap\mathbb Z^3$，
$$
 \begin{gathered}
 G(u)=\langle z_u\bar z_0\rangle,\quad
 K(u)=\langle z_u^2\bar z_0^2\rangle,\quad
 H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,\\
 g(r)=G(re_1),\qquad b(r)=\sqrt{K(re_1)},\qquad q(r)=b(r)/g(r),
 \qquad X_r=\sum_{Q_r}G,\quad a_r=X_r/r^3 .
 \end{gathered}
$$

## 定理

假设存在常数 $C_0<\infty,\ 0<\lambda<3$ 使
$$
 b(r)\le C_0 (R/r)^\lambda b(R)\qquad(1\le r\le R).                \tag{1}
$$
如果规范方差下所有磁场极限都高斯，那么对每个 $\epsilon>0$，有
$$
 \boxed{\quad
 C_\epsilon^{-1}(r/R)^\epsilon q(r)\le q(R)\le C q(r),\qquad
 g(R)\asymp a_R \quad(1\le r\le R).
 \quad}                                                             \tag{2}
$$
进而
$$
 \boxed{\qquad
 g(R)=R^{-3/2+o(1)},\qquad K(Re_1)=R^{-3+o(1)} .
 \qquad}                                                           \tag{3}
$$
特别地，若 (1) 成立且
$\limsup \log X_R/\log R>3/2$，则有非高斯重构子列。这包括 $K(Re_1)\asymp R^{-3}$ 而普通二点只有任意小的上极限指数增益的情形。未对普通二点预设倍增、指数存在性或任一双边幂律。(1) 作用于**每个区间**，仅有 $K(Re_1)=R^{-3+o(1)}$ 不保证它。

常数依赖固定模型、(1) 的参数及注明的小量。实际所用高斯条件只是每个磁场子列极限的四点满足 Wick 分解。磁场取
$$
 Z_R(f)=(R^3\sqrt{a_R})^{-1}\sum_x f(x/R)z_x .
$$
所用临界输入是[磁场的紧性、矩收敛与重构](../os/field.md)、[四点判别](../os/gaussian.md)、[临界反射下界](../os/reflection.md)和[单点预测 (6)](../continuity/prediction.md)。特别是 $X_R\ge c R$，$g(d)\le C(r/d)g(r)$ 对 $d\ge r\ge1$ 成立。以下先在二进半径证明。

## 只在四个分离盒比较

由[多标记 (1) 后的比较](onefar.md)，$g,b$ 各自在固定倍率上一致可比。在每个固定环带 $cR\le |u|\le CR$ 上，$G(u)\asymp g(R)$，$K(u)\asymp b(R)^2$。写 $g=g(R), b=b(R)$。取固定的 $0<\delta<D$，设
$$
 A_R=\{u:\delta R\le |u|\le DR\},\qquad
 I_R=\frac1{R^6 g^2}\sum_{u,v\in A_R}H_{uv}(0).
$$
断言可选 $\delta,D,c_1>0$，使对每个固定 $B<\infty$，充分大的满足 $a_R/g\le B$ 的半径有
$$
                     I_R\ge c_1 q(R).                              \tag{4}
$$
关键是 $c_1,\delta,D$ **均与 $B$ 无关**，只有充分大的起点可依赖 $B$。

用[反对称磁腿的四盒 (4)–(5)](oddchannel.md)，即对 $x,y,u,v$ 取中心为 $3Re_1/4,-3Re_1/4,(3/4-\alpha)Re_1,Re_1/4$ 的小盒，半径 $\gamma R$，格点取整。先取 $\alpha$ 充分小，再取 $\gamma$ 充分小。记
$$
 \begin{aligned}
 F_{uv}&=\langle z_x\bar z_y z_u\bar z_v\rangle,\quad
 W_{uv}=G_{xy}G_{uv}+G_{xv}G_{uy},\\
 J_{uv}&=\langle z_x^2\bar z_y^2 z_u\bar z_v\rangle ,
 \end{aligned}
$$
点对下标表示差。则
$$
 W_{vu}-W_{uv}=G_{xu}G_{vy}-G_{xv}G_{uy}\ge c g^2.
$$
这是因为单点预测给 $G_{xu}\ge c g/\alpha$，其余三项与 $g$ 可比。所有比较均使用轴值，因而不含 $B$。取 $\delta$ 小于任意两盒的相对间距、$D=4$。

以横线记各自在盒内的独立均匀平均。由磁场极限高斯和复 Wick 逐项上界，
$\overline{|F_{uv}-W_{uv}|}+\overline{|F_{vu}-W_{vu}|}=o_B(g^2)$。用非负光滑窗覆盖四盒，先得 $o(a_R^2)$，再用 $B$。由[六点双向交换 (7)](pointmirror.md)，
$$
 |G_{xy}J_{uv}-K_{xy}F_{uv}|
 \le H_{yv}(x) H_{xu}(y).
$$
四盒间每个这样的三点至多 $Cgb$，其平均至多 $C g^2 I_R$，只要平移中心后放宽两腿到 $A_R$。因此
$$
 \overline{J_{vu}-J_{uv}}
 \ge g b^2\big(c-C I_R/q(R)-o_B(1)\big).                           \tag{5}
$$
这里在 Wick 反对称差上逐项使用 $K_{xy}/G_{xy}\asymp b^2/g$。

取[单链有序二访 (3)](orderhit.md)的测度 $\mu_{uv}$，固定两端 $u,v$ 在指定盒中，$P_p$ 为该文的开链接合比例。只平均 $u,v$，取 $\nu=g^{-1}\overline{\mu_{uv}}$，总质量的热力学极限有界。令 $T$ 为两盒 $x,y$ 上 $P_p$ 的总和。则
$$
 \lim_{\rm vol}\int T\,d\nu\le C R^3 b\,I_R/q(R),\qquad
 \limsup_{\rm vol}\int T^m d\nu\le C (R^3 b)^m
$$
对某固定 $m>2$ 成立。第一项用一访公式。第二项对两盒分别应用[多个标记 (3)、(5)](onefar.md)，取 $m(3-\lambda)>3$。在同盒内标记互距至少 $l$ 时，两普通腿各付 $C\sqrt g$，每个标记付 $C_m b(l)$，因为盒径小于各盒间距。所有格点恒等式都先固定 $R$ 及各盒在有限自由图内使用。

由同一链的有序二访公式和 Hölder，
$$
 \overline{|J_{vu}-J_{uv}|}
 \le \frac{C g}{R^6}\limsup_{\rm vol}\int T^2\,d\nu
 \le C g b^2 (I_R/q(R))^{(m-2)/(m-1)} .
$$
与 (5) 合用，得到 (4)，其中 $B$ 只限制误差何时足够小。

## 从暂时有界到全尺度有界

取 $R$ 满足 (4)。对任意 $1\le r\le\delta R/2$ 取 $p=re_1$。由[交换三角式 (3)](collisionlimit.md)及[远腿界 (2)](onefar.md)，每个 $u,v\in A_R$ 有
$$
 H_{uv}(0)g(r)\le H_{up}(0)G(v)+H_{vp}(0)G(u)\le C g(R)^2 b(r).
$$
所以 $q(R)\le C q(r)$，对 $r>\delta R/2$ 固定倍率比较即可。常数仍与 $B$ 无关。由 (1)，
$$
 g(r)\le C g(R) b(r)/b(R)\le C g(R)(R/r)^\lambda .
$$
分二进壳求和，$\lambda<3$ 给出
$$
                A(R):=a_R/g(R)\le B_*                             \tag{6}
$$
对所有满足 (4) 的 $R$ 成立。原点一项可并入 $r=1$ 的壳。$B_*$ 完全独立于 $B$。

由固定倍率比较有 $A(2R)\le C_2 A(R)$。又有无穷多个二进半径使 $A(R)\le B_0$，其中 $B_0$ 固定。确实取 $X_R/\sqrt R$ 的向上纪录，由 $X_R\ge cR$ 知纪录无界。删去 $Q_{R/16}$ 后至少剩四分之三的质量，且外部每点至多 $g(R/16)\le Cg(R)$。

现只选一次 $B>\max(B_0,C_2 B_*)$。从超过 (4) 门槛的一个上述纪录开始，(6) 使下一半径仍满足 $A(2R)< B$，归纳即得所有更大二进半径都满足 (4)、(6)。反向 $g(R)\lesssim a_R$ 由一范数内球即得。也得到了 (2) 的上比较，有限个小半径另调常数。

## 反方向来自碰撞对角

现在[同号碰撞定理 (1)–(2)](collisionlimit.md)可取 $b_R=b(R)$，同一个 $A_R$，因为
$$
 L_R=(g(R)/a_R)^2 I_R\asymp q(R)
$$
对所有大二进半径成立。上界用逐腿反射，下界用 (4)。故存在固定 $C_3$ 使
$$
 \sup_{m\ge1}\limsup_{R\to\infty}\frac{q(2^{-m}R)}{q(R)}\le C_3 .
$$
取固定 $m$ 使 $2 C_3\le 2^{m\epsilon}$，超过依赖 $m$ 的门槛后按步长 $m$ 向内迭代。最后不足 $m$ 步的部分由固定倍率比较处理，门槛以下只有有限个比值。这证明 (2) 的下比较。一般整数半径由相邻二进半径得到。

## 两个端点

由[荷二增长判据](chargecriterion.md)，高斯假设给 $Y_R=\sum_{Q_R}K=R^{o(1)}$。一范数内球给 $b(R)\le R^{-3/2+o(1)}$，(2) 在 $r=1$ 给 $q(R)\ge R^{-o(1)}$，故 $g(R)\le R^{-3/2+o(1)}$。

最后用临界[折叠下界 (2)](../os/reflection.md)，
$$
            1\le C R g(R)\sum_{j=1}^R j g(j).
$$
和式至多 $R^{1/2+o(1)}$，所以 $g(R)\ge R^{-3/2-o(1)}$。再用 (2) 得 (3)。这里使用 $\beta_\chi$ 处磁化率发散。整个推论不对一般有序相适用。

若 (1) 成立而 (2) 或 (3) 失败，必有某个收敛子列的四点不满足 Wick 分解，按文首所引重构输入得到非高斯 Wightman 子列。仍有两项限制。首先尚未证明 (1) 对实际临界模型成立。其次即使 (1) 成立，本页也未排除 (2)、(3) 同时成立。固定端柱扭转曲率的一致上界仍待证明。
