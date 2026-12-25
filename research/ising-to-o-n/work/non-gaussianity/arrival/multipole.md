# 两个转角的每个固定荷数都需无界的正负响应

**研究推导，待复核。** [互离两区](../plateau/scorepair.md)的混合响应可以用复零方向连续求导。这里用未加补偿的真实线性窗作任意指定次幂。它在一份给定半径的圆周图中正是带号窗的同号荷读数。每一阶都要求在给定其余颜色后有无界的正部和负部，而且可各用两份互离的有界单轴测试检出。以下没有证明这些要求互相冲突。

## 结论

取三维最近邻单位球面、固定有限 $N\ge3$，周期磁化率端点 $\beta_*$、W 和[纯牛顿平台](../plateau/selector.md)的可积纪录。取两份实光滑紧支函数 $\theta,\psi$，均不恒为零，支撑有正距离。用[一阶磁导数](torque.md)的 $X,Y,Z$，均含 $\sqrt2$。写
$$
     z=(X+\mathrm i Z)/\sqrt2,\qquad w_{ij}=J_{ij}/2,\qquad
     A_\theta=\sum_{ij}w_{ij}(\theta_i-\theta_j)z_i Y_j ,
     \quad \theta_i=\theta(i/R).
$$
对 $\psi$ 一样。固定任意正整数 $k$，记
$$
            H_k=\mathbb E\left[A_\theta^k\overline{A_\psi}^k
                                        \ \middle|\ \mathcal Y\right].
$$
$\mathcal Y$ 可给出 $Y$ 这一根轴，也可再给出所有不属于 $X,Z$ 的其它轴。这两种情况下 $H_k$ 都是实数，由 $Z$ 的反射即得。后一种正是在实际半径的零场铁磁 XY 图上计算。一份实权取 $a_i=\sum_j w_{ij}(\theta_i-\theta_j)Y_j$，另一份取 $\psi$ 给出的权。

在 $\theta,\psi$ 各自支撑的一对互离开邻域内，仅用该邻域的 $Y$ 表，各选一个取值在 $[0,1]$ 内的实函数 $B,C$。则
$$
 \boxed{\qquad
      \mathbb E H_k\longrightarrow0,\quad
      \sup_{B,C}\mathbb E[H_k B C]\longrightarrow+\infty,\quad
      \inf_{B,C}\mathbb E[H_k B C]\longrightarrow-\infty .
              \qquad}                                             \tag{1}
$$
取极限均先热力学后格距，可用相应下极限或上极限。特别 $\mathbb E(H_k)_+$ 和 $\mathbb E(H_k)_-$ 都发散。对 $B,C$ 甚至只须考察事件的指示，由有界非负函数的层集展开即可。

## 零方向的转角分部

取 $\mathcal R_\theta$ 为 $(X,Y)$ 和 $(Z,Y)$ 两个区域转动的生成元以系数 $(1,\mathrm i)/\sqrt2$ 组合，前者把 $Y$ 送到 $\theta X$，后者送到 $\theta Z$。则
$$
   \mathcal R_\theta Y_i=\theta_i z_i,\qquad
   \mathcal R_\theta z_i=0,\qquad
   \mathcal R_\theta A_\theta=-D_\theta,\qquad
   D_\theta=\tfrac12\sum_{ij}w_{ij}(\theta_i-\theta_j)^2 z_i z_j .
$$
最后一式来自交换 $i,j$。$A_\theta$ 是该生成元作用在 Gibbs 指数上的结果。记
$$
        S_{\theta,k}=\left.\partial_t^k\right|_0
                         \exp(tA_\theta-t^2D_\theta/2).
$$
对任一光滑测试 $F$ 有
$\mathbb E[S_{\theta,k}F]=(-1)^k\mathbb E[\mathcal R_\theta^k F]$，
因为对 Gibbs 密度连续求导时 $\mathcal R_\theta D_\theta=0$。

每个固定 $p<\infty$，在热力学极限有
$$
                \|D_\theta\|_p+\|D_\psi\|_p\lesssim_p Rb_R=o(1).    \tag{2}
$$
例如对 $\operatorname{Im}D_\theta$ 作偶次展开，$X_i Z_j$ 的各项权至多 $C R^{-2}$，且只对近邻边使用。在非负实色矩中[移动单个标签](../twoplane/current.md#移动单个实标签)，把每个 $Z_j$ 移到 $i$。因此其范数由 $C_p R^{-2}\|\sum_{Q_{C R}}X_iZ_i\|_p$ 控制。由[二荷矩](../../large-charge/tensorhardy.md#结论)及可积纪录，即得 (2)，趋零由[红外单位](../summable/charge.md)。实部可转动固定角变成虚部。

给两份局部光滑测试 $B,C$，允许它们依赖格距。只要固定构造参数后它们分别在自身生成元下直到 $k$ 次导数的各固定阶矩有界，就有
$$
  \mathbb E[H_k B C]=
   \mathbb E[(\mathcal R_\theta^k B)
                 (\overline{\mathcal R}_\psi^k C)]+o_R(1).          \tag{3}
$$
确实把 $A_\theta^k$ 按生成函数展开为
$$
          \sum_{j=0}^{\lfloor k/2\rfloor}
              \frac{k!}{(k-2j)!2^j j!}D_\theta^j S_{\theta,k-2j}
$$
并在另一侧共轭展开。分部时每一侧都不动另一侧，且不动同侧的 $D$ 因子，故由 (2) 与 Hölder，只有两侧都取 $j=0$ 时有贡献。取 $B=C=1$ 得 (1) 首式，一份取常数也仍趋零。

## 同一个实测试的高次导数

在第一侧取 $j,v$ 使 $p=v\partial_j\theta$ 非负非零，支撑紧含于本侧开集。取[一阶预测 (4)](torque.md#一阶转角的预测)中只读 $Y$ 的
$$
           L_n=Y_{[v W_{R,n}^Y+(N-1)\partial_j v]} ,
$$
尺度从充分靠后的固定级开始取连续 $n$ 级，使全部读数位于本侧。对每个固定 $a\ge1$ 有
$$
    \limsup_R\left(\|L_n\|_a+
           \|\mathcal R_\theta L_n-z_{[p]}\|_a+
            \sum_{j'=2}^3\|\mathcal R_\theta^{j'}L_n\|_a\right)
                      \le C_a n^{-1/2}.                            \tag{4}
$$
一阶是所引式对两个实轴作线性组合，高矩由同页的 Wick 配对及联合矩收敛。再求导时，平方位置的第二次导数是 $\theta^2 z^2$ 所给的无迹插入，第一次导数是 $\theta Yz$ 的无迹插入，都用原有的实际系数。于是二次导数中出现的颜色只有 $z$ 乘 $Yz$ 和 $Y$ 乘 $z^2$，三次导数中只有 $z$ 乘 $z^2$。在极限中它们都没有一次收缩，因为 $z$ 对 $Y$ 和自身的双线性协方差均为零。给相应三次项用[异尺度内积 (2)](torque.md#三次项的异尺度内积)，乘上的光滑系数按该页 (4) 的论证处理，即得 (4)。更高导数恒为零。

另一侧取 $q,L'_n$，以共轭生成元代替。令
$$
      \phi_k(t)=\cos(t-k\pi/2),\qquad
      B_*=\phi_k(\epsilon\sqrt n L_n),\qquad
      C_*=\phi_k(\epsilon\sqrt n L'_n).
$$
固定 $\epsilon>0$，$n$ 充分大。对 $\mathcal R_\theta^k B_*$ 用链式法则，除以 $(\epsilon\sqrt n)^k$ 后首项为
$\cos(\epsilon\sqrt n L_n)(\mathcal R_\theta L_n)^k$，其余项由 (4) 在各固定阶范数的上极限中均为 $O_{k,\epsilon}(n^{-1})$。这是因为每项至少少一次外函数求导，也至少用一次二阶或三阶内导数。余弦离一的任意固定阶范数上极限至多 $C\epsilon$。故由 (3)、两侧的 (4) 和普通磁极限，
$$
    \limsup_R\left|
      \frac{\mathbb E[H_k B_* C_*]}{(\epsilon^2 n)^k}
                             -k!\,G(p,q)^k\right|
            \le C_k\epsilon+C_{k,\epsilon}n^{-1/2}.                 \tag{5}
$$
这里极限常数由两种相反复荷的 $k!$ 种 Wick 配对得到，严格为正。以 $B=(1+B_*)/2$、$C=(1\pm C_*)/2$ 使用 (3)，带常数的项在每个固定 $n,\epsilon$ 下均消失。先选充分小的 $\epsilon$，再取任意大的 $n$，即证 (1)。
