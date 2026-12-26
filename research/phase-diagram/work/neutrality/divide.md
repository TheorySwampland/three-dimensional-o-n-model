# 以化学势控制实场在空间分割时的压强损失

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定 $N\ge2,\ \beta>0$。记 $\pi$ 为零场周期极限，$G(x)=\pi(s_0\cdot s_x)$，$X_R=\sum_{x\in Q_{\lfloor R\rfloor}}G(x)$。取均匀正场 $hX$，其中 $X=s^1$。记每点实场增压、磁化、单轴横向磁化率分别为 $H(h), M(h),\chi(h)=M(h)/h$，单平面化学势体增压为 $g$。在零场态上对非负有限支撑表 $v$ 写
$$
        P(v)=\log\pi\exp\left(\sum_i v_i X_i\right),\qquad
        P_L(h)=P(h\mathbf1_{[1,L]^3}).
$$

## 结论

任取 $R\ge1,\ h>0$，对每个整数 $L\ge R$ 有
$$
    \boxed{\quad
       0\le H(h)-L^{-3}P_L(h)
          \le C \left(\frac R L\right)^{1/4}
                           [H(h)+g(1/R)] .
          \quad}                                                     \tag{1}
$$
因此任取 $\epsilon>0$，存在 $C_\epsilon$ 一致使
$$
 \boxed{\qquad
          h M(h)\le C_\epsilon h^2 X_R+\epsilon g(1/R).
       \qquad}                                                       \tag{2}
$$
特别是
$$
              g(1/R)\le h M(h)
           \quad\Longrightarrow\quad
                         \chi(h)\lesssim X_R                        \tag{3}
$$
对任意有限 $N$ 都成立，只看这一个场强和一个尺度。在 $m_*=0$ 时，这消去[横向行的重叠](../disorder/overlap.md#取零场和正场的几何平均)中由较远二进壳产生的对数。这里用的额外信息是[紧支场上的真实距离二阶矩](../contraction/lipschitz.md#紧支实场)，即使 $N>4$ 也没有假设带场二点逐点不大于零场二点。

## 盒内变更强度

首先，对任意边长的格长方体 $B$，原模型零场反射棋盘给
$$
        0\le P(h\mathbf1_B)\le |B| H(h).
                                                                    \tag{4}
$$
在三边分别为 $B$ 边长 $2^k$ 倍的周期盒，逐向以半整数面将正指数倍增，见[零场棋盘 (3)](tile.md#先作条件角比较再作零场棋盘)。取极限，局部零场态由[平移不变和全正交不变的唯一性](../../../ising-to-o-n/work/continuity/sphere.md)确定。下界用 Jensen。下文还用 $P(v)$ 对非负表逐点不减，由正坐标展开。齐次实场的 Lee–Yang 乘积给 $H(h)/h^2$ 不增及 $H(h)\le hM(h)\le 2H(h)$；也可直接积分 $\chi(h)$ 不增。

固定 $L\ge R$，简记 $b=H(h)+g(1/R)$。设 $B$ 边长都在 $[L/2,L]$ 内，在一坐标上切为两半，$L$ 取偶数。要证
$$
   P(h\mathbf1_B)\le
       \sum_{\text{两个半盒 }B'} P(h\mathbf1_{B'})
                + C b L^3 (R/L)^{1/4}.                             \tag{5}
$$
只需考虑 $L/R$ 充分大，否则用 (4)。在切口两侧去掉总厚度 $\asymp \delta L$ 的整层，$\delta=\sqrt{R/L}$，记去掉的长方体为 $U$，余下两片为 $A,B_1$。令 $p=h\mathbf1_{A\cup B_1}, q=h\mathbf1_U$。取 $\lambda=\sqrt\delta\le1/2$，Hölder 及射线上的二次比较给
$$
  P(p+q)\le (1-\lambda) P(p/(1-\lambda))+\lambda P(q/\lambda)
           \le \frac{P(p)}{1-\lambda}+\frac{P(q)}{\lambda}
           \le P(p)+C\sqrt\delta\,L^3 H(h).
                                                                    \tag{6}
$$
此处 $P(sv)/s^2$ 不增，对任意非负有限支撑 $v$ 都由有限周期的实场 Lee–Yang 性质并取极限成立。

## 同时变动两片

置 $F(t,s)=P(t h\mathbf1_A+s h\mathbf1_{B_1})$。对 $0<t,s\le1$，记该实场表为 $v$，横向二点为 $T_v(i,j)$，取 $\pi$ 按上述有限场作指数重权。由[纵横协方差支配](../../../ising-to-o-n/work/ising-ii/center.md#两面加场和自由端的交比)及[紧支实场二阶矩](../contraction/lipschitz.md#紧支实场)，
$$
  \begin{aligned}
        ts\,|\partial_t\partial_s F|
         &\le \sum_{i\in A,\ j\in B_1} v_i v_j T_v(i,j)\\
         &\lesssim (\delta L)^{-2}
                \sum_{i<j}v_i v_j T_v(i,j)|i-j|^2
          \lesssim L^3 b\frac{R^2}{(\delta L)^2} .
  \end{aligned}                                                     \tag{7}
$$
切口间隔只用在第一项到第二项之间。任意 $0<\eta<1$ 有
$$
 \begin{aligned}
   F(1,1)-F(1,0)-F(0,1)
    &\le \int_\eta^1\!\!\int_\eta^1
                  |\partial_t\partial_s F|\,dt\,ds+2\eta F(1,1)\\
    &\lesssim L^3 b\left[\frac{R^2}{(\delta L)^2}\log^2(1/\eta)
                              +\eta\right].
  \end{aligned}
$$
第一行在小强度端只用分点凸性及非负性。例如 $F(\eta,1)-F(0,1)\le\eta F(1,1)$，另一端同样，余下 $-F(\eta,\eta)\le0$。取 $\eta=R/L$，方括号为 $O((R/L)^{1/4})$。将 $A,B_1$ 各自恢复到对应半盒只增加右侧的两份压强，与 (6) 合用，得到 (5)。

## 二进求和

依次对三方向应用 (5)，得到
$$
          (2L)^{-3}P_{2L}(h)
              \le L^{-3}P_L(h)+C b(R/L)^{1/4}.
$$
在 $L,2L,4L,\ldots$ 上求和。左侧极限为 $H(h)$，因为任意外界造成的对数配分比误差只按出盒边数计。结合 (4) 即为 (1)。再由零场[实窗的二次比较](../../../ising-to-o-n/work/continuity/response-volume.md)，
$$
              L^{-3}P_L(h)\le h^2 X_L/(2N).
$$
取 $L=\lceil C'_\epsilon R\rceil$ 使 (1) 的误差系数充分小。固定倍数下 $X_L\lesssim_\epsilon X_R$，可将边长 $2L+1$ 和的二阶矩与有限个半径 $R/2$ 的小盒和作 Cauchy，再用二点非负及交叠计数。这给 (2) 和 (3)。

## 实场平台的全部分量

设 $m_*=0,\ \beta\in\mathcal D_N$，$a=R^3 g(1/R)\le1$。沿用[平台](plateau.md#两个场端的估计)的 $h(R)M(h(R))=R^{-3}$ 与 $C(R)=\chi(h(R))$，则 (3) 直接给 $C(R)\lesssim X_R$。合用该文反向及平台估计，
$$
           C(R)\asymp X_R,\qquad X_{R/a}\lesssim X_R,
                      \qquad a\gtrsim R X_R^{-8/9}.
$$
这一步在 $N\ge5$ 也不再需要 $a^2\log R$ 很小。对有界 $a$，调整 (2) 中 $\epsilon$ 即得 $C(R)\asymp X_R$。这不是 $a$ 本身有界的证明。
