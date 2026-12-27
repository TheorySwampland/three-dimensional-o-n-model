# 一张固定高斯表上的闭四形式

**S52，固定共形聚点上的推导和条件判据，待复核。** 接[三角多项式表](../relative/difference.md)、[有孔表的五次差](../comparison/star.md)、[管内四区](pipe.md)和[磁报告的外微分](../hodge/cycle.md)。若 $J(H)\ne0$，则在一张固定物理高斯表上，有指数局部的闭四形式。其有限盒代表迫使四形式到五形式的外微分常数在全体足够大的信号振幅下一致指数小。以下用一个 $s>1$，没有预设二阶得分矩。

## 一次高斯提升

取[光滑换表](../rayleigh/switch.md)中的一张固定 $T$，按[消矩替换](../relative/difference.md#只读消矩窗的替换表)选成有限三角多项式。记一格所用的有限磁窗为 $X_i$，整表记作 $X$。取
$$
          Y_i=aX_i+G_i,\qquad
          G_i\text{ 各坐标独立标准高斯，与真场独立}.
$$
若 $T_c(x)=\sum_\lambda t_{c,\lambda}e^{\mathrm i\lambda\cdot x}$，用
$$
         K_{a,c}(y)=\sum_\lambda t_{c,\lambda}
             e^{|\lambda|^2/(2a^2)}e^{\mathrm i\lambda\cdot y/a}.
$$
有固定 $a_0$，在 $a\ge a_0$ 时 $K_a$ 是严格正的概率表，$a^m\|\partial^m K_a\|_\infty\le C_m$，且 $E[K_a(Y_i)\mid \Phi]=T(X_i)$。前两项由有限个频率及 $T$ 的统一正底，最后一项由高斯特征函数直接得到。只在物理场上提升，不改变实际格点通道。

取整盒 $B_{10N}$，用[两种四区 (1)](pipe.md#两种四区)之一分 $B_N$，余下标为 $E$。此处不缩成管。记 $\rho_{N,a}$ 为盒内 $Y$ 的边缘密度，$d_L$ 是只在 $L$ 色涉及的高斯报告坐标取外微分，$d$ 为总外微分。给定 $Y=y$ 按 $K_a$ 逐格独立生成字母 $A$，以 $S_N$ 表该整盒的真实有限表得分。置
$$
       f_{N,a}(y)=E[S_N(A)\mid Y=y],\qquad
       \omega_{N,a}=a^4 d_U d_V d_B d_C f_{N,a}.
$$
各处实外积基按正交归一，以下常数允许依赖固定表和聚点，对 $a\ge a_0$ 一致。有一个 $s>1$ 和常数 $c>0$，在盒外补同一张无限高斯表时
$$
 \boxed{\begin{aligned}
    \|\omega_{N,a}\|_{L^s(\rho_{N,a})}&\le C,\\
    \|\omega_{N+1,a}-\omega_{N,a}\|_{L^s(\rho_{N+1,a})}
                  + a\|d\omega_{N,a}\|_{L^s(\rho_{N,a})}
                 &\le C e^{-cN}.
 \end{aligned}}                                                     \tag{1}
$$
上式每项还可取任意固定阶 $m$ 的普通 $y$ 导数，再乘 $a^m$，常数允许依赖 $m$，$c$ 可预先减半。

确实，每次微分只把 $K$ 换成导数，在原字母平均中以相应的导数除原概率计入，乘上 $a$ 的相应幂后一致有界。每一被微分位的导数按字母求和为零，故可先把 $S_N$ 换成这些位上相对于参考字母的混差。一个固定数目的改位只付正底的固定倍。给定四枚活动位置 $i,j,k,l$，以 $i\in U$ 为首，[比较整盒与根差](../comparison/star.md#把四面体的顶点移到块代表)可把这份四格混差换为 $h_{ijkl}$，仅有 $L^s$ 下 $C e^{-cN}$ 的误差。这里 $h_I$ 用[闭四形式的改字差](../weakform/tetrahedron.md#字母微分)，字母指标照常收缩。

将 $h_i$ 取以 $i$ 为心的指数层展开。第 $m'$ 层仅在另三位都在该层支撑内时有贡献，四种颜色齐全又令四位离原点至多 $2m'+C$。若有额外固定阶的导数，只能落在这一层及四个显式因子上。故按所有位置和张量分量求和只损失层半径的固定幂。得到一份与 $N$ 无关的无限和 $\omega_a$，它与 $\omega_{N,a}$ 的差在各固定阶导数下都指数小。所用 $s$ 先取低于根差尾及五次差所用的阶数。在 $d\omega_{N,a}$ 中只剩 $d_E$，也可直接用[一段完整环的五次差](../comparison/star.md#在未读块之间找一段完整环)，因为五点直径至少为 $N/2$，此时可将 $S_N$ 换成五位的删位混差。由此得 (1)，且 $\omega_a$ 的外微分按上述极限为零。

## 物理四向量和上界

用 $J=J_\infty$ 读维三实磁标量初级 $Z$，$\xi=D\wedge P_1\wedge P_2\wedge P_3$。以 $\mathcal Z_N$ 表整盒外的[真实代表乘半径三次方](../comparison/star.md#循环与得分)，即 $J(F)=E[\mathcal Z_N F]$。另一套选择为[固定空隙](../modulus/finitepole.md)的 $J_z,\xi_z$ 和固定小球内的 $\mathcal Z_N=Z_*$，此时下式 $J(H)$ 前取负号。记
$$
       W_{N,a}(y)=E\big[\mathcal Z_N(\wedge^4 dX)(\xi)\mid Y=y\big],
$$
其中 $dX$ 取物理运动，第一套下括号内的外积为
$DX\wedge P_1X\wedge P_2X\wedge P_3X$。每个固定 $t<\infty$ 有
$\|W_{N,a}\|_{L^t(\rho_{N,a})}\le C_tN^{C_t}$，由代表和各速度的固定阶矩及位置计数即可。对光滑紧支三形式 $\beta$，
$$
 \boxed{\begin{aligned}
      \int\langle d\beta,W_{N,a}\rangle\,\rho_{N,a}&=0,\\
      \int\langle\omega_{N,a},W_{N,a}\rangle\,\rho_{N,a}
                     &=\pm J(H)/3+O(e^{-cN}).
 \end{aligned}}                                                     \tag{2}
$$
第一式先固定高斯噪声，把 $\beta$ 沿 $X\mapsto aX+G$ 拉回，除以 $a^4$。拉回与外微分交换，用 $J(d\eta)(\xi)=0$ 即得。第二式同样拉回 $\omega$，每处 $a$ 正是物理微分的链式因子。
积掉各格高斯后，微分的各位给 $dT$，其余给 $T$。故所读的正是[四区 (1)](pipe.md#两种四区)截到 $B_N$ 并换成整盒得分的配对。换空隙时用[有限点公式 (2)](../modulus/finitepole.md#空隙中的点态)，棱柱论证不变，因为固定点代表及共形速度只多付位置幂。

仿照[三形式的谱隙](../hodge/cycle.md#磁报告和结论)，记
$$
 \lambda_{5,s}(\rho)=
    \inf_{\gamma\in C^\infty_c(\wedge^4)}
          \frac{\|d\gamma\|_{s,\rho}}
          {\operatorname{dist}_{s,\rho}
              (\gamma,\overline{d C^\infty_c(\wedge^3)})},
$$
分母只取非零，本页不取平方。若 $J(H)\ne0$，则
$$
     \boxed{\qquad
        \sup_{a\ge a_0} a\,\lambda_{5,s}(\rho_{N,a})
                                      \le C e^{-c'N}.
          \qquad}                                                  \tag{3}
$$
事实上 (2) 及 Hölder 将 (1) 中四形式到准确形式的距离下控到固定负幂。对每个有限盒和每个 $a$，用光滑截断趋于一即可在形式及外微分的 $L^s$ 中同时逼近，故可用于上式下确界。

这里的零外微分极限指由同一高斯表上的柱函数及其各阶导数定义的极限。没有要求无穷维的全部闭形式都是准确的，也未得到 (3) 左端的非指数下界。
