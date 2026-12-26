# 局部能量的正下界与总能量上界

**条件定理，研究推导待复核。** 在[局部平移酉群](flow.md)的前提下，可选择其自伴生成元满足更强的型界
$$
                  \boxed{\qquad 0\le T\le H+C_r/r .\qquad}          \tag{1}
$$
这里不扣真空均值，故 $0<\langle\Omega,T\Omega\rangle\le C_r/r$。$T$ 及 $H-T$ 在光滑能量域上都本质自伴，下界分别为零和 $-C_r/r$，并保留原有的各阶交换子界及内区短时平移。上界按闭型序理解，特别 $\operatorname{Dom}H^{1/2}\subset\operatorname{Dom}T^{1/2}$。这是局部下界，没有把不同区域的 $T$ 认作同一可加密度的积分。

以下也给出较弱的抽象充分条件。保持[联合正映射](linear.md)的 $K,\mathcal M,\mathcal M_0,\mathcal C,\pi_s$，其中 $K=rH$ 表示无量纲时间生成元。用下式代替该页的热核分解。对每个 $0<u\le1$，有正泛函 $\omega_u$，使
$$
       \Theta_u(X)=e^{-uK}X e^{-uK}
              \ \le_{\rm cp}\ \omega_u(X)I,\qquad
       \omega_u(1)\le e^{C u^{-p}},\quad X\in\mathcal M .              \tag{2}
$$
$\le_{\rm cp}$ 表示两映射之差完全正。只要求每个固定 $u$ 有这样一份支配。它同时控制局部测试含任意辅助的情形。

## 只热化一次

[热核分解 (1)](linear.md)蕴含 (2)。因为 $\Theta_u$ 保持伴随，可将每份 $\omega_l(X)D_l$ 与其伴随映射平均，写成两个自伴泛函乘自伴算子的项，范数总费用至多加倍。每份自伴泛函拆成正负部分。对正泛函 $\rho$ 与自伴算子 $B$，$\rho(X)B\le_{\rm cp}\rho(X)\|B\|I$。逐项相加即得，允许放大常数。

在上半盘 $z=s+iu$ 置 $A=e^{izK}$。由 (2) 有 $A X A^*\le_{\rm cp}\omega_u(X)I$，因为 $A$ 只在热因子外再乘酉。取 $\omega_u(X)=\langle d,\rho(X)d\rangle$ 的循环表示，$\rho$ 在 $\mathcal L_0$ 上。存在收缩 $W:\mathcal L_0\otimes\mathcal H\to\mathcal H$，满足
$$
      W(\rho(X)d\otimes\xi)=X A^*\xi .
$$
事实上对任意有限和，收缩不等式就是上述完全正序作用于 $[X_i^*X_j]$。故对任意代数有限和 $F=\sum X_i\otimes Y_i$，
$$
            \sum_i Y_i A X_i
               =(\langle d|\otimes I)(\rho\otimes{\rm id})(F) W^* .
                                                                        \tag{3}
$$
该映射对最小张量范数的完全有界范数至多 $\sqrt{\omega_u(1)}$。这一点很重要，右端的 $X_i$ 与物理输入之间无需再留热隙。

沿用[联合正映射的记号](linear.md#行与列的不同热界)。在 $P_E=\mathbf1_{K\le E}$ 上的压缩 $\Phi_z$ 原先在上半盘使用 $\Phi_z(F)e^{2izK_E}$。现在改成
$$
                    \Psi_z(F)=\Phi_z(F)e^{izK_E}.
$$
此式恰为 (3) 左侧在 $P_E$ 上的压缩。由 (2)–(3)，上半盘有 $e^{C u^{-p}}$ 的完全有界估计，下半盘对 $\Phi_z$ 用伴随。仍按菱形最大模原理得到[该页 (4)](linear.md#行与列的不同热界)。

## 实轴上的等距映射和两侧导数

用[下半圆盘因子](linear.md#下半圆盘的因子)及其证明，把所有 $e^{2izK_E}$ 换成 $e^{izK_E}$。对任意固定 $E\ge1$ 得到一份表示 $\sigma$ 和算子值全纯函数 $L$，在固定半径 $b$ 圆盘内满足
$$
 \begin{split}
       &L(s)^*\sigma(F)L(s)=\Phi_s(F)+\delta Q_*(F),\\
       &\|L(z)\|\le C_1\quad(\Im z\le0),\qquad
          \|L(z)e^{izK_E}\|\le C_1\quad(\Im z\ge0),\\
       &\int\chi(s)\|L'(s)\xi\|^2 ds
                          \le C_2\|(1+K)\xi\|^2 .
 \end{split}                                                         \tag{4}
$$
$\chi$ 为固定支在 $(-b/2,b/2)$ 的光滑非负概率密度，末行见[能带导数](linear.md#各能带导数正交到可求和误差)。常数与 $E,\delta$ 无关。取 $\delta$ 使 $\delta\|Q_*\|\le E^{-3}$。因 $L(s)^*L(s)=I+\delta Q_*(1)$ 不随 $s$ 变，右乘 $(I+\delta Q_*(1))^{-1/2}$ 即可归一化，但上半盘的能量权与此因子未必交换。为此保留原来的 $L$，记
$$
      A_*=I+\delta Q_*(1),\qquad S_E(s)=iL(s)^* L'(s)=S_E(s)^* .
$$
对 $|s|\le b/2$ 有一致的型界
$$
                      -C_3 I\le S_E(s)\le K_E+C_3 I.                 \tag{5}
$$

事实上固定一单位向量 $\xi\in\mathcal H_E$。在下半盘取次调和函数 $u_-(z)=\|L(z)\xi\|^2$，上半盘取 $u_+(z)=\|L(z)e^{i(z-s)K_E}\xi\|^2$。二者实边值在直径上有一致二阶导数界，前者为常数，后者只需对 $e^{-i(t-s)K_E}(A_*-I)e^{i(t-s)K_E}$ 微分，代价至多 $4E^2 E^{-3}$。在以 $s$ 为心、半径 $b/4$ 的各自半圆盘上，减掉实边值在 $s$ 的一次 Taylor 多项式及一个固定大常数乘 $(t-s)^2$ 的调和延拓。所得函数在直径上非正，在圆弧上有一致上界，在 $s$ 为零。因此往内部走距离 $h>0$ 的增长至多 $Ch$，只需用圆弧的调和测度在此处至多 $C_b h$。被减项取实系数多项式的实部，向内法向导数为零。两边的向内导数分别为
$$
        -2\langle\xi,S_E(s)\xi\rangle,\qquad
           2\langle\xi,S_E(s)\xi\rangle
                      -2\Re\langle\xi,A_* K_E\xi\rangle .
$$
由于 $\|(A_*-I)K_E\|\le E^{-2}$，即得 (5)。

## 保留真实表示的乘法

以 $\widetilde S_E=\int\chi(s)S_E(s)\,ds$ 作用在 $\mathcal H_E$ 上，外部补零。由 (4)，
$$
                   \|\widetilde S_E\xi\|\le C_4\|(1+K)\xi\| .
$$
沿 $E\to\infty$ 取 $\widetilde S_E(1+K)^{-1}$ 的弱算子聚点，右乘 $1+K$，得 $\operatorname{Dom}K$ 上的对称算子 $S$，保留上述界和 (5) 的型界。

给定 $\mathcal M_0\otimes_{\max}\mathcal C$ 上任意 $F$，置 $F_s=(\alpha_{-s}\otimes{\rm id})(F)$。对固定的有限能带向量 $\eta$，$E$ 充分大时，
$$
    \|\sigma(F_s)L(s)\eta-L(s)P_E\pi_0(F)\eta\|^2
          \le\|(1-P_E)\pi_0(F)\eta\|^2+
                                C E^{-3}\|F\|^2\|\eta\|^2.           \tag{6}
$$
展开左边平方，在每一项用 (4) 第一行，误差来自 $\delta Q_*$，主要项恰为右端的谱尾，因为 $\pi_s$ 是真实表示且 $\pi_s(F_s)=\pi_0(F)$。对 $F^*$ 也有此式。故对固定有限带 $\xi,\eta$，先把 $F_s$ 固定，在 (4) 第一行自时间 $s$ 处求导，得到
$$
 \begin{split}
   \left.\partial_t\langle\xi,\pi_t(F)\eta\rangle\right|_{t=0}
     &=\langle L'(s)\xi,\sigma(F_s)L(s)\eta\rangle
               +\langle\sigma(F_s)^*L(s)\xi,L'(s)\eta\rangle\\
     &=i\big(\langle S_E(s)\xi,\pi_0(F)\eta\rangle
                 -\langle\pi_0(F)^*\xi,S_E(s)\eta\rangle\big)
                                                        +o_E(1).
 \end{split}
$$
余项对 $|s|\le b/2$ 一致，因为固定能带上的 $L'$ 有 (4) 两侧估计所给出的一致 Cauchy 界。对主项按 $\chi$ 积分再取聚点，遂得[局部作用 (3)](flow.md#加宽外代数)。对 $\operatorname{Dom}K$ 的延拓由[一阶界的末段](linear.md#平移内测试以固定所求的导数)同样给出。

余下按[时间平滑和自伴性](flow.md#平滑与自伴性)对 $S$ 作非负时间平均，同时保留 (5) 的界。对平均后的算子及 $K$ 减去它的差分别使用同一预解式论证，均在 $\operatorname{Dom}K$ 上本质自伴；光滑能量域在该域的图范数下稠密，故也为二者的核心。将平均后的算子加 $C_3 I$ 再除以 $r$ 得 (1)，常数取 $2C_3$。闭型序由 $K$ 的算子域在其型域稠密及闭性得出。$T\Omega$ 不为零沿用[局部循环性](flow.md#实现内区群作用)，所以正性给真空均值严格正。全推导不需谱离散。
