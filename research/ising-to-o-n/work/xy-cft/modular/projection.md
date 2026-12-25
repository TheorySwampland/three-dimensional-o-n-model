# 一枚磁腿在双锥内的实投影

**研究推导，待复核。** 固定三维自由 XY 在 $\beta_\chi$ 的一个极限。只要求分量二点已为

$$
 \mathbb E\Phi^a(x)\Phi^b(y)=C\delta_{ab}|x-y|^{-2\Delta},
 \qquad C>0,\qquad \tfrac12<\Delta<1,                                \tag{1}
$$

包括没有额外接触项。可以先有精确标度律，也可以只知道 (1)。下面给出的一个附加不等式推出**同一极限**全部磁矩共形。它没有给出极限唯一性。结论适用于[非高斯子列](../../non-gaussianity/README.md)中满足前提者。此处并未证明这样的子列已经存在。

## 一侧二次检验

用[强局域构造](local.md)的实时间场 $\phi^a$ 及真空 $\Omega$。取单位开双锥 $D=\{(t,y):|t|+|y|<1\}$，$D_0\subset D$ 任意非空开集，$\xi_f=\phi^1(f)\Omega$。在复 Hilbert 空间上取实内积 $(u,v)=\Re\langle u,v\rangle$，原内积第二槽线性。定义二点数值

$$
 q(f)=\sup_{g\in C_c^\infty(D,\mathbb R)}
       \{2(i\xi_f,\xi_g)-\|\xi_g\|^2\}.
$$

它由 (1) 唯一确定。只需对每个 $f\in C_c^\infty(D_0,\mathbb R)$ 及两个分量在 $D$ 内的任意形式自伴磁多项式 $P$ 验证

$$
 \boxed{\quad 2(i\xi_f,P\Omega)-\|P\Omega\|^2\le q(f).\quad}             \tag{2}
$$

各个测试空间均可限于一份可数稠密实线性族的有理组合。右侧只需线性词。左侧允许混合词，但只用总荷 $\pm1$ 的部分即可，因为内部旋转在真空表示上酉，投到这对扇区保持形式自伴、保留第一项并减小平方项。固定一个实分量作源已经足够。

(2) 比较的是一个明确的最小二乘问题。它也可换成[时类相位检验](phase.md)。两种检验在三维 XY 临界格点尚未证明。

## 从不等式到一次空间的不变性

记 $E=\overline{M(D)_{\rm sa}\Omega}$，$E_1$ 为 $D$ 内实一次第一分量词的实闭包，$\mathcal H_1$ 为所有时空第一分量一次词的复闭包。$E$ 是标准实子空间，即 $E\cap iE=0$ 且 $E+iE$ 稠密。$E_1$ 在 $\mathcal H_1$ 也标准，分离性由包含得到，循环性由正能量谱的解析唯一性得到。确实，若一个向量与一切 $D_0$ 内复一次词正交，其一次分布的谱支撑在单个闭锥，故由管域边值唯一性处处为零。

对实正交投影 $p_E,p_1$，(2) 由[实局域向量的词逼近](local.md#实局域向量)等价于 $\|p_Ei\xi_f\|^2\le\|p_1i\xi_f\|^2$。有 $E_1\subset E$，故反向恒成立，差为 $\|(p_E-p_1)i\xi_f\|^2$。又 $(p_E-p_1)\xi_f=0$，由上述复稠密性知

$$
          p_E|_{\mathcal H_1}=p_1|_{\mathcal H_1}.                    \tag{3}
$$

这等价于复正交投影 $\Pi_1$ 满足 $\Pi_1 E\subset E_1$。因此 $E$ 按 $\mathcal H_1\oplus\mathcal H_1^\perp$ 正交分解，Tomita 算子 $S_E(u+iv)=u-iv$ 及其平方模 $\delta_E=S_E^*S_E$ 也按此分解。在 $\mathcal H_1$ 上恰为 $S_{E_1}$ 及 $\delta_{E_1}$。内部旋转给第二分量同样的结论。一次空间不是粒子数假设，允许连续质量谱。

## 一次空间的模流只用二点

用 $v=(v_0,\mathbf v)$ 参数化上叶双曲面 $v_0^2-|\mathbf v|^2=1$。取

$$
 \lambda(\tau,v)=(\cosh\tau+v_0)^{-1},\quad
 x(\tau,v)=\lambda(\tau,v)(\sinh\tau,\mathbf v),\quad
 X(\tau,v)=\lambda(\tau,v)^\Delta\phi^1(x(\tau,v))\Omega .
$$

这是 $\mathbb R\times\mathbb H^2$ 到 $D$ 的坐标，最后一式按分布理解。由 (1) 和正能量边值，

$$
 \langle X(\tau,v),X(\tau',w)\rangle
 =C[2(\cosh d(v,w)-\cosh(\tau'-\tau+i0))]^{-\Delta}.                   \tag{4}
$$

于是共同平移 $\tau\mapsto\tau+s$ 给强连续酉群 $U_s=e^{isB}$，保持 $E_1$。对实涂抹 $x,y$，$\langle x,U_sy\rangle$ 在 $0<\Im s<2\pi$ 解析，上边值为 $\langle U_sy,x\rangle$。这是因为括号在带内不碰非正实轴，两边分别从相反方向取值。紧支涂抹下，两边都是通常边值。也可用 $\Delta<1$ 的局部可积性直接过极限，令 $u=\tau'-\tau+\Re s$，分解绝对值的两个因子为 $|\sinh((d\pm u\pm i\Im s)/2)|$，它们分别不小于实轴上的绝对值。双曲面积元在 $d=0$ 还带因子 $\sinh d$。远端指数衰减允许平移 Fourier 积分路径。

对实涂抹的复组合 $z$，令 $\mu_z$ 为 $B$ 的正谱测度。由上述上下边值及共轭系数，$e^{-2\pi p}d\mu_z(p)=d\mu_{S_{E_1}z}(-p)$。所以在这些组合上 $\|e^{-\pi B}z\|=\|S_{E_1}z\|$。两侧具有同一核心。对 $S_{E_1}$ 由实部和虚部的定义即得。对 $e^{-\pi B}$，此稠密线性族在 $U_s$ 下不变，故其图闭包包含由 $U_s$ 作高斯卷积后的向量，先对族内向量作图范数 Riemann 和，再用 $e^{-\pi B}e^{-\epsilon B^2}$ 有界扩到全空间。最后在图范数下取 $\epsilon\downarrow0$。两闭二次型相同，得到

$$
      \delta_{E_1}=e^{-2\pi B},\qquad
      \delta_E^{-is/(2\pi)}|_{\mathcal H_1}=U_s .                     \tag{5}
$$

第一式无条件取自 (1)，第二式才用 (2)。这也给出 $q(f)$ 的显式读法。对 $\xi\in E_1$ 有
$p_1(i\xi)=i\tanh(\pi B)\xi$。确实，标准实空间上的实投影为 $(1+S)(1+\delta)^{-1}$，由配对 $u,Su$ 或实正交分解可直接检验，且 $S(1+\delta)^{-1}\xi=\delta(1+\delta)^{-1}\xi$。于是 $q(f)=\|\tanh(\pi B)\xi_f\|^2$。

## 单场传到全词

写 $V_s=\delta_E^{-is/(2\pi)}$。由 [Tomita–Takesaki 定理](https://arxiv.org/abs/0812.1511)，$V_s M(D)V_s^*=M(D)$。将支在 $D$ 的每枚实 Gevrey 场 $A$ 依 (4) 平移双曲时间，连同 $\lambda^\Delta$ 权及涂抹换元写成 $A_s$。变换在紧支集上实解析，保持同阶 Gevrey 类，(5) 给 $V_s A\Omega=A_s\Omega$。这一步只有真空向量恒等式。

对任一词 $A F$，$Q\in M(D)'$，有

$$
 \langle Q\Omega,V_s A F\Omega\rangle
   =\langle V_s A^*\Omega,Q^* V_s F\Omega\rangle .                     \tag{6}
$$

对有界元由模自同构立即成立。对磁词可给每个因子用指数差商，按[联合整向量](local.md#联合整向量)同时收敛于 $A F\Omega,A^*\Omega,F\Omega$。归纳假设右侧已为 $\langle A_s^*\Omega,Q^*F_s\Omega\rangle$，再以 $s=0$ 的 (6) 得 $\langle Q\Omega,A_s F_s\Omega\rangle$。$M(D)'\Omega$ 稠密，故 $V_s A F\Omega=A_s F_s\Omega$。这里避开了“两个无界算子在真空上相同即相同”的推断。

真空不动，故 $D$ 内任意实时间词满足双曲时间平移协变，逼近后含全部光滑测试。在 Minkowski 坐标该生成元作用在一枚点场上为

$$
 \frac12\big[(1-t^2-|y|^2)\partial_t-2t(y\cdot\nabla_y+\Delta)\big].
$$

由共同时间平移不变性，消去常数项得到时间方向特殊共形微分恒等式。它最初只在 $D^n$ 上成立。对任意 Wightman 次序，微分后依旧在相邻差动量的闭正锥乘积上有谱支撑，共同基点的依赖仅是有限次多项式。取一小块乘积开集逐个系数应用管域边值唯一性，就得到全时空恒等式。继续到严格欧氏时间序时，多项式和导数可逐项延拓，如 [Huang，§23.7](https://hexagonmath.org/pdf/2612.02399v2) 的末段。用欧氏旋转、平移交换子和[有限变换积分](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)即得伸缩与反演协变。由 (1)、配对支配及矩确定性得到紧支测试上完整的场律变换。

## 与圆盘模恒等式的关系

[Huang，§23.1 的假设 M](https://hexagonmath.org/pdf/2612.02399v2)比较不同弧上四个变形圆盘的模群，由此确定生成元，再在磁场上识别其作用。这里固定单一双锥，利用 (1) 预先识别**一次空间**的模群，再只比较磁词投影。[Ising II 的磁场定理](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/unique-cft-lean/output/UniqueCFT/Conformal/Diamond/MagneticConformal.lean)亦将单场与全词区分。以上推导没有把任何 Ising 的熵等式当成 XY 的输入。
