# 统一于物理网和中间代数的对数模谱尾

**研究推导，待复核。** 用[物理 Lorentz 网](../armmotion/boost.md)的任一真空表示。以下上界只依赖两份固定开盒的几何及所列能量范数，因此可在不同聚点、超滤和变化中的代数上同时使用。核心是沿两根未来类时向量作复平移。无需给分离端的真空循环性指定逼近代价。

## 两个方向的平移

记 $U(t,x)$ 为物理平移，$H\ge0$ 为时间生成元，约定 $U(t,0)=e^{itH}$。任取固定 $0<c<1$，空间单位向量 $n$，沿 $e_\pm=(1,\pm cn)$ 的平移生成元 $H_\pm$ 强交换且为正，$H_++H_-=2H$。这是物理正能量和 Lorentz 群律的直接结果。任意有界的一组位移可写为 $s_+e_++s_-e_-$，$|s_\pm|$ 共同有界，允许 $n$ 随位移改变。

设 $O$ 是一只开盒，$A$ 为支在一只足够小开盒内的收缩，允许用任一更小支撑。具体要求存在上述有界位移，把 $A$ 的支撑平移进 $O$，并有统一正余量，因而两参数的某个边长 $2r>0$ 的实矩形上都如此。写 $\xi=A\Omega$。设 $\|\zeta\|\le1$，
$$
   |\langle\zeta,B\Omega\rangle|\le e^{-M}
                \quad(B\in\mathcal F(O),\ \|B\|\le1).
$$
则有常数 $c_0>0$ 使
$$
          |\langle\zeta,e^{-2yH}\xi\rangle|
                     \le \exp(-c_0 M y^2),\qquad 0<y\le1 .          \tag{1}
$$

事实上函数 $\langle\zeta,e^{izH_+}e^{iwH_-}\xi\rangle$ 在两个上半平面内逐变量全纯，连续到实边，模至多一。在所给实矩形上其模至多 $e^{-M}$，因为真空平移不变。先固定第二实参数在对应区间内，对第一变量用对数模的 Poisson 上界，再把第一变量固定为 $iy$，对第二变量重复。共同有界的区间中心和共同正半宽使每次的调和测度
$$
                 \int_{s-r}^{s+r}\frac{y}{\pi(u^2+y^2)}\,du
$$
至少为 $c_1y$。若有零点可先对 $\log(|F|+\epsilon)$ 用次调和性再降 $\epsilon$。这给 (1)。

## 有限阶能量给任意指定的幂次

对任一整数 $m\ge1$，若 $M\ge1$ 且 $\xi\in\operatorname{Dom}H^m$，则
$$
   \boxed{\quad
         |\langle\zeta,\xi\rangle|
                 \le C_m(1+\|H^m\xi\|)\,M^{-m/4}.
          \quad}                                                     \tag{2}
$$
取 $y=M^{-1/4}/m$，用
$$
             1=(1-e^{-2yH})^m
                      +\sum_{j=1}^m(-1)^{j+1}{m\choose j}e^{-2jyH}.
$$
第一项作用于 $\xi$ 的范数至多 $(2y)^m\|H^m\xi\|$，余项由 (1) 至多 $2^m e^{-c_0 M^{1/2}/m^2}$。只使用真实平移和正能量，不需以复时间平移代数。

取任意中间冯诺依曼代数 $\mathcal A$，要求两份固定小开盒 $O_+,O_-$ 满足
$$
           \mathcal F(O_+)\subset\mathcal A,\qquad
           \mathcal F(O_-)\subset\mathcal A'.
$$
两开盒真空循环，故 $\Omega$ 对 $\mathcal A$ 循环分离。令 $K_{\mathcal A}=\log\Delta_{\mathcal A,\Omega}$。对任一上述小支撑收缩 $A$，要求它能分别经有界平移放入两盒并有正余量。则
$$
     \boxed{\quad
       \|1_{\{|K_{\mathcal A}|>M\}}A\Omega\|
                \le C_m(1+\|H^m A\Omega\|)(1+M)^{-m/4}.
            \quad}                                                   \tag{3}
$$
取高谱投影后的单位向量为 $\zeta$。对每个 $B\in\mathcal F(O_+)$ 的收缩有
$$
              \|\Delta_{\mathcal A}^{1/2}B\Omega\|
                            =\|B^*\Omega\|\le1,
$$
故相应配对至多 $e^{-M/2}$，用 (2)。低谱一侧对 $\mathcal A'$ 用相同证明。小 $M$ 用平凡界。时间涂抹 $\int \chi(t)\alpha_t(A)\,dt$ 给出这样的统一能量表，$\|H^m\xi\|\le\|\chi^{(m)}\|_1$，只须把小支撑略缩以保留平移余量。故可在每个 $O_\pm$ 的任意小内部开盒选到稠密向量表，且前后都用相同几何常数。

## 半径夹逼下的酉群

给定 $I=[a_0,a_1]\Subset(0,\infty)$。设 $\mathcal A_a$ 在 $I$ 的固定邻域随 $a$ 递增，都有上述两盒。若另一份代数 $\mathcal B_a$ 也有这两盒，且
$$
           \mathcal A_{a-\theta}\subset\mathcal B_a
                 \subset T_a^*\mathcal A_{a+\theta}T_a ,
               \qquad 0<\theta\ll1,                                 \tag{4}
$$
$T_a$ 是真空平移，位移长至多 $C\theta$，则对 $m=12$、$\|H^{12}\xi\|\le C_*$ 及任意固定 $T<\infty$ 有
$$
  \boxed{\quad
       \int_I\sup_{|t|\le T}
             \|(\Delta_{\mathcal A_a}^{it}
                       -\Delta_{\mathcal B_a}^{it})\xi\|^2\,da
                                   \le C_{T,C_*}\theta^{1/2}.
        \quad}                                                       \tag{5}
$$
若 $\mathcal B_a$ 的选择未指定可测性，左侧取上积分，证明给出可测上盖。$\theta$ 乘固定正数或取各 $a$ 的共同上界不影响结论。

置 $P_a(u)=u(u+\Delta_{\mathcal A_a})^{-1}$，$Q_a(u)$ 同法用 $\mathcal B_a$。由 Tomita 图包含及[二次型配方](strict.md)，有
$$
   P_{a-\theta}(u)\le Q_a(u)\le T_a^*P_{a+\theta}(u)T_a,\qquad
                   P_{a-\theta}(u)\le P_a(u)\le P_{a+\theta}(u).
$$
正收缩差的平方不超过差本身。分别减去共同下界，由谱锥和位移界知
$$
 \begin{aligned}
    \|(P_a(u)-Q_a(u))\xi\|^2
       &\le4\langle\xi,(P_{a+\theta}(u)-P_{a-\theta}(u))\xi\rangle
                          +4\|(T_a-1)\xi\|\\
       &\le4\langle\xi,(P_{a+\theta}(u)-P_{a-\theta}(u))\xi\rangle
                          +C_{C_*}\theta .
 \end{aligned}
$$
积分后只剩区间两端长 $2\theta$ 的项，故上界为 $C_{C_*}\theta$，对每个 $u>0$ 一致。第一项随 $a$ 是单调函数的差，随 $u$ 连续。

对标量 $x>0$ 及 $t\in\mathbb R$，
$$
    x^{it}-1=-\frac{\sin(\pi it)}{\pi}
      \int_0^\infty u^{it}\left[\frac u{u+x}-\frac u{u+1}\right]
                                                \frac{du}{u}.
$$
由分式积分在 $-1<\operatorname{Re}z<0$ 先算，再对差的绝对收敛积分延拓至 $\operatorname{Re}z=0$。代入两模算子。若 $u=e^s,\,|s|\ge1$，则
$$
      \|(P_a(e^s)-e^s/(e^s+1))\xi\|
           \le 2e^{-|s|/2}
                 +2\|1_{\{|K_{\mathcal A_a}|>|s|/2\}}\xi\|.
$$
$Q_a$ 同理。因此由 (3)，积分中 $|s|>M$ 的范数尾一致为 $O_{T,C_*}(M^{-2})$。在 $|s|\le M$ 上用前一可测上盖，先取绝对值再作 $L^2(I)$ 的 Minkowski。得到 (5) 左侧平方根至多
$$
                     C_{T,C_*}(M\sqrt\theta+M^{-2}).
$$
取 $M=\theta^{-1/8}$ 即得 (5)。若改取 $M=\theta^{-1/6}$ 还可在右边得到 $\theta^{2/3}$。此估计适用于给定聚点上的所有中间代数，未要求它们关于聚点有先验连续性。
