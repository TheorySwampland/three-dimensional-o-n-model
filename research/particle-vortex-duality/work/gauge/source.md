# 闭 Villain 曲率给出的连续磁通流

**研究推导，待复核。** 取 Goldstein–Guevara [固定证明版本](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/README.md)中的格点模型。本页对每个满足下述极限顺序的聚点成立，质量与非零性另见[共同反项](family.md)。使用 Lean 源码给出的已证陈述，后续推论为数学证明稿。

## 参数和测试

坐标按 $(0,1,2)$ 正定向，时间为 **2**。固定 $\kappa>0$、$\delta_0>0$、$\ell\in\mathbb R$，写

$$
\epsilon=\delta_0 5^{-N},\qquad
e=\exp(-\ell)/\sqrt{\delta_0},\qquad
e_f=e\sqrt\epsilon,\qquad
\lambda_f=\kappa e^2\epsilon,\qquad
\rho_f^2=\epsilon/e^2 .
$$

依[耦合换算](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKappa.lean#L85-L143)，$e$ 在源所用长度单位下固定，$\kappa=\lambda/e^2$。在这一参数化中经典矢量质量为 $1$，经典标量质量平方为 $8\kappa$。两者没有给出物理谱隙的数值。深 Higgs 结论的窗口要另加小 $\delta_0$、大 $\ell$。

在边长 $n$ 的三维周期格上，取一个复标量的幺正规范，变量为模长 $\rho_x\ge0$、键变量 $B_b\in(-\pi/e_f,\pi/e_f]$ 和满足 $dm=0$ 的整数二形式 $m$。正向键每条一次，面取 $\mu<\nu$。曲率及权重为

$$
\begin{aligned}
\mathfrak f_p &=(dB)_p+\frac{2\pi}{e_f}m_p,\\
w&=\prod_x\rho_x\exp\left(-\lambda_f(\rho_x^2-\rho_f^2)^2-\tfrac12\delta m(N,n)\rho_x^2\right)\\
&\quad{}\times\prod_{b=(x,y)}\exp\left(-\tfrac12|\exp(i e_f B_b)\rho_y-\rho_x|^2\right)
\prod_p\exp(-\mathfrak f_p^2/2).
\end{aligned}
$$

见[积分域](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/BoxIntegral.lean)、[权重](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/Weight.lean)、[键项](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/Hop.lean)及[模长项](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/SiteWeight.lean)。$\delta m$ 允许依赖环面边长。$dm=0$ 排除局部单极事件，保留周期磁通。单位电荷联络为 $a_b=e_f B_b$，面通量为 $e_f\mathfrak f_p$。在闭整数二链上求和，$dB$ 部分逐边相消，故除以 $2\pi$ 后为整数。

令 $f_{\mu\nu}=-f_{\nu\mu}$ 为实光滑紧支测试，[源配对](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/Phi.lean)为

$$
\Phi_{N,n}(f)=\epsilon^{3/2}\sum_{p=(x,\mu\nu)}f_{\mu\nu}(y_p)\mathfrak f_p,\qquad
y_p=\epsilon\left(x+\frac{e_\mu+e_\nu}{2}\right).
$$

$x$ 取[居中代表](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/Centre.lean)，$\mu<\nu$ 只求和一次。取向量测试 $h$，写 $(*h)_{12}=h_0,\ (*h)_{02}=-h_1,\ (*h)_{01}=h_2$，$c_e=e/(2\pi)$。则

$$
\boxed{\quad
J_{N,n}(h)=\Phi_{N,n}(c_e *h)
=\epsilon\sum_{p=(x,\mu\nu)}(*h)_{\mu\nu}(y_p)\frac{e_f\mathfrak f_p}{2\pi}.
\quad} \tag{1}
$$

若 $F$ 表示 $\Phi$ 插入的规范动能归一化场强，则连续字典为 $J=c_e *F$。若 $F_a=eF$ 表示单位电荷联络的场强，则 $J=*F_a/(2\pi)$。式 (1) 中每条穿面的对偶边权为 $\epsilon$，可直接对比格距为 $a_{\rm XY}$ 的整数流 $a_{\rm XY}\sum_b h_b I_b$。二者不要求取相同格距。

时间反射 $R=\operatorname{diag}(1,1,-1)$ 在[二形式测试](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/Theta.lean)上诱导 $h\mapsto\vartheta h=-Rh(R\,\cdot)$。时间分量反射偶，空间分量反射奇。反线性反射在字符上取 $\Theta\exp(iJ(h))=\exp(-iJ(\vartheta h))$。因此与实角旋转流的极向量反射比较时，需跟踪源变分的虚单位。实磁通与整数流在同一个特征函数约定下比较，实角流的两次插入在分离处多一个负号。

## 极限和全阶界

固定正偶数 $j$，每层 $N$ 先沿 $n\to\infty$、$j5^N\mid n$ 的一列环面，使 $\langle\exp(i\Phi_{N,n}(f))\rangle$ 对所有测试有共同极限 $Z_N(f)$。随后沿严格递增的 $N$ 子列取共同点态极限 $Z(f)$。允许缺少有限多个初层。量词见[层极限](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKappa.lean#L27-L48)与[点态极限](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/IsLimit.lean)。这一节仅假定相应收敛，暂不要求材料中的时间连续性。记

$$
\mathcal Z(h)=Z(c_e*h).
$$

**命题 1。** $\mathcal Z$ 给出中心实随机分布 $J$，其配对线性连续地延拓为 $L^2(\mathbb R^3;\mathbb R^3)\to L^r(\mathbb P)$，对任意有限 $r\ge1$ 均成立。设 $P_T$ 为到散度零向量的 $L^2$ 正交投影，有

$$
\begin{aligned}
\mathcal Z(h+\nabla\xi)&=\mathcal Z(h),\\
\mathbb E\exp(tJ(h))&\le\exp\big(t^2 c_e^2\|P_T h\|_2^2/2\big),\\
\mathbb E J(h)^2&\le c_e^2\|P_T h\|_2^2,\qquad
|\mathcal Z(h)-\mathcal Z(g)|\le c_e\|P_T(h-g)\|_2.
\end{aligned} \tag{2}
$$

这里 $\xi$ 为任意实光滑紧支函数，$t\in\mathbb R$。任意有限个固定测试的矩沿上述两个极限逐次收敛，生成函数关于有限个源参数整解析。所有奇阶矩为零。

**证明。** 由[环面期望的归一化](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRtwo.lean#L9-L34)、[线性指数的可积性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/NewLean/Interface_Moments_v3_p435b_ag.lean#L82-L113)及[高斯支配](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/NewLean/Interface_GaussDom_v3_p435b_ag.lean#L1007-L1011)的[准确陈述](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/NewLean/HiggsGap_Reduction_v1_ag.lean#L325-L337)，任意实面系数 $u$ 满足

$$
\mathbb E\exp\left(t\sum_p u_p\mathfrak f_p\right)
\le \exp\left(\frac{t^2}2\sum_p u_p^2\right). \tag{3}
$$

每层环面均为偶边长。取 $u_p=c_e\epsilon^{3/2}(*h)_{\mu\nu}(y_p)$，先让紧支集完全放入居中盒，随后 $\sum_p u_p^2\to c_e^2\|h\|_2^2$。同一论证适用于任意有限个源之实线性组合。有限维特征函数由二阶矩界在原点等度连续，逐次点态极限就是相应概率律的特征函数。式 (3) 在任意固定 $t$ 的两倍仍有界，故逐次弱极限保留指数矩与全部多项式矩的收敛，且复参数紧集上由相同的可积界控制。变换 $(B,m)\mapsto(-B,-m)$ 在忽略区间端点零测集后保持权重，给出奇阶消失。

由二阶矩界及 $|e^{ix}-e^{iy}|\le|x-y|$ 得不带 $P_T$ 的 (2)。特征泛函正定且在 Schwartz 拓扑下连续，故由 Bochner–Minlos 得实缓增随机分布。这里先按 $L^2$ 稠密性延拓特征泛函，再限制到 Schwartz 空间。高斯尾积分给出

$$
\|J(h)\|_{L^r(\mathbb P)}\le C\sqrt r\,c_e\|h\|_2 .
$$

于是同一随机分布的配对可以按 $L^r(\mathbb P)$ 极限延拓到每个 $L^2$ 测试。这里只要求配对作为随机变量连续，样本无需属于 $L^2$。

## 分部求和与极限守恒

立方体中心记 $z_x=\epsilon(x+\tfrac12(1,1,1))$。对面 $p=(x,\mu\nu)$，取剩余轴 $i$，$\sigma_i=(1,-1,1)_i$。此面位于 $z_{x-e_i}$ 与 $z_x$ 中点。用[曲率的闭性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtDer.lean#L193-L205)得到逐样本恒等式

$$
\sum_p \sigma_i\,
\frac{\xi(z_x)-\xi(z_{x-e_i})}{\epsilon}\,\mathfrak f_p
=-\epsilon^{-1}\sum_x\xi(z_x)(d\mathfrak f)(x)=0. \tag{4}
$$

对固定 $\xi$ 取环面充分大，周期切口不接触支撑邻域。中点差商与 $\partial_i\xi(y_p)$ 相差 $O_\xi(\epsilon^2)$，仅 $O_\xi(\epsilon^{-3})$ 个面有贡献。乘上 $c_e\epsilon^{3/2}$ 后误差系数的 $\ell^2$ 范数至多 $C_\xi c_e\epsilon^2$。用 (3) 或直接用[可替换同配对系数的差源界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtCont.lean#L34-L59)即得

$$
\|J_{N,n}(\nabla\xi)\|_r\le C_\xi\sqrt r\,c_e\epsilon^2 .
$$

故 $J(\nabla\xi)=0$。取可数稠密测试即得几乎处处的分布恒等式 $\operatorname{div}J=0$。闭包 $\overline{\nabla C_c^\infty}^{L^2}$ 的正交补正是分布散度零的场，故 $J(h)=J(P_T h)$ 于 $L^r(\mathbb P)$，补齐 (2)。这也证明了每个流槽和任意其余流槽重叠时的散度恒等式。证明没有引入带磁荷算符，不能从 (4) 推出带源 Ward 接触系数。

## 对称性与可选子列

**命题 2。** 固定模型参数与上面的极限次序。每层可取共同热力学极限。在任一层族的任一严格递增层序列内可再取共同子列。每个点态聚点有全平移、带符号坐标置换的轴向量协变、时间连续性和坐标平面反射正性。这里不主张任意角度的旋转。

**证明。** 每层存在性直接取 [`R2.free_part`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRtwo.lean#L198-L208)。取可数 $L^2$ 稠密的光滑紧支测试族，逐层极限特征函数在其上有收敛子列。对任一固定光滑紧支测试与族内任一固定逼近，(3) 对差源的上界在 $N\to\infty$ 后就是 $c_e$ 倍 $L^2$ 距离，故该子列对所有测试收敛。此处无需假定由格点采样给出的泛函在固定 $N$ 对普通 $L^2$ 距离连续。

固定格点平移与带符号置换在有限环面上保持权重。反向键变换 $B$ 的符号，反向面变换 $m$ 的符号，方向改变时用变换后面自身的起点，面心因此按真实位置变换。忽略零测端点，闭性和积分域均保留，紧支集放入大盒后没有居中切口误差。故每层保留格平移及立方群，后者在流上为 $h(x)\mapsto\det(U)Uh(U^{-1}x)$。任意平移取最近格平移，差测试有公共紧支和 $O(\epsilon)$ 一致误差，用 (3) 送入连续极限。[时间连续性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/TimeContinuous.lean)从 (2) 及 $L^2$ 平移连续性立即得到。因此每个点态聚点满足 [`IsContinuumLimit`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/IsContinuumLimit.lean) 附加的两个条件。

对有限个正时间紧支测试的字符线性组合 $A$，每层取充分大的可容许环面，使测试均在正时间半环面内。[有限环面反射正性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/NewLean/HiggsGap_Reduction_v1_ag.lean#L4578-L4587)取 $u=0$，给出 $\langle\Theta A\, A\rangle\ge0$。此处测试对的第二分量取零，面心对齐，有限个特征函数逐次取极限即可。再由平移与立方群得任一坐标面。有限差商按 (3) 在任意固定 $L^r$ 中收敛，因此也适用于流多项式。

## 与旧版的适用范围

旧版 [`GGOS.osterwalder_schrader`](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/OS/Statement.lean#L19-L39)假定每层已有[固定系数下的周期聚点](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/IsLimitPoint.lean#L25-L42)，有曲率与有界密度函数的[测试对](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/Phi.lean#L26-L35)。取密度测试为零、[旧系数](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Infra/Coeffs.lean#L19-L36) $(\gamma,\lambda_0,\rho_{0,0},\kappa_{\rm hop},\delta m_B)=(e_f,\lambda_f,\rho_f,1,\delta m)$，在单个有限环面上配对和权重一致。旧 $\kappa_{\rm hop}$ 是跳跃系数。其[时间平移](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/GGOS/Frozen/Defs/TauA.lean#L20-L23)也用索引 2。

新版反项可随边长改变，且层极限只跟踪曲率字符。不能仅凭系数同名就将新层族视作旧版要求的固定系数联合态。上面各证明直接用新版有限环面陈述，未借用旧版[扩张声明](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/README.md#hypotheses-and-open-points)中的未证部分。两份工程都未在所引主定理中识别临界点。对标准连续作用量的识别另见[新版作者的范围说明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/README.md#what-is-not-claimed)。
