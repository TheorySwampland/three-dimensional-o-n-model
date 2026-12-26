# 同时反号奇的原格镜奇增益

**研究推导，待复核。** 在[原格镜奇增益](mirror.md)的条件下写 $a_s=\sqrt{g_s}$。若读数 $F$ 对两色同时反号为奇、对 $M:x_1\mapsto -x_1$ 为奇，则有
$$
       \boxed{\qquad
          t_R(F)+m_R(F)\lesssim
                    \frac rR\frac{a_R}{a_r}\|F\|_{L^3(\nu_r)}
                         \qquad (R\ge2r).
               \qquad}                                              \tag{1}
$$
[整表求和 (1)](table.md#任意有限表)同样成立，右端改为上式用 $H_F$。若改取两色同时反号奇及 $M$ 奇的投影 $\mathcal P$，对任意 $1\le q<\infty$ 和多指标 $\beta$，
$$
 \boxed{\quad
 \left\|\sup_{\substack{|x|_\infty\le R/32\\ |f|\le1}}
      \left|E[\Delta^\beta(\mathcal P f)(X_x)\mid Y]\right|
                   \right\|_q
          \lesssim_{\beta,q} R^{-|\beta|}\frac rR\frac{a_R}{a_r}
                     \qquad (R\ge C_\beta r).
 \quad}                                                             \tag{2}
$$
$Y$ 及参考见[完整外端 (3)](table.md#先给出完整外端)。同样可将坐标镜奇换成空间中心反演奇，此时 (1) 只用 $m_R$ 项。这里不需要用于[真场双奇预测](../mask/odd.md)的精确伸缩子列。

## 纪录与折叠

以下一次处理有限表，取[整表纪录](table.md#任意有限表)中的 $p=3$、$w(r,h)=(h/r)a_r/a_h$ 和 $\zeta=7/4$。由[原格两侧幂 (1)](mirror.md#结论)，$w(r,h)\lesssim(h/r)^\zeta$ 且 $\zeta<3-3/p$。在 $16r\le h\le Tr$ 上取纪录，如所引证明，若无界，记半最优表的总单镜范数为 $a$，则 $h/r\to\infty$、$w(r,h)a\to\infty$。先用稀疏平移平均压去 $H_F>B$ 的尾，$B$ 充分大但固定。此步骤只要求 $h/r\to\infty$，允许 $r$ 有界。分成两类子列。

* 当 $r\to\infty$ 时，按[有限表的分箱](table.md#任意有限表)在 $\partial Q_{2r}$ 上预测，得到一族支在 $Q_{3r}$ 的固定次数、统一系数界的磁多项式，至少一份经双奇投影后单镜范数超过 $c a$。确实近似的表系数在每个分箱上的绝对值和不超过 $B$，分箱数固定。这里在表的预测上使用的是纪录的上盖，还没用到 (1)。
* 若 $r$ 有界，可先固定此格半径。两侧有限盒与正距外端的联合密度在独立边缘上有有限矩形简单函数的一阶逼近，这里外端只须取 $\partial Q_{2r}$。直接用[整表同一个有限分箱](table.md#任意有限表)的证明，取固定个数的边界角函数，再用三角多项式逼近即可。每枚点自旋在固定 $r$ 上是系数有界的磁窗，常数可依赖此 $r$。

设第一色在所得单项式中出现奇数次 $i$，第二色出现偶数次 $j$。必要时交换颜色。取 $s=3r$，仍用半径 $s$ 的归一均匀磁窗及其平移，写
$$
          A_l=X_l^i,\qquad B_l=Y_l^j,\qquad
          W_l=A_{-l}B_l,\qquad S=(1-M)W_s,\qquad H_*=\theta_h S .
$$
按[奇词折叠](../atlas/odd.md#折叠和推开)，每份相应单项式的镜奇投影满足 $t_h\le C_{i,j} t_h(S)$，可另乘归一后的系数上界。因为全部比较在同一全格零场图上，折叠中不使用尺度协变性。由纪录有 $t_h(S)\lesssim_{i,j}a$。

## 异色小窗

依[奇词推开 (2)–(3)](../mask/odd.md#先沿切向取反射)的原格不等式，有
$$
  0\le E[(A_{-l}-A_l)B_{3l}H_*]
          =E[(\tau_{le_1} W_{2l}-\tau_{2le_1}W_l)H_*] .
$$
对 $s\le l\le ds$，取充分大固定二幂 $d$。$W_l$ 的每枚定荷分量都是非零奇荷，按[推开时的共同转角](mirror.md#两枚推开的小窗分别取中心化预测)得
$$
              t_{\lfloor h/2\rfloor}(W_l)
                             \lesssim_{i,j,d} a_h/a_s .
$$
$A_l$ 同理。用[位移 (5)](mirror.md#大值先作稀疏平移平均)迭代并扣去 $B$ 的均值，均值项用 $H_*$ 关于 $M$ 的奇性。于是
$$
       t_h(S)^2/2=E[W_s H_*]
               \le E[A_{-ds}(B_{ds}-E B_{ds})H_*]+o_d(a^2).
$$
这也包括 $j=0$，其右端的期望为零。

令 $A',B'$ 为右侧两个因子在各自半径 $ds/4$ 的壳上的条件均值。第一个满足
$$
        \|A'\|_{L^6(\nu_{2ds})}\lesssim_i a_{ds}/a_s .
$$
确实按[共同转角](../wire.md#两张角表的共同转角)分别对有限个非零奇荷作比较，再以条件 Jensen 及小盒的六阶矩上盖即可。第二个如[中心化预测 (9)](mirror.md#两枚推开的小窗分别取中心化预测)有 $\|B'\|_{L^6(\nu_{2ds})}\lesssim_j(b_{ds}/b_s)^{1-\delta}$，$\delta>0$ 任意固定。关于 $M$ 奇投影后，$A'B'$ 是一份可用于同一纪录的新读数。反射 Cauchy 和纪录上盖给
$$
       |E[A'B'H_*]|\lesssim
             a^2 w(r,2ds)(a_{ds}/a_s)(b_{ds}/b_s)^{1-\delta}
                     \lesssim a^2 d^{1-(1+2\alpha)(1-\delta)}.
$$
这里 $\alpha$ 同[原格两侧幂](mirror.md#结论)。取 $\delta$ 小，再按先沿纪录、后送 $d$ 的次序，得 $t_h(S)=o(a)$，矛盾。

这给出整表的单镜结论。对单份 $2r\le h<16r$ 只须直接用反射 Cauchy 和删边。由[二进求和及位置平均](table.md)得整表的 $m_R$ 结论及 (2)，只须把倍程增长的上界幂改成 $\zeta=7/4<3$。
