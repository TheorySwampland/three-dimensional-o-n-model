# 一次项的两个无压强共形判据

**研究推导，待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的[非零全格距弱极限 W](../normalization.md)。$B,C$ 是[正半径算子笔](../modular/pencil.md)的一次项与常数项。下列两个条件分别足以推出全阶磁矩共形。

* $B$ 在 Hilbert 范数有界，即存在 $K<\infty$ 使 $|B[w]|\le K\|w\|^2$ 对全部 $w\in\mathcal D$ 成立。
* $B,C$ 有强交换的自伴实现，形式及共同域按[谱解](gamma.md)中的约定。

两条都无需额外的压强、单盒恢复或正场检验。这里没有从 W 证明任一附加条件。第二条允许实轴上的任意连续谱，故加强[只用实边卷积的谱隙判据](gap.md)。

## 同一个楔自同构群

先只假设[算子核心条件 (1)](sum.md#附加的算子条件)，上述两条均足够。记 $b=B/2$ 为该处的自伴实现。沿用[单点漂移](dilation.md)的 $G_t,V_s(t),S_t^0=e^{itA_0}$ 及 $R=\widehat R$。由[正半径的强极限 (3)](sum.md#正半径上的强极限)和[单点的极限 (2)](dilation.md#结论)，在**整个**磁空间有
$$
    G_{-t}V_s(t)\longrightarrow Z_t=e^{-itA}\quad\text{强收敛},\qquad
    A=
       \begin{cases}
          0 & \text{真空},\\
          A_0 & p>0,\ R=0,\\
          b & p>0,\ R>0 .
       \end{cases}                                                  \tag{1}
$$
每行的其余变量均作恒等延伸。$Z_t$ 与 $p,k,R$、$G_r$ 以及整个光面测度强交换。事实上正半径上 $b$ 与形状强交换，且只作用在重数空间，零半径上测度就是 $p\delta_Y$。

对 $t\ge0$，极限前的酉共轭将磁楔 $\mathcal M$ 送进自身，故 $Z_t$ 亦然。因它保持真空且与楔模群交换，其像等于 $\mathcal M$。这里给出直接证明。$Z_t$ 也与楔模共轭 $J_W$ 交换。对正半径，$J_W$ 在 $p,Y,x$ 上逐点用 $j$，由[反实性](../modular/shape.md#实结构的一个充分条件)有 $jbj=-b$。即便只假设算子核心条件，该式也由 $j\mathcal D=\mathcal D$ 及 $B(jv,jw)=-\overline{B(v,w)}$ 在核心两槽测试、再用自伴性得到。对零半径则用 $jS_t^0=S_t^0j$。故
$$
        Z_t\mathcal M'Z_t^*
           =J_W Z_t\mathcal M Z_t^*J_W\subset\mathcal M'.
$$
取对易代数给反向包含。取逆即得所有实 $t$ 的自同构。

## 复制与有界性

全空间中的 $\operatorname{spec}A$ 是实轴的闭加法子群。对任意两枚单位向量 $X\Omega,Y\Omega$，其中 $X,Y\in\mathcal M$，令 $Y_d=T_y(d)YT_y(-d)$。因 $Z_t$ 保持真空、横向平移及楔代数，由[横向分离的两个楔算子 (3)](spectator.md#横向分离的两个楔算子)，
$$
   \lim_{d\to\infty}\langle XY_d\Omega,Z_t XY_d\Omega\rangle
        =\langle X\Omega,Z_t X\Omega\rangle\,
                         \langle Y\Omega,Z_t Y\Omega\rangle .        \tag{2}
$$
这次允许非中心化算子。故两份谱律的卷积也支于 $\operatorname{spec}A$，由弱收敛及谱闭性即可。利用楔循环性，可将任意两份单位向量按范数逼近，谱律在全变差中收敛，故结论仍成立。取任意两个谱点周围越来越窄的谱带内的单位向量，得到和仍是谱点。真空给零，$J_W A J_W=-A$ 给反号。

若 $B$ 有界，由[多粒子中的谱和 (5)](sum.md#同一群的两种读法)得 $A_0=0$。于是 $A$ 有界，故其谱只能是 $\{0\}$。此时 $B=0$。又 $S_t^0=1$，由 $S_t^*\mathsf M S_t=e^{-t}\mathsf M$，每个零半径标签在正质量上的谱律均为伸缩不变的有限测度，只能为零。因此一次向量没有零半径漏失。将 $B=0$ 代入[高频不等式 (4)](approximation.md#保留两项平方)，得内部整锥图差 $\gamma=0$，即全阶磁共形。

## 强交换与零端

现在假设 $B,C$ 强交换。对固定 $t$，$Z_t$ 在正半径上与每份 $A_\tau=\tau^2+2\tau b+C$ 及 $x$ 的乘子强交换，故在所有正半径紧留白段保持 $\operatorname{Dom}\mathsf M$ 及 $\|\mathsf M\cdot\|^2$。确实将测试除以 $e^x$，用[闭形式的紧支域](../modular/pencil.md#闭包和紧支撑)和 Fourier 表示即可，$Z_t^*$ 同样适用。由[远置楔算子引理](spectator.md#从内部对易到全局对易)，
$$
                   Z_t\mathsf M=\mathsf M Z_t
                   \qquad(t\in\mathbb R).                          \tag{3}
$$
这一步包含了零端边界，并未从正半径微分表达直接推出全局对易。

在 $\mathcal K_0$ 上 $Z_t=S^0_{-t}$。给定 $w\in\mathcal K_0$ 和任意有界 Borel $F$，由 (3) 与物理伸缩，
$$
        \langle w,F(\mathsf M)w\rangle
        =\langle S_{-t}w,F(\mathsf M)S_{-t}w\rangle
        =\langle w,F(e^t\mathsf M)w\rangle.
$$
因此 $\mathcal K_0\subset\ker\mathsf M$。这里没有先假设零半径约化质量。一次谱为 $m^{2\Delta-2}dm$，故其零半径投影为零。

## 回到一枚磁分量

在去掉 $p,k$ 后的重数空间 $\mathcal K$ 中仍用 $A$ 表 (1) 的后两行，$I$ 是[一次等距](../atlas/causal.md#三种半径)。因 $A$ 的谱投影与 $\mathsf M$ 和物理伸缩 $S_r$ 都强交换，
$$
            I^*\mathbf1_{E}(A)I=\lambda(E)1
                                      \qquad(E\text{ 为 Borel 集}) . \tag{4}
$$
确实与 $m$ 的强交换使一次压缩为标量质量表示中的乘法算子，与伸缩强交换使该乘子在 $\log m$ 上平移不变。$\lambda$ 是偶概率，因楔模共轭在一次上为实结构且将 $A$ 反号。

到一次对数半径的 Fourier 坐标，零半径漏失已经消失，(4) 等价于
$$
             \langle u(\tau),\mathbf1_E(b) u(\tau)\rangle
                            =\lambda(E) \quad\text{几乎处处}.
$$
先用有理端点半线，去掉一个零集后即有概率律相等。由[弱虚移的实边域](../atlas/pencil.md#实边值和图范数)，$u(\tau)\in\mathcal D$。强交换下 $b^2\le C$，故此律有有限一阶矩。它为偶，所以 $B[u(\tau)]=2\int r\,d\lambda(r)=0$ 几乎处处。再用[高频不等式 (4)](approximation.md#保留两项平方)，得 $\gamma=0$。这里甚至未用 Gamma 商显式解。

两种判据都只约束一次项及其与常数项的关系。当前[形状保持](../modular/shape.md)给 $B$ 与各形状乘子在形式域上的交换以及 $C$ 的二重交换子，尚未给 $B$ 与 $C$ 的强交换或 $B$ 的有界性。
