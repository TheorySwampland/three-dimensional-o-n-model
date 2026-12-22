# 另一块可以无场的磁化下降

**研究推导，待复核。** 用[双场磁化下降](drop.md)的 W、可积纪录及记号，仍取 $G(f,f)=1$。现在令 $t_A=t\to\infty$，$t_B=s\ge0$ **固定**，$g$ 非负光滑紧支，$v=g/p$，$p=G*f$。整图场为 $tX_f+sZ_f$，积分 $\mathbb M$、起始振幅 $r^+=a+T,r^-=a$ 及 $D_A=t[m_A(g;a+T)-m_A(g;a)]$ 都用这份场。未给定桥的振幅律记为 $\mathbb P$。设 $C_B(1-r)$ 是给定 $r$ 后的 $B$ 图在 $sZ_f$ 下 $f,f$ 普通桥质量。$s>0$ 时它是 $m_B(f;1-r)/s$，$s=0$ 时它是 $\widehat{Z_f^2}$。不论 $s$ 是否为零，$r^-$ 边缘都是 $C_B\,d\mathbb P$。

## 结论

对任意固定 $N\ge3$，
$$
  \boxed{\quad
     \int\big(D_A-L(v)/\alpha\big)^2d\mathbb M
        =\mathbb E_{\mathbb P}[(1-C_B)V_A(g;r)]+o(1),\qquad
       V_A(g;r)=t^2\operatorname{Var}_{A,r,tf}(X_g).
    \quad}                                                          \tag{1}
$$
先热力学、格距，再送 $t\to\infty$。特别若两块维数均至多二，$N=3,4$，则在任意固定 $s$，包括 $s=0$，
$$
           \int\big(D_A-L(v)/\alpha\big)^2d\mathbb M\to0 .           \tag{2}
$$
允许受场块是一维 Ising，或补块是一维 Ising。这里只有 $A$ 需要大场。给定余图后将已用时间补到 $A$ 块、比较该块前后两份磁化就可读取实际时间。

## 未用自旋的两个正交式

令 $R=P_A-\lambda I$。在末图按其实际半径取
$$
    D_R^{\rm post}(v)=m_R^{-1}\sum_i v(i/R)
                         \big[a_i-\lambda(1-T_i)\big].
$$
下式的中心化**始终减原图有场均值**。下列首式取先格距再送 $t\to\infty$，次式在每个固定 $t,s$ 的格距极限已成立。
$$
 \begin{aligned}
    \int L(v)\big(D_R^{\rm post}(v)-\langle D_R(v)\rangle\big)
                                                     d\mathbb M&\to0,\\
    \int L(v)\big(m_A(g;a)-\langle X_g\rangle\big)d\mathbb M&\to0 .
 \end{aligned}                                                       \tag{3}
$$
普通桥不接场，故只给定桥时末图物理自旋仍绕总场方向 $n$ 对称。第二式先把 $X$ 投到 $n$，再取两条与 $n$ 正交的实轴 $U,V$。实际时间一次插入是 $U_f D_{UV}(v) V_f$，$D_{UV}$ 指矩阵 $e_U e_V^{\mathsf T}+e_V e_U^{\mathsf T}$。在它以外插入纵向磁窗只能留在末图。格距极限由磁链沿 $n$ 的高斯平移给 (3) 第二式。

第一式先将 $R$ 绕 $n$ 平均，记为 $\bar R$。它在横轴上是常数 $\delta$，在轴向为 $-(N-1)\delta$。将上一插入再乘中心化的 $D_{\bar R}(v)$。按实色切口，$D_{\bar R}$ 在 $U,V$ 路上时贡献 $\delta\int L(v)^2d\mathbb M$，在末图时就是 (3) 首行。确实 $U,V$ 之间必须经过那唯一一枚换色，$\bar R$ 不改变颜色；其余纵源均留在末图。另一方面由[全部磁链](../polar/all.md#恢复全部含磁腿的词)，普通两端只能经两枚张量相连，得
$$
                     2\delta\alpha^2\langle f,GvGvGf\rangle.
$$
在两重极限下 $\int L(v)^2d\mathbb M$ 趋于 $2\alpha^2\langle f,GvGvGf\rangle$，这由[大场时间律](positive.md#结论)成立，总场强 $\sqrt{t^2+s^2}$，对场方向可转角。两项相减给 (3) 首行。在只有两根横轴的情形，不能在固定场下直接用第三根横轴消去二访的被动圈。

## 一份边缘就能恢复交叉项

取原图有界误差
$$
    J_0=\alpha^{-1}D_R^\circ(v)-(1-\lambda)tX_g^\circ,
                         \qquad H_0(r)=\widehat J_0 .
$$
这里用“有界”指每个固定阶范数有共同上界，常数可依赖固定的 $s$。它与[两块的误差](drop.md#原图的有界误差)只差 $\lambda s Z_g^\circ$。同理 $V_A$ 有各阶界。由[给定表后的抽取](sample.md#结论)，只须 $t$ 趋于无穷就有
$$
                   \int H_0(r^+)L(v)\,d\mathbb M\to0 .
$$
这是因为把桥放入 $A$ 后可将 $L$ 换成确定常数，而 $H_0$ 在原图均值为零。截尾用 $r^+$ 的密度 $C_A$ 及时间高矩。按定义，
$$
 H_0(r^+)
       =\alpha^{-1}\big(D_R^{\rm post}(v)-\langle D_R(v)\rangle\big)
                   +(1-\lambda)L(v)/\alpha
                   -(1-\lambda)t\,[m_A(g;a)-\langle X_g\rangle]
                   -(1-\lambda)D_A .
$$
将 (3) 代入，第二份正交式可先乘固定 $t$，得
$$
                \int D_A L(v)/\alpha\,d\mathbb M\to2G(g,g).
$$
再用[两次配分微分 (3)](drop.md#磁化变化的二阶矩)。其中只有 $V_A$ 的两边缘之差要保留；$C_A\to1$ 仍成立，而 $C_B$ 暂不换为一。这就得到 (1)。

## 三、四分量的反向权重

设 $A,B$ 各自至多二维。对每个**固定** $t,s$，
$$
              \mathbb E_{\mathbb P}[(1-C_B)V_A]\to0
                                      \quad\text{在格距极限}.        \tag{4}
$$
事实上先在原始无场振幅律 $\mathbb P_0$ 上工作。给定初始振幅后，按块取归一化磁指数的条件期望 $P_A(t),P_B(s)$，均指相对零场的配分。$\mathbb P$ 正是将 $\mathbb P_0$ 乘 $P_A(t)P_B(s)$ 再归一。所有给定的条件磁矩表在 $\mathbb P_0$ 下跨块渐近独立，见[两表独立 (5)](../amplitude/tilt.md#无权两表的渐近独立)，用大窗覆盖 $f,g$。它也适用于固定场的条件配分及其有限阶实导数。确实按角图各自的指数作有限次截断，原图磁高斯尾与条件 Jensen 在任意固定有限次范数下一致控制余项，有限表上的分解可用高矩截尾。求条件均值时分母至少一，故也可对条件方差使用。这些陈述还适用于 $s=0$。

因此在 $\mathbb P$ 下 $V_A,C_B$ 的协方差也在固定 $t,s$ 的格距极限趋零，因换测度的两份配分各在本块内。$C_B$ 的均值是整图桥质量，趋于 $G(f,f)=1$。即得 (4)，从而 (2) 成立。这里取 $t\to\infty$ 前 (4) 的误差已为零，没有要求振幅偏序在依赖整份格点记录的势倾斜下仍成立。
