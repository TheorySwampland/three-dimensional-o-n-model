# 联合正映射的时间导数与一阶能量

**研究推导，待复核。** 设 $K\ge0$ 自伴，$\alpha_s(X)=e^{isK}Xe^{-isK}$。设 $\mathcal M,\mathcal C$ 是同一 Hilbert 空间 $\mathcal H$ 上的冯诺依曼代数，$[\alpha_s(\mathcal M),\mathcal C]=0$ 对 $|s|<1$ 成立。允许把这里的时间一换成任意固定正数。假设对 $0<u\le1$，
$$
           e^{-uK} X e^{-uK}=\sum_l\omega_l(X) D_l,\quad
           \sum_l\|\omega_l\|\|D_l\|\le e^{C u^{-p}},
                \qquad X\in\mathcal M .                              \tag{1}
$$
$\omega_l$ 为有界线性泛函，$p>0$ 固定。若另有 $\mathcal M_0$ 满足 $\alpha_s(\mathcal M_0)\subset\mathcal M$ 对 $|s|<b_0$ 成立，则对
$$
          \pi_s(X\otimes Y)=\alpha_s(X)Y,\qquad
            F=F^*\in\mathcal M_0\otimes_{\max}\mathcal C
$$
有
$$
 \boxed{\quad
   \left|\left.\partial_s\langle\psi,\pi_s(F)\psi\rangle\right|_{s=0}\right|
      \le C'\|(1+K)\psi\|\,\|\pi_0(F)\psi\|,
                  \qquad \psi\in\operatorname{Dom}K .\quad}          \tag{2}
$$
最大张量积只需后文的自然映射，不要求其对子代数单射。常数仅依赖 (1) 及两个时间区间，若 $\mathcal C$ 并入任意参考空间仍相同。以下构造一整份表示的全纯因子，使各输入能量带间的导数交叉项可求和。

## 行与列的不同热界

以 $\mathcal A=\mathcal M\otimes_{\max}\mathcal C$ 为测试代数，$P_E=\mathbf1_{K\le E}$，$\mathcal H_E=P_E\mathcal H$。在固定复圆盘内记
$$
                  \Phi_s(F)=P_E\pi_s(F)P_E
$$
的全纯延拓为 $\Phi_z$，按 $\mathcal A\to\mathcal B(\mathcal H_E)$ 的完全有界范数计算。对实 $s$ 它是保单位完全正映射，$\Phi_{\bar z}(F^*)^*=\Phi_z(F)$。

确实，按[联合表示的延拓](generator.md#正态曲线)，上半平面 $z=s+iu$ 取 $Y e^{izK} X e^{-izK}$ 的次序，两端取 $P_E$，下半面用伴随。当 $E$ 固定时，底下实段处两次序相同，故穿过实轴。记 $K_E=K|_{\mathcal H_E}$，写
$$
           \Psi_z(F)=\Phi_z(F)e^{2izK_E}.
$$
在上半平面，右端指数抵消后，中间的 $X$ 两侧都有 $e^{-uK}$。因线性泛函的完全有界范数就是其范数，由 (1) 分解后取切片，有
$$
           \|\Psi_z\|_{\rm cb}\le e^{C u^{-p}},\qquad
           \|\Phi_z\|_{\rm cb}\le e^{2uE+C u^{-p}} .                  \tag{3}
$$
同一估计可在 $\mathcal H$ 与参考空间的张量积中使用 $K\otimes1$ 和 $\mathcal M\otimes1$，只须把 $D_l$ 也补上恒等。

对 $\Phi$ 在整个菱形，$\Psi$ 在上半个菱形，分别使用[端点乘子](warm.md#压住实轴两端)及最大模原理。先处理各级矩阵上的代数有限和，每个有限和在实轴端点处有平凡的逐项界。上半个菱形的底边上 $\|\Psi_s\|_{\rm cb}\le1$。于是对一个固定 $b>0$，
$$
  \sup_{|z|\le 3b}\|\Phi_z\|_{\rm cb}\le C_E,\qquad
  \sup_{\substack{|z|\le 3b\\ \Im z\ge0}}\|\Psi_z\|_{\rm cb}\le C_1,
                                                                        \tag{4}
$$
其中 $C_1$ 与 $E$ 无关。完备化后仍有这些界。逐矩阵元的 Cauchy 系数有同样的完全有界估计，故两映射在开圆盘内按该范数全纯；$\Psi$ 在下半盘内的界允许依赖 $E$。把 $b$ 缩到小于 $b_0$。

## 完全正支配

对线性映射 $L$ 记 $L^\natural(F)=L(F^*)^*$。若
$$
                \begin{pmatrix} Q_1&L\\ L^\natural&Q_2\end{pmatrix}
                           :\mathcal A\to\mathcal B(\mathcal H_E^{\oplus2})
                                                                        \tag{5}
$$
完全正，称 $(Q_1,Q_2)$ 支配 $L$。若 $\|L\|_{\rm cb}\le C$，可取 $\|Q_i\|\le C$。

说明最后一项。缩放到 $C=1$。在 $M_2(\mathcal A)$ 的算子系中，主对角只取标量，非对角任意。主对角不变，非对角施以 $L,L^\natural$，所得映射保单位且完全正。在每个矩阵层，把可逆的正主对角块化为恒等后，正性正是非对角为收缩；一般情况加正标量趋零。把映射完全正地延至整个 $M_2(\mathcal A)$，作用于四块都为 $F$ 的矩阵即得 (5)。这里延拓可直接用实 Hahn–Banach。在有限维输出 $\mathbb C^d$ 中，对应于一个 $d$ 级放大后的正泛函，由各坐标向量的配对求和给出。保其在单位上的值和范数延拓，再逐块还原映射。任一级正性将所测向量表在 $\mathbb C^d$ 中展开后归于这个泛函的正性。一般输出空间先压到任意有限维，取各个输入处的弱算子聚点。

在 $|z|\le2b$ 上可取一份固定完全正映射 $Q_*$，使 $(Q_*,Q_*)$ 支配所有 $\Phi_z$，并使这些映射相对于这份支配在圆盘内部按范数全纯。具体地，把 $\Phi_z$ 写成以 $z/(2b)$ 为变量的幂级数，各系数的完全有界范数之和有限。用 (5) 将各份主对角的和累加为 $Q_*$。在 $\mathcal A\odot\mathcal H_E$ 上以
$$
             \langle F\otimes\xi,G\otimes\eta\rangle_*
                            =\langle\xi,Q_*(F^*G)\eta\rangle
$$
作商完备化，记为 $\mathcal L$，$\sigma$ 为左乘表示，$J\xi=1\otimes\xi$。支配意味着同样用 $\Phi_z$ 代替 $Q_*$ 的型由一枚收缩 $D(z)\in\sigma(\mathcal A)'$ 表示；交换性来自将左乘移到另一侧。因此
$$
             \Phi_z(F)=J^*\sigma(F)D(z)J,\qquad D(\bar z)=D(z)^* .
$$
幂级数中每个系数的代表均为收缩，遂有内部全纯性。实轴上 $D(s)\ge0$。

还可以增大 $Q_*$，使上半圆弧 $|z|=b$ 被分成有限段，每段有固定的一对 $(Q_1,Q_2)$ 支配该段所有 $\Psi_z$，且
$$
                    0\le Q_i\le Q_*,\qquad \|Q_i\|\le C_1+1 .        \tag{6}
$$
这里的序均为完全正序。确实，对 $\Psi$ 同样先取一份可依赖 $E$ 的幂级数总支配。按该支配的代表在小段上与中心值任意接近，故差可由范数至多一的固定完全正映射在两侧支配。只在中心值处用 (4)–(5) 给一对代价 $C_1$ 的支配，合计即得。将各段的有限份支配加入 $Q_*$ 后再作上述完备化即可。

在上弧每一段，用 $A_1$ 表示 $Q_1$ 在 $\mathcal L$ 上的正收缩代表。由 (5) 的正性，对所有 $\xi\in\mathcal H_E$ 和 $v\in\mathcal L$ 有
$$
     |\langle v,D(z)J e^{2izK_E}\xi\rangle|^2
       \le\langle v,A_1v\rangle\,\langle\xi,Q_2(1)\xi\rangle .         \tag{7}
$$
先对 $v=\sum F_i\otimes\eta_i$ 验证，此时非对角正是 $\Psi_z(F_i^*)$ 的配对之和。

## 下半圆盘的因子

取 $0<\delta<1$，满足 $\delta\|Q_*\|\le1$。在下半圆盘 $|z|<b,\ \Im z<0$ 的边界指定算子权
$$
         M(s)=D(s)+\delta I\quad(-b<s<b),\qquad
         M(\bar z)=A_1+\delta I\quad(|z|=b,\ \Im z>0).
$$
各处 $\delta I\le M\le2I$，与 $\sigma(\mathcal A)$ 交换。有可逆全纯 $B$，它与其逆均有界、均与 $\sigma(\mathcal A)$ 交换，且边界值满足
$$
                             B^*B=M .                                \tag{8}
$$
给出证明。以保形映射换到单位盘，在 $\mathcal L$ 值 Hardy 空间 $H^2$ 上按 $\int\langle f,M f\rangle$ 赋等价范数。乘坐标 $w$ 是纯等距，因 $\bigcap_{n\ge0}w^nH^2=0$。$wH^2$ 的正交补 $\mathcal W$ 经零点评价与 $\mathcal L$ 有界可逆对应，且交织常数表示。评价映射的酉极分解部分仍交织。以此酉把各份 $w^n\mathcal W$ 送至普通 $H^2$ 上的 $w^n\mathcal L$，得到交织乘 $w$ 和常数表示的酉。两个空间的范数等价，故按普通范数它和逆都是有界乘子。确实先看常向量的像，再乘多项式；用点值再生核得逐点的算子界。乘子即 $B$ 和 $B^{-1}$。酉性在任两单项式上给出 (8) 的每个 Fourier 系数。只需对每对固定向量读边界值，不要求所有向量共用同一例外零集。

在上半盘置
$$
                  B(z)=B(\bar z)^{-*}\big(D(z)+\delta I\big).
$$
这与下半盘的函数在开直径上有相同的几乎处处边值。因此拼成整个圆盘的有界全纯函数，界暂依赖 $\delta,E$。可对标量矩阵元将两侧积分线趋近直径，再用 Morera 定理。具体地，Hardy 边值沿弧的非切向收敛对每个固定向量按二次范数成立，(8) 也给 $B^{-*}M=B$ 的边值恒等式。若 $\mathcal L$ 不可分，在给定可数向量表的可分约化子空间上读这些计算即可。取生成该子空间的算子为 $B,B^{-1},D$ 在各自可数稠密点的值、各份 $A_1$ 及它们的伴随。

令 $L(z)=B(z)J$。在下弧由 (6)、(8) 有 $\|L(z)\|\le C_2$。上弧由 (7)–(8) 得
$$
       \| B(\bar z)^{-*} D(z)J e^{2izK_E}\|
                      \le\sqrt{C_1+1}.
$$
含 $\delta I$ 的项至多 $\sqrt{\delta}\|J\|\le1$。直径上有
$$
             L(s)^*\sigma(F)L(s)=\Phi_s(F)+\delta Q_*(F) .           \tag{9}
$$
它由 (8) 先给出几乎处处的值，延拓后按连续性处处成立。特别 $\|L(s)\|\le\sqrt2$。在两个半盘分别对有界标量矩阵元用最大模原理，遂有
$$
   \|L(z)\|\le C_2\quad(\Im z\le0),\qquad
   \|L(z)e^{2izK_E}\|\le C_2\quad(\Im z\ge0)                           \tag{10}
$$
在 $|z|<b$ 成立。这里 $C_2$ 与 $E,\delta$ 无关，边界仅有几乎处处界时，可换到单位盘用 Poisson 积分。

## 各能带导数正交到可求和误差

把 $\psi\in\mathcal H_E$ 按 $2^n\le1+K<2^{n+1}$ 分成 $\psi_n$。固定非负光滑 $\chi$，紧支在 $(-b/2,b/2)$，积分为一。由 (10) 在半径 $c_b 2^{-n}$ 的小圆作 Cauchy 估计，
$$
          \|L^{(j)}(s)\psi_n\|\le C_j 2^{jn}\|\psi_n\|,
                         \quad 0\le j\le 2,\qquad |s|\le b/2 .
$$
因此对 $m\ge n$，
$$
  \left|\int\chi(s)\langle L'(s)\psi_m,L'(s)\psi_n\rangle\,ds\right|
          \le C 2^{2n}\|\psi_m\|\|\psi_n\| .
$$
这里直接把较高能一端的导数移到 $\chi$ 与低能端。右侧为 $C2^{n-m}$ 乘两端各自的一阶能量范数上界。按能带差求和，有
$$
               \int\chi(s)\|L'(s)\psi\|^2\,ds
                              \le C\|(1+K)\psi\|^2 .                \tag{11}
$$

## 平移内测试以固定所求的导数

给定 (2) 中的 $F$，对每个 $s$ 令 $F_s=(\alpha_{-s}\otimes{\rm id})(F)\in\mathcal A$。这是先固定 $s$ 再使用 (9)。有 $\pi_{s+h}(F_s)=\pi_h(F)$，故
$$
 \begin{split}
     \left.\partial_h\langle\psi,\pi_h(F)\psi\rangle\right|_{h=0}
         &=2\Re\langle L'(s)\psi,\sigma(F_s)L(s)\psi\rangle ,\\
     \|\sigma(F_s)L(s)\psi\|^2
         &\le\|\pi_0(F)\psi\|^2+
                          \delta\|Q_*\|\|F\|^2\|\psi\|^2 .
 \end{split}
$$
第一行的左端与 $s$ 无关。将右端用 (11) 估计，先固定 $E$ 送 $\delta$ 至零，即得 (2)。这一操作不要求 $s\mapsto F_s$ 在代数范数下连续，因为只把逐点成立的数值上界积分。

最后对 $\psi\in\operatorname{Dom}K$ 取 $P_E\psi$。对代数有限和，若含未必保持能量域的外算子，导数也须说明存在。上面的证明在 $0$ 附近每个实点 $t$ 都成立，只要把 $F_s$ 换成 $(\alpha_{t-s}\otimes{\rm id})(F)$，事先把 $\chi$ 支撑缩小。由 (2) 的一致界对角极化，有限能量向量的各混合导数受 $C\|F\|\|(1+K)\xi\|\|(1+K)\eta\|$ 控制。故逼近时导数在共同小段上一致收敛，所求导数存在且保留 (2)。证明对完成的最大张量积内所有自伴 $F$ 同时适用。
