# 固定高度的小场解与能量的连续极限

**研究推导，待复核。** 本页只涉及[无移除区的小场方程](vacuum.md#同一数据的两个解)，为比较不同去格距序列准备。高度 $h$ 从最粗端计，固定 $h$ 和粗格周期 $m$。取 $m$ 为 $5^h$ 乘[共同容许倍数](period.md#线性核与复制)的任一正整数倍。以第 $h$ 层格步为一，置
$$
       R=5^{N-h},\qquad x=d5^{-h},\qquad x_0=x/R .
$$
实数据记为 $U=(z,B)$，一枚复标量和三枚实键，所交给小场方程的细单位数据为 $(z/R,\bar z/R,B/R)$。以 $f_R=R\psi,\ A_R=R\alpha$ 记实际小场解。在 $\Lambda_m=\mathbb R^3/(m\mathbb Z)^3$ 把细场作边长 $1/R$ 的分片常数延拓，键按起点编号，周期边界照旧。导数用 $R$ 乘普通格差，按此约定记为 $\nabla_R$。积分计数因子为 $R^{-3}$。

## 结论

数据在固定充分小的闭上确界球内时，$f_R,A_R$ 在上确界范数收敛到唯一的 Lipschitz 极限 $F_h(U)=(f,A)$。以下各项也收敛。

* 总经典能量在每个单位盒上的站项，归一为 $R\,\mathrm{mE}$。
* [下一细级数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L79-L99)乘以 $R/5$，记其极限为 $\mathcal D_h U$。在下一细级按每步为一的单位，
  $$
      F_{h+1}(\mathcal D_h U)(y)
                    =\tfrac15 F_h(U)(y/5).                          \tag{1}
  $$

收敛在固定 $m,h$ 的所述实数据球上一致。所用小球半径和解的大小估计可以不依赖 $m,h$。特别这不涉及不同大环面上的随机场先后极限。以后对任意固定周期的重复数据使用这一结论，依据为[周期复制](period.md#线性核与复制)。

## 平均、相位和缩放

记 $P_r$ 为边长 $r=1,1/5,\ldots$ 的立方胞平均。必要时将胞量延为胞内常值。键平均 $Q_r$ 在每个方向 $i$ 定义为
$$
        (Q_r A)_i(q)=r^{-4}\int_{r(q+[0,1)^3)}
                           \int_0^r A_i(y+s e_i)\,ds\,d^3y .
$$
以 $P_r^R,Q_r^R$ 表示对应的格点均值。对固定 $r$，足够大的 $R$ 使 $rR$ 为整数。逐次五倍键平均按偏移展开正是离散的这个公式。树相位的连续算子为
$$
       \Theta_r A=
          \sum_{s=r/5,r/25,\ldots} s\,
                         \mathrm{tw}(Q_s A)^\uparrow .              \tag{2}
$$
其中 $\mathrm{tw}$ 是五倍块内的角点路径和减块均值，箭头表示延到边长 $s$ 的胞内，见[树相位定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L50-L71)。离散 $\Theta_r^R$ 用相同的有限和到 $s=1/R$。各项的上确界算子范数及按物理体积计的 $L^1$ 算子范数至多 $C s$。事实上 $Q_s$ 为正平均且保持各方向的积分，$\mathrm{tw}$ 在固定大小的块上行列和有界。故 $\Theta_r$ 及其伴随均在 $L^\infty$ 有界。对一致收敛到连续场的离散场，$Q_r^R,\Theta_r^R$ 分别按格值和分片常数值一致收敛。先截有限层用均值的 Riemann 和，再用几何尾即可。

[小球估计](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L60-L76)给
$$
      \|f_R\|_\infty+\|A_R\|_\infty+
          \|\nabla_R f_R\|_\infty+\|\nabla_R A_R\|_\infty
                   \le C\|U\|_\infty .                              \tag{3}
$$
协变差与普通差的换算见[小场比较 (1)](vacuum.md#同一数据的两个解)。以多线性插值取一致极限，分片常数值与插值之差趋零。离散导数的弱极限由分部积分确定为连续弱导数。

## 线性键核

对每个固定 $r$，记 $H_r^R$ 为[平均提升](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L97-L118)在比为 $rR$ 时的实矩阵。输入各个键单位向量，列的值及 $\nabla_R$ 分别有界于
$$
                C e^{-c\,{\rm dist}_r},\qquad
                  (C/r)e^{-c\,{\rm dist}_r},
$$
距离按 $r$ 胞编号。因此取子列后一致收敛到 Lipschitz 列。任意给定数据 $B_r$ 的极限提升 $H_r B_r=V$ 满足
$$
 \begin{aligned}
   Q_r V&=B_r,\\
   \int \operatorname{curl}V\cdot\operatorname{curl}W&=0
                                 &&(W\in H^1,\ Q_r W=0),\\
   \int \operatorname{div}V\,\Delta u&=0
                                 &&(u\in H^2,\ P_r u=0).
 \end{aligned}                                                       \tag{4}
$$
这些是[离散 Landau 条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L92-L101)的直接极限。说明受约束测试的逼近。$P_r,Q_r$ 均从光滑函数满射到对应的有限维格数据。对粗格 Fourier 字符，取同一频率的连续字符，每个 $r$ 单位的频率分量选在 $[-\pi,\pi)$。$P_r$ 的乘子为三个区间平均因子之积，$Q_r$ 再乘一个本方向区间均值，均非零。取实部和虚部即可处理实数据。故有固定光滑右逆，其采样后的矩阵趋于恒等。对光滑测试的采样，按离散数据误差用这个右逆及有限矩阵的逆作小校正。校正的任一固定阶差分均趋零。对所列 Sobolev 测试先光滑逼近再校正。由此 (4) 成立。

(4) 的解唯一。差的旋度为零，由 $Q_r$ 的积分保持性，均值也为零，所以差为 $\nabla u$，$u\in H^2$。$Q_r\nabla u=r^{-1}\nabla_{\rm lat}P_r u$，故 $P_r u$ 为常数。扣掉它，取 (4) 第三式给 $\Delta u=0$。旋度的离散 $L^2$ 范数也收敛。取同一数据的光滑离散校正提升 $W_R$，用第二式的离散版本把 $\|\operatorname{curl}_R V_R\|_2^2$ 换成与 $\operatorname{curl}_R W_R$ 的内积，极限由 (4) 等于 $\|\operatorname{curl}V\|_2^2$。故旋度强收敛。

当 $r<1$ 时，在这一固定的较细格上，$C_r^R$ 的作用由[受约束二次型的逆](period.md#线性核与复制)唯一确定。二次型为
$$
             \frac1r\int |\operatorname{curl}_R H_r^R B|^2 .
$$
这是将原来的 $(rR)^{-1}$ 乘细格曲率平方和按当前单位换算得到。由刚证的强收敛，固定维度的矩阵收敛。$C_r^R$ 由原界一致有界，任何聚点都满足同一个受约束逆的恒等式，故极限 $C_r$ 存在。两个核的行和、列和及差分上界也保留。

## 极限临界方程

设 $a=2(1-1/25)$，$D_A f=\nabla f+iAf$，$P=P_1$，$\Theta=\Theta_1$。写 $P^*$ 为从胞表延到单位胞的常值函数。实能量为
$$
  \mathcal E(f,A)=
      \int\left(\tfrac12|D_A f|^2+
               \tfrac12|\operatorname{curl}A|^2+
                       \kappa(|f|^2-x^2)^2\right)
             +\frac a2\sum_q |P(e^{i\Theta A} f)(q)-z(q)|^2 .
                                                                    \tag{5}
$$
用 $\mathcal J$ 表示去掉曲率项后此能量对键势的一阶导数。它在任意实有界方向 $V$ 上的值为
$$
 \int \mathcal J\cdot V
  =\int\operatorname{Im}(\bar f D_A f)\cdot V+
    a\operatorname{Re}\sum_q
       \overline{(P(e^{i\Theta A}f)-z)(q)}\,
                         P(i(\Theta V)e^{i\Theta A}f)(q).
$$
由 (2) 的伴随界，它属于 $L^\infty$。记 $H_r^*$ 为使用连续体积与格点计数的伴随。任一聚点满足
$$
 \begin{aligned}
   Q_1 A&=B,\\
   D_A^*D_A f+4\kappa(|f|^2-x^2)f+
                 a e^{-i\Theta A}P^*(P(e^{i\Theta A}f)-z)&=0,\\
   A&=H_1 B-\sum_{r=1/5,1/25,\ldots}
                        r^{-1}H_r C_r H_r^* \mathcal J .
 \end{aligned}                                                       \tag{6}
$$

具体由[离散方程和电流](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L123-L150)传递。标量式乘 $R^3$ 后按光滑测试分部积分，$\mathrm{pin}(N-h)\to a$。动能中的离散协变差在 $L^2$ 弱收敛到 $D_A f$，由 (3) 即可。原键流乘 $R^3$ 后一致有界，与任一一致趋向连续场的方向配对收敛到上述电流，软钉部分用 (2)。特别可用 $H_r^R$ 的各列。$\mathrm{DD}$ 中每层的因子 $(rR)^{-1}$ 经 $A_R=R\alpha$ 变为 $r^{-1}$，内层转置配对用 $R^{-3}$ 权。$H_r^*$ 从上确界范数到格点上确界范数至多 $C r^3$，$H_r,C_r$ 的行和有常数界，$\nabla H_r$ 行和至多 $C/r$。故 (6) 的和在值与梯度上分别有可和的 $C r^2,C r$ 上界。离散尾也有同一界，得到第三式。

## 统一小球内的唯一性

线性算子 $-\Delta+aP^*P$ 的逆在每个 $\Lambda_m$ 上从 $L^\infty$ 到 $W^{1,\infty}$ 有共同界。取有界源的胞平均近似，应用[缩放后的离散标量逆](vacuum.md#同一数据的两个解)，即
$-\Delta_R+\mathrm{pin}(N-h)(P_1^R)^*P_1^R$
的逆界。由 (3) 所用的紧性和弱方程得到连续解，核为零由能量式直接可见。若源仅有界，配对光滑测试时胞平均可直接过极限。

把 (6) 的标量线性部分取为这一算子。对两份同数据的解，设它们与数据的上述范数均至多 $c$。记差的 $W^{1,\infty}$ 范数之和为 $Z$。标量右侧之差和 $\mathcal J$ 之差的 $L^\infty$ 范数之和至多
$$
                           C(c+x^2) Z.
$$
事实上协变 Laplace 余项只含 $A\nabla f,(\operatorname{div} A)f,|A|^2 f$，针项扣掉无相位的线性项后再用 (2) 的行列和。势的线性部分贡献 $C x^2$，电流每项至少两枚小量。由线性标量逆和 (6) 第三行的几何和，得 $Z\le C'(c+x^2)Z$。先定小数据和小 $d$ 保证系数小于一。因此固定 $m,h$ 的解没有子列歧义。该证明也适用于随 $R$ 收敛的数据列，故在固定周期的紧数据球上一致。

## 能量和向下一级的传递

动能的强收敛可用标量方程与 $f_R$ 配对，所得范数平方只读一致收敛的势与针项，极限由 (6) 给出。对曲率能用[键的弱变分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L90-L94)，取 $A_R$ 减去与它有相同 $Q_1^R$ 数据的光滑校正提升。有限 $R$ 有
$$
          \int \operatorname{curl}_R A_R\cdot\operatorname{curl}_R V_R
                                  =-\int \mathcal J_R\cdot V_R
                     \qquad(Q_1^R V_R=0).
$$
用光滑测试及校正得到连续版本，再以光滑稠密性扩到 $H^1$。上述特殊方向的右端可按一致收敛过极限。与 (4) 相同的范数论证给旋度强收敛。现在以[每盒的合并能量](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L19-L34)逐胞使用两项强收敛，即得 (5) 的相应局部项。

下一细级数据由[残差份额公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L81-L89)给出。键为 $Q_{1/5}A/5$。标量为
$$
        \frac15 P_{1/5}(e^{i\Theta_{1/5}A}f)
          +\frac1{125} e^{-i\,\mathrm{tw}(Q_{1/5}A)/5}
                 (z-P_1(e^{i\Theta_1 A} f))^\uparrow .
$$
这里 $\mathrm{sig}(N-h-1)/\mathrm{sig}(N-h)\to1$。两者显然连续收敛。有限格的嵌套临界性与小球唯一性传到极限，正是 (1)。

## 只用场值选择嵌套的小球

以后还用到 $\|F_h(U)\|_\infty\le c_*$ 时，$\|U\|_\infty\le C c_*$，只要 $U$ 已在上述固定存在域。键由平均给出。在每个单位胞内取同一非负光滑内窗，积分一，与 (6) 的标量式配对。将协变 Laplace 移到窗上，其 $L^1$ 范数由 (3) 一致控制。$z$ 的系数是 $a$ 乘窗与 $e^{-i\Theta A}$ 的积分，模有正下界。其余项均为 $O(c_*)$。因此可取以下实域
$$
       \mathcal U_h=\{U\text{ 在固定小数据球内},
                              \ \|F_h(U)\|_\infty\le c_*\}.
$$
它含统一的较小数据球。$c_*$ 取足够小，(1) 保证 $\mathcal D_h U$ 已在固定数据球内且解的值至多 $c_*/5$。该数据再作固定小上确界位移，解仍在 $\mathcal U_{h+1}$，由[小场位移](vacuum.md#同一数据的两个解)的极限即可。这一步让以后各高度都能使用同一个余量。
