# 有号磁场的压强极值与保留两端的诱导子图

**有限图定理，研究推导待复核。** 取无自环有限铁磁 XY 图，单点单位圆 Haar 概率。给定普通耦合上界 $J^0$，对 $0\le q_i\le1$、$0\le J\le J^0$ 写
$$
 z_i=X_i+\mathrm iY_i=\sqrt{q_i}\,e^{\mathrm i\theta_i},\qquad
 Z_{q,J}(f)=\int\exp\!\left(\sum_{i<j}J_{ij}\Re(z_i\bar z_j)
                             +\sum_i f_i X_i\right)d\theta,
 \qquad P_{q,J}(f)=\log\frac{Z_{q,J}(f)}{Z_{q,J}(0)} .
$$
$f$ 是任意实表，纵场允许混号。以 $P^D$ 记满半径、原边强 $J^0$ 的诱导子图 $D$ 上同一增压，场自动限制到图内。$P=P^V$。有
$$
 \boxed{\quad
      \max_{q,J,\,0\le r\le1}P_{q,J}(rf)
       =\max_{D\subset V}\{P^D(f_+)+P^{D^c}(f_-)\}.
       \quad}                                                       \tag{1}
$$
这里 $r$ 是逐点外场衰减，$f=f_+-f_-$ 为正负部。这把[有号源的二阶极值](../kelvin/bond.md)推广到任意剂量。与 [Ising 的分隔面补偿](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Barrier/Compensation.lean)相比，(1) 先固定反向场再选图，不用任意混号场协方差受同图零场支配。后一个比较在 XY 有[反例](../../continuity/longitudinal.md)。

## 在零场删一条路

固定 $q,J$，省略下标。记 $U(f)=\exp P_{q,J}(f)$，$m_i=E_f X_i$。对非负表 $\psi$，写 $X_\psi=\sum_i\psi_i X_i$，其余读数同样约定。取[单色开路](../arm/vacuum.md#记号与抽路)的零场横色测度，两端权均取 $\psi$，将质量乘二，记所得测度为 $\Pi_{\psi\psi}$，故总质量为 $E_0|z_\psi|^2$。只用开路抽取以后的剩余平方半径 $q'$。有
$$
 \boxed{\begin{aligned}
   &\int\left(e^{P_{q',J}(f)}-U(f)\right)d\Pi_{\psi\psi}
        -2\sum_{i<j}\psi_i\psi_j\partial_{J_{ij}}U(f)\\
   &\hspace{18mm}=-U(f) E_f\Re(z_\psi^2)
            \ \ge\ -U(f)(\psi\cdot m)^2 .
 \end{aligned}}                                                     \tag{2}
$$

确实在零场插入 $Y_\psi^2\exp(X_f)$。横色两端必须互配，抽完这条路后纵色指数仍在，只须把各点半径换成剩余半径。故积分中第一项为 $2 U(f) E_f Y_\psi^2$。这在混号场下也直接成立，因可先逐项用 $|f|$ 展开控制绝对和。微分项为 $U(f)(E_f-E_0)|z_\psi|^2$，对角的 $q_i$ 与场无关。合并即得等式。最后的不等式等价于
$$
            \operatorname{Var}_f(X_\psi)\le E_f Y_\psi^2 ,
$$
是[有号背景的单向比较 (1)](../../walsh/finite/pencil.md#结论)在原点的二阶项，半径可吸入外腿及普通耦合。这里 $\psi\ge0$，没有把该比较用于有号方向。

## 极值图

固定 $r$，把 $rf$ 暂记为 $f$。在紧集上最大化 $U(f)$，再在最优图中最小化 $\sum_i q_i$。只看 $q_i>0$ 的点及其间 $J_{ij}>0$ 的边。若有一点 $m_i=0$，取 $\psi=\delta_i$。若有一条边上两端的 $m$ 异号，取两端的正凸组合 $\psi$ 使 $\psi\cdot m=0$。两种情况下 $\Pi_{\psi\psi}$ 质量均严格正。路几乎处处使至少一个 $q_i$ 严格减小，包含同点的零步路，故 (2) 左边的积分严格负。双点时唯一涉及的边可向下减弱，极大性给出其偏导非负，仍与 (2) 矛盾。

因而每一连通分量中各点均值全正或全负。在正分量上，由压强凸性，把全部负场去掉只会使其增压上升。再复原半径、耦合及正向外场，仍由 Ginibre 比较上升。负分量先把场同时反号即可。将同号分量合并也可复原它们之间的所有普通边。没有使用的点任选一侧补回。这给 (1) 上界。反向只须删去 $D,D^c$ 之间的边，在每侧只保留指定符号的场。

## 一次分区同时保留两项增压

以下一律用原图。对非负 $a,b$，置
$$
    L_a(D)=P(a)-P^D(a),\qquad
    T(a,b)=a^{\mathsf T}K_{a+b} b,\qquad K_w(i,j)=E_wY_iY_j .
$$
则有同一对互补诱导子图满足
$$
  \boxed{\quad
      0\le L_a(D)+L_b(D^c)\le
        P(a)+P(b)-P(a-b)\le\tfrac{\pi^2}2 T(a,b).
          \quad}                                                   \tag{3}
$$
两场可重叠。中间一步用 (1) 及 $(a-b)_+\le a,(a-b)_-\le b$。最后用 $P(a)+P(b)\le P(a+b)$ 和[对向扭转 (4)](../../walsh/finite/opposite.md#两端全角范围)。特别 $T(a,b)\le b\cdot m(a)$。

写 $a=u+v$，$u,v\ge0$，令 $F(u,v)=P(u+v)-P(u)-P(v)$。则
$$
  F^D(u,v)\ge F(u,v)-L_a(D),\qquad
  L_b(D^c)\ge \tfrac12\sum_{i\in D} b_i m_i(b).                    \tag{4}
$$
第一式用两份单独的增压均随删点不增。第二式先只删去 $D$ 内的外场，沿场 $b\mathbf1_{D^c}+t b\mathbf1_D$ 积分。各点均值至少为 $m_i(tb)\ge t m_i(b)$，由 [Ginibre 及横核沿场下降](../../lee/response.md#正场与分离源)和 $m(w)=K_w w$ 即得。再删点只使单独的增压更小。

因而原图上的 $F$ 很大时，可在保留不少于 $F-\pi^2 T(a,b)/2$ 的同一子图上约束任意一张 $b_i m_i(b)$ 表的入图总量。分离两组源时若 $D$ 中已无连路，则 $F^D=0$。一般情形由[两端相对角 (1)](../../lee/phase/angle.md#定理)有 $F^D\le 2\log(2)T^D(u,v)$。这一方向无需假定原图混合增压与角曲率同阶。

## 给定一张分隔面的每点上界

取 $S$ 与 $u,v$ 的支撑不交。设 $\max_{i\in S}m_i(u+v)\le M$，且存在非负表 $b^0$ 满足
$$
       \inf_{i\in S} m_i(b^0)\ge A>0,\qquad
                      b^0\cdot m(u+v)\le B .
$$
则对任意 $t>0$ 存在随机诱导图 $D$，每份实现都有
$$
  \boxed{\begin{aligned}
     F^D(u,v)&\ge F(u,v)-\tfrac{\pi^2}2 (B+t M),\\
     \sup_{i\in S}\Pr(i\in D)&\le
                         \frac{\pi^2(B+t M)}{t A}.
  \end{aligned}}                                                     \tag{5}
$$
事实上对任意 $S$ 上概率 $\pi$ 在 (3) 取 $b=b^0+t\pi$，再用 (4) 及 $m(b)\ge m(b^0)$ 得到上面阈值的 $\pi(D)$ 上界。将满足第一行的所有 $D$ 的指示函数取凸包，有限极小极大即给同时的边缘上界。也可只保留 $D$ 在 $S$ 上的限制，在 $S$ 外补回全图。此时将第一行换成同一下界除以 $2\log 2$ 后用于 $T^D$，由角曲率增边单调性成立，不要求 $F^D$ 随普通边单调。
