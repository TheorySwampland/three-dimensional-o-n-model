# 磁通二点的动量上界和轴向表示

**研究推导，待复核。** 设 $J$ 为三维平移不变、中心、实的守恒流，在坐标轴反射下按轴向量变换，满足反射正性。记 $Q$ 为其协方差的复半双线性延拓。假定

$$
0\le Q(h,h)\le b\|h\|_2^2 ,
$$

并且以任一坐标为时间，单流正时间测试态的时间平移谱支撑均在 $[M,\infty)$，$M>0$。只需线性流态上的隙。对[共同反项](family.md)，可取 $b=(e/(2\pi))^2$，$M=m/\delta_0$，也可取[单流谱底](slice.md#谱与质量) $M_J$，三个坐标由立方群等同。

## 二次界

记 $P_T(p)=I-pp^\mathsf T/|p|^2$，$p\ne0$。则

$$
\boxed{\quad
Q(h,h)\le \frac{2b}{M^2}\|\operatorname{curl}h\|_2^2 .
\quad} \tag{1}
$$

更精确地，取 Fourier 约定 $\widehat h(p)=\int e^{-ipx}h(x)\,d^3x$，有

$$
\begin{aligned}
Q(h,h)&=\int\widehat h(p)^*\Sigma(p)\widehat h(p)\frac{d^3p}{(2\pi)^3},\\
0\le \Sigma(p)&=P_T(p)\Sigma(p)P_T(p)\le b P_T(p),\\
\Sigma_{ii}(p)&\le b\frac{|p|^2-p_i^2}{M^2+p_i^2}.
\end{aligned} \tag{2}
$$

**证明。** 有界正算子与所有平移交换，故在 Fourier 侧为本质有界矩阵乘子。守恒给 $\Sigma(p)p=0$。先证明最后一式几乎处处成立。取 $i$ 为时间，余下两个坐标记为 $x'$，对 $\psi\in H^1(\mathbb R^2)$ 作[时间切片](slice.md#切片的构造) $j_\psi$。该证明在二阶只用方差界、守恒及反射谱，将 $c_e^2$ 换成 $b$，故

$$
C_\psi(t)=\mathbb E[\overline{j_\psi(0)}j_\psi(t)]
=\int_{[M,\infty)}e^{-\lambda |t|}\,d\rho_\psi(\lambda),\qquad
2\int\lambda\,d\rho_\psi\le b\|\nabla\psi\|_2^2 .
$$

复窗由相同反射内积给出，$t<0$ 用平移不变和共轭。对时间 Fourier 变换，取 $p=(q,\omega)$、$p_i=\omega$，得到

$$
\int |\widehat\psi(q)|^2\Sigma_{ii}(q,\omega)\frac{d^2q}{(2\pi)^2}
=\int\frac{2\lambda}{\lambda^2+\omega^2}\,d\rho_\psi(\lambda)
\le \frac{b}{M^2+\omega^2}\int |q|^2|\widehat\psi(q)|^2\frac{d^2q}{(2\pi)^2}. \tag{3}
$$

左端等式可先配对任意光滑时间窗，由切片积分公式得到分布等式。取可数稠密空间窗后，对几乎每个 $\omega$ 一致适用于所有 $\psi$，即得 (2)。正矩阵的最大特征值至多为迹，而 $\sum_i(|p|^2-p_i^2)=2|p|^2$。再用 $|p|^2|P_T(p)\widehat h|^2=|p\times\widehat h|^2$ 得 (1)。

## 实解析性与低动量展开

记协方差算子为 $C$。两个窗沿坐标 $i$ 的支撑投影间隔 $r>0$ 且各在一个半空间内，则

$$
|Q(f,g)|\le b\,e^{-Mr}\|f\|_2\|g\|_2 . \tag{4}
$$

把前窗沿靠近其支撑的分隔面反射，后窗向前移动 $r$，用正时间线性态的谱界。反射范数受普通二阶矩控制，贴面情形由逼近得到。式 (4) 延拓到有相同支撑限制的 $L^2$ 窗。

按边长 $M^{-1}$ 的半开立方体分解 $L^2$，编号 $a\in\mathbb Z^3$，正交投影记 $P_a$。对偏移 $l\in\mathbb Z^3$，式 (4) 及全局算子界给

$$
\Big\|\sum_a P_{a+l} C P_a\Big\|
=\sup_a\|P_{a+l} C P_a\|
\le b\exp[-(|l|_\infty-1)_+] .
$$

对实 $z$ 共轭 $e^{-iz\cdot x} C e^{iz\cdot x}$。在每个块内把坐标分成左下角和剩余量，左下角贡献 $e^{-iz\cdot l/M}$，两端剩余量逐坐标均至多 $1/M$。故分块共轭在 $|\operatorname{Im} z|_1<M$ 的每个较小管内依算子范数正规收敛并全纯，范数界只依赖 $b$ 及缩小比例。实 $z$ 上这就是平移动量乘子 $\Sigma(p+z)$。对 $z$ 求导得所有动量弱导数的 $L^\infty$ 界，逐阶至多 $C b\,|\alpha|!(C/M)^{|\alpha|}$。例如先配对光滑紧支的动量测试，识别分布导数，再将乘子光滑化并用这些一致导数界取局部极限。因而 $\Sigma$ 有实解析代表，(2) 的界对每个 $p$ 成立，且 $\Sigma(0)=0$。

若另有立方群协变，则全反演使 $\Sigma$ 为偶且实对称。在 $|p|\ll M$，

$$
\Sigma(p)=\chi\big(|p|^2 I-pp^\mathsf T\big)+O\big(b|p|^4/M^4\big),
\qquad 0\le\chi\le b/M^2. \tag{5}
$$

事实上带符号置换只允许二次对角项 $A p_i^2+B\sum_{j\ne i}p_j^2$ 与非对角项 $D p_i p_j$，横向性给 $A=0$、$D=-B$。沿坐标轴用 (2) 即得 $\chi=B$ 的范围。

## 轴向截面

取 $i\ne j$。存在 $[M,\infty)$ 上的有限正测度 $\nu_{ij}$，总质量至多 $b$，使

$$
\boxed{\qquad
\Sigma_{ii}(s e_j)=s^2\int_{[M,\infty)}\frac{d\nu_{ij}(\lambda)}{\lambda^2+s^2}.
\qquad} \tag{6}
$$

此式不需要一般旋转。先以 $j$ 为时间，在 (3) 取 $\widehat\psi$ 的平方归一为概率密度并集中到空间动量 $q=\eta e_i$，$\eta\ne0$，二阶矩趋于 $\eta^2$。测度 $2\lambda\,d\rho_\psi$ 的总质量上极限至多 $b\eta^2$。抽取对 $C_0([M,\infty))$ 的弱星极限，核 $(\lambda^2+s^2)^{-1}$ 属于这个空间。左侧由实解析代表的有界连续性收敛，(3) 的等式对每个 $s$ 由连续性成立。于是

$$
\Sigma_{jj}(\eta e_i+s e_j)=\int\frac{d\sigma_\eta(\lambda)}{\lambda^2+s^2},
\qquad \sigma_\eta([M,\infty))\le b\eta^2 .
$$

在这个坐标平面，$\Sigma(p)p=0$ 与 Hermite 对称性给 $\eta^2\Sigma_{ii}=s^2\Sigma_{jj}$。令 $\eta\to0$，对 $\sigma_\eta/\eta^2$ 再取弱星极限即得 (6)。允许质量逃到无穷远。特别在立方对称下，$\chi=\int\lambda^{-2}d\nu_{ij}$，所以任一非零轴向截面已使 $\chi>0$。若另有完整正交协变，非零二点就足够，因为任意非零动量都可旋到轴上。

## 只凭线性假设不能保证严格正的二次系数

取三分量中心实高斯场 $X$，协方差乘子为

$$
\frac{I-\mathbf1\mathbf1^\mathsf T/3}{(1+p_0^2)(1+p_1^2)(1+p_2^2)},\qquad \mathbf1=(1,1,1)^\mathsf T .
$$

令 $J_i=\partial_j\partial_k X_i$，$\{i,j,k\}=\{0,1,2\}$。由于 $\sum_i X_i=0$，流严格守恒。协方差乘子有界，非零但在每条坐标轴上全为零。以任一轴为时间，原场协方差在时间差上为 $\frac12 e^{-|t|}$ 乘正的空间矩阵核。因此反射二次型非负，正时间线性态的非零谱仅为 $1$。映到 $J$ 后，时间法向分量不含时间导数，两个切向分量各含一次时间导数，恰为轴向量的反射规则。微分可转移到严格正时间测试上，保留线性反射谱界。坐标置换对 $X$ 的分量作同一置换，奇置换再乘整体负号，均保持高斯律，故 $J$ 具有立方群轴向量协变。

这只说明 (5) 中的严格符号需要额外信息。这个例子不满足[深 Higgs 的分离四阶结论](family.md)，也没有声称它来自该模型。
