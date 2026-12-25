# 匹配自由环的低能量变量及可测磁窗

**研究推导，待复核。** 采用[齐次单环检验](../smoothing/average.md)的格点试验。其报告下的平均条件总变差若不趋零，则有正概率出现有界、常方差的慢函数。在下述扩散尺度上，慢函数与一类允许按实际数据选取、磁窗数随格数增长的读数有固定距离。这给出一项只在这类读数的正交补附近检验的谱条件。尚未排除该补空间上的低谱。

## 抽样和谱条件

用[双切后的有限自由环](../smoothing/report.md#固定几何) $Q_{4As}\setminus Q_{s/2}$，$A\ge128$ 固定。用 $s$ 为长度单位，记 $L=s/a$，$R=s/r$，先在固定物理中心、$s,R$ 下令原格距 $a\to0$，再令 $R\to\infty$。$R$ 是报告密度参数，$L$ 是原格步数。真格点端 $A_-,A_+$ 在单位坐标分别为 $Q_2\setminus Q_1$ 与 $Q_{2A}\setminus Q_A$ 的完整自旋。$Q$ 用最大范数。$Y$ 为 $Q_{3A/2}\setminus Q_{3/2}$ 内的 Poisson 报告，中心强度 $R^3$，宽度 $l$ 在 $[1/R,2/R]$ 均匀，使用[同一份场及 Laplace 型噪声](poisson.md#一种齐次试验)。位置和宽度包括在 $Y$ 中。

令
$$
   d=E\big\|P(A_-,A_+\mid Y)-P(A_-\mid Y)\otimes P(A_+\mid Y)\big\|_{\rm TV}.
$$
按真实律先抽 $(Y,A_+)=(y,b)$，再考虑
$$
     \nu=\tfrac12P(\sigma\mid y,b)+\tfrac12P(\sigma\mid y).
$$
在 $Q_9\setminus Q_3$ 内取 $m\asymp L$ 个连续切口，在 $Q_{10}\setminus Q_2$ 中计算[修正角能量](lattice-bath.md#所用能量与结论) $\mathcal E$，取 $K\asymp L/R$。$R$ 足够大时，跨切口的全部窗均在此区域。能量与方差只用 $\nu$ 在此区域的边缘。

若 $d\ge\epsilon>0$，则以至少 $\epsilon/2$ 的概率存在只读该区域的光滑 $0\le g\le1$，使
$$
                \operatorname{Var}_\nu g\ge\epsilon^2/16,\qquad
                L^2\mathcal E(g)\le C_{\beta,A} .                    \tag{1}
$$
事实上用 $P(A_-\mid y,b)$ 与 $P(A_-\mid y)$ 在内端的密度差正集指示为 $F$。它们在 $F$ 上的期望差 $h$ 满足 $E h=d$，且 $0\le h\le1$。固定 $y,b$ 后两个模型的标签只影响外端。给定外端后的内部条件律相同，故 $\operatorname{Var}_\nu E_\nu[F\mid A_+]\ge h^2/4$。外部点质量与连续后验的混合亦可用[精确消边 (4)](lattice-bath.md#所用能量与结论)，因观察到 $A_+=b$ 的标签在所选切口外，混合后左右分解的内核仍公用。对 $h\ge\epsilon/2$ 应用即得 (1)。

下文只对这套**匹配**抽样给出进一步限制。其关键是对任意只用 $Y$ 和模型自旋的非负读数 $W$，
$$
                 E_{Y,b}E_\nu W(Y,\sigma)=E W(Y,\sigma).              \tag{2}
$$
右端恰为实际匹配实验。给定 $b$ 不能直接用这个式子。

## 多个尺度上的恢复

令 $\Phi$ 为单位坐标的原格磁测度，磁单位与全格真态相同。在给定磁列上假设全格极限二点为 $\delta_{ij}|x-y|^{-2\Delta}$ 且无接触质量，$1/2<\Delta<1$。固定一个紧集 $D$ 在报告区内部，例如 $\overline Q_{10}\setminus Q_2$。对 $u\in D$、$R^{-1}\le t\le t_0$ 及任意固定 $f\in C_c^\infty(B_1)$，写
$$
 f_{u,t}(x)=t^{-3} f((x-u)/t),\qquad
 M_{u,t}=t^\Delta\Phi(f_{u,t}),\qquad
 \widehat M_{u,t}=\frac{t^\Delta}{R^3}\sum_{j}l_j^{-\Delta} f_{u,t}(x_j)Y_j .
$$
$t_0$ 小到使这些窗支落在报告区。令 $\gamma=3/2-\Delta$。对任意固定 $p\ge2$，
$$
        \limsup_{a\to0}\|M_{u,t}-\widehat M_{u,t}\|_p
                          \le C_{f,p}(Rt)^{-\gamma}.                 \tag{3}
$$
对给定 $R$，上极限可在参数紧集上取共同上界。常数不依赖物理尺度和位置。

为证 (3)，给定场先积分位置、宽度和噪声。均值与 $M_{u,t}$ 的差是将 $f_{u,t}$ 卷积平均报告窗后相减。由径向性，差的绝对值至多
$C_f t^{-3}(Rt)^{-2}\mathbf1_{B_{3t}(u)}$。原格自由环的二点由增边单调性受全格控制。对相应正包络用 Wick 和连续二点极限，得偏差的每个固定阶范数上极限至多 $C_{f,p}(Rt)^{-2}$。同理，每张报告的各阶范数有统一上极限，上述参数的统一性由固定尺度的紧窗族及二点测度弱收敛得到。

再看扣掉上述均值的随机和。只须考虑偶整数 $p$。条件于场，Poisson 积分的 $p$ 阶中心矩为对 $p$ 个标号所有无单点块分拆的求和，每块积分同一枚点相应次数的乘积。此式可由指数母函数在零点求导得到。每个点的系数至多 $C_f(Rt)^{\Delta-3}$，有效期望点数至多 $C(Rt)^3$。用 Hölder 在真实场上积不同块的报告，$k$ 块的费用至多
$$
              C_{f,p}(Rt)^{p(\Delta-3)+3k}
                         \le C_{f,p}(Rt)^{-p\gamma}.
$$
这证明 (3)，向量逐实分量处理。对任意固定阶的 $t\partial_u$ 和 $t\partial_t$ 微分，分别换成其它固定光滑窗即可。

## 在读到数据后选择函数

固定 $0<\delta<1$，$0<\eta<\delta\gamma$，在
$$
          u\in D,\qquad R^{-1+\delta}\le t\le t_0
$$
取整个连续参数族。对任意固定 $p<\infty$，
$$
    \limsup_{a\to0}\left\|\sup_{u,t}|M_{u,t}-\widehat M_{u,t}|\right\|_p
                             \le C_{p,f,\delta,\eta} R^{-\delta\gamma+\eta} .  \tag{4}
$$
确实令 $t\in[h,2h]$，位置按边长 $h$ 的小盒划分，至多 $C h^{-3}$ 个。将每个盒和宽度区间换到单位坐标，在四个坐标依次用一维微积分基本定理，单位盒上确界至多是各坐标至多微分一次的全部导数绝对值积分之和。可先把 $D$ 略微放大。由 (3) 得每盒上确界的 $p'$ 阶范数至多 $C_{p'}(Rh)^{-\gamma}$。全体盒与二进宽度求最大，取 $p'>\max(p,4/\eta)$，即得 (4)。同时取有限组窗和固定阶参数导数仍成立。

以 $M$ 表这一族的全部磁读数，$\widehat M$ 表相应估计。对 $\nu$ 下构形取均方，定义
$$
         B(y,b)=E_\nu\|M-\widehat M\|_\infty^2 .
$$
由 (2)、(4)，对任意固定 $k>0$，
$$
       \limsup_{a\to0}
       \Pr\{ B(Y,b)> R^{-2\delta\gamma+2\eta} \}
                                \le C_{k,f,\delta,\eta}R^{-k}.        \tag{5}
$$
这里先将 (4) 的 $\eta$ 换成 $\eta/2$，再取足够高的矩。在 (5) 的好事件上，**同时对所有**依赖实际 $(y,b)$ 的 Lipschitz 函数 $H$，以所列磁窗族的一致范数计算 Lipschitz 常数，有
$$
                  \operatorname{Var}_\nu H(M)\le
                  R^{-2\delta\gamma+2\eta}\operatorname{Lip}(H)^2 .   \tag{6}
$$
只要用 $H(\widehat M)$ 作常数即得。对只在磁窗取值集定义的实函数可先等常数延拓到全空间，用 $\inf_z(H(z)+\operatorname{Lip}(H)\|x-z\|_\infty)$ 即可。

## 谱下界的剩余部分

(1)、(6) 合用表明，若 $d\ge\epsilon$ 沿某列保留，则在至少 $\epsilon/3$ 的概率上，所构造的 $g$ 还满足
$$
      \inf_{\operatorname{Lip}(H)\le R^{\delta\gamma-2\eta}}
                       \|g-H(M)\|_{L^2(\nu)}\ge \epsilon/8             \tag{7}
$$
对充分大的 $R$ 成立，这里固定 $2\eta<\delta\gamma$。这允许 $H$ 依赖模型标签外的全部已给资料。条件 (7) 也可用任意正比例的正幂小 Lipschitz 余量。若只对常数检验，(7) 只说方差有下界，整族检验还同时排除了从任意多张局部磁窗稳定读出该变量的可能。

因此只需对满足 (7) 的 $[0,1]$ 值函数，在真实抽样下排除扩散尺度或更小的能量。也可只排除由精确切口预测所生的这一族 $g$。例如证明这些变量在任意给定二阶误差内可由 $M$ 作 $R^{o(1)}$ Lipschitz 逼近，即足够推出[单种匹配报告检验](../smoothing/average.md)。固定次数和支撑的磁多项式可先按其自然尺度截断，用 Wick 和 (2) 控制尾部。这里尚无对上述 $g$ 的逼近定理。仅有原格每个有限窗口的代数稠密性并不给出所需的统一 Lipschitz 代价。
