# 整球三密度的两个转动体积

**G32，固定共形聚点上的推导，待复核。** 接[整球接触校正 G31](contact.md)、[紧群分解 S57](../screening/lie.md#紧群方向分解)。在真场变成密度后，无须非紧群逆。最后有三个标量，分别是四次的密度积分和两枚一次球谐。本页给出它们的准确线性组合，未消掉该组合。

## 公式

延用[圆图](../rayleigh/cartan.md#球外点态的记号) $x=(x_0,x_1,x_2,x_3)$，南极 $p=(-1,0,0,0)$。记 $dx$ 为圆**概率**，$A_a$ 的速度是 $e_a-x_a x$，$a=0,1,2,3$。用
$$
 v_0=D=-A_0,\qquad v_i=B_i=A_i,\qquad P_i=B_i+C_i ,
$$
$i=1,2,3$。$C_i$ 把 $e_0$ 转向 $e_i$，$M_i$ 是后三个方向中绕 $e_i$ 的正转动。对 $\epsilon=\pm1$ 和 $(i,j,k)$ 为 $(1,2,3)$ 的循环排列，置
$$
 \begin{aligned}
  t_{i\epsilon}&=(M_i+\epsilon C_i)/2,\qquad
     T_\epsilon=t_{1\epsilon}\wedge t_{2\epsilon}\wedge t_{3\epsilon},\\
  W_{i\epsilon}&=(\epsilon v_0\wedge v_i-v_j\wedge v_k)/2,\qquad
  L_x=-x_0 v_0+\sum_i x_i v_i,\\
  V&=v_0\wedge v_1\wedge v_2\wedge v_3
        -2\sum_{i,\epsilon}\epsilon W_{i\epsilon}
                       \wedge t_{j\epsilon}\wedge t_{k\epsilon}.
 \end{aligned}
$$
令 $\alpha$ 为光滑三密度值四余链，密度仍相对于标准圆体积取系数。用 $d$ 记[密度微分](contact.md#接触在余链上的原函数)。则
$$
 \boxed{\begin{aligned}
      c_\epsilon&=\int_{S^3}\alpha(L_x\wedge T_\epsilon)(x)\,dx,\\
      \alpha(\xi)(p)&=\int_{S^3}\alpha(V)(x)\,dx
                       -2(c_+-c_-)+O(\|d\alpha\|_{C^m}),
       \qquad \xi=D\wedge P_1\wedge P_2\wedge P_3 .
 \end{aligned}}                                                      \tag{1}
$$
$m$ 为某一固定有限阶。特别对 G31 的 $\alpha=T\Omega$，左边为 $J(H)/24$ 加指数小量，右端误差指数小。在 $c_\epsilon$ 中，$L_x$ 有 $\sigma_{L_x}(x)=-1$，三枚转动的 $\sigma$ 为零，故校正就是在 $T_\epsilon$ 上加 $l C\Omega$ 的圆平均。

## 旋转纤维上的两枚体积

令 $\mathfrak k=\mathfrak{so}(4)$，$\mathfrak p=\operatorname{span}(v_a)$。三组括号为
$$
   [v_0,v_i]=C_i,\qquad [v_j,v_k]=-M_i,\qquad
        [t_{j\epsilon},t_{k\epsilon}]=t_{i\epsilon}.
$$
两个符号的转动因子彼此交换。这些式子可由在五维的推进和转动矩阵直接核对，物理速度用左群作用的约定。下标 $\epsilon$ 表投影到相应的三维理想，令三个 $t_{i\epsilon}$ 标准正交。于是 $[W_{i\epsilon}]=t_{i\epsilon}$，方括号在外二次幂上按线性延拓。

以 $\nu_\epsilon(a,b,c)=\langle[a,b]_\epsilon,c_\epsilon\rangle$ 为相应的转动体积。向全群延伸成平凡系数三余链 $\tau_\epsilon$，在三个转动方向上取 $\nu_\epsilon$，另有
$$
       \tau_\epsilon(X,Y,a)
                    =\langle[X,Y]_\epsilon,a_\epsilon\rangle ,
     \qquad X,Y\in\mathfrak p,\quad a\in\mathfrak k,
$$
其余按交错和零延拓。以 $\mathrm{vol}$ 为只读推进且在 $v_0,\ldots,v_3$ 上为一的四形式。则
$$
               d_{\rm triv}\tau_\epsilon
                        =6\epsilon\,\mathrm{vol}.                  \tag{2}
$$
确实在 $X,Y,a,b$ 上，三转动部分的外微分是
$-\langle[X,Y]_\epsilon,[a,b]_\epsilon\rangle$。两推进部分的外微分取正号给同一内积，由转动不变性即可。四推进输入贡献三个配对各两份，即
$$
     -2\sum_{i=1}^3
       \langle[v_0,v_i]_\epsilon,[v_j,v_k]_\epsilon\rangle
                           =6\epsilon .
$$
四转动上由 $\nu_\epsilon$ 闭得零，奇数推进槽则自动为零。

## 先读紧群平均的首阶

先将 $\alpha$ 按 $K=SO(4)$ 同时右平均，即对每个 $k$ 用
$\alpha(\operatorname{Ad}_{k^{-1}}\cdot)(k^{-1}x)$。等式 (1) 右侧的两个积分不变，因为 $V,T_\epsilon$ 均转动不变，$\operatorname{Ad}_k L_x=L_{kx}$。左边按[G31 的转动路](contact.md#对四面体读数的效果)只变误差。下文略去有此误差上盖的项，预留有限阶导数。

用 [S57 的分次](../screening/lie.md#紧群方向分解)，先写推进槽，再写转动槽。$\alpha_{1,3}$ 在两枚转动体积上的投影系数为
$\theta_\epsilon(X)=\alpha(X\wedge T_\epsilon)$。扣掉 $\alpha_{0,4}$ 的一份原函数时，可取转动体积的正交补，故其推进导数对该投影没有贡献。$\theta_\epsilon$ 是从标准四维模到圆球光滑密度的转动等变映射，必有
$$
        \theta_\epsilon(X)(x)=c_\epsilon\langle X,L_x\rangle
                         =d(c_\epsilon/3)(X)(x).
$$
内积取推进基正交。首式由固定 $x$ 的稳定子只固定 $L_x$ 所在直线，且 $K$ 在球面上传递。系数对 $X=L_x$ 求积分即为 (1) 的数。末式由 $\rho_X1=3\langle X,L_x\rangle$，转动时两者均为零。

由[S57 逐次消去](../screening/lie.md#依次减少转动次数)，可写
$$
            \alpha=d\beta+f\,\mathrm{vol}
                          +O(\|d\alpha\|_{C^m}).
                                                                    \tag{3}
$$
$\beta$ 为右 $K$ 不变三形式，$f$ 为转动不变密度的系数，故是常数。这里将 S57 的第一次非紧求逆换成直接减去
$d\sum_\epsilon(c_\epsilon/3)\tau_\epsilon$。确实它消去两枚 $\theta_\epsilon\wedge\nu_\epsilon$，新项只有至多一枚转动。其它步骤只用转动复形的有限维逆及固定次球面微分。具体地，先按转动微分的右逆消去 $(0,4)$，在 $(1,3)$ 除去体积投影后取一份 $(1,2)$ 原函数。余下的 $(2,2)$ 和 $(3,1)$ 上的转动二次和一次上同调均为零，依次下降即可。每次转动微分下的非闭误差由 $d\alpha$ 和已经删去的误差的有限次微分控制。这样
$$
               \beta(T_\epsilon)=c_\epsilon/3
$$
作为常密度系数成立。按 G31 的点态边界，(3) 在 $\xi,p$ 上给 $f$ 加误差，因为 $\mathrm{vol}(\xi)=1$。

## 再读零阶

记 $I$ 为密度的圆平均，$I d=d_{\rm triv}I$，由散度积分为零。转动不变的平凡系数三形式 $I\beta$ 由
$\nu_\epsilon$ 和 $\mu_\epsilon=\tau_\epsilon-\nu_\epsilon$ 张成。确实奇数推进槽由 $-1\in SO(4)$ 消去，两推进槽对应从 $\bigwedge^2\mathfrak p$ 到 $\mathfrak k$ 的等变映射。括号是同构，两个因子分别只与自身等变，三个转动槽只余两枚体积。于是
$$
       I\beta=\sum_\epsilon\left(
                     (c_\epsilon/3)\nu_\epsilon+b_\epsilon\mu_\epsilon\right).
$$
对 $V$ 作平凡系数微分配对时，
$$
      d_{\rm triv}\nu_\epsilon(V)=6\epsilon,\qquad
      d_{\rm triv}\mu_\epsilon(V)=0 .
$$
前式用 $d_{\rm triv}\nu_\epsilon(W_{i\epsilon},t_{j\epsilon},t_{k\epsilon})=-1$，交叉符号时为零。后式由 (2)。因此 (3) 给
$$
                 I\alpha(V)=2(c_+-c_-)+f+O(\|d\alpha\|_{C^m}),
$$
即 (1)。两枚转动体积相加时外微分为零，差则给非零的四维体积。只保留密度积分的第一项一般会漏掉这个差。
