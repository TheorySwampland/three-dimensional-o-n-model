# 由真实观测的局域估计迫出磁对中的三阶自旋二

这里给出一个条件性判据。它把磁对中维数恰为三的自旋二投影非零，归结为**真实高斯观测下一个条件期望的局域估计**。无须应力已存在、Ward 定标、剪切扇区单纯性、双镜正锥、任意掩膜或错配报告。所需幂次固定。本文没有从三维临界 XY 证明该局域估计。

[Ising III 的分离读数](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Lower/Radial/Ward.lean)通过校准前的局部仿射源检测非零响应。[其格点裁剪估计](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Affine/Locality/Main.lean)在实际与替代噪声上同时工作，允许任意幂次。这里改用整体平移与速度族的交换子，避开替代噪声。多出的一次导数用空间张量结构消去。

## 磁场前提

设 $\Phi$ 是三维随机分布，具有 $O(N)$ 内对称及包括反射的空间共形律，为维数 $0<\Delta<3/2$ 的标量多重态。归一化为 $\langle\Phi^a(x)\Phi^b(y)\rangle=\delta^{ab}|x-y|^{-2\Delta}$。假设光滑紧支窗的所有磁矩存在，光滑测试收敛给出各阶矩收敛。以下对同一分量的两窗作外测。

所用径向假设具体如下，可作为验证更弱版本的接口。

* 球壳的径向 Hilbert 空间上，非负伸缩生成元在有界能段谱离散，有限重数。内球变量在该空间的投影为 $L^2$ 收缩，与旋转、反射及内对称等变。若 $A$ 是单位球内的局部平方可积读数，$A_{x,r}$ 是它在 $x+rB_1$ 中按磁场单位搬运的读数，$F$ 是支撑距 $x$ 一致为正的两个磁窗之积，则在这个正距离的一小部分以内
  $$
  \mathbb E[A_{x,r}F]=
  \sum_{d\le4}r^d\sum_{u\in\mathcal B_d}
     \langle P A,u\rangle\,M_{u,F}(x)+
  O\left(r^{4+\epsilon}\|A\|_2\right).
  \tag{1}
  $$
  $\mathcal B_d$ 是能量 $d$ 的正交归一基。误差对固定支撑及有界光滑测试族一致。径向 Markov 分离及紧自伴正时间半群给出这个尾界。先在固定外半径 $\rho$ 配对，传播时间为 $\log(\rho/r)$，高于四的谱与四有正距离，余项用 Cauchy–Schwarz 即可。作为 Ising 对照，见 [Semigroup](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/unique-cft-lean/output/UniqueCFT/Conformal/Radial/Semigroup.lean) 和 [Compact](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/unique-cft-lean/output/UniqueCFT/Conformal/Radial/Compact.lean)。
* 低能态按酉共形表示分解，初级态的 $\ell\ge1$ 时 $d\ge \ell+1$，平移后裔能量逐级增加一。$M_{u,F}$ 是该态与两窗的分离三点配对，平移后裔由对 $x$ 求导给出。对内对称不变读数，只有单态初级及其后裔贡献。两个同种标量的三点结构只允许交换偶的普通张量。确实，将一磁点移到无穷远，余下的轴向旋转和反射将无迹张量固定到沿轴方向的一条线，交换磁点给出 $(-1)^\ell$。因此奇自旋或伪张量初级及其后裔的配对为零。

这里没有对标量初级维数附加大于一的假设。即使有维数一的标量及其二阶后裔，也能处理。

## 真实观测及唯一附加估计

令 $\kappa$ 为单位球内紧支的径向光滑概率密度，$\kappa_{h,x}(y)=h^{-3}\kappa((y-x)/h)$。取独立的 $N$ 分量白噪声 $W$，有界区域 $D$ 上定义

$$
X(x)=h^\Delta\Phi(\kappa_{h,x}),\qquad
Y=X+h^{3/2} W,\qquad
V_v(x)=h^\Delta\Phi\left(-\operatorname{div}(v\kappa_{h,x})+
       \frac{\Delta}{3}\operatorname{div}(v)\kappa_{h,x}\right).
$$

$\Phi$ 逐分量作用。$v$ 是光滑速度。用下式定义真实信号 $X\mapsto X+tV_v$ 的得分及其关乎数据的梯度。

$$
\begin{aligned}
L_v&=h^{-3/2}\int_D V_v\cdot dW,\qquad
S_D^v=\mathbb E[L_v\mid Y_D],\\
Z_D^v(x)&=\mathbb E[V_v(x)\mid Y_D]+
         \operatorname{Cov}(X(x),L_v\mid Y_D).
\end{aligned}
\tag{2}
$$

这里的 $L_v$ 为标量，$Z_D^v(x)$ 为内空间向量。条件于信号，积分就是确定性白噪声积分。有限维高斯平移求导给 $Z_D^v=h^3\,\delta S_D^v/\delta Y$，只需下面用到的弱积分版本。若 $v$ 在整个 $D+B_h$ 为一个平移、转动、伸缩或其组合，共形律给 $S_D^v=0$ 及 $Z_D^v=0$。

**局域估计 (L)。** 在单位 $h=1$ 下，有 $C<\infty,\ \beta>4$，对 $R\ge2$、$x\in D$ 和光滑速度满足

$$
\|Z_D^v(x)-Z_{D\cap B_R(x)}^v(x)\|_2
\le C R^{-\beta}\sup_{D+B_1}|\nabla v|.
\tag{L}
$$

两项在同一个真实 $Y$ 上取值。只需 $D=B_{2R}(x)$ 及下列大立方体情形。令 $D$ 为边长 $L$ 的立方体，$v$ 支于离边界至少 $cL$ 的内域，$c>0$ 固定。对于距边界至少 $cL/2$ 的 $x$ 只需 $R<cL/8$，对其余中心只需 $R$ 是小于 $cL/8$ 的固定比例，此时裁剪项为零。速度只需用证明中固定光滑族及有限级 Taylor 剩余族。可把右边的速度范数增加 $\sum_{j=2}^6\|\nabla^j v\|_\infty$。不要求点态控制后验、对所有边界条件的比较、额外噪声替换或外部指定观测。若只对几乎所有 $x$ 控制 (L)，以下积分论证也成立。

(L) 约束的对象和磁对三阶投影很不同。[单壳屏蔽](screen.md)将其进一步归结到真实后验在一个固定形状的环带上的定性估计。

## 交换子的检测

取两个不交小球 $B,B'$，第一球以零为中心，另一球靠近 $e_1$。取非负光滑磁窗 $f,g$ 分别支在二球内。下面用三个速度 $v^{(k)}$，写作 $V_{kj}=v^{(k)}_j$，与 (2) 的信号速度 $V_v$ 区分。要求

$$
\operatorname{tr} V=0,\qquad
\sum_{k,j}\partial_k\partial_j V_{kj}=0,
\tag{3}
$$

且在 $B$ 的邻域取
$$
V_{kj}(x)=c_k x_j+\tfrac12(c_j x_k-\delta_{kj}c\cdot x),\qquad c=e_1.
\tag{4}
$$

在 $B'$ 的邻域取零。每一行在 $B$ 为伸缩加转动，按行取平移导数求和得 $\sum_k\partial_k v^{(k)}=2c$。光滑紧支延拓存在。取

$$
A(x)=\tfrac12 c |x|^2-\tfrac14 x(c\cdot x).
$$

这是无散二次向量场。由 $\nabla\times(x\times A)=-4A$，先截断 $-x\times A/4$ 再取旋度，得紧支无散延拓 $\widetilde A$。取 $V$ 的对称部分为 $\partial_k\widetilde A_j+\partial_j\widetilde A_k$，它在 $B$ 正好是 (4) 的对称部分。反对称部分直接截断。两项分别满足 (3)。

在支撑外留固定正余量后选大立方体 $D$。记 $\Psi_h(p)=h^{-\Delta}Y^1(p)$，$F_h=\Psi_h(f)\Psi_h(g)$。对 $X$ 作平移 $X(x)\mapsto X(x+t e_k)$，固定白噪声。平移不变性给出

$$
\begin{aligned}
I_h&=h^{-3}\sum_k\int_D
\mathbb E[ F_h\, Z_D^{v^{(k)}}(x)\cdot\partial_k X(x)]\,dx\\
&=\sum_k\mathbb E\left[S_D^{v^{(k)}}h^{-\Delta}
\big(X^1(\partial_k f)\Psi_h(g)+\Psi_h(f)X^1(\partial_k g)\big)\right].
\end{aligned}
\tag{5}
$$

为严格解释 (5)，把 $Y_D$ 投影到递增的有限维光滑测试空间，其并稠密且从一开始就含两个探针及各一阶导数。令 $\Pi_n$ 表示投影，$L_{v,n}$ 用 $\Pi_n V_v$ 代替 $V_v$。高斯混合密度为正且光滑，方向得分为 $\mathbb E[L_{v,n}\mid\Pi_n Y]$，其数据梯度乘 $h^3$ 为 $\Pi_n$ 作用于相应的 (2)。对紧支光滑数据测试先用平移不变性，再用截断放入得分乘探针，截断项由有限矩消失。固定 $h$ 时 $L_{v,n}\to L_v$ 在每个固定 $L^p$ 成立，条件期望鞅收敛，投影梯度在各有限 $L^p$ 的空间 $L^2(D)$ 值范数中收敛，故 (5) 成立。同样的有限投影论证证明刚性速度时 $Z=0$。

式 (5) 右侧可以把 $X$ 换成 $Y$，误差趋零。例对第一项，在 $f$ 处新增白噪声作分部积分，$f,g$ 支撑互离使探针间收缩为零。余项是

$$
h^{-\Delta}\int_D\partial_k f(x)
\mathbb E[(Z_D^{v^{(k)}})^1(x)\Psi_h(g)]\,dx .
$$

在该支撑取半径固定的刚性邻域，缩放到单位观测后 (L) 及裁剪项为零给 $O(h^{\beta-\Delta})$。$\Psi_h$ 的固定阶矩一致有界。

替换后即为精确得分响应。令 $f_h=\kappa_h*f,\ g_h=\kappa_h*g$，记 $G(x,y)=|x-y|^{-2\Delta}$，则响应的极限为

$$
\lim_{h\downarrow0}I_h=
\sum_k\int (\mathcal D_{v^{(k)}}G)(x,y)
(\partial_{x_k}+\partial_{y_k})(f(x)g(y))\,dx\,dy
=-2\int f(x)g(y)c\cdot\nabla_x G(x,y)\,dx\,dy\ne0 .
\tag{6}
$$

这里 $\mathcal D_v$ 在每一腿为 $v\cdot\nabla+(\Delta/3)\operatorname{div}v$，有限 $h$ 公式将 $f,g$ 换成 $f_h,g_h$。第二步用 $(\partial_x+\partial_y)G=0$ 及 (4)。小球选得足够小，末项有严格定号。

## 局部化和低谱消去

下面反证。假定与磁对有非零三点配对的内对称单态中没有维数三的自旋二初级场。

**缩放与裁剪。** 在 $x$ 附近采用 $y=x+h\zeta$ 的单位，速度为 $v(x+h\zeta)/h$，白噪声及 $X$ 变回单位观测，$Z$ 无额外幂次，$\partial_k X$ 带 $h^{-1}$。故 (5) 在空间积分前的公共幂次是 $h^{-4}$。选小常数 $\rho>0$，令 $R_*$ 是满足 $hR_*\le\rho$ 的最大二幂。把 $Z_D$ 裁至 $D\cap B_{hR_*}(x)$。在 $L^2$ 中误差 $O(h^\beta)$，乘回 $\partial X$ 及 $F_h$ 用 Hölder 即知对 $I_h$ 的总误差为 $O(h^{\beta-4})$。

$\rho$ 取足够小，裁剪后所有靠近 $D$ 边界或磁窗的项都因刚性为零。剩余中心处整个球落在 $D$ 内。积分可在整个空间写成球裁剪的表达式。局部变量涉及的白噪声与两个外窗独立，故可以先积掉局部白噪声，并把 $F_h$ 换成 $\Phi^1(f_h)\Phi^1(g_h)$。

**逐壳估计。** 在单位观测中用半径 $2,4,\ldots,R_*$ 的球，设 $\delta_R Z$ 表示半径 $R$ 与 $R/2$ 的差，首项直接用半径二的值。对球内单位速度 $w$ 减去其中心常数，不改变读数。写 $M=\sup_{B_{R+1}}|\nabla w|$。各阶矩给

$$
\|\delta_R Z^w(0)\|_p\le C_p R^{5/2}M,\qquad 2\le p<\infty.
$$

理由是局部信号导数各点的 $L^p$ 成本至多 $C_p R M$，积分域平方根再付 $O(R^{3/2})$，最后用 (2)。这里若磁场只对光滑测试连续，可用至多固定阶导数的上界替代 $M$。对球面自旋的磁矩极限，用逐颜色非负和正光滑窗控制绝对系数直接得到所需的上确界界。下文仅需要单项式速度与固定光滑速度在固定阶 Taylor 展开中的余项，因而也可用较高阶范数。

结合 (L) 和插值，对某个 $\beta_0>4$ 有

$$
\left\|
\mathbb E_W\big[\delta_R Z^w(0)\cdot\partial_k X(0)\big]
\right\|_2
\le C R^{-\beta_0} M.
\tag{7}
$$

确实先插值得 $L^{2+\eta}$，$\eta$ 取很小，再对单位尺度的 $\partial_k X$ 用足够大的固定矩。$R=2$ 时调大常数。读数只依赖 $B_{R+1}$ 中的磁场，且在内对称下不变。

**速度展开。** 将 $v_j^{(k)}(x+h\zeta)/h$ 展开至五次，常数项逐壳为零，余项的单位 Lipschitz 范数 $O((hR)^5)$。因此余项对 (5) 的总贡献由

$$
C h^{-4}\sum_{R\le R_*} R^{-\beta_0}(hR)^5=o(1)
$$

控制，和号均表示二幂半径。对 $n=1,\ldots,5$ 的单项式速度，(7) 给成本 $C R^{n-1-\beta_0}$，系数另乘 $h^{n-1} \partial^n V(x)/n!$。在 $V$ 为 (4) 或零的邻域，全部 $n\ge2$ 的系数为零，$n=1$ 的完整收缩因伸缩和转动不变性逐样本为零。故每一级的收缩都可在离磁窗固定正距离的区域计算。

把第 $n$ 级读数看作 $B_{2hR}(x)$ 内单位化的变量。逐壳应用 (1)，中心与外窗之间有统一空隙。展开所得每一项的空间系数带 $n+2$ 个指标，分别是 $n$ 个速度导数、速度分量 $j$ 及 $\partial_k X$ 的 $k$。球形裁剪、径向平滑和白噪声的对称性保证同一 $R,n$ 对所有中心的系数是同一 $O(3)$ 等变张量。单一乘积 $F_h$ 由各级共用。

**标量及其后裔。** 设一个标量初级 $O$ 的第 $p$ 级平移后裔作贡献。该能量空间中从对称 $p$ 阶导数到态的映射为等变映射，取核的正交补即可等变选取代表。相应的贡献除统一数值因子外是

$$
\int C^{k j\, i_1\ldots i_n\,b_1\ldots b_p}
  (\partial_{i_1}\cdots\partial_{i_n} V_{kj})(x)
  \partial_{b_1}\cdots\partial_{b_p} M_{O,F_h}(x)\,dx ,
\tag{8}
$$

其中 $C$ 是常系数 $O(3)$ 不变张量。在磁窗邻域，先收缩 $V$ 的导数后得到的系数为零，包括 $n=1$ 的情形。可把 $M$ 用光滑截断延拓到全空间，不改变积分。把 $p$ 个导数全部分部积分。所得线性微分算子从矩阵到标量，其符号为一个 $O(3)$ 协变的二阶张量多项式。固定非零频率 $\xi$，由其稳定子 $O(2)$，该符号必为 $a(\xi)I+b(\xi)\xi\xi^t$，在零频率处也只有迹可能留下。由 (3) 积分恰为零。此论证同时处理所有低标量，包括真空。对磁窗支撑的截断放在收缩之后，故没有多余的切边项。

**其余谱。** 对 $n=1$，空间系数为奇秩，中心反射为负。与两磁腿可配对的普通偶自旋初级必须再取至少一次平移后裔。奇自旋无三点配对。若反证假设成立，则所有有贡献的非标量初级维数严格大于三，于是 $n=1$ 的非标量能量严格大于四。对 $n\ge2$，可贡献的非标量能量严格大于三。由低能谱离散性，有限个级别可以共用某个 $\epsilon_0>0$，使剩余项连同 (1) 的尾部，都由
$$
C h^{-4}\sum_{R\le R_*} R^{-\beta_0}(hR)^{4+\epsilon_0}
$$
控制。具体地，取能量 $d$ 时要计入 $n-1$ 阶额外的 $hR$，故 $d+n-1>4$ 即够。令 $\epsilon_0<\beta_0-4$，这个和为 $O(h^{\epsilon_0})$。

这与 (6) 矛盾。因而在真实观测满足 (L) 时，必有与同分量磁对非平凡配对的维数三自旋二单态。

## 对改进磁对的含义

取 $Q_{ij}(n)=n_i n_j-\delta_{ij}/3$，$dn$ 为概率球面积测度，

$$
U(x,r,n)=\frac{(2r)^{2\Delta}}N\Phi(x+rn)\cdot\Phi(x-rn),\quad
U_0=\int U\,dn,\quad U_{ij}=\frac{15}2\int Q_{ij}(n)U\,dn .
$$

以下等式可用互离点的径向态配对解释，需要磁对径向读数及其空间、尺度导数在固定外壳存在。也可先以光滑中心窗和相对半径窗积分，并把导数移到测试上。令

$$
X_{ij}=(r\partial_r-1)U_{ij}-
\frac{r^2}{2}\left(\partial_i\partial_j-\frac{\delta_{ij}}3\nabla^2\right)U_0 .
$$

按同一三点归一化，若 $T_b$ 是正交归一的维数三自旋二初级基，磁三点系数为 $k_b$，则与 $T_b$ 的无穷远外态配对，$U_{ij}$ 的投影为 $(2r)^3 k_b$ 乘相应无迹偏振，$U_0$ 无此投影。故 $X_{ij}$ 的对应系数为 $16r^3 k_b$。对任意单位对称无迹实偏振 $A$，径向反射正性给出

$$
\langle X_A(0,r)\,\Theta X_A(0,r)\rangle
\ \ge\ 256\,r^6\sum_b |k_b|^2>0.
$$

这个下界只用三阶真初级的分量，无须先消去其他能级。精确极限和应力定标还要使用改进量消去标量后裔的独立计算。

## 尚缺的格点步骤

(L) 在本文尚为假设。它只涉及从真实报告缩域时固定一点的得分梯度。对于球面自旋，先平滑再加噪声会在后验中产生二次项，不能把该后验认作仅受外场扰动的最近邻原模型。原 Ising 的强屏蔽估计没有直接给出此处的 (L)。同样，在尚未得到共形磁极限、径向分离和低谱结构时，本判据不能用来证明它们。
