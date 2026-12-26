# 半盒角根在序号与边长同阶时的密度

研究推导，待复核。沿用[首根半盒接缝](parity.md)，三维最近邻，任意固定有限 $N\ge2$，二次幂边长 $L$。记 $r_*$ 为齐次场第一正虚根，$j$ 为单球面第一正虚根。以下取一列 $0<r\le r_*$，$V r\to R\in(0,\infty)$。在有序点可直接取 $r=r_*$，此时 $R=j/m$。在一切温度也可用固定 $0<R<j$，取 $r=R/V$，因为[首根下界](gap.md#单球面曲线)给 $Vr_*\ge j$。

按降序取[余弦根乘积](parity.md#余弦根和独立差)中的 $\lambda_{a,L}$，并置
$$
       u_{a,L}=\frac1{L\sqrt{2\lambda_{a,L}}},\qquad
       \nu_L=\frac1L\sum_a\delta_{u_{a,L}}.
$$
也就是说，相对角余弦的第 $a$ 根恰为 $2L^2u_{a,L}^2-1$。此处 $a$ 编号的是相对角的根，不改变所用齐次场的根序号。

## 结论

令 $d=mR$。有序时，$P_\rho$ 用[互补荷源解 (2)](liouville.md#结论)。则 $t>0$ 时
$$
 \boxed{\quad
 \begin{aligned}
   \lim_{L\to\infty}\frac1L\log
        \frac{F_r(-1-2L^2 t^2)}{F_r(-1)}
    &=\lim_{L\to\infty}
            \int_0^\infty\log(1+t^2/u^2)\,d\nu_L(u)\\
    &=\begin{cases}
          P_\rho(dt),&m>0,\\
          0,&m=0 .
       \end{cases}
 \end{aligned}
 \quad}                                                             \tag{1}
$$
$\nu_L$ 在 $[0,\infty)$ 上局部弱收敛。零磁化时极限是零。有序时极限没有原点原子，在 $u>0$ 的密度是
$$
 \boxed{\qquad
    w(u)=\frac d\pi\operatorname{Re}\frac{\sin(2q)}{2q},
             \qquad \frac q{\cos q}= e^{\mathrm i\pi/4}
                          \sqrt{\frac{d u}{32\rho}},
                \qquad 0<\operatorname{Re}q<\pi/2,\ \
                              \operatorname{Im}q>0 .
         \qquad}                                                    \tag{2}
$$
它严格正且
$$
               w(0+)=d/\pi,\qquad
              w(u)\sim\frac{4\sqrt{\rho d}}{\pi\sqrt u}
                                       \quad(u\to\infty).
$$
所以当 $a/L\to s\in(0,\infty)$，$u_{a,L}$ 收敛到 $\int_0^{u} w(v)\,dv=s$ 的唯一解。零磁化时同一比例的 $u_{a,L}$ 趋于无穷，不足的根取无穷。特别地，有序时取首根，整个密度只用 $\rho$ 和 $N$。

## 两枚小的负荷源

记[互补荷源](liouville.md)的配分比为 $Z_L$。将两个场方向关于一条轴对称选取，再延拓半角，得到
$$
  F_r(-1-2L^2 t^2)=Z_L(A_L,B_L),\qquad
    A_L=\frac{Vr}{2L}\big(\sqrt{1+L^2t^2}+Lt\big),\qquad
    B_L=-\frac{(Vr)^2}{4L^2 A_L}.                                    \tag{3}
$$
事实上作用的外场部分可写成
$r L t\sum X_i+\mathrm i r\sqrt{1+L^2t^2}\sum\sigma_i Y_i$，内轴或半盒反号不改配分。$A_L\to R t$，但 $B_L$ 从负侧逼近零，不能在取绝对值后直接给对数下界。归一分母 $W=F_r(-1)\to1$，因为 $V r$ 有界，半盒差的平均为零频以外的读数，由[周期高斯支配](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)其二阶矩为 $O(L^{-1})$。

取任意 $A>0$，定义整函数
$$
       T_L(A,z)=\frac{Z_L(A,-z/(A L^2))}{Z_L(A,0)} .
$$
在 $A$ 的任意正紧区间，$T_L(A,0)=1$，复紧集上一致有界。确实先对幂级数取绝对值，再用[加单种荷源的代价 (6)](liouville.md#沿横场方向延拓)，逐种补上大小为 $|z|/(A L^2)$ 的少量源，得到
$$
          |T_L(A,z)|\le\exp\{C\sqrt{|z|}+C|z|/(A L)\}.
$$
结合 (3) 和 $Z_L(A,0)$ 的极限，立即给 (1) 上界。在 $m=0$ 时，$Z_L(A,0)\le Z_L(A,A)$，后者的 $L^{-1}$ 对数趋零，由[小正场压强 (3)](rank.md#有序时的所有前段)即可。(1) 中对数非负由乘积可知，故此情形已证。

设 $m>0$。在取下极限的任一列上固定 $0<A<Rt$，再取子列使 $T_L(A,\cdot)$ 复紧收敛到不恒零的整函数。选
$$
                    A/t<R'<R
$$
使极限在 $z=(R')^2/4$ 非零。取 $r'=R'/V$，再选 $t'_L$ 使 (3) 的 $A_L(r',t'_L)=A$，则 $t'_L\to A/R'<t$。在该点 (3) 为正，故
$$
  \frac1L\log\frac{F_{r'}(-1-2L^2 (t'_L)^2)}{F_{r'}(-1)}
                \longrightarrow P_\rho(m A).
$$
而此比不超过 (1) 左边对数中的比，因为[每一项 $\lambda$ 随虚场不减](inertia.md#各个角根及总荷的比较)，且每项 $1+2L^2\lambda(t'_L)^2$ 随 $t'_L$ 不减。令 $A\uparrow R t$ 完成下界。这一步只在规定的物理首根以前改变振幅，不需要在原始边强上假设任何单调性。

## 密度的反演

以 $G_L(t)$ 表示 (1) 的有限盒读数。对每个 $t>0$，
$\nu_L([0,t])\le G_L(t)/\log2$。对固定 $t$，$u\le\epsilon<t$ 的对数积分至多
$$
          G_L(\epsilon)+2\log(t/\epsilon)\nu_L([0,\epsilon]).
$$
$u\ge H>t$ 的对数积分至多 $2(t/H)^2 G_L(H)$。由 (1) 的两端量级，取上极限后再送 $\epsilon\downarrow0,H\to\infty$ 时两项都消失。因此每份局部弱极限 $\nu$ 都无原点原子，且在有序情形有
$$
                 \int\frac{2t}{t^2+u^2}\,d\nu(u)=d P_\rho'(d t)
                               \qquad (t>0).
$$
可在 $\operatorname{Re}t>0$ 延拓。实部在 $t=\epsilon+\mathrm i v$ 是关于 $v-u,v+u$ 两个 Poisson 核之和的积分，核均未除 $\pi$。若右端在 $v>0$ 可延拓过虚轴，取边值即给出纯密度及 (2)。确实对任一正轴内部光滑紧支测试积分，靠近测试支撑时用 Poisson 逼近恒等，远处用 $\int(1+u^2)^{-1}d\nu<\infty$。

说明延拓和密度符号。令 $q=\kappa/4$，$q=a+\mathrm i b$。在 $0<a<\pi/2,\ b>0$ 中
$$
            \arg(q/\cos q)=\arctan(b/a)+\arctan(\tan a\tanh b).
$$
对固定 $a$ 该角随 $b$ 严格增加，导数为正。对固定 $0<\vartheta<\pi/2$，有唯一 $b=b(a)$ 使其等于 $\vartheta$。沿此线模长从零严格增到无穷。两端先用 $b\le a\tan\vartheta$ 与 $\tan a\tanh b\le\tan\vartheta$，导数则由 Cauchy–Riemann 等式给出，$\log|q/\cos q|$ 关于 $a$ 的沿线导数是角的梯度平方除以其 $b$ 导数。故有自正轴连续进入的解析逆，尤其可越过 $\vartheta=\pi/4$。用 $P_\rho'(x)=\sin(2q)/(2q)$ 即给 (2)。

此时 $\operatorname{Re}[\sin(2q)/(2q)]$ 的符号是
$$
                      a\sin(2a)\cosh(2b)+b\cos(2a)\sinh(2b)
$$
的符号。$a\le\pi/4$ 时显然正。否则 $b/a<1$ 且 $\tan a\tanh b<1$，用 $-\cot(2a)<\tan a/2$ 和 $\tanh(2b)<2\tanh b$ 得正性。小 $u$ 时 $q\to0$，大 $u$ 时
$$
            \pi/2-q\sim(\pi/2)e^{-\mathrm i\pi/4}
                                   \sqrt{32\rho/(d u)} .
$$
这给出两端密度、极限的唯一性及所述分位数。尚未由角根比较控制实际接缝副本的奇偶差 [式 (3)](parity.md#真实最近邻变温)。
