# 常量矢量背景下的小场消元

**研究推导，待复核。** 本页与[累积行列式有限部](trace.md)配合，用于[实测二次系数的位移](shift.md)。以下 $M5^N$ 为细环面边长，$V=(M5^N)^3$，$L_j=5^j,\ b_j=\epsilon L_j,\ d=b_N$，$\epsilon$ 为细格距。$j$ 从细格开始计步，源码高度为 $N-j$。$\kappa$ 固定，$d$ 充分小。以下的 $t$ 是计算经典导数的实参数，只在真空附近使用，不改变真实配分的磁通扇区。

## 两条背景曲线

令 $F_c=(c,c,0)$ 为常量实标量、零键角的细构形，$F_t^{\rm v}$ 取
$$
\psi=\psi'=\epsilon Q(t),\qquad A=\epsilon t e_1,\qquad
Q(t)^2=1-\frac{1-\cos(\epsilon t)}{2\kappa\epsilon^2},\qquad Q(0)=1 .
$$
记 $c_*^{\rm v}=Q''(0)=-1/(4\kappa)$。这里 $A$ 是单位电荷连接角，$e_1$ 为第 $1$ 方向的单位向量。两条曲线在各高度都是给定自身数据的临界构形。末层 $j$ 的实标量数据和键数据，以该层单位缩放，即乘 $L_j$ 后分别为
$$
\begin{array}{c|cc}
 &\text{标量}&\text{键}\\ \hline
F_c & L_j c\left[1+\dfrac{4\kappa L_j^2}{\mathrm{pin}(j)}
                           (c^2-\epsilon^2)\right] &0\\[2mm]
F_t^{\rm v}& b_j Q(t) A_j(t)& b_j t e_1
\end{array}
\quad
A_j(t)=\frac{\sin(b_j t/2)}{L_j\sin(\epsilon t/2)}.
\tag{1}
$$
$j=0$ 的标量修正取零，$A_j(0)=1$。第一行见[一步压力的常量数据](../diagonal/window.md#统一的一步输入)。第二行直接看[细临界方程](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L126-L151)。$\operatorname{lap}_A\psi+4\kappa(|\psi|^2-\epsilon^2)\psi=0$，标量针残差为零。对常量键角，逐层路径和减块均值恰为细点相对块中心的有向坐标乘键角，故其相位平均为 $A_j(t)$。键电流为空间常量。[`GKer`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L97-L117) 的均值提升将常键送到同一常键，因平坦场已经是最小值，差为块均值零的平坦场，Landau 条件消去剩余梯度。更具体地，零均值平坦差的细调和量为零，故为梯度，势的块均值为常数，减去该常数后代入 `IsLan.gauge` 得势的 Laplace 平方和为零。提升伴随把常电流送到常电流，因为提升的均值恰为原表。各步 `C` 的均值为零且对称，故 `DD` 消去该电流。由[小数据唯一性](restriction.md#无去除区的递推逐步相同)，局部小场求解器给的正是这些构形。

## 在固定高度的比较

记 $H_j(F)$ 为[一步 Hessian](../diagonal/window.md#结论)在背景 $F$ 的值，只含经典能量及当步核。用
$$
B_j^{\rm cl}(F)=\frac1{2V}\log\det H_j(F),\qquad
P_j(F)=\frac1V\sum_z W_j(z,F)
$$
表示按细格体积计的量，$W_j$ 是[`WW` 相互作用](../diagonal/counterterm.md#由局部相互作用限制二次系数)。下式先在固定 $N$ 取热力学极限，若相互作用随边长改变，则理解为误差的上极限。对 $X_j=B_j^{\rm cl}$ 或 $P_j$，
$$
\boxed{\quad
\limsup_{M\to\infty}
\bigg|\left.\partial_t^2 X_j(F_t^{\rm v})\right|_0
       -2\epsilon^2 c_*^{\rm v}[c^2]X_j(F_c)\bigg|
\le C\,\epsilon^3 b_j .
\quad} \tag{2}
$$
常数与 $N,j$ 无关。这里 $B_j^{\rm cl}$ 取 $j\ge1$。

**全纯界。** 在第 $j$ 步后的格上给定常量标量数据 $\zeta=\zeta'=\sigma/L_j$，常量键数据 $a e_1/L_j$，读其临界解 $F(\sigma,a)$。在一个固定小复双盘内，$L_j^3 X_j(F(\sigma,a))$ 有与 $j,N$ 无关的全纯界。对 $P_j$，这是[`Loc` 及小数据全纯性](cartesian.md#笛卡尔标签的局域界)，从第 $j$ 步读出时直接使用对应高度的 `famD` 和 `hol_D`。对 $B_j^{\rm cl}$，可逐项沿用[一步 Hessian 的输入](../diagonal/window.md#统一的一步输入)：那里用背景的条件是临界方程、数据小域与全纯性。这里由[`famD`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperShfProof.lean#L69-L90)用数据上界 $|\sigma|+|a|$ 取得对应的统一小场界，再由[`MinHol`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L23-L31)给全纯性。一步涨落标签二阶导数由[任意小场临界族的系数界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepOneProof.lean#L1381-L1451)给一致指数行和，常量数据的两个变量不改变这些界。故 $H_j(\sigma,a)-H_j(0,0)$ 的算子范数至多 $C(|\sigma|+|a|)$。零背景的[统一谱上下界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L38-L50)使小盘中的对数行列式在剔除零点常数后至多固定常数乘标签数，标签数至多 $C V/L_j^3$。这给所需界。这里不对联合常量 $c,A$ 的任意细构形套用临界假设，独立变动的是**该层数据**。

**两个对称及纯角二阶项。** 上述函数分别关于 $\sigma$ 与 $a$ 偶。对 $P_j$ 用常值规范相位 $\pi$ 和电荷共轭。对一步 Hessian，把实标量涨落反号或作复共轭并反向键角，变换在标签上为正交，故结论相同。$P_j$ 在 $\sigma=0$ 的 $a^2$ 系数在热力学极限为零。理由是该处对任意小实梯度的规范不变，加上[逐站归零差的指数局域性](cartesian.md#笛卡尔标签的局域界)。将两键的 Hessian 作平移平均，以当层为单位，所得卷积核有一致有限的一阶位置绝对矩。非零轴频率 $2\pi/(M5^{N-j})$ 上，同向元为零，因为这是梯度方向。移到零频率时误差随边长趋于零。

对 $B_j^{\rm cl}$ 同一消失可直接用下面的行列式组合。把阶数到 $j$ 为止的 Hessian 合成后，在零标量、常键角 $\alpha e_1$ 处，标量与键解耦。键部分无角依赖。标量部分是协变 Laplace 加常量势与协变块针投影。乘逐点相位 $e^{i\alpha x_1}$ 后，作用与无角时相同，差别只在绕环的边界相位。确实块平均中各细点相位是 $\alpha(x_1-\text{块中心})$，块中心的常相位在投影中抵消。等价地分解为粗胞 Bloch 矩阵，频率改为 $\xi+L_j\alpha e_1$。固定 $N,j$ 时正谱下界保证对数行列式的两次导数连续，热力学极限为周期积分，移频不变。对到 $j-1$ 为止的组合也作此论证，取差得到单步的消失。不需要在热力学极限前假设常键为周期纯规范。

**Taylor 比较。** 因此剔除常数后只需保留 $L_j^3 X_j$ 的 $\sigma^2$ 项，余下项从总次数四起。式 (1) 中 $A_j(t)=1+O(b_j^2 t^2)$，标量曲线在 $c=0$ 的线性系数为 $L_j(1+O(b_j^2))$。代入两条曲线，$t$ 的二阶导及乘 $2\epsilon^2 c_*^{\rm v}$ 的 $c^2$ 系数之差至多 $C b_j^4/L_j^3=C\epsilon^3 b_j$。这证明 (2)。

## 完整 Hessian 与逐步行列式

取任意 $k\le N$，$l=L_k,\ b=b_k$，保留第 $k$ 步后的粗数据。记 $H_{\rm u}(t)$ 为[幺正规范细格能量](classical.md#消去粗标签)在 $F_t^{\rm v}$ 上对实模长与实键的 Hessian，记 $H_{\rm c}(t)$ 为对应粗数据在粗幺正规范下的经典能量 Hessian。后者是把恒定键源加到粗标签上，在驻点取的 Hessian。令
$$
\begin{aligned}
D_{\rm u}(t)&=\frac1{2V}\log\det H_{\rm u}(t)-\log Q(t),\\
D_{\rm c}(t)&=\frac{l^3}{2V}\log\det H_{\rm c}(t)-\log[Q(t) A_k(t)] .
\end{aligned}
$$
则
$$
\boxed{\qquad
D_{\rm u}(t)=l^{-3}D_{\rm c}(t)+
                   \sum_{j=1}^k B_j^{\rm cl}(F_t^{\rm v})+\text{常量}.
\qquad} \tag{3}
$$
常量不依赖 $t$。此处 $t$ 足够靠近零，有限环面上的邻域即可。

下面说明与[树规范合并证明](../diagonal/tree.md#合并高斯消元)相比需处理的背景与 Jacobian。引入到第 $k$ 层为止的所有复标量数据，包括末层，在每一步加入高斯针项。给键加恒定线性源使 $F_t^{\rm v}$ 驻定，强度由对常量键求导确定。粗键平均保持总均值，故源也可写成任一粗度上的键总和乘常数。在实小邻域作规范变换只加周期梯度，源不变。沿该驻点，各级标量取前一级的协变块均值，每个核的残差均为零。故标量及键的所有方向均驻定，加入线性源不改变 Hessian。

* 先将规范固定在最细层，积分掉所有中间标量和末层标量。每次协变针项在外层标量上为固定系数的平移高斯，逐层 Schur 消元只剩 $H_{\rm u}(t)$ 和与 $t$ 无关的行列式因子。细格标量取极坐标给每细站模长 $Q(t)$ 乘与 $t$ 无关的常数。
* 另一种截面在每级五倍块把该级树键置零，剩余末层相位用末层标量实正固定。细格键到自由键与粗键、树梯度的换元为固定线性变换。标量随之作逐站相位旋转，作为包含键的三角换元，绝对 Jacobian 为一。最后的极坐标给每末层站模长 $Q(t) A_k(t)$ 乘常数。更明确地，把细规范函数分为各级块内均值零部分和末层块常数。前者到树键的线性映射由[逐块提升 (3)](../diagonal/tree.md#在各级块树上置零)可逆，后者到末层相位的导数是常数。故两种截面在除掉相同的规范体积后恰有上述相对密度。所有变换只在驻点附近，非线性换元的 Hessian 附加项乘总一阶导数而消失。

在第二种截面细到粗消去站涨落和树上为零的自由键，各步给 $H_j(F_t^{\rm v})$。确实给定该步外数据，内变量取临界构形，[`mE` 的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L46-L55)与[驻点能量等式](hessian.md#所用驻定性)将前面所有层的驻点值换成给本步使用的能量。对给定外部数据的驻点值求两次导数即为 Schur 补。在本步纤维内，外部规范变换只对标量增量作固定相位旋转，键增量的树分量为零，故核所用的树相位不随自由键增量改变。这与[一步标签及 `actS`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L108-L129)相符。任一步的线性源只读其外部粗键，不进内块 Hessian。最后剩 $H_{\rm c}(t)$。两种顺序所得 Gaussian 行列式乘上述截面密度相同，得 (3)。同一合并在**固定**末层标量为零时只用于内块的乘积，此时不做末层极坐标，也不需要末层模长非零。
