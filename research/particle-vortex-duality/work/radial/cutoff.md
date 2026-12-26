# 截断共形荷的真空交换子

**研究推导，待复核。** 本页在磁场的纯真空表示内工作，时间是第零轴，Minkowski 度量为 $(+,-,-)$。目的是把时间特殊共形生成元在某个额外局部读数上的作用换成固定小区内的应力交换子。[多项式检验](damping.md)只须连用三次。困难是截断荷作用在真空上的向量未必随截断半径增大而有界。

## 输入与结论

取[强局域磁代数](../../../ising-to-o-n/work/xy-cft/modular/local.md)和[楔形模几何](../../../ising-to-o-n/work/xy-cft/action/pair.md#有序词的实闭包)。记真空 $\Omega$，$E(W)$ 是任一楔中形式自伴磁词真空向量的实闭包，$E(W')=E(W)^\angle$ 为它的辛补。$H,\mathbf P$ 是平移生成元，$M^2=H^2-|\mathbf P|^2$。此处 $M^2$ 表质量平方算子，与共形磁场条件 M 无关。

设 $T^{\mu\nu}$ 是实时间对称、无迹、守恒的厄米应力张量。只要求 $T(f)\Omega$ 在每个包含实测试支撑的楔中属于 $E(W)$，并且
$$
               \mathbf1_{\{0\}}(M^2)T(f)\Omega=0 .                 \tag{1}
$$
最后一项在下节核实。取一实向量意义下的局部准备 $b$，即 $b\in E(W)$ 对每个包含某固定有界双锥 $O$ 的楔都成立。无需假设 $b\in E(O)$。

给定次数至多二的实共形 Killing 场 $v$、实光滑紧支时间函数 $a$ 及空间截断 $\chi$，记
$$
             Q_v=\int a(t)\chi(\mathbf x) T^{0\nu}(t,\mathbf x)
                                      v_\nu(t,\mathbf x)\,dt\,d^2x .
$$
要求在 $a$ 的支撑所及时间内，$\chi$ 等于一于 $O$ 的闭因果影响区的空间投影邻域。可用半径充分大的光滑紧支截断。则
$$
                     \boxed{\qquad \Im\langle Q_v\Omega,b\rangle=0 .\qquad}
 \tag{2}
$$
特别地，若 $b=B\Omega$，$B$ 为相对磁场局域的对称算子，且乘积在公共域上有意义，则 $\langle\Omega,[Q_v,B]\Omega\rangle=0$。取实虚部后适用于有形式伴随的局部乘积。

## 质量带保持类空消失

由楔的模几何，$E(W)$ 是楔反酉反射乘模算子平方根的实不动点空间。每个 $M^2$ 的有界实 Borel 函数都与两者交换。确实 $M^2$ 在实 Lorentz 推进及楔反射下不变，平移后同理。于是对这样的 $m$，分布
$$
       C_m^{\mu\nu}(x)=\Im\langle T^{\mu\nu}(x)\Omega,m(M^2)b\rangle
$$
在与 $O$ 类空的开区为零。检验时取足够小的球，使之与 $O$ 可分别放入相对的开楔，即可用辛正交。比如中心在原点、半径 $R$ 的 $O$ 在实时间满足 $|t|+|\mathbf x|<R$，对 $|\mathbf x_0|-|t_0|>R$ 沿 $\mathbf x_0$ 方向选切楔即可。故每个有限时间段的空间支撑有同一个紧集上界。守恒、对称及无迹对 $C_m$ 仍成立。

令 $I=[\eta,\eta^{-1}]\subset(0,\infty)$，$0<\eta<1$。取 $m(z)=\mathbf1_I(z)z^{-3}$，在零处置零，由平移谱有
$$
                         C_{\mathbf1_I}=(-\Box)^3 C_m .              \tag{3}
$$
这一步在分布意义下成立，因 $T(f)\Omega$ 随测试平移而酉平移，且 $m(M^2)b$ 已在 $M^6$ 的定义域中。

对任一这样的守恒张量分布 $C$，在固定时间紧集内记
$$
     q_v(C)(t)=\int C^{0\nu}(t,\mathbf x)v_\nu(t,\mathbf x)\,d^2x .
$$
用等于一的安全空间截断定义即可。$\partial_\mu(C^{\mu\nu}v_\nu)=0$，因为对称梯度为纯迹。故 $q_v(C)$ 局部为常分布。$v$ 的每个平移导数也为共形速度。空间分部积分和时间 Leibniz 公式于是给
$$
                 q_v(\partial_\alpha C)=-q_{\partial_\alpha v}(C).
$$
每个导数 $\partial_\alpha C$ 也满足同样条件。由 (3)，$q_v(C_{\mathbf1_I})=0$，因为对 $v$ 求六次导数为零。实际取 $z^{-2}$ 及四次导数也够。乘 $a$ 积分，此时截断荷已固定，令 $\eta\downarrow0$ 只用 Hilbert 空间谱投影强收敛和 (1)，就得到 (2)。不能对未分质量带的 $C$ 直接作用 $M^{-6}$。

## 三维共形应力没有质量零原子

若 $T$ 在严格分时欧氏点的真空二点为[应力标准核](../../../ising-to-o-n/work/ising-iii/pair.md)，则 (1) 自动满足。令 $r=|x|$，$I_{ij}(x)=\delta_{ij}-2x_i x_j/r^2$ 且 $\Pi_{ij}=\partial_i\partial_j-\delta_{ij}\Delta_x$。对 $x\ne0$，
$$
 \begin{aligned}
 &\left[\tfrac12(\Pi_{ik}\Pi_{jl}+\Pi_{il}\Pi_{jk})
                     -\tfrac12\Pi_{ij}\Pi_{kl}\right]r^{-2}\\
 &\qquad=48r^{-6}
       \left[\tfrac12(I_{ik}I_{jl}+I_{il}I_{jk})
                                    -\tfrac13\delta_{ij}\delta_{kl}\right].
 \end{aligned}                                                      \tag{4}
$$
可将 $x$ 转到第零轴。在 $12,12$、$01,01$、$00,00$ 分量左边分别为 $24,-24,32$ 乘 $r^{-6}$，其余由横向正交对称及无迹确定。又
$$
                      r^{-2}=4\pi\int_0^\infty
                                \frac{e^{-m r}}{4\pi r}\,dm .
$$
每项在正时间的二维空间 Fourier 变换是 $e^{-t\sqrt{|p|^2+m^2}}/(2\sqrt{|p|^2+m^2})$。时间、空间微分只乘能动量多项式，Wick 分量换算只乘常数。故严格正时间已给出一份无 $m=0$ 原子的谱测度，每个分量取交叉测度亦然。正谱的 Fourier–Laplace 唯一性确定原 Wightman 二点的谱测度，因而 (1) 成立。这个推理不用在欧氏对角延拓 (4)，也不把接触项读成新的真空态。
