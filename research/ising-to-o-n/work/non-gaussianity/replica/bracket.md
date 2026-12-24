# 先平均单轴的符号与二阶系数的括号

**研究推导，待复核。** 沿用[单轴方程](hessian.md)。其平台测试只读 $X$ 的逐点平方。把解也选成逐点偶函数，可在条件横向图中多平均一份铁磁 Ising 符号。另给二阶系数的微分形式，不需对所有对称矩阵检验四点。以下有限图结论不用 W。

## 条件符号

令 $m=N-1$，$x_i=|X_i|$，$r_i=\sqrt{1-x_i^2}$。给定 $x$，有彼此独立的

* Ising 符号 $\sigma_i=\operatorname{sign}(X_i)$，耦合 $J_{ij} x_i x_j$，
* 单位球面 $m$ 分量自旋 $s'_i$，耦合 $J_{ij}r_i r_j$，其中实轴 $Y_i,Z_i$ 已带半径 $r_i$。

写 $\widetilde Y_i=\sigma_iY_i,\ \widetilde Z_i=\sigma_iZ_i$，$S_{ij}=\mathbb E[\sigma_i\sigma_j\mid x]$，$C_{ij}=\mathbb E[Y_iY_j\mid x]$，$K_{ij}=S_{ij} C_{ij}$。对逐点偶的 $h$ 取正象限上的通常导数，令
$$
          L_+ h=x\cdot\nabla h-K:\nabla^2 h,\qquad
    \mathcal G_+(h)=\mathbb E[\nabla h^{\mathsf T}K\nabla h].
$$
这里矩阵冒号为逐项内积。以 $\widetilde Y,\widetilde Z$ 和给定 $x$ 的联合律定义[同一个行列式差](hessian.md#有限图问题) $\mathcal J_x^+$。有
$$
     \boxed{\qquad
       \mathbb E h L_+h=\mathcal G_+(h),\qquad
       \|L_+h\|_2^2=\mathcal G_+(h)-
                            \mathbb E\mathcal J_x^+(\nabla^2 h).
                \qquad}                                              \tag{1}
$$
在[两次共同旋转](hessian.md#两次共同旋转)中，$D_Yh$ 变为 $x\cdot\nabla h-\widetilde Y^{\mathsf T}(\nabla^2 h)\widetilde Y$，再投到 $x$ 即是 $L_+h$，混合二阶导数中也同时出现这两份符号。因此该证明直接给 (1)。精确地写，
$$
  \mathcal J_x^+(H)=
    \mathbb E_\sigma\mathcal J_X(D_\sigma H D_\sigma)
                 +\operatorname{Var}_\sigma(C:D_\sigma H D_\sigma),
             \qquad D_\sigma=\operatorname{diag}(\sigma_i).
$$
末项非负，不能把加上符号简单地当成单向改善。

光滑逐点偶函数上的值域仍含全部光滑中心化逐点偶函数。把 $X$ 的原密度相对独立先验在逐点反射群上平均，将 $C$ 同时按 $D_\sigma C D_\sigma$ 共轭并作带密度的平均。这正给 $K$ 在有号立方体上的等变延拓。原来的光滑性、退化因子和一致椭圆下界都保留，故[同一球面提升](hessian.md#两次共同旋转)适用，解再按反射群平均即可。因而若 W 在牛顿平台上成立，对 $L_+$ 解出四次测试时同样必须有
$$
           \mathcal G_+(h)\to\infty,\qquad
           \mathbb E\mathcal J_x^+(\nabla^2h)=\mathcal G_+(h)-1.        \tag{2}
$$
在全体 $x_i$ 上用 $a_i=x_i^2$ 作为变量时，$L_+$ 的漂移变成 $2N(a_i-1/N)/m$，二阶系数变成 $4x_i x_j K_{ij}$。

## 独立符号的精确式

若固定横向图不动，先把 $\sigma$ 换为相互独立的公平符号，则对任意实对称 $H$ 有
$$
 \boxed{\quad
 \mathcal J_x^+(H)=
    -(1+2/m)\mathbb E\left(\sum_i H_{ii}Y_i Z_i\right)^2
         -\sum_{i<j}H_{ij}^2\,\mathbb E(Y_i Z_j-Y_j Z_i)^2 .
 \quad}                                                             \tag{3}
$$
每个非对角项仅能与自己组成非零符号均值，此时相应二次型的行列式就是所列负平方。对角项给 $B_Y=\sum H_{ii}Y_i^2$ 和 $B_Z$，各实轴上的和为确定数，故 $\operatorname{Cov}(B_Y,B_Z)=-\operatorname{Var}(B_Y)/(m-1)$。转四十五度又有 $\operatorname{Var}(B_Y)-\operatorname{Cov}(B_Y,B_Z)=2\mathbb E(\sum H_{ii}Y_i Z_i)^2$，从而得到 (3)。同一论证允许只有 $H$ 支撑内的符号相互独立。在真实图上这不能普遍要求。

## 只用二阶系数及其微分

本节用有号立方体上的 $K$ 和对称化密度 $p$（相对 Lebesgue），仍记自变量为 $x$。以下也可以用[原单轴方程](hessian.md)的 $C$ 和原密度。都有
$$
                  \sum_i\partial_i(p K_{ij})=-p x_j ,
                  \qquad L_+=-p^{-1}\operatorname{div}(pK\nabla).
$$
这是 (1) 中双线性形式的分部积分，也可直接对 $D_Y$ 用一次共同旋转。令 $V_i$ 为 $K$ 的第 $i$ 列所给向量场，定义
$$
           A_{ijl}=([V_l,V_i])_j
             =\sum_k(K_{lk}\partial_k K_{ij}
                            -K_{ik}\partial_k K_{lj}) .
$$
记 $d=\nabla h,\ H=\nabla^2 h$。则
$$
 \boxed{\begin{aligned}
      \|L_+h\|_2^2
         &=\mathbb E\!\left[d^{\mathsf T}K d+
             \operatorname{tr}(KHKH)+\sum_{ijl} d_i A_{ijl} H_{jl}\right]\\
         &=\mathbb E\!\left[\operatorname{tr}(KHKH)+
                           d^{\mathsf T}\mathcal R d\right],
       \qquad
       \mathcal R_{ij}=K_{ij}-p^{-1}\sum_l\partial_l(p A_{ijl}).
 \end{aligned}}                                                      \tag{4}
$$
确实 $\partial_j L_+h=L_+d_j+d_j-\sum_{kl}(\partial_j K_{kl})H_{kl}$。代进 $\mathbb E d^{\mathsf T} K\nabla(L_+ h)$，把 $L_+ d_j$ 移到梯度即得第一行。第二行在 $l$ 方向分部，导数落在 $d_i$ 时由 $A_{ijl}=-A_{lji}$ 消去。各 $K_{lj}$ 在 $l$ 两端有因子 $1-x_l^2$。在 $\sum_k K_{ik}\partial_k K_{lj}$ 中，$k=l$ 时由 $K_{il}$ 保留同一因子。故 $pA_{ijl}$ 在 $l$ 方向边界为零，因独立先验密度的单点幂为 $(N-3)/2\ge0$。

于是 $\mathcal R$ 的对称部若在平均意义给 $c K$ 下界，$c>0$ 固定，即有单轴谱隙。或者只用一阶导数，设 $(A_d)_{jl}=\sum_i d_i A_{ijl}$，$\operatorname{sym}$ 表对称部。若
$$
       \mathbb E\big\|K^{-1/2}\operatorname{sym}(A_d)K^{-1/2}
                       \big\|_{\rm HS}^2
                         \le(4-c)\mathcal G_+(h),                    \tag{5}
$$
则对 (4) 第一行配方得 $\|L_+h\|_2^2\ge c\,\mathcal G_+(h)/4$。只须对 (2) 的测试有此界即可排除该平台。完全可交换的列向量场是一个足够的特殊情况。当前没有在三维周期端点证明所需的括号控制。
