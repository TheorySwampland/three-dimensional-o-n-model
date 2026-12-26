# 粗标签与细格的三阶导数

**研究推导，待复核。** 本页延伸[加源经典驻点](classical.md#消去粗标签)。只涉及有限环面上的实解析变换，不将物理 Gibbs 期望等同于经典驻点。固定 $N\ge1$，沿用 $L=5^N,\ \epsilon=d/L,\ g=e\sqrt\epsilon,\ \rho=\epsilon/g$，$D_f,\nabla_f$ 为细格外差分，$\mathcal P,\mathcal B_N,\theta$ 分别为块均值、逐层键均值和线性相位，$K_N>0$ 为针项系数。粗标签 $x=(r,l)$ 含一个实站变量和三个实键变量。$U$ 为 [`Eu` 经典能量](hessian.md#所用驻定性)，$U_k=D^k U(0)$，$H=U_2,\ C=H^{-1}$。

## 局部坐标

写细格物理变量为实站场 $s$、实键场 $B$，在真空附近作
$$
\psi=g(\rho+\sqrt\epsilon\, s)e^{i\varphi},\qquad
A=g\sqrt\epsilon\, B-\nabla_f\varphi,\qquad \alpha=\mathcal P\varphi .
$$
注意这里 $B$ 以物理格距归一，是[细格公式](classical.md#细格公式)中的实键变量再除 $\sqrt\epsilon$。粗格梯度 $\nabla$ 不除格距。逐层有
$$
\mathcal B_N\nabla_f\varphi=L^{-1}\nabla\mathcal P\varphi,\qquad
\theta(\nabla_f\varphi)=\varphi-\mathcal P\varphi
$$
第二式将块均值视作逐块常值。确实[每段长五的线均值](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L50-L56)作用于梯度给相邻块均值之差除五。[树路径和去均值](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L57-L78)作用于梯度给本块内原函数减其均值，逐层倍率抵消梯度均值的倍率，所有均值之差望远镜求和。

以复残差
$$
Z=\rho+\frac{r}{\sqrt L}
-e^{i\alpha}\mathcal P\!\left((\rho+\sqrt\epsilon\,s)
                    e^{ig\sqrt\epsilon\,\theta(B)}\right)
$$
作新变量。这个等式在原点对 $r,\alpha$ 的微分分别为 $1/\sqrt L,-i\rho$，故在局部可反解 $r,\alpha$。粗键变量是
$$
l=\sqrt d\,\mathcal B_N B-\frac{1}{g\sqrt L}\nabla\alpha.
$$
于是得到从 $z=(s,B,\operatorname{Re}Z,\operatorname{Im}Z)$ 到粗标签的局部映射 $x=\mathcal L(z)$。没有出现的块内相位可自由选择，能量与标签都不读它。逐步平均每一级只沿块内路径或到相邻块的线段，因此 $\mathcal L$ 的各坐标只依赖固定粗距离内的输入，距离可用各层的几何级数 $\sum_{j\ge0}C5^{-j}$ 控制。粗格平移与映射对易。

写 $P=D\mathcal L(0),\ N_2=D^2\mathcal L(0)$，有
$$
Pz=\left(\sqrt d\,\mathcal P s+\sqrt L\operatorname{Re}Z,\quad
\sqrt d\,\mathcal B_N B+\frac{\sqrt L}{d}\nabla\operatorname{Im}Z\right),
\qquad
D\,(\mathcal L(z))_{\rm bond}=\sqrt d D\mathcal B_N B .
\tag{1}
$$
第一式用到 $\mathcal P\theta(B)=0$。第二式中 $D$ 是粗外差分，故对每个只测粗面曲率的线性表 $a=(0,D^*w)$ 有 $a^\mathsf T N_2=0$，是整个双线性型为零。

## 粗细三阶恒等式

以 $\mathcal F(z)$ 表示[细格能量 (2)](classical.md#消去粗标签)中的无源部分，把其中的 $R,B$ 换成 $\rho+\sqrt\epsilon s,\sqrt\epsilon B$，再加 $K_N\|Z\|^2$。按实坐标计，记 $G=(D^2\mathcal F(0))^{-1}$，$\mathcal F_3=D^3\mathcal F(0)$。$G$ 为正定矩阵。$Z$ 的两实部件独立于物理部分，其协方差均为 $(2K_N)^{-1}I$。则
$$
\boxed{\begin{aligned}
C&=P G P^\mathsf T,\qquad z_a=G P^\mathsf T a,\\
U_3(Ca,Cb,Cc)
&=\mathcal F_3(z_a,z_b,z_c)\\
&\quad - a^\mathsf T N_2(z_b,z_c)
       - b^\mathsf T N_2(z_a,z_c)
       - c^\mathsf T N_2(z_a,z_b).
\end{aligned}}\tag{2}
$$

给任意小的实标签源 $j$，令 $D U(x(j))=j$。沿 $x(j)$ 的细构形对 $\mathcal F(z)-j^\mathsf T\mathcal L(z)$ 的所有方向驻定。证明同[消去粗标签](classical.md#消去粗标签)，每个变分减去沿诱导粗数据的细提升后是保持粗数据的变分，这一项由 [`SR_stat`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L1012-L1025) 消去。新坐标中每个变分都来自上述变量的变分。正定 Hessian 保证局部驻点唯一。于是
$$
D_j z(0)[a]=G P^\mathsf T a,\qquad x(j)=\mathcal L(z(j)).
$$
对最后等式求一次导数得 $C$ 公式。对驻点值
$U(x(j))-j^\mathsf T x(j)=\mathcal F(z(j))-j^\mathsf T\mathcal L(z(j))$
取三阶导数，含 $D^2_j z(0)$ 的项由 $D^2\mathcal F(0)z_a=P^\mathsf T a$ 抵消，即得 (2)。

映射和 $\mathcal F$ 均有电荷共轭对称 $(s,B,Z)\mapsto(s,-B,\bar Z)$，诱导 $(r,l)\mapsto(r,-l)$。因此 $C$ 分站、键两块，$U_3$ 中含奇数个键槽的项为零。$C,U_3$ 在粗格平移下不变。对固定 $N,d,e$，在粗边长趋于无穷时这些核有唯一全格极限。事实上 $G$ 的物理部分是固定正质量的格 Green 核及其有限差分，有指数尾，$P,N_2$ 局部。由 (2) 可先对 $C$ 和 $U_3(C\cdot,C\cdot,C\cdot)$ 取极限。$C$ 的谱下界与 $C^{-1}=H$ 的一致指数尾见[末层输入](expansion.md#附加的已有输入)，故对 $U_3$ 也成立。此步不使用高阶量子修正的平移对称性。

## 物理高斯核

把细格键在各自中点作 Fourier 变换。$G$ 的物理部分以格距为 $\epsilon$ 的站点或键中心偏移为变数，有核
$$
\begin{aligned}
G_s(x,y)&=\int_{[-\pi/\epsilon,\pi/\epsilon]^3}
\frac{e^{ip\cdot(x-y)}}{\mu^2+|k|^2}\frac{d^3p}{(2\pi)^3},\\
(G_B)_{ij}(x,y)&=\int_{[-\pi/\epsilon,\pi/\epsilon]^3}
\frac{\delta_{ij}+k_i k_j}{1+|k|^2}e^{ip\cdot(x-y)}\frac{d^3p}{(2\pi)^3},
\qquad k_i=2\epsilon^{-1}\sin(\epsilon p_i/2).
\end{aligned} \tag{3}
$$
这里 $\mu=\sqrt{8\kappa}$。为核对归一化，细格物理变量的 Hessian 为 $\epsilon^3$ 乘物理格梯度的动能加质量平方。逆矩阵在格 Fourier 归一中有 $\epsilon^{-3}$，与物理 Brillouin 体积元的变换因子恰好抵消。第二式直接求逆 $((1+|k|^2)I-kk^\mathsf T)$。由 (1)，粗标签的传播核是上述两核各经两侧的 $\sqrt d$ 倍相应块均值，另加来自 $Z$ 的有限距离核。

最后，对两条实矢量方向 $b,b'$ 和一个站方向 $s$，有精确式
$$
\mathcal F_3(b,b',s)=e\,\epsilon^3\sum_{l=xy}(s_x+s_y)b_l b_l' .
\tag{4}
$$
这是 $(\rho+\sqrt\epsilon s_x)(\rho+\sqrt\epsilon s_y)(1-\cos(e\epsilon B_l))$ 在真空的相应三阶导数。它将用于[两条传播线的系数](dispersion.md)。
