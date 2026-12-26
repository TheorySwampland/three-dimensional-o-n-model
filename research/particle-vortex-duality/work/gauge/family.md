# 同一反项下任意层族的隙和分离四点

**研究推导，待复核。** 本页在[磁通流的约定](source.md)下，组合 Goldstein–Guevara 固定证明版本的中间结论。所得共同量词比直接引用两个主声明更强。本页的组合与定量后果尚未另作 Lean 形式化。

## 两个原声明

* [`RK.mainThmK`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKappa.lean#L39-L55)在给定 $\kappa>0$ 的深 Higgs 窗口内，选出反项与一族层极限，对此族的每个连续聚点给反射正、隙、非平凡性、正四阶累积量及四个分离时间层的正截断四点。
* [`RK.mainThmK_sharp`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKappa.lean#L134-L137)所用的 [`R3.GoalSharp`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRthree.lean#L1182-L1190)允许选定反项后的任意一族层极限，给相对紧、全平移、隙、非平凡性等。该声明没有四点条款。

两个存在量词不保证选出同一反项。以下从反项选择前的统一界出发。模型与原稿[定理 1.1 和第 1.5 节](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/paper/mass_gap_abelian_higgs_3d.pdf#page=4)的关系以源码为准，不将论文中的反项数值与形式化工程中的反项数值等同。

## 共同结论

每个固定 $\kappa>0$ 有 $\bar\delta>0$。每个 $0<\delta_0\le\bar\delta$ 有正偶数 $j$、正数 $m,C$ 及 $\ell_{\min}$。对每个 $\ell\ge\ell_{\min}$，存在实反项函数 $\delta m(N,n)$ 与正数 $c_1,k$，满足

$$
|\delta m(N,n)|\le C e^{-2\ell}5^{-N}.
$$

按[层极限顺序](source.md#极限和全阶界)先让 $n\to\infty$，边长为 $j5^N$ 的倍数，再让 $N\to\infty$。任意一族允许的层极限沿任一严格递增层序列均有聚点。每个聚点同时满足以下结论。

1. 有[全阶次高斯界、分布守恒、全平移、立方群与坐标反射正性](source.md)。
2. 设 $A,B$ 为正时间流字符的有限线性组合，$\Theta$ 为反线性时间反射，$\tau_t$ 向未来平移。写 $A^\circ=A-\mathbb E A$，$\|A\|_{\rm OS}^2=\mathbb E[(\Theta A)A]$。有
   $$
   |\mathbb E[(\Theta A^\circ)\tau_t B^\circ]|
   \le e^{-(m/\delta_0)t}\|A^\circ\|_{\rm OS}\|B^\circ\|_{\rm OS},
   \qquad t\ge0. \tag{1}
   $$
   同式适用于正时间流多项式。
3. 写 $d=\delta_0$，$\tau(u)=(1-|u-1|)_+$，$\psi(x_0,x_1)=\tau(x_0/d)\tau(x_1/d)$。对同一个 $L^2$ 测试
   $$
   h_*(x)=d^{-3/2}\psi(x_0,x_1)\mathbf1_{[0,d)}(x_2)e_2
   $$
   有
   $$
   \boxed{\quad
   \operatorname{Var}J(h_*)\ge c_e^2 c_1,\qquad
   \operatorname{cum}_4 J(h_*)\ge c_e^4 k,\qquad c_e=e/(2\pi).
   \quad} \tag{2}
   $$
   可用同一光滑紧支测试逼近并保留两个下界的一半。由[时间切片](slice.md)可改为固定有限套光滑测试，保证每个聚点上至少一组四个严格有序的时间层有正截断四点，且均只读法向流。线性流态的最慢谱率也有共同的正下界与有限上界。

## 选择一次反项

使用 [`PaperLean.uniformNGv`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L310-L314)。三个输入依次是 [`kapX0V`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMainSep.lean#L21-L25)、[`Unc.litScalar`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperUnA.lean#L23)、[`LitG.litGauge`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperUncond.lean#L31-L35)。输出 [`UniformNGx`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGm.lean#L46-L53) 正按上述顺序选择参数，并在选定 $c_1,k>0$ 后，对每个 $N\ge1$ 给同一函数 $n\mapsto\delta m(N,n)$ 与门槛 $n_0(N)$，使三个结论成立。

* [`R2.GapAt`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRtwo.lean#L333-L340)对每个正时间有限曲率字符和给出第 (3) 式的指数率。
* [`FlucAt`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L147-L151)及 [`KapX0At`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGm.lean#L24-L30)对**所有**充分大可容许环面上的同一读数 $X_N=\sum_p w_N(p)\mathfrak f_p$ 给出 $\mathbb E X_N^2\ge c_1$ 及 $\mathbb E X_N^4-3(\mathbb E X_N^2)^2\ge k$。

逐层作此选择并设 $\delta m(0,n)=0$。其中 $m,j,C$ 可在选 $\ell$ 前固定，$c_1,k$ 可依赖 $\ell$。[证明中给出的数值](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L64-L123)还允许在固定 $\kappa,d$ 后取 $c_1=b_1(1+b_2\ell^4)^{-2}$、$k=b_3 e^{-2\ell}$，$b_i>0$ 不依赖 $\ell$。不从这里读出趋向临界的统一估计。

## 消掉依赖层数的聚类前因子

固定一层 $N\ge1$ 及该层任一允许的热力学极限。用 $\langle\cdot\rangle_N$ 表示该极限，$\tau_{s\epsilon}$ 为整数格步平移。每个在正时间紧支的测试在此层只读有限个面，且每个读到的面的起点时间坐标非负。因此有限字符和 $A$ 满足 [`CurvComb`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/NewLean/Assembly_A0_1208_v204w_ag.lean#L74-L83) 及 [`IsPosTime`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/NewLean/Phase2_v3_p435_ag.lean#L48-L52) 并且有界局部。反射与平移用[格点定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/NewLean/Phase0_Glue_ag.lean#L14-L27)，反向时间面有一个起点格步的修正，恰好保持反射面心。

写 $A_N^\circ=A-\langle A\rangle_N$，
$b_r=\langle(\Theta A_N^\circ)\tau_{2r\epsilon}A_N^\circ\rangle_N$，$r=0,1,\ldots$。每个固定 $r$ 只需有限个固定源的层极限。[环面反射正性传到本层](source.md#对称性与可选子列)给 $b_r=\|\tau_{r\epsilon}A_N^\circ\|_{{\rm OS},N}^2\ge0$。相邻两向量 $\tau_{(r-1)\epsilon}A_N^\circ,\tau_{(r+1)\epsilon}A_N^\circ$ 的反射内积恰为 $b_r$，故 $b_r^2\le b_{r-1} b_{r+1}$。

对每个固定正整数 $q$，在 `GapAt` 中写 $n=M5^N$，先让满足 $j\mid M$ 的 $M\to\infty$。因 $j$ 为偶数，有

$$
b_{qj5^N/2}\le K_{N,A}\exp[-m(qj-1)] . \tag{3}
$$

充分大环面的门槛可依赖 $q$，但 $K_{N,A}$ 不依赖 $q$。设 $s=qj5^N/2>r$。对数凸性给 $b_r\le b_0^{1-r/s}b_s^{r/s}$，零值情形由同一相邻不等式逐点传播。固定 $N,r$ 送 $q\to\infty$，得

$$
b_r\le b_0 \exp(-2mr/5^N).
$$

这一步在取连续极限前已消掉 $K_{N,A}$。两个不同的正时间字符和用 $\tau_{r\epsilon}$ 后的反射 Cauchy–Schwarz 得同样的中心化双线性估计。取 $2r\epsilon\to t$，用[差源界](source.md#极限和全阶界)将移动测试替回固定平移，得 (1)。由全阶矩界可用字符差商取流多项式。真空分量与中心化部分正交，因此 (1) 也推出 [`Gap`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/GGAP/Goal/Gap.lean) 的原式。

## 共同的实测试

记 $L=5^N$。由[权重 `wXP`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L130-L134)，充分大环面上仅 $(0,1)$ 面有贡献，且

$$
w_N(x,01)=L^{-3/2}\tau((x_0+1)/L)\tau((x_1+1)/L)\mathbf1_{0\le x_2<L}.
$$

原式使用从 $0$ 到 $n-1$ 的代表。取 $n>4L+2$ 时，所有非零权重都与这里的居中坐标相容。$h_*$ 的面心采样系数 $\epsilon^{3/2}(*h_*)_{01}(y_p)$ 将两个分子中的 $1$ 换为 $1/2$。由 $\tau$ 的 Lipschitz 性，差的 $\ell^2$ 范数为 $O(L^{-1})$。

固定光滑紧支向量 $h$，差系数的 $\ell^2$ 范数在两次极限后为 $\|h-h_*\|_2$，因为该分段连续函数的平方 Riemann 可积。由[高斯支配](source.md#极限和全阶界)，对 $r=2,4$，

$$
\limsup_{N\to\infty}\limsup_{n\to\infty}
\|c_e X_N-J_{N,n}(h)\|_r
\le C_r c_e\|h-h_*\|_2 .
$$

这里取各自允许的序列。甚至无需先假定 $X_N$ 的极限律存在。用 $|x^r-y^r|\le r|x-y|(|x|+|y|)^{r-1}$ 和 Hölder 将两个下界转给 $h$，再令 $h\to h_*$ 于 $L^2$，即得 (2)。$\|h_*\|_2^2=4/9$，故 $c_1\le4/9$。所有逼近误差对选定反项下的各族及其聚点一致。

若只需光滑源的存在性，亦可直接用 [`R6.LimQ`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRsix.lean#L85-L89) 的两个实例 [`limQ_kur`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRsix.lean#L159-L165) 与 [`limQ_sep`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRsix.lean#L2171-L2177)。该接口明确对任意层族量化，有限个缺失初层用 [`R2.free_part`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRtwo.lean#L198-L208) 补齐，聚点不变。前面的证明保留了可重复测试的具体形状与常数。
