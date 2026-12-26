# 小盒的整张白报告对原格完整外部的两色响应

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[非零全格距极限 W](../normalization.md)和[标准柱曲率 H](../../os/vector/twist.md)。对照[完整外部的磁谱展开](../separated/raw-wall.md)与[局部字母](../replica/letter.md)。本页只留两个系数，用两只普通磁窗直接给出系数，并在实际变差质量及其位置差分中保留去首荷后的精确幂
$$
                     e=D_2-\Delta>D_2/2 .
$$
无需 (P)。内盒报告强度可以任意依赖倍率，但仍要在每次固定倍率后送格距。

## 观测和系数

设 $B$ 为充分大的正整数，$s$ 为趋于无穷的正整数，$R=Bs$，
$\chi_s=\sum_{Q_s}E[s_0\cdot s_i]$。写 $Z$ 为 $Q_R$ 外的全部真角，可读 $S_R=\partial Q_R$。在 $x+Q_s$ 上作逐点报告
$$
           \sqrt{t/\chi_s}\,s_{x+i}+W_i,\qquad i\in Q_s ,
$$
$W_i$ 为独立标准二维高斯。$0\le t<\infty$ 固定。允许把整表经任意私有核改成 $Y_x$，核可随 $B,s,t$ 改变。故包含任意掩膜以及总精度矩阵不超过 $t/\chi_s$ 乘恒等的线性高斯表。输出取标准 Borel 空间。讨论位置差分时，同一私有核随盒心平移，报告以相对坐标编号。

把产生 $Y_x$ 的核记为 $Q_x(dy\mid s)$，其作用在自旋取负前后的半和、半差为 $Q_x^\pm$。设
$$
   P(dy)=\mathcal L(Y_0),\qquad
   K_x^\pm(Z,dy)=E[Q_x^\pm(dy\mid s)\mid Z].
$$
给出的真条件律为 $K_x^++K_x^-$。直接读整表时，半和及半差也可对输出 $y,-y$ 取。

取固定非负光滑窗 $f$，积分为一，紧支在 $Q_{1/4}$ 内。定义两个分量的有界磁窗
$$
       U_s^a=\sin\left(\frac{\eta}{s^3 v_s}
                                 \sum_i f(i/s)s_i^a\right),\qquad
       v_s=\sqrt{\chi_s/s^3},\quad a=1,2 ,
$$
$\eta>0$ 是固定小常数。记
$$
 \begin{aligned}
     H^a&=\mathsf T_{1024R e_1} U_R^a,\qquad
     \kappa=E[U_s^1 H^1]=E[U_s^2 H^2],\\
     M_a(dy)&=\kappa^{-1}E[H^a;\ Y_0\in dy],\qquad
     V_x^a=E[\mathsf T_x U_s^a\mid Z].
 \end{aligned}                                                       \tag{1}
$$
$\mathsf T$ 为整格平移。$M_a$ 是确定的有号测度，两个交叉分量的校准配对为零。此处的远窗只用来定标系数，不加入报告。

## 结论

对每个固定 $1\le p<\infty$，
$$
 \lim_{s\to\infty}\kappa\asymp B^{-\Delta},\qquad
              \limsup_s\left\|dM_a/dP\right\|_{L^p(P)}\le C_p .      \tag{2}
$$
对位置差分多重指标 $\nu$ 记 $k=|\nu|$，对有号测度值或标量值随机函数置
$$
         \mathcal N(F)=
            \left\|\sup_{|x|_\infty\le R/256}
                   \big\| R^k\nabla_x^\nu F_x\big\|_1\right\|_p .
$$
内范数为变差质量，标量时用绝对值。则
$$
 \boxed{\begin{aligned}
      \limsup_s \mathcal N(V^a)                &\le C_{p,\nu} B^{-\Delta},\\
      \limsup_s \mathcal N(K^+-P)             &\le C_{p,\nu} B^{-D_2},\\
      \limsup_s \mathcal N\left(K^--\sum_{a=1}^2 V^a M_a\right)
                                               &\le C_{p,\nu} B^{-e}.
 \end{aligned}}                                                     \tag{3}
$$
常数与 $t,B$ 和私有核无关，可在每个 $B$ 上另选任一有限的 $t=t(B)$。真实外部还可经任意不随 $x$ 改变的私有通道处理，式中对 $Z$ 的预测相应改为给定该输出。

## 整表的有界测试可同时移到连续场

下面以 $s$ 为物理长度单位。固定 $t$。对任一随格距改变的 $|g_s|\le1$，先积分报告噪声和私有核，
$$
                       F_s=E[g_s(Y_0)\mid\text{全部自旋}].
$$
可抽取子列，使 $F_s$ 在磁场耦合下强收敛到只读 $Q_2$ 中连续磁场的 $F$，$|F|\le1$。这里所需的具体含义是，允许同时取固定个数的平移、坐标反射和统一反号副本，平移量除以 $s$ 有极限，则其全部联合矩收敛到相同操作后的连续磁读数的矩。对一切 $1<q<\infty$ 还有
$$
                         \|F\|_q\le\liminf_s\|g_s\|_{L^q(P)}        \tag{4}
$$
沿所用收敛列成立。

说明这一点以处理上确界中的测试。可先在 $Q_2$ 内读同强度的全部格胞白表，原读数由私有核取得。用[匹配白化 (2)](../pressure/matched.md#结论)记 $T_s$ 为把原场读数 $X$ 送至整白表相对固定白噪声 $\gamma_0$ 的有号密度
$N_s(X)$ 的算子。其在 $\|X\|_2\le1$ 上的像关于所有 $s$ 在某个 $L^r(\gamma_0)$ 中共同预紧，$r>1$ 可随 $t$ 变化。将测试写成白化表的有界函数 $G_s$，已积分其余私有随机数。取弱星极限 $G$。则
$$
       \|F_s-T_s^*G\|_2
          =\sup_{\|X\|_2\le1}
             \left|\int(G_s-G)T_s X\,d\gamma_0\right|\to0
$$
由共同预紧即得。把 $G$ 在 $L^{r/(r-1)}(\gamma_0)$ 中以同界连续柱函数逼近，仍在原格二阶中一致逼近。

对固定柱函数，白化矩阵在测试向量上有强极限，因为[磁协方差按算子范数收敛](../pressure/matched.md#一固定阶-wick-核)。取格胞关于格点居中。积分独立噪声后只剩有限个磁窗的有界连续函数，窗向量的二阶逼近误差由协方差算子范数一致控制。由 W，任意上述共同平移与反射的有限个副本有联合极限，先对光滑窗验证，再作二阶逼近。两步逼近在每个副本上的二阶误差相同，故也对原测试成立。条件 Jensen 及有界收敛给 (4)。若测试使用统一更大的固定界，同样成立。

## 两色系数和单镜

记 $U^a$ 为 $U_s^a$ 的连续磁读数，$H_B^a$ 为对应远窗。由[远腿系数](gap.md#把常数换成算子范数)的有界性和三阶 Taylor 估计，
$$
        \gamma_b(U^a)=c_\eta\delta_{ab},
               \qquad c_\eta=c\eta+O(\eta^3),\quad c>0.
$$
此处取 $Q_2$ 为固定内支撑，按二点单位调 $\gamma$，对同一内盒内的全部读数使用相同的调法。固定 $\eta$ 充分小。直接在 $\kappa$ 展开两只正弦，线性配对在连续极限中为 $\eta^2$ 乘一项与 $B^{-\Delta}$ 可比的正数。其余每项至少一对跨端腿，其绝对配对至多 $C B^{-\Delta}$，其它各对至多固定常数。Wick 和阶乘求和给 $O(\eta^4 B^{-\Delta})$，证得 (2) 第一式。用同一展开或连续映射定理均可先过格距极限，记 $\kappa_B=\lim_s\kappa$。

对 $g_s$ 取上节子列，则
$$
     c_{a,s}:=\int g_s\,dM_a
          \ \longrightarrow\ c_a(F)=\frac{E[F H_B^a]}{\kappa_B}.
$$
由[半空间的奇部 (1)](gap.md#结论)有 $|c_a(F)|\le C_q\|F\|_q$ 对每个 $q>1$ 成立。具体地以 $B$ 为单位，$H_B^a$ 是固定远端有界读数，$F$ 的支撑半径为 $2/B$。为证 (2) 第二式，取 $p>1$ 并以 $q=p/(p-1)$ 对偶。固定 $B$ 后，充分大 $s$ 时 $\|dM_a/dP\|_\infty\le C B^\Delta$。故当 $L^p$ 范数至少为一时，其标准对偶测试的上界可取为 $(C B^\Delta)^{p-1}$，对固定 $B$ 仍是常数。沿上极限使用 (4) 即得，$p=1$ 由 Jensen 给出。

以下再次取 $|g_s|\le1$。设 $F^\pm$ 是 $F$ 的反号偶奇部分。置
$$
              F_0=F^--\sum_a \frac{\gamma_a(F^-)}{c_\eta}U^a .
$$
这份有界读数的 $\gamma$ 为零。由[去首荷后的 (1)](gap.md#结论)，
$$
            |c_a(F)-\gamma_a(F^-)/c_\eta|
                =|E[F_0 H_B^a]/\kappa_B|
                            \le C B^{-(e-\Delta)} .                 \tag{5}
$$
于是对 $256\le l\le B$，由[两端独立尺度 (2)](gap.md#结论)，
$$
 \begin{aligned}
 t_l(U^a)&\le C l^{-\Delta},&
 t_l(F^+-EF)&\le C l^{-D_2},\\
 t_l\left(F^--\sum_a c_a(F) U^a\right)
           &\le C l^{-e}+C B^{-(e-\Delta)}l^{-\Delta}
                  \le C' l^{-e}.
 \end{aligned}                                                       \tag{6}
$$
固定较小倍率用有界性即可。若几何中的 $Q_2$ 需要把下限 $256$ 乘固定数，也由此处理。

## 先在中间整壳给单个测试取矩

在原格以 $A_s$ 代表以下三张表之一，并依次赋予下列幂
$$
          U_s^a,\quad F_s^+-E F_s,\quad
                F_s^--\sum_a c_{a,s}U_s^a ;
         \qquad d=\Delta,\ D_2,\ e .
$$
三张表的上确界在固定 $B,t$ 后对所有充分大的 $s$ 都由共同常数控制，常数与 $B,t$ 无关，见 (2)。对 $h\ge 4s$ 设 $u(h)=(2s/\min(h,R))^d$，从 $h=2s$ 开始也用同一公式。由 (6) 和测试的共同子列论证，
$$
                         t_h(A_s)\le C u(h)                        \tag{7}
$$
对所有充分大的 $s$ 一致成立。确实对 $4s\le h\le R$ 的反例可取 $h/s$ 收敛，单镜平方随此子列传至 (6)。更大的 $h$ 只须用反射范数单调性。所有幂严格小于 $3/2$，$u$ 在固定倍率处停止下降后仍满足[单镜传递的尺度条件 (2)](propagate.md#条件与结论)。

取 $J=S_{\lfloor R/2\rfloor}$。由该文 (3)，$|x|_\infty\le R/128$ 时
$$
      \| R^k E[\nabla_x^\nu\mathsf T_x A_s\mid J]\|_{2p}
                                                \le C_{p,\nu}B^{-d}. \tag{8}
$$
这是逐个测试的界，但充分大 $s$ 的门槛可统一于所有测试。否则可沿反例逐个选取测试，仍与 (7) 及单镜传递矛盾。

## 全部测试和全部位置

先将 $Z$ 只取 $S_R$。记 $k(z,w)$ 是 $(Z,J)$ 联合律相对其真实边缘积 $\mu_Z\otimes\mu_J$ 的密度。固定比例在中间切开，真联合边缘受独立参考积的常数倍控制。由[真实边缘下的三半阶矩 (2)](../../ising-ii/compact.md#真实边缘下的可积性)，
$$
      \iint k^{3/2}\,d\mu_Zd\mu_J\le C .
$$
对 $p\ge2$，按 $\int k(z,w)\,d\mu_J(w)=1$ 插值，得
$$
       \left\|\|k(Z,\cdot)\|_{L^{2p/(2p-1)}(\mu_J)}
                                                \right\|_p\le C .
$$
确实内层范数至多为 $(\int k(Z,w)^{3/2}d\mu_J(w))^{1/p}$。

给定 $J$ 后，内测试的预测与 $Z$ 条件独立。将 (8) 与 $k(z,\cdot)$ 积分，用 Hölder 后即可对固定 $z$ 同时取全部模一测试的上确界。对测度值的两行，这正是相应位置差分的变差质量。可先在可数生成代数的有限划分上取上确界再取极限。故 (3) 对每个 $x$ 已成立，常数一致。$p<2$ 用二阶即可。恢复完整外部不改预测。

最后在 $Q_{\lfloor R/128\rfloor}$ 用三个坐标依次作一次平均及一次差分恢复。对标量或测度值的 $G_x$，逐轴望远镜得到
$$
     \sup_{|x|\le R/256}\|G_x\|_1
       \le C\sum_{\rho\in\{0,1\}^3} R^{|\rho|-3}
                        \sum_{|x|\le R/128}\|\nabla^\rho G_x\|_1
$$
其中最大模用于位置，差分只取落在大盒内的项。将逐位置结果用于 $\nu+\rho$，再用 Minkowski，即得 (3)。
