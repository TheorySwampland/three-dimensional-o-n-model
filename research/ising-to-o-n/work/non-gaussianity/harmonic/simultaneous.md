# 同时增加整份共同方差的热流

**研究推导，待复核。** 在[共同报告](../onset/score.md)的有限矩阵问题中，保留任意实位移，不要求诸槽的平移方向一致。下文给出一个只涉及当前矩阵的一次判据。它在[单一方差方向](parabola.md#任意位移的源项)已证，对多方向仍待解决。

## 当前方差和当前位移

令 $A\succeq0$ 为 $l$ 阶实阵，$c_i>0$，$Y\in\mathbb R^{l\times N}$。置 $A_t=tA$，$0\le t\le1$，记
$$
     q_i(y)=c_i+|y|^2/2,\qquad
         F(Y,t)=\mathbb E\prod_i q_i(Y_i+X_i),
$$
其中 $X$ 各色独立，单色为协方差 $A_t$ 的实高斯。以 $Z$ 为形式对角变量，写
$$
 \begin{aligned}
       \Gamma&=Z(I-A_t Z)^{-1},\\
       \langle B\rangle
           &=\frac1F\left[\prod_i Z_{ii}\right]
                     \det(I-A_tZ)^{-N/2}
                    e^{\sum_i c_i Z_{ii}+
                           \operatorname{tr}(Y^{\mathsf T}\Gamma Y)/2}\, B,
                \qquad R=\langle\Gamma\rangle,\quad
                       D=\operatorname{diag}(R_{ii}).
 \end{aligned}
$$
通过配方，$\langle1\rangle=1$。$R$ 的各矩阵元也可写成不重顶点简单路和，每步付 $A_t$ 的元，另付去掉路上各因子以后的 $F$ 与完整 $F$ 之比。故 $R_{ii}$ 等于去掉第 $i$ 个因子的配分比。在 $(Y,t)=(0,1)$ 处 $R$ 是[需要比较的路径和](../onset/slot.md#两种开路权)，其中 $G=A+\operatorname{diag}(2c_i/N)$。

## 一个充分条件

要求以下两项对当前 $A$ 及各主子阵、所有 $Y$ 与 $0<t\le1$ 成立。先要有
$$
          I+A_t^{1/2} R A_t^{1/2}\succ0.
                                                                    \tag{1}
$$
置
$$
 \begin{aligned}
         K&=A_t^{1/2}(I+A_t^{1/2}R A_t^{1/2})^{-1} A_t^{1/2},\\
         \mathsf H&=R A R-\langle\Gamma A\Gamma\rangle ,\\
         \mathsf B&=\sum_{i,j,\alpha}
             A_{ij}(\partial_{Y_{i\alpha}}R) K(\partial_{Y_{j\alpha}}R).
 \end{aligned}
$$
第二项要求
$$
                  \boxed{\qquad
                             \mathsf H\succeq\mathsf B .
                      \qquad}                                      \tag{2}
$$
则[逆阵比较](../onset/score.md#单个矩阵)对给定 $A,C$ 成立。这里的 $K$ 用已经加入的 $tA$。对于 $t>0$，(2) 中的 $\mathsf H,\mathsf B$ 同乘 $t$，就只用 $A_t$。因而要处理一族对正倍数封闭的矩阵，只须检验 $t=1$。

令
$$
     \mathcal T=\partial_t-\tfrac12\Delta_A
                  -\sum_{i,j,\alpha}A_{ij}
                      (\partial_{Y_{i\alpha}}\log F)\partial_{Y_{j\alpha}},
      \qquad
     \Delta_A=\sum_{i,j,\alpha} A_{ij}
                            \partial_{Y_{i\alpha}}\partial_{Y_{j\alpha}}.
$$
分子分母的高斯平均都解相同的热方程，故
$$
                        \mathcal T D=0,\qquad
                        \mathcal T R=\langle\Gamma A\Gamma\rangle .
$$
确实第二式只剩下简单路内每条边逐一求导，或在形式级数中取 $\partial_t\Gamma=\Gamma A\Gamma$。

置 $P=(I+A_t R)^{-1}$，则 $K=P A_t$。写 $U=R P$，它也等于 $R-R K R$。对 $R$ 的一阶方向导数是 $P^\top L P$，二阶同向是 $-2P^\top L K L P$。保持 $R$ 不动而对 $t$ 求导得 $-U A U$。故
$$
          \boxed{\qquad
            \mathcal T(D-U)=P^\top(\mathsf H-\mathsf B)P .
             \qquad}                                                \tag{3}
$$
注意这里不需要 $R$ 本身在任意非共线平移下可逆。

在 $t=0$ 有 $R=D$，所以 $D-U=0$。乘回 $F$ 使左边成为 $(\partial_t-\Delta_A/2)(F(D-U))$。由热核及 (2)–(3)，$D-U\succeq0$。可直接用 Duhamel 积分。为说明多项式增长界，取任意位置参数列，沿子列各行要么有有限极限，要么模长趋于无穷，且 $t$ 有极限。在后一种行把因子 $q_i$ 同除以 $1+|Y_i|^2$，极限为 $1/2$。由高斯矩，正规化后配分有严格正极限，简单路和中这些行上的开路项趋零，其余项得到剩下主子阵的公式。因此由 (1) 对各主子阵的要求，$P$ 一致有界。各式在整个实空间连同所需导数至多多项式增长。取 $(Y,t)=(0,1)$ 即得结论。

## 为什么不能照此逐个方向证明

若已积累的方差为某个正定阵 $A_*$，再用速度 $E\succeq0$，则 (3) 在该点将 $K$ 用 $A_*$，将 $\mathsf H,\mathsf B$ 的显式速度 $A$ 换成 $E$。这个较强版本的 (2) 对两个槽就能失败。

取 $A_*=\left(\begin{smallmatrix}1&a\\a&1\end{smallmatrix}\right)$，$0<a<1$，$E=e_1e_1^{\mathsf T}$，$Y_1=y\ne0,\ Y_2=0$，$\alpha=N/2$。令
$$
        q_1=c_1+\alpha+|y|^2/2,\qquad q_2=c_2+\alpha .
$$
直接展开高斯矩和简单路，
$$
          F=q_1 q_2+\alpha a^2,\qquad
          R=\frac1F\begin{pmatrix}q_2&a\\a&q_1\end{pmatrix}.
$$
因简单路不走自步，$\langle\Gamma E\Gamma\rangle=0$，$\mathsf H=R e_1e_1^{\mathsf T}R$。令 $u=(-a,q_2)^{\mathsf T}$，则 $\mathsf H u=0$。但
$$
         (\partial_{Y_{1\beta}}R)u
                     =\frac{y_\beta q_2(\alpha+1)a^2}{F^2}\,e_2 .
$$
由 $K\succ0$ 得 $u^\top\mathsf B u>0$。这不违反 (1)–(2) 中取同时热流的可能性，也不反驳所求终点的矩阵序。对所有槽只共一根方向的同时热流，(1)–(2) 已由[抛物面上的源项](parabola.md#任意位移的源项)给出。
