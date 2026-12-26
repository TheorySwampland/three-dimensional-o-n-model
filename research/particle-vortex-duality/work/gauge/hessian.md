# 末层 Hessian 的磁通部分

**研究推导，待复核。** 以下是[粗面高斯比较](coarse.md)中参考二次型的一个恒等式。在每个允许的有限环面上成立。推导只用 Goldstein–Guevara 固定版本中实临界构形的驻定性和光滑性，不用经典构形为全局极小的假设。

取 $L=5^N,\ N\ge1$，粗格距 $d=\delta_0$，细格距 $\epsilon=d/L$。记

$$
E_0=e^{-\ell},\qquad e_f=E_0/\sqrt L,\qquad \eta_b=E_0/L,\qquad x_0=d/L .
$$

本页 $x_0$ 为模型参数，对应源码 `p.x₀`。记 $D_f,D$ 为细、粗两格的键到面外差分，$\nabla_f$ 为细格点到键的正向差分，均不除格距。$\mathcal B_N$ 是[键的逐层线平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L50-L62)，$\mathcal Q_N$ 是[面平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L117-L123)。

**命题。** 对 [`HsF`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L68-L74) 所给 $H$，取粗格实高斯标签 $G\sim\mathcal N(0,H^{-1})$，$DG$ 只用键标签。另取细格实高斯键场 $B$，密度正比于

$$
\exp\left(-\tfrac12\|D_f B\|_2^2-\tfrac{\epsilon^2}{2}\|B\|_2^2\right).
$$

则有全部粗面上的联合律恒等式

$$
\boxed{\quad DG\ \overset{\rm law}{=}\ L^{-1/2}\mathcal Q_N D_f B .\quad} \tag{1}
$$

左边 $G$ 是参考高斯量。真正的有限环面规范场不满足 (1)，与左边的关系是[弱耦合比较](coarse.md#陈述)。

## 所用驻定性

逐项核对[实能量](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L827-L879)，它以细格复场 $\psi$、实键角 $A$ 和粗格复数据 $\zeta$ 为变量，

$$
\begin{aligned}
\mathcal S(\psi,A,\zeta)
&=\tfrac12\sum_{b=(x,y)}|e^{i A_b}\psi_y-\psi_x|^2
 +\kappa\sum_x(|\psi_x|^2-x_0^2)^2
 +\tfrac12\|D_f A\|_2^2\\
&\quad +K_N\|\zeta-\mathcal P(e^{i\theta(A)}\psi)\|_2^2 .
\end{aligned}
$$

其中 $K_N=\mathrm{pin}(N)L/2>0$，$\mathcal P$ 按 $L^3$ 细站取块均值。$\theta(A)$ 为[逐层路径和减块平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L63-L78)，是实线性函数，且 $\mathcal P\theta(A)=0$。后一式可逐层看，每一子块内同层偏移的重数相同，路径和与其子块均值的差在子块内总和为零。

粗标签写成 $x=(r,l)$，$r$ 为实站标签，$l$ 为实键标签。按照[数据定标](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L1244-L1250)，取

$$
\zeta=x_0+\eta_b r,\qquad \mathcal B_N A=\eta_b l.
$$

足够小的 $x$ 对应一份实临界构形 $(\psi(x),A(x))$，零点为 $(x_0,0)$。具体使用以下结论。

* [小数据假设的取得](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L45-L109)沿用[共同反项](family.md)构造中 `l7T` 采用的小 $d$、大 $\ell$、允许边长和核输入。若需，先减小 $d$ 的上端再增加 $\ell$ 的下端。
* [`sol_smooth`、`sol_d0`、`sol_en`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L1179-L1210)给实构形的光滑性、真空值与临界方程。[`SR_stat`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L1012-L1025)给所有保持 $\mathcal B_N A$ 且固定 $\zeta$ 的细变量方向驻定。
* 由 [`EuF_SR`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L1297-L1310) 与 [`Eu_EuF`、`Eu_two`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L2595-L2628)，$H$ 为 $e_f^{-2}\mathcal S(\psi(x),A(x),x_0+\eta_b r)$ 在 $x=0$ 的实 Hessian。

这里的临界构形指给定外部粗数据的驻点，和调温临界点无关。

## 线性化

固定任意粗方向 $x=(r,l)$。写沿 $t x$ 在真空的一阶细变量为 $\psi'=u+i v,\ A'=a$，所有 $u,v,a$ 为实。函数 $\mathcal S$ 在真空的一阶导数全零，故沿构形的二阶能量只用一阶细变量。约束线性化给 $\mathcal B_N a=\eta_b l$。二次变分为

$$
\begin{aligned}
\mathcal D(u,v,a;r)
={}&\|\nabla_f u\|_2^2+8\kappa x_0^2\|u\|_2^2+
\|\nabla_f v+x_0 a\|_2^2+\|D_f a\|_2^2\\
&+2K_N\big(\|\eta_b r-\mathcal P u\|_2^2+\|\mathcal P v\|_2^2\big).
\end{aligned}
$$

对驻定方程在 $t=0$ 微分，得上述一阶细变量使 $\mathcal D$ 在该仿射约束上驻定。因为 $\mathcal D$ 是平方和，驻定已足以极小，故

$$
x^\mathsf T H x
=e_f^{-2}\min_{\mathcal B_N a=\eta_b l,\ u,v}\mathcal D(u,v,a;r). \tag{2}
$$

这允许细变量的二次型有规范零方向。$H$ 本身正定，来自[粗面比较中的下界](coarse.md#末层的输入)。

## 只对曲率作对偶

每步的键均值是 $625^{-1}$ 倍的 $125$ 条长五线段的键和。对一个粗面作环量，固定偏移时内部边相消，恰剩 $25$ 个细面的和。面平均的系数为 $125^{-1}$，故

$$
D\mathcal B_N=L^{-1}\mathcal Q_N D_f . \tag{3}
$$

对任意实粗面系数 $s$，用 (2)–(3) 得

$$
\begin{aligned}
\operatorname{Var}\langle s,DG\rangle
&=\sup_{r,l}\{2\langle s,Dl\rangle-x^\mathsf THx\}\\
&=\sup_{r,u,v,a}
\{2E_0^{-1}\langle s,\mathcal Q_N D_f a\rangle-e_f^{-2}\mathcal D(u,v,a;r)\}.
\end{aligned}
$$

这里已经消去 $l=\eta_b^{-1}\mathcal B_N a$。令 $a'=a+x_0^{-1}\nabla_f v$，则 $D_f a'=D_f a$，且

$$
\mathcal D\ge \|D_f a'\|_2^2+x_0^2\|a'\|_2^2 .
$$

对每个给定 $a'$，取 $r=u=v=0$、$a=a'$ 即达等号。最后令 $a'=e_f B'$，得

$$
\operatorname{Var}\langle s,DG\rangle
=\sup_{B'}\left\{2 L^{-1/2}\langle s,\mathcal Q_N D_f B'\rangle
-\|D_f B'\|_2^2-\epsilon^2\|B'\|_2^2\right\}.
$$

右端正是 (1) 右边同一面测试的方差。两边都是中心高斯，且 $s$ 任意，故联合律相同。该恒等式还证明参考曲率律按粗格平移不变，因而[平移平均](coarse.md#陈述)可直接改为一次取值。
