# 真实高斯场的严格位移压力与大特征值限制

**研究推导，待复核。** 此处用三维最近邻的周期高斯支配。全篇 $N\ge2$，$\beta>0$ 固定，$\Lambda=12\beta$。在[全边读数](fourth.md)中，场及单点函数记为
$$
       H_i=\sqrt\beta\sum_{e\ni i}x_e,\qquad
       g(h)=\log\Phi_N(h)-|h|^2/(2\Lambda),\qquad
       L_v(H)=\sum_i [g(H_i+v_i)-g(H_i)] .
$$
$\Phi_N(h)$ 是球面均匀概率在向量场 $h$ 下的配分。

## 任意确定的有界位移

普通零场的三维偶环面上，任给 $a<\infty$ 有 $c=c(a,\beta,N)>0$，使每个确定场 $\max_i|v_i|\le a$ 满足
$$
                 \boxed{\qquad
        \mathbb E e^{L_v(H)/2}\le e^{-c\sum_i|v_i|^2}.
                 \qquad}                                          \tag{1}
$$
只考虑各边长至少六的环面。先有不需大小限制的 $\mathbb E e^{L_v(H)}\le1$。令 $\Delta$ 为正图 Laplace 矩阵，$X$ 是真实零场自旋，$G_e$ 为独立标准高斯。按读数定义
$$
      H=KX+\xi,\qquad K=\Lambda I-\beta\Delta,\qquad
      \xi_i=\sqrt\beta\sum_{e\ni i}G_e,\qquad
      \mathbb E\xi\xi^{\mathsf T}=K
$$
（省略内轴单位阵）。给定读数的各处后验是单点倾斜球面律，故
$$
  \mathbb E e^{L_v(H)}
      =e^{-|v|^2/(2\Lambda)}\mathbb E e^{v\cdot(X-H/\Lambda)}\le1.
$$
确实 $X-H/\Lambda=(\beta\Delta X-\xi)/\Lambda$，用[周期高斯支配](../../../ising-to-o-n/work/continuity/endpoint.md#周期盒的穿越)
$\mathbb E e^{\beta w\cdot\Delta X}\le e^{\beta w\cdot\Delta w/2}$，再代入独立高斯的矩母函数，两项的矩阵和恰为 $\Lambda I$。

为取严格量，选两两距离至少三的点集 $D$，满足 $\sum_{i\in D}|v_i|^2\ge c_0\sum_i |v_i|^2$。给距离二以内的点异色后取最重的一色即可。给定全部自旋以及不接触 $D$ 的所有 $G_e$ 后，余下是各中心的独立六边星。$L_v$ 是常数加逐星函数之和。一个中心 $i$ 的六份剩余高斯记为 $Z_1,\dots,Z_6$，相应函数为
$$
       F=f_{v_i}\left(b+\sqrt\beta\sum_{\ell=1}^6 Z_\ell\right)
                   +\sum_{\ell=1}^6 f_{v_{j_\ell}}
                                      (b_\ell+\sqrt\beta Z_\ell),
       \qquad f_w(h)=g(h+w)-g(h).
$$
这里 $|b|\le\Lambda$，邻点的 $b_\ell$ 可无界。对 $0\le t\le1$，以 $e^{tF}$ 倾斜六份标准高斯后的方差满足
$$
                     \operatorname{Var}_t F\ge c_1 |v_i|^2 .
$$
证明如下。$F$ 是一致 Lipschitz 函数，因为 $\nabla^2 g$ 一致有界。故扣掉 $F(0)$ 后，倾斜概率在固定的乘积单位球上对均匀概率有一致正下界。对该球上的平方积分，将中心项投至常数及逐份 $Z_\ell$ 函数之和的正交补。这些单份函数的中心化空间彼此正交，其和闭。邻点项全消。若 $v_i\ne0$，把中心项除以 $|v_i|$，在 $v_i\to0$ 时按方向 $u$ 连续延为 $\partial_u g$。所有所得函数依 $b,|v_i|,u$ 在紧参数集上连续。它们的投影都非零。否则对两份不同高斯变量的混合二阶导数为零，迫 $f_{v_i}$ 或 $\partial_u g$ 在一个开球上仿射，故由实解析性在全空间仿射。扣掉 $g$ 的二次项只改仿射部分。但对 $\log\Phi_N$，相应差分或方向导数有界，且沿 $\pm u$ 两条射线极限互异，因为实场趋向无穷时单点趋向场方向。矛盾。紧性给投影范数的一致正下界。

条件对数矩母函数的二阶导数即上述方差之和。取 $0,1$ 的中点，得到条件下的
$\mathbb E e^{L_v/2}\le e^{-c\sum_i|v_i|^2}(\mathbb E e^{L_v})^{1/2}$。去条件用 Jensen 即得 (1)。采用整星是为允许交错号位移。只对一条边的高斯考察线性项，两端贡献可能相消。

## 两端的共同近似

取[四图](posterior.md)普通柱，两种图可以有任意两端正连续权。截面和柱长分别为 $S\asymp L^2$ 和 $n\asymp L$，截面为方形。$H,K'$ 代表任意耦合下两图的终末场。只取离所有公共柱边界至少两格的点集 $D_0$，记 $d=K'-H$ 在此集合的限制。若逐点 $|d_i|\le a$，对任意与这两份场一同抽取的近似 $w$ 有
$$
  \boxed{\quad
       \mathbb E|d|^2
           \le C\{S+I(w;H)+I(w;K')+\mathbb E|w-d|^2\}.
         \quad}                                                     \tag{2}
$$
场在互信息中只需保留 $D_0$。常数还可依赖长宽比。先逐点把 $w_i$ 投到半径 $a$ 的球上，两个互信息和平方误差均不增。

普通柱内这些场的律相对足够大偶环面同一块的律密度至多 $e^{CS}$。事实上只须比较 $D_0$ 同一格邻域中的自旋律，两边给定外界后，共同的内部作用相消，跨界只有 $O(S)$ 条边，再混合即得。给定这些自旋后，两边产生所需场的高斯通道完全相同。故按 (1) 对 $w$ 的独立边缘用熵变分，
$$
 \begin{aligned}
   \tfrac12\mathbb E L_w(H)+c\mathbb E|w|^2&\le CS+I(w;H),\\
   \tfrac12\mathbb E L_{-w}(K')+c\mathbb E|w|^2&\le CS+I(w;K').
 \end{aligned}
$$
两式相加，若 $w=d$，两份对数项逐样本相消。一般令 $r=w-d$，用 $\nabla^2g$ 有界得
$$
       |L_w(H)+L_{-w}(K')|\le C |d|\,|r|+C |r|^2 .
$$
Young 不等式即得 (2)。

特别令 $\Sigma=\mathbb E dd^{\mathsf T}$，则存在固定 $M<\infty$ 使
$$
      \operatorname{Tr}\Sigma
          \le C\left(S+\sum_{\lambda_j(\Sigma)\le M}
                                  \lambda_j(\Sigma)\right).        \tag{3}
$$
确实将 $d$ 投到大于 $M$ 的特征空间，在该空间加独立标准高斯得到 $w$。两个互信息各至多 $\frac12\sum_{\lambda_j>M}\log(1+\lambda_j)$，误差为小特征值的和加大特征值的个数。取 $M$ 足够大吸收大特征值的贡献。这里 (3) 控制的是总迹中必须落在有界特征值上的部分，不是特征值的逐个上界。

## 最优输运上的一致位移界

对 [Brenier 配对](complex.md#变量替换的正则性) $x,y=T(x)$，写 $\delta=x-y$。两份读数密度记为 $e^{-V_a}$，于是 $\nabla V_a(x)=x-m_a(x)$，每边 $|m_{a,e}|\le2\sqrt\beta$，因为 $m_a$ 是信号的后验均值。任取单位向量 $v$ 和有界非降光滑函数 $f$，$f'$ 有界，均值按配对取。分部给
$$
 \begin{split}
 \mathbb E [v\cdot(\nabla V_0(x)-\nabla V_1(y))] f(v\cdot\delta)
  &\le \mathbb E f'(v\cdot\delta)\,
                  v^{\mathsf T}(2I-U-U^{-1})v\le0.                \tag{4}
 \end{split}
$$
在 $x$ 变量，$v\cdot T$ 沿 $v$ 方向非降，故 $f(v\cdot(x-T(x)))$ 沿该方向的奇异导数非正，通常导数为 $f'$ 乘 $v^{\mathsf T}(I-U)v$。对 $y$ 变量用反向映射和负号相同。可逐线按一维有界变差分部，先用紧支截断，再令截断半径趋无穷。通常导数中的 $U,U^{-1}$ 由凸函数通常二阶导数给出，和[中点坐标](complex.md#变量替换的正则性)的导数商相同。也可在中点两映射导数可逆的集合上分解为可数个双 Lipschitz 限制，再按链式法则取近似微分。沿线导数与此导数的对应分量几乎处处相同。

令 $v$ 仅在一条边上非零，取 $f$ 在 $4\sqrt\beta$ 以内为零，以上为正。由 (4) 左侧得 $v\cdot\delta\le4\sqrt\beta$。用可数稠密方向可得
$$
                   |\delta_e|\le4\sqrt\beta,\qquad
                   |d_i|\le24\beta .                              \tag{5}
$$
故 (2)、(3) 均可用于该配对。另在 (4) 对各坐标用在所需区间等于恒等的截断，求和得
$$
     \mathbb E|\delta|^2 +\mathbb E\operatorname{Tr}(U+U^{-1}-2I)
                           \le C(S+\mathbb E|d|^2).                \tag{6}
$$
因为右侧只来自后验均值差乘读数差。移回单点后，在 $D_0$ 上是 $(\nabla\log\Phi_N(H_i)-\nabla\log\Phi_N(K'_i))\cdot(H_i-K'_i)$，由有界 Hessian 控制。边界附近 $O(S)$ 个点则直接用 (5) 和自旋长为一。

## 若有中心异常

这一节不要求 $N$ 为偶数。取 $q\ge c L\log L$ 的[长短柱](posterior.md#保留对数交比所需的投影距离)。对每个内部层把其左方各边取 $F_e=x_e$，右方各边取 $F_e=y_e$，该层内各边任选一侧，$G$ 取互补。每层只要在左右端层之间即可。按[交比变换 (3)](complex.md#变量替换的正则性)，只换一部分坐标的两份雅可比乘积仍不小于原值。这也可直接用 [Cayley 式](../oneaxis/cayley.md#不同转角)取 $R_e=\pm I$，不需要复结构。于是 $q$ 至多为该层各点的对数配分差之和的期望。两份场的和保持，对着中点 Taylor，用 $\nabla^2\log\Phi_N$ 有界得
$$
           q\le C\sum_{e\text{ 接该层}}\mathbb E|\delta_e|^2 .
$$
对层求和，用 (6)、(3)，可知
$$
            \sum_{\lambda_j(\Sigma)\le M}\lambda_j(\Sigma)
                             \ge c' L^2\log L .                    \tag{7}
$$
特别，读数最优输运的内场差若靠 $O(L^2)$ 个实数、每个只需固定精度就能以总均方误差 $O(L^2)$ 还原，且这些编码的总熵为 $O(L^2)$，则与 (2) 矛盾。尚未给出这种编码，(7) 也未限制所有小特征值的总量。
