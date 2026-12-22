# 零场重插误差有一个非零的可见分量

**研究推导，待复核。** 取[振幅平移](shift.md)的 $N\ge3$、零场、W、可积纪录和牛顿核。两块的维数写成 $d,e$，$\lambda=d/N$，$c=1-\lambda$，$T=P_A-\lambda I$。$X\in A,\ Y\in B$ 是两根实轴，带 $\sqrt2$。本页允许 $e=1$，使用[另一块重插](../insert/conditional.md#只留一块条件角变量)中的记号
$$
 \begin{aligned}
 H_X&=X(f)D_{XY}(v)-\alpha Y(vp_f),\qquad
                   p_f=G*f,\\
 H_B&=\mathbb E[H_X\mid (P_B s_i)_i],\qquad E_R(f,v)=\mathbb E H_B^2 .
 \end{aligned}
$$
这里 $D_{XY}$ 的格点因子是 $X_iY_i$，下标对应对称矩阵的两个非对角元一。$f,v$ 均为非负非零光滑紧支窗。

## 一枚振幅窗已经排除条件均方相消

取任意非负非零光滑紧支 $g,w$。记 $p_g=G*g$，$D_R(w)$ 为 $T$ 的张量窗。则
$$
  \boxed{\qquad
    \lim_R\mathbb E[H_B\,Y(g)D_R(w)]
       =c\alpha^2\langle p_g v,G(p_f w)\rangle>0 .
       \qquad}                                                       \tag{1}
$$
确实 $D_R$ 只用 $B$ 的坐标即可读到，因为 $|P_A s_i|^2=1-|P_Bs_i|^2$。故左端可换成 $H_X$。按[磁链](../polar/all.md#恢复全部含磁腿的词)，从 $X(f)$ 到 $Y(g)$ 经过 $D_{XY}$，另一枚张量 $D_R$ 可在其前或其后。放在后面的项与 $\alpha Y(vp_f)$ 项相消，放在前面的留下 (1)。两张量自配的项因两根磁色不同而没有贡献。

因此在这批假设下，$\liminf_R E_R(f,v)>0$。下界可取 (1) 右端的平方除以 $Y(g)D_R(w)$ 二阶矩的格距极限。该极限存在且有限，由相同磁链和固定高矩界即可。因而[重插的均方充分条件](../insert/conditional.md#只留一块条件角变量)与这里的假设不能并存。在 $d=2$ 时，[条件平面四腿差](../insert/excess.md#磁链只消掉交叉项)即使乘上另一块的条件二点，求和以后仍必须有严格正的下极限。这一障碍针对条件二阶范数，未否定只同有势的单枚终端作配对时可能相消。

## 只读另一块就得到的独立场

以下在联合概率极限中工作，原磁场仍记 $X,Y$，其余坐标按轴标号。写
$$
       Q_A=\frac12\sum_{j\in A}{:X_j^2:},\qquad
       Q_B=\frac12\sum_{j\in B}{:X_j^2:},\qquad
       \Lambda=D_T+\alpha\lambda Q_B
                  =\alpha c Q_A+E_T .
$$
$E_T$ 是[独立剩余张量](../frequency/residual.md#等式)。由此 $\Lambda$ 和全部 $B$ 块磁窗独立。$\Lambda$ 可以从 $D_T$ 和后者恢复。所需的 $Q_B$ 用格距极限后连续点分裂取得，允许用有限个 $B$ 块磁窗的多项式在各固定有限阶范数逼近。

用随机分布
$$
           U_f(\phi)=\mathbb E[X(\phi)X(f)\mid\Lambda]
$$
定义一份由 $\Lambda$ 可测的条件响应。它有局部有限正测度版本，且对只在紧区取点的有界可测读数 $F$，
$$
       \mathbb E\int F(x,\Lambda)U_f(dx)
                =\int p_f(x)\,\mathbb E F(x,\Lambda_0+cL_{xf})\,dx ,
                                                                    \tag{2}
$$
其中 $\Lambda_0$ 与 $\Lambda$ 同律，独立于[从 $x$ 到 $f$ 的参考占用](shift.md#两种正测度)。为证 (2)，对光滑紧支实 $w$ 及足够小的实 $z$，按高斯二次型积分得
$$
    \mathbb E[X(\phi)X(f)e^{z\Lambda(w)}]
         =\mathbb E e^{z\Lambda(w)}
                  \langle\phi,(I-\alpha c z G w)^{-1}G f\rangle .
$$
多窗同理。右端按参考时间的矩展开即是 (2)。由小指数矩唯一性，对每个 $\phi\ge0$，条件均值几乎处处非负。取可数稠密测试并用正性，以各紧集上的大窗控制一致范数，即得正测度及 (2)。它的均值为 $p_f(x)\,dx$。

特别地，$U_f$ 几乎处处奇异于体积。用[振幅厚点](point.md#三种取点)的 $V_{n,x}$，只须在其中将 $D$ 换成 $\Lambda$。由其协方差仍由常数倍 $G^2$ 控制，体积典型点上的 $\Lambda(V_{m^2,x})/m^2$ 趋于零，而 $U_f$ 典型点上的极限为 $\alpha c$。同一覆盖还给出小于三的维数上界，因为 Wick 平方也满足[多尺度指数界 (4)](point.md#振幅场在对数多个尺度上的指数界)，用算子范数和 Hilbert–Schmidt 范数两界及高斯二次型公式即可。

## 整个可见投影

沿任一再取的联合聚点，令 $H_B^*$ 表格点 $H_B$ 的极限。对实紧支测度 $\nu$ 写
$\|\nu\|_G^2=\iint G(x-y)\nu(dx)\nu(dy)$，只在全变差的能量有限时使用。则
$$
 \boxed{\begin{aligned}
    \mathbb E[H_B^*\mid\Lambda,(X_j)_{j\in B}]
                  &=\alpha\,Y\big(v(U_f-p_f\,dx)\big),\\
    \liminf_R E_R(f,v)&\ge
       \alpha^2\,\mathbb E\|v(U_f-p_f\,dx)\|_G^2>0 .
 \end{aligned}}                                                     \tag{3}
$$
右边的磁窗依赖 $\Lambda$，与 $Y$ 独立。它也有下列只用 $G$ 的有限上界
$$
          \mathbb E\|v(U_f-p_f\,dx)\|_G^2
                 \le G(f,f)(v,v)_{G^2}+(vp_f,vp_f)_G .              \tag{4}
$$

先说明读数的意义。对任一平滑 $\phi$，条件 Jensen 和磁 Wick 给
$$
    \mathbb E\big|(U_f-p_f\,dx)(\phi)\big|^2
               \le G(f,f)G(\phi,\phi)+\langle p_f,\phi\rangle^2 .
$$
对 $G$ 作两端正的光滑卷积，所得正定核可用牛顿核的正 Fourier 密度积分。逐个测试上式即得 (4) 的平滑形式。对 $U_f$ 本身也有同样的界，末项系数换成二。用正性和 Fatou 得 $vU_f$ 的平均能量有限。卷积核由常数倍 $G$ 控制，支配收敛即可撤去平滑，得到 (4)。因此 $Y(vU_f)$ 可以先把测度作光滑卷积再按二阶均方取限。

在格点上乘以任何由 $D_R$ 和 $B$ 磁窗生成的有界连续柱函数时，$H_B$ 均可换回 $H_X$。由固定高矩和联合弱收敛，极限中也一样。于是投影到 (3) 所用资料时，只须以
$$
               X(f)(\alpha (X Y)(v)+E_{XY}(v))-\alpha Y(vp_f)
$$
作输入，其中 $(X Y)(v)$ 指不同色乘积场的光滑点分裂极限。剩余张量项的条件投影为零，因可只将高斯 $X$ 反号，保留全部剩余张量及其余磁色不变。点分裂项中，先将 $X,Y$ 分别平滑。给定 $\Lambda$ 后 $A$ 块磁窗仍独立于 $B$ 磁窗，故将 $X(f)X$ 换成相同平滑的 $U_f$。让平滑半径趋零，由 $G^2$ 局部可积及上段能量控制得到 (3) 第一式。具体地，先只放开 $X$ 的平滑，此时 $Y$ 的固定平滑给连续窗；再放开 $Y$ 的平滑，原输入和条件投影都在二阶均方收敛。乘 $X(f)$ 可用高斯固定高矩或直接缩并。取投影范数得下界，严格性也可由 (1) 直接看出。

最后，不同 $A$ 轴的 $H_{X_j}$ 互相正交于极限，给定 $B$ 的投影都一样。前者只需[两种角度的交叉项](../insert/excess.md#磁链只消掉交叉项)的磁链计算，对任意两个不同轴均成立。因此还有
$$
             \limsup_R E_R(f,v)\le\frac1d
             \left[\tfrac12 G(f,f)(v,v)_K+\alpha^2(vp_f,vp_f)_G\right].
$$
确实可先把输入在 $d$ 根轴上取平均，再用投影收缩。单轴的二阶矩由磁对与纯张量对相乘，加上磁链的两种次序再减去一次磁投影平方得到。
