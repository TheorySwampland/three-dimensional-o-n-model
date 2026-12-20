# 逐点揭示真实层后的两侧预测

## 一　真实切口上的切向量

取三维最近邻铁磁单位球面自由柱，$N\ge2$，$0<\beta<\infty$，横截面为 $\Lambda$。取依次距中心 $j-1,j,j+1$ 的真实三层 $U,X,Y$，$2\le j<L$，写
$$
         d_j=\Delta_j+\Delta_{j+1},
$$
其中 $\Delta_i$ 按[交替变分](alternate.md)定义。依某个顺序逐个读取 $X$ 上的自旋，记 $\mathcal F_{<i}$ 为在读取 $i$ 前已经看到的整份记录。顺序可以依先前的记录选择。这里与[逐块读入中点](chain.md)的区别在于读到的是**真实球面自旋**。记 $\Pi_s=I-ss^{\mathsf T}$，$s\wedge u=su^{\mathsf T}-us^{\mathsf T}$。

**定理。** 有
$$
 \boxed{\begin{aligned}
   \sum_i\mathbb E\left|
        \mathbb E[\Pi_{X_i}(U_i-Y_i)\mid\mathcal F_{<i}]
                      \right|^2 &\le C_{\beta,N} d_j,\\
   \sum_i\mathbb E\left\|
        \mathbb E[X_i\wedge(U_i-Y_i)\mid\mathcal F_{<i}]
                      \right\|_{\rm HS}^2 &\le C d_j/\beta .
 \end{aligned}}                                                      \tag{1}
$$
更一般地，每步可根据已有记录选取一个球面切向量场 $v_i(s)$，则
$$
 \boxed{\quad
  \left|\mathbb E\sum_i v_i(X_i)\cdot(U_i-Y_i)\right|^2
       \le C_{\beta,N}d_j\ \mathbb E\sum_i\|v_i\|_{C^2}^2 .
 \quad}                                                             \tag{2}
$$
只对本步输入 $s$ 求导，允许依赖先前记录的方式仅仅可测。球面上的 $C^2$ 范数使用通常的协变导数。

若 $u_l=T^l b_{\rm end}$，记半柱对数比
$F_j(x)=\tfrac12\log(u_{L+j}(x)/u_{L-j}(x))$，则
$$
          \nabla_i F_j(X)
             =\tfrac\beta2\,\mathbb E[\Pi_{X_i}(U_i-Y_i)\mid X] .
$$
这是对转移公式直接求球面梯度，两个水平半权的导数相消。故 (1) 第一行也给出这组梯度在已读部分上的条件均值平方和估计。

## 二　两侧反向改变一个实层

取 $p,q,r$ 为 $U,X,Y$ 的边缘。令 $C_T$ 按[原核的代价](../center-plane/contraction.md)定义，则
$$
 \begin{aligned}
 g_-&=C_T(p,q)-\inf_m C_T(p,m),\\
 g_+&=C_T(r,q)-\inf_m C_T(r,m),\qquad
                    g_-+g_+\le d_j.
 \end{aligned}
$$
该界也可直接用 $2\inf_m C_T(p,m)=V_{T^2}(p)\ge2R_{j-1}$，后一步在两个镜像 $p$ 之间重复 $T^2$ 自耦合即可。对 $r$ 类似，得到 $g_+\le a_{j+1}-R_{j+1}\le\Delta_{j+1}$。

令 $H_t$ 为过程如下的可逆变换。按原始记录逐步选择 $v_i$ 和下一点，把当时读到的 $s$ 送到向量场 $v_i$ 的时间 $t$ 流。决定后续操作时使用输入的记录，不使用变换后的值。从变换后的整层可以依次还原原始记录，因为每次单点流均可逆。它对球面乘积先验的变量替换公式使用各步单点 Jacobian 的乘积 $J_t$。即使次序依赖原始输入，这一点也可按第一步的坐标分解，对剩余坐标在给定第一输入后归纳，再对第一坐标换元。无需对前面的输入求任何导数。

写 $X_t=H_t(X)$，$B(x)=\beta\sum_{\{i,l\}\text{ 水平边}}x_i\cdot x_l$。在 $C_T(p,\operatorname{Law}(X_t))$ 中使用 $(U,X_t)$ 作为试验耦合。互信息不变，边缘相对熵的改变量为 $-\mathbb E\log J_t$，故
$$
     g_- \ \ge\
     \tfrac12\mathbb E\log J_t
       +\beta\mathbb E[U\cdot(X_t-X)]
       +\tfrac12\mathbb E[B(X_t)-B(X)] .
$$
对另一侧用 $-t$。相加时两份 Jacobian 和水平项的一阶导数均相消。沿单点流 $\varphi_t^i$ 有
$$
  \left|\frac{d^2}{dt^2}\varphi_t^i(s)\right|
               \le C\|v_i\|_{C^1}^2,\qquad
  \left|\frac{d^2}{dt^2}\log\operatorname{Jac}\varphi_t^i(s)\right|
         =\left|\nabla\operatorname{div}v_i(\varphi_t^i(s))
                              \cdot v_i(\varphi_t^i(s))\right|
               \le C_N\|v_i\|_{C^2}^2 .
$$
第一项的二阶导数是在环境欧氏空间计算，球面的法向加速度也受 $|v_i|^2$ 控制。由于每个水平点度数至多四，水平项的二阶导数也仅需各点平方和。于是对任意 $t\in\mathbb R$，
$$
     d_j\ge t\beta\mathbb E\sum_i v_i(X_i)\cdot(U_i-Y_i)
                      -C_N(1+\beta)t^2\mathbb E\sum_i\|v_i\|_{C^2}^2 .
$$
只用有限二阶矩的向量场选择，先截断亦可。优化 $t$ 得 (2)。

取 $v_i(s)=\Pi_s m_i$，$m_i$ 为 (1) 第一行的条件均值。则 (2) 左侧是待估总和的平方，右侧的范数平方和至多为该总和的常数倍。即得第一行。若取 $v_i(s)=-A_i s$，$A_i$ 为 (1) 第二行的条件均值，则
$v_i(X_i)\cdot(U_i-Y_i)=\langle A_i,X_i\wedge(U_i-Y_i)\rangle_{\rm HS}/2$。这时变换逐点为正交旋转，Jacobian 恒为一，二阶余项只需 $C\beta t^2\mathbb E\sum_i\|A_i\|_{\rm HS}^2$，即得第二行。

## 三　一步即可读任意固定大小的块

同一证明允许逐个读取不交块 $I$，每块至多 $m$ 个格点。向量场此时定义在该块的球面乘积上，可同时依赖整块的本次输入，代价常数改为 $C_{\beta,N,m}$。确实块内流仍可逆，有相同的二阶导数与散度估计，块间水平边的余项由每点有界度数控制。其他格点可在最后逐个读入并取零向量场。

例如，先完整读取指定的格点集，再读不交固定窗。对每个窗取一份固定光滑切向量场，乘上给定已读记录后的窗口读数均值，得到
$$
 \sum_I\mathbb E\left|
    \mathbb E\left[\sum_{i\in I}v_{I,i}(X_I)\cdot(U_i-Y_i)
                                           \,\middle|\,\mathcal F_{<I}\right]
                         \right|^2 \le C d_j,
$$
这里要求所用向量场 $C^2$ 范数一致有界。因此在[大批层距](window.md#二所有长度共用同一批层距)上该平方和至多为 $C\epsilon(R_j-V_0)$，使用该文 (4) 的 $k=1$ 即可。这个估计控制按某一顺序逐次得到的条件均值，尚未给出对每一项都先完整读取其余全部格点时的同阶界。
