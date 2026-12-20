# 向量值的自适应 Wick 泛函和路径比较

本页给出张量值全纯多项式的实二阶导数界，推广[复标量的随机泛函](../embedding/association/probe-wick.md)和[两个探针](../embedding/association/probe-root.md)。其[球面应用](../continuity/real-wick.md)允许任意分量数及张满全部空间的实外场。证明有两个要点。

* 在每个独立复高斯向量上只约束一个实方向，使同侧收缩矩阵的 Hilbert–Schmidt 范数至多为一。
* 在全部张量槽上选一个乘积正交基，使一个实内积的消失逐项成立。由此得到一个允许交换任意部分槽、算子范数仍至多为一的双线性型。

两点结合后，沿交替路径计算的是矩阵的 Hilbert–Schmidt 范数之积，不会每经过一个顶点就多出一个色数。以下取有限维数和有限次多项式。

## 有限次多项式的估计

取 $r$ 个独立标准圆复高斯向量 $\zeta_\ell\in\mathbb C^d$，每个复坐标的模平方均值为一。所有内积在第一项共轭。设 $A$ 为 $n\times r$ 逐项非负实矩阵，$C=AA^{\mathsf T}$，允许奇异。记 $I=\{1,\ldots,n\}$，取复 $d\times d$ 矩阵 $D$ 和复对称矩阵 $C_0$。对于 $a_i\in\mathbb C^d$ 和 $S\subset I$，定义
$$
 \begin{aligned}
 p_S &=\bigotimes_{i\in I\setminus S}
                  \left(a_i+D\sum_\ell A_{i\ell}\zeta_\ell\right),\\
 \mathcal W &=
       \exp\left(\tfrac12\sum_{\ell=1}^r
                 \partial_{\zeta_\ell}^{\mathsf T} C_0\partial_{\zeta_\ell}\right),
 \qquad
 F_S(a)=\mathbb E_\zeta\|\mathcal W p_S\|^2,\qquad F=F_\varnothing .
 \end{aligned}                                                        \tag{1}
$$
张量积按点的固定次序排列，采用 Hilbert 空间张量积。假设
$$
 \begin{gathered}
 \text{每个单位 }b\in\mathbb C^d\text{ 有一个复对称收缩 }\Omega
                 \text{ 使得}\\
     \Omega\bar b=b,\qquad
     \|D(C_0+\Omega)D^{\mathsf T}\|_{\rm HS}\le1 .                    \tag{2}
 \end{gathered}
$$
例如 $D=I,C_0=0$ 时取 $\Omega=bb^{\mathsf T}$ 即可。对任意 $i,j$ 令
$$
     K_{ij}=\sum_{\gamma:i\to j}
               \left(\prod_{xy\in\gamma} C_{xy}\right) F_{V(\gamma)}(a) ,
$$
只取无重复顶点的路，删集含两端。$i=j$ 时只取长度零的路。若 $F>0$，任意两组复向量 $u_i,v_i\in\mathbb C^d$ 所给的实参数方向微分都满足
$$
   \boxed{\quad
           F\,|\partial_u\partial_v\log F|
                     \le2\sum_{i,j}\|u_i\|\,\|v_j\|\,K_{ij}.
   \quad}                                                             \tag{3}
$$

## 保持实内积的随机泛函

令 $\mathscr H$ 为任一有限维复 Hilbert 空间，$f,g$ 是取值于 $\mathscr H$ 的全纯多项式，变量为上述 $r$ 个复向量。存在随机线性泛函
$$
   \lambda(h)=\left[
      \exp\left(\tfrac12\sum_\ell
         \partial_{\zeta_\ell}^{\mathsf T}\Omega_\ell
                                  \partial_{\zeta_\ell}\right)h
                              \right](\mu)
$$
按分量作用。这里 $\mu$ 有全部绝对矩，$\Omega_\ell$ 是复对称收缩，且几乎处处满足 (2) 的范数界。对任意有限维值的全纯多项式 $H$，以及指定的一对 $f,g$，有
$$
 \begin{aligned}
   \mathbb E_\lambda\|\lambda(H)\|^2&=\mathbb E_\zeta\|H(\zeta)\|^2,\\
   \operatorname{Re}\langle\lambda(f),\lambda(g)\rangle
             &=\operatorname{Re}\mathbb E_\zeta\langle f,g\rangle
                                        \quad\text{几乎处处}.           \tag{4}
 \end{aligned}
$$
泛函的分布可以依赖 $f,g$。与[标量泛函](../embedding/association/probe-wick.md#逐步选相位)不同，每步处理一整个 $d$ 维复向量。二次项只在条件平均下精确，取步长极限时用其方差消去误差。

### 一步增量

对任一实线性约束 $\operatorname{Re}(b^*\eta)=0$，可取有界、有限取值的中心随机向量 $\eta$ 使
$$
       \mathbb E\eta\eta^*=I,\qquad
       \mathbb E\eta\eta^{\mathsf T}=-\Omega ,
       \qquad \operatorname{Re}(b^*\eta)=0\quad\text{几乎处处}.       \tag{5}
$$
非零约束先把 $b$ 归一化，再按 (2) 选 $\Omega$，零约束任取一个单位 $b$ 即可。事实上对任意复对称收缩 $\Omega$，定义实协方差，使实线性读数 $\operatorname{Re}(v^*\eta)$ 的方差为
$$
   \tfrac12\big(\|v\|^2-\operatorname{Re}(v^*\Omega\bar v)\big).
$$
这是半正定实二次型，取其正半定平方根乘 $2d$ 个独立公平符号即得中心向量，范数至多 $\sqrt{2d}$。由实极化得到两项复协方差。取 $v=b$ 时方差为零，证毕。

### 有限步递推

固定正整数 $m$，每个向量做 $m$ 步。对剩余次数 $k_\ell\in\{0,\ldots,m\}$，用两组独立形式变量 $z,w$ 规定
$$
 [F_1,F_2]_k=\left.
   \prod_{\ell=1}^r\left(1+\frac1m\sum_{a=1}^d
              \partial_{\bar z_{\ell a}}\partial_{w_{\ell a}}\right)^{k_\ell}
             \langle F_1(z),F_2(w)\rangle\right|_{z=w=0}.
$$
这是半正定型。开始时 $k_\ell=m$，令 $m\to\infty$ 后为圆复高斯内积，因为每个多重指标 $\alpha$ 的等阶导数配对权趋于 $1/\alpha!$。结束时 $k_\ell=0$，只在零点求值。

本步处理第 $\ell$ 个向量，记 $k'=k-e_\ell$，用已有随机分支上的新多项式继续运算。令
$$
             T=1+\frac1{\sqrt m}\partial_\eta,\qquad
             \partial_\eta=\sum_a\eta_a\partial_{\zeta_{\ell a}} .
$$
要求 $\eta$ 满足 (5)，约束取为
$$
        \operatorname{Re}\big([f,\partial_\eta g]_{k'}
                                +[\partial_\eta f,g]_{k'}\big)=0 .
$$
这里 $f,g$ 指已经过此前各次 $T$ 的多项式。该式确为一个实线性约束。有限步各分支都可各自选取增量分布。由
$$
  [F_1,F_2]_k=[F_1,F_2]_{k'}
                       +m^{-1}\sum_a[\partial_{\ell a}F_1,
                                         \partial_{\ell a}F_2]_{k'}
$$
可知任意两多项式的 $[TF_1,TF_2]_{k'}$ 条件均值为 $[F_1,F_2]_k$。对指定的 $f,g$ 取实部后，一次增量逐分支消失，剩下的是
$$
   m^{-1}\operatorname{Re}
       \left([\partial_\eta f,\partial_\eta g]_{k'}
                    -\sum_a[\partial_{\ell a} f,\partial_{\ell a}g]_{k'}\right).
                                                                        \tag{6}
$$

### 取极限

所有 $T$ 均交换。在任一固定次数上限的多项式空间上，取到任一时刻的算子乘积，其形式对数是
$$
 \sum_\ell\left((\mu_\ell^{(m)})^{\mathsf T}\partial_{\zeta_\ell}
       +\tfrac12\partial_{\zeta_\ell}^{\mathsf T}
                    B_\ell^{(m)}\partial_{\zeta_\ell}\right)+R_m,
 \quad
 \mu_\ell^{(m)}=m^{-1/2}\sum_{\ell\text{ 的各步}}\eta,\quad
 B_\ell^{(m)}=-m^{-1}\sum_{\ell\text{ 的各步}}\eta\eta^{\mathsf T}.
$$
求和只取已经走过的步骤。$R_m$ 只有三阶及以上项，系数为 $O(m^{-1/2})$，因为增量有固定界。$\mu_\ell^{(m)}$ 的全部固定阶绝对矩一致有界，可逐个实坐标对有界中心鞅增量用指数矩界。$B_\ell^{(m)}$ 一致有界。形式指数也截在固定阶，故任何时刻的多项式系数的全部固定阶矩一致有界。

因此 (6) 每一步的二阶矩为 $O(m^{-2})$。鞅差正交，$rm$ 步后指定实内积与初值之差在 $L^2$ 中趋零。同时在终点
$$
 B_\ell^{(m)}-m^{-1}\sum_{\ell\text{ 的各步}}\Omega_{\rm step}
                    \longrightarrow0\quad\text{于 }L^2 .
$$
这是再一次对有界鞅差求和。平均矩阵是复对称收缩，并由凸性满足 (2) 的范数界。将 $\mu^{(m)}$ 与这些平均矩阵联合取分布收敛子列，极限记作 $\mu,(\Omega_\ell)_\ell$。将终点算子作用后在零点求值，形式指数和上面的各阶一致矩界给所有固定多项式的联合矩收敛到 $\lambda$ 的相应矩。这条子列只由有限个随机参数选出。保持条件均值和指定实内积的二阶误差分别给 (4) 的两式。

## 逐槽交换不变的双线性型

给定 $E=\bigotimes_{i\in I}E_i$ 上的两个向量 $P,U$，假设 $\operatorname{Re}\langle P,U\rangle=0$。存在复双线性型 $B$ 满足
$$
 \begin{gathered}
     |B(F,G)|\le\|F\|\|G\|,\qquad
     B(P,G)=\langle P,G\rangle,\quad B(U,G)=-\langle U,G\rangle,\\
     B\big(\textstyle\bigotimes_i F_i,\bigotimes_i G_i\big)
         \ \text{在任意一批点上交换 }F_i,G_i\text{ 时不变}.              \tag{7}
 \end{gathered}
$$
最后一条按线性也适用于 $E\otimes E$ 上的任意张量。

先在第一槽找正交基 $e_j$，使对每个部分内积 $P_j=(e_j^*\otimes I)P$、$U_j=(e_j^*\otimes I)U$，都有 $\operatorname{Re}\langle P_j,U_j\rangle=0$。事实上这是把一个迹为零的厄米矩阵的对角线全取为零。取其特征基后再作离散 Fourier 变换即得。逐个分支在剩余槽上重复。得到一组由单位乘积向量 $e_\omega$ 构成的正交基，$\operatorname{Re}(\bar P_\omega U_\omega)=0$，这里下标表示在该基下的坐标。不同分支在后续槽所选的基可以不同，因分支出现差异的第一个槽已保证正交。

选 $|\theta_\omega|=1$，使 $\theta_\omega P_\omega=\bar P_\omega$ 且 $\theta_\omega U_\omega=-\bar U_\omega$。前述实部为零恰好使两个要求相容，某个坐标为零时也可选取。置
$$
                      B(F,G)=\sum_\omega\theta_\omega F_\omega G_\omega .
$$
由 Cauchy 及每个 $e_\omega$ 都是乘积向量即得 (7)。后文只用 (7) 推导与 $B$ 的选取无关的逐样本上界，故不涉及随机基的可测选取。

## 两份张量匹配

记 $p=p_\varnothing$，令 $\alpha=\partial_u F/(2F)$。选用 (4) 中的两多项式
$$
                     f=\mathcal W p,\qquad
                     g=\mathcal W(\partial_u p-\alpha p).
$$
其给定实内积为零。选好随机泛函后不再改变，置
$$
   P_S=\lambda(\mathcal W p_S),\qquad
   P=P_\varnothing,\quad
   U=\lambda(\mathcal W\partial_u p),\quad
   V=\lambda(\mathcal W\partial_v p),\quad
   W=\lambda(\mathcal W\partial_u\partial_v p).
$$
逐样本 $\operatorname{Re}\langle P,U-\alpha P\rangle=0$。在 (7) 对 $P,U-\alpha P$ 选取双线性型，于是
$$
 \langle U,V\rangle+\langle P,W\rangle-2\alpha\langle P,V\rangle
                      = B(P,W)-B(U,V).                              \tag{8}
$$
左侧实部的期望是 $(F/2)\partial_u\partial_v\log F$，由 (4) 的第一式极化得到。

固定一次实现，$P_S$ 是 $I\setminus S$ 上所有匹配对应的张量之和。未配点取向量
$$
  b_i=a_i+D\sum_\ell A_{i\ell}\mu_\ell ,
$$
配对 $ij$ 取张量
$$
  Q_{ij}=\sum_\ell A_{i\ell}A_{j\ell}\,
                     D(C_0+\Omega_\ell)D^{\mathsf T}\in E_i\otimes E_j,
               \qquad E_i=\mathbb C^d .
$$
这是两个常系数微分指数合并后的直接展开。一次微分每次选一槽，二阶算子的系数 $1/2$ 被端点顺序抵消，每槽多仿射。因 (2)，
$$
                    \|Q_{ij}\|_{E_i\otimes E_j}
                      =\|Q_{ij}\|_{\rm HS}\le C_{ij}.                \tag{9}
$$
$U,V,W$ 则依次把一个未配点、一个未配点、两个不同的未配点的向量替换为相应的 $u_i,v_j$，并对所选点求和。

固定 $u_i,v_j$ 两个标记，先设 $i\ne j$。在 (8) 右边将两份匹配叠加，标记所在的槽在相应匹配中不能接边。若 $i,j$ 不在同一连通分量，则把含 $i$ 的整个分量交换两色，包括单点向量与标记。该分量可以仅为一个点。由 (7) 交换前后的双线性型取值完全相同，故两项抵消。

其余情形下，$i,j$ 由一条无重复顶点的交替路连接。路有奇数条边时只来自 $B(P,W)$，偶数条边时只来自 $B(U,V)$。端点标记决定路的着色。先固定这条路，对路外全部匹配求和，两份剩余张量都为 $P_{V(\gamma)}$。在路上，每份张量只含该色的配对张量及该色的端点标记。由 (7) 的范数界，该路贡献的绝对值至多为
$$
       \|u_i\|\,\|v_j\|\prod_{xy\in\gamma}\|Q_{xy}\|_{\rm HS}
                                      \,\|P_{V(\gamma)}\|^2 .
$$
这里保留了两份路外张量的完整和，也没有对路内的颜色坐标先逐项取绝对值。$i=j$ 时 $W$ 不含该项，$B(U,V)$ 的对应项恰满足长度零的同一估计。

所以逐样本在 (8) 左侧取绝对值，以这些路的上界之和控制。由 (9) 去掉边张量的随机性，再用 (4) 的第一式将 $\mathbb E_\lambda\|P_{V(\gamma)}\|^2$ 换成 $F_{V(\gamma)}$。这就证明 (3)。

## 每个潜在向量的不同方向

在 (1) 还可以逐项换成
$$
      a_i+\sum_\ell A_{i\ell} O_{i\ell} D\zeta_\ell ,
                       \qquad \|O_{i\ell}\|_{\rm op}\le1
$$
其中 $O_{i\ell}$ 为任意复矩阵，特别可取任意实收缩。这时 (9) 中路边的张量变成
$$
    Q_{ij}=\sum_\ell A_{i\ell}A_{j\ell}
       O_{i\ell}D(C_0+\Omega_\ell)D^{\mathsf T} O_{j\ell}^{\mathsf T}.
$$
左右乘收缩不增大 Hilbert–Schmidt 范数，故 (9) 及 (3) 原样成立。特别当 $d=N,\ C_0=I,\ D=I/\sqrt2$ 时，这就是
$\tfrac12\sum_\ell A_{i\ell}A_{j\ell}
 O_{i\ell}(I+\Omega_\ell)O_{j\ell}^{\mathsf T}$。
