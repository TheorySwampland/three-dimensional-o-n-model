# 反对称三色的一枚真边和一枚近点

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度的周期热力学极限 $\nu$。以下只要求自身方差定标的磁场有四点 Wick 的收敛子列，穿孔二点不为零。特别适用于 W 的宽二荷纪录。这里使用[同侧一流公式](../flux/fock.md#一流任意磁词)，须区分角流单位有界与无界。

## 三个内部方向

用[斜板的磁密度](../flux/board.md#质量窗)
$$
    J_R=\frac1{R^3}\sum_{u\in Q_R}2\nu(s_0^1s_u^1),\qquad
    X_R^a(x)=\sqrt{2/J_R}\ s_{\lfloor Rx\rfloor}^a,\qquad
    G(x)=\int Y_m(x)\,d\mu(m),\qquad
    Y_m(x)=\frac{e^{-m|x|}}{4\pi |x|}.
$$
质量变量是 $m$，$G$ 只在 $x\ne0$ 使用。写 $e$ 为第一空间单位向量，$e'$ 为第二空间单位向量。取
$$
     j^{ab}=\beta_*(s_0^a s_e^b-s_0^b s_e^a),\qquad
     B_R(t)=R^2\big[j^{12}X_R^3(te)+j^{23}X_R^1(te)
                                  +j^{31}X_R^2(te)\big].
$$
这是三色外积，故
$$
                   B_R(0)=B_R(1/R)=0                                 \tag{1}
$$
逐自旋成立。外面只放三枚磁端，记
$$
             F_R(t;x,y,z)=\nu\big(B_R(t) X_R^1(x) X_R^2(y) X_R^3(z)\big).
$$
设沿该列 $R c(1/R)$ 有界，$c$ 为[法向谱的角流系数](../../../../phase-diagram/work/neutrality/edge.md)。则有如下判据。

* 若 $\mu$ 支在一个质量上，对任意互异 $x,y,z$ 且 $x_1,y_1,z_1>0$，有 $\lim_{t\downarrow0}\lim_R F_R(t;x,y,z)=0$。
* 若 $\mu$ 的支撑至少有两个点，则对任意 $0<r<s$，取
  $$
          x=r e,\qquad y=r e'+a e,\qquad z=s e'+a e
  $$
  及充分小的固定 $a>0$，均有
  $$
      \boxed{\qquad \lim_{t\downarrow0}\lim_R F_R(t;x,y,z)>0 .\qquad} \tag{2}
  $$
  对三个外端各在小开球上另取一个非负光滑概率窗，(2) 仍成立。

这里真边的两个端点始终只隔一个格距。与[首达后两枚活动腿](spectral.md)的判据相比，本式去掉了首达及余图，代价是要保留角流在自身未除振幅的单位。

## 两个质量之间的差

置
$$
       D(u,v)=\int\big[(\partial_eY_m)(u)Y_m(v)
                              -Y_m(u)(\partial_eY_m)(v)\big]\,d\mu(m).
$$
在同侧一流公式中用角流单位一，适用性见[共同推进](../flux/boost.md#角流单位与结论)和[全质量结论](../flux/diagonal.md#结论)。对于充分小的固定 $t>0$，四根磁腿互离且在真边的同一开侧。对 $j^{12}$，两枚角流腿只能分别接到 $x,y$，剩余两枚第三色磁端互接。另两项轮换即可。因此
$$
     \lim_R F_R(t;x,y,z)
       =D(x,y)G(z-te)+D(y,z)G(x-te)+D(z,x)G(y-te).                  \tag{3}
$$
这个极限在 $t=0$ 有解析延拓。若仅有一个质量，置 $t=0$ 后三项两两抵消。一般情形，先在 (3) 中送 $t\downarrow0$，再送 $a\downarrow0$。各项连续，理由是外端到原点的距离均有正下界，指数衰减足以支付质量的任意固定幂。写 $Y_m(r)=Y_m(re)$，同样略去 $G$ 的方向。取概率及两个函数
$$
   dP_r(m)=\frac{Y_m(r)}{G(r)}d\mu(m),\quad
   A(m)=(m+1/r)Y_m(r),\quad C(m)=Y_m(s)/Y_m(r).
$$
$D(re,re')=-G(r)P_r(A)$，$D(re',se')=0$，$D(se',re)=G(r)P_r(AC)$。故得
$$
     \boxed{\quad
      \lim_{a\downarrow0}\lim_{t\downarrow0}\lim_R F_R(t;x,y,z)
       =\frac{G(r)^2}{2}\iint
                [A(m)-A(n)][C(m)-C(n)]\,dP_r(m)dP_r(n).
             \quad}                                                \tag{4}
$$
$A,C$ 在非负半轴都严格递减，包括从零质量到任意正质量。因此只要有两处不同的支撑点，右侧就严格正。取分开的两个紧质量段，仅留两段之间的项，给出的下界为两段的 $P_r$ 质量之积、两函数在段间的最小降幅之积再乘 $G(r)^2$。固定小 $a$ 后，(3) 在分离位置紧集上一致，故也可用光滑外窗。

若 $R c(1/R)\to\infty$，同一公式只给 $F_R(t)/\sqrt{1+R c(1/R)}\to0$ 于每个固定的分离位置。不能由此推出 (2) 或未除振幅的连续性。(1) 与 (2) 给出有界分支须克服的同点不连续，尚未排除这一分支。
