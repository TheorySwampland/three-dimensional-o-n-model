# 一格错缝上的两个二点函数

**研究推导，待复核。** 三维临界零场最近邻自由 XY，取 W。用[整层平移动量](section.md)的两种标架 $\nu,w$ 及其读数 $X$。以下每张图都是局部原生、全部等耦合的有限商格。不加磁场、角扭转或任何插入权。最终只比较同一图上两个方向的自旋二点。

## 结论

取 $R\to\infty$ 沿二幂，整数 $n$ 满足 $0<c\le n/R\le C<\infty$，例如 $n=R$。对整数 $k$ 用三根周期
$$
              n\nu+k w,\qquad Rw,\qquad R e_3 .
$$
记配分为 $Z_k$，每点取概率 Haar。$\mathcal G$ 表 $k=1$ 时的点积二点 $\mathbb E_1[s_0\cdot s_z]$，写
$$
 \begin{array}{c|c|c|c}
    \text{型}&\text{第一周期 }(k=1)& \text{第二周期}&
                                      D_R\\ \hline
    F & n e_1+e_2 & R e_2 &
             \mathcal G(e_1+e_2)-\mathcal G(e_1-e_2)\\
    D & (n+1)e_1+(n-1)e_2 & R(e_1-e_2) &
             \mathcal G(e_1)-\mathcal G(e_2)
 \end{array}
$$
则
$$
 \boxed{\qquad
       \frac{Z_0-Z_2}{Z_1}\asymp R^{-2},\qquad
       \frac{2 R^2 Z_1 D_R}{Z_0-Z_2}\longrightarrow L_X .
       \qquad}                                                       \tag{1}
$$
若 $L_X=0$，则 $|D_R|\le C R^{-4-\eta}$，某个 $\eta>0$。因此每一型的严格正号分别等价于
$$
                       \limsup_R R^4 D_R>0 .                         \tag{2}
$$
只问符号时不需要计算配分。$L_X<0$ 则这两个二点的大小顺序在所有充分大的图上反转。与[给定磁源的切面式](plane.md)相比，(2) 不保留磁源或求任何耦合导数。

## 非零横向动量

用[整层公式](section.md)的首值归一转移 $P$，取正单位真空 $\Omega$。两种几何都有常数 $M$，使每个充分大的 $R$ 存在共同本征向量 $a$ 满足
$$
           R E_a\le M,\qquad p_a\ne 0 .                              \tag{3}
$$
为证此，取小的固定 $\epsilon>0$，$l=\lfloor\epsilon R\rfloor$，$S$ 为整层原点一色自旋乘子。则
$$
  \begin{aligned}
     \langle S\Omega,P^l(1-U^l)S\Omega\rangle&\ge c_1 z_l^{-2},\\
     \langle S\Omega,P^{\lfloor l/2\rfloor} S\Omega\rangle
                                                  &\le C_1 z_l^{-2},
                       \qquad z_l=z(1/l).
  \end{aligned}                                                      \tag{4}
$$
在全格，首行乘 $z_l^2$ 的极限为
$|\nu|^{-2\Delta}-|\nu+w|^{-2\Delta}>0$，由磁二点即得。柱真空与全格在三组点积二点上的差均至多 $C(l/R)^\alpha z_l^{-2}$，与[单位荷方柱 (2)](charged.md#单位荷的能量)相同。确实以全格均值中心化后，在固定大倍数 $l$ 的壁有 $C z_l^{-2}$ 的一阶预测，由[两磁盒分离](../xy-cft/stress/fixed.md#用一阶预测控制全分离核)。再用[一般单态传递 (2)](../xy-cft/temperature/template.md#结论)至 $\rho R$ 的内壁，作[局部续接](../xy-cft/screen/period.md)即可。$\rho>0$ 固定充分小。两种柱都有这些嵌入盒。两种律内部旋转不变，一色二点等于点积二点的一半。取 $\epsilon$ 充分小得 (4)。

在第一行中，$R E_a>M$ 的总贡献绝对值至多是第二行乘 $2e^{-\epsilon M/3}$，$p_a=0$ 的项为零。取大 $M$ 即得 (3)。由[频率上界 (2)](section.md#几何与结论)，该态还满足 $2\pi\le R |p_a|\le C_M$。

## 从整层矩阵到迹

以 $\lambda$ 表未归一转移首值，$x_a=\langle\bar X\rangle_{aa}$。有
$$
       \lambda^{-n} Z_k=\operatorname{Tr}(P^n U^k)
                         =\sum_a e^{-n E_a}\cos(kp_a),\qquad
       \lambda^{-n} Z_k \mathbb E_k X
                         =\sum_a e^{-n E_a} i\sin(kp_a)\,x_a .       \tag{5}
$$
第一式的迹在原始格点上粘合的是末层横点 $y$ 与初层横点 $y-kw$，对应第一周期 $n\nu+k w$。第二式中先用平移把 $X$ 改为 $\bar X$，放在周期中间，首尾空步使零谱部分无贡献。带有 $e^{ikp_a}$ 的迹式逐项成立。沿横向 $w$ 的反射在柱上将 $U$ 变成 $U^{-1}$，$X$ 变号。对 $\bar X$ 中的半步平移，反射只改一个横向平移，在迹中无影响。因而无插入取偶部，有插入取奇部，得 (5)。由两型定义和平移不变，$\mathbb E_1 X=D_R$。

按[热回返 (3)](section.md#两个开放端)，$\sum e^{-n E_a/2}\le C$。在[整层估计 (2)](section.md#几何与结论)中取指数常数小于 $c/8$。于是
$$
       \sum_a e^{-n E_a}\big(1+R^2 p_a^2+ R^4 |p_a x_a|\big)
                                     \le C ,
$$
且在 $R E_a>M'$ 的尾上有 $C e^{-c M'/4}$ 界。由 (3) 及 $\sin p_a\sim p_a$ 于固定带，
$$
       \sum_a e^{-n E_a} R^2\sin^2 p_a\asymp1,\qquad
       \lambda^{-n} Z_1=\operatorname{Tr}P^n+O(R^{-2})\asymp1 .
$$
这给 (1) 第一项，因为 $1-\cos(2p)=2\sin^2 p$。固定带内 $iR^3 x_a=L_X R p_a+o(1)$ 一致成立，按 (5) 先截带再撤上盖，得到
$$
     R^4\lambda^{-n} Z_1 D_R
                   =L_X\sum_a e^{-n E_a}R^2\sin^2 p_a+o(1).
$$
这证明 (1)。若 $L_X=0$，由 $m_{\rho R}(\bar X)\le C R^{-3-\eta}$ 以及[两端比较 (3)–(4)](section.md#两个开放端)，$R^3|x_a|$ 的全能量上盖中都有额外因子 $R^{-\eta}$，故得到所列加强。

## 同一对整步长度

只取 $n=R$，两图还可以写成一张循环群与一个周期方向的直积。置 $L=R$，以 $y$ 表循环群坐标，第三轴不动，则

| 型 | 循环群长度 | $e_1$ 对应步长 | $e_2$ 对应步长 |
| --- | --- | --- | --- |
| $F$ | $L^2$ | $1$ | $-L$ |
| $D$ | $2L^2$ | $L-1$ | $-(L+1)$ |

确实每行的两根平面周期都映到零，映射满射，前者显然，后者用 $L$ 偶而 $L-1,L+1$ 互素。群阶等于平面周期行列式的绝对值，故为同构。耦合只取表中两种步长以及第三轴单步。在两行各自的图上，(2) 中的差恰为
$$
                \mathcal G(L-1,0)-\mathcal G(L+1,0).                \tag{6}
$$
第一行的水平键为 $1,L$，第二行的水平键为 $L-1,L+1$。这两个生成集并不包含按循环距离排列的全部短边，依次向外的通常径向单调性没有给出 (6) 的差或阶数。两行均还须在相应等耦合图上证明 (2)。
