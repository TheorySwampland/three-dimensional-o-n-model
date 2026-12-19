# 非恒定缝转角与高斯自由场的切片

取[共同下降](step.md)中的三维临界 XY。若 $A(2R)/A(R)\to1$，对任意非恒定的实光滑紧支切向窗 $h$，有
$$
 \boxed{\quad E_I\exp\!\left(i\sum_{z\in\mathbb Z^2}h(z/R) I_{b_z}\right)
   \longrightarrow 0.\quad}
\tag{1}
$$
因此未归一的平滑缝流逃离每个有界区间。这个结论只使用磁场在时间零切片的高斯自由场极限，不要求角流也有牛顿核尺度极限。角流 $I$ 的记号及真实扭角密度 $\varphi_h$ 见[镜像质量墙](wall.md#输入与结论)。

## 物理层的磁迹

以 $a_R=H(R)$，对缝的两侧相邻层定义
$$
 W_{R,\pm}(f)=\frac1{\sqrt{R^3 a_R}}\sum_z f(z/R)\cdot s_{t_\pm,z},
 \qquad t_-=0,\quad t_+=1 ,
$$
其中 $f$ 为切向实二分量光滑紧支测试。两层在未扭转律下共同趋于同一高斯迹 $\Gamma$，两颜色独立、协方差 $k(y)=1/(8\pi |y|)$。确实，[共同平台](step.md#磁谱平方泡与共同平台)给体积磁窗的高斯极限及逐点式 (14)。同处的上界 $H(s)\le C\sqrt{R/s}A(R)$ 和格点压缩给 $R g(x)/a_R\le C_L (R/(1+|x|))^{3/2}$ 于 $|x|\le LR$。此奇性在切平面上局部可积。把每层窗换成宽度 $d$ 的物理时间平均，二阶差在先送 $R\to\infty$ 再送 $d\downarrow0$ 时趋零。这由二点配对中切向距离小于 $\epsilon$ 的统一 $O(\epsilon^{1/2})$ 及其余部分的连续性给出。高斯一侧同理。

记 $h_R(z)=h(z/R)$。沿子列，按 $\varphi_{h_R}$ 加权的次概率律下两侧磁迹有共同极限 $\mathcal L$。只需在可数测试上取对角列。[真实扭角的切面 Cauchy–Schwarz](wall.md#真实扭角下的磁记录)给每个边缘相对普通极限迹律 $\mu$ 的密度 $L^2(\mu)$ 范数至多一。实际上对任一侧的有界连续柱函数 $D$，另一侧取一，即得 $|E[\varphi_{h_R}D]|\le\|D\|_2$；这也保证紧性。

## 缝上的匹配

令 $R_h$ 为逐点转角 $h$ 的二维正交矩阵。尽管扭角的总配分比可以很小，仍有
$$
 E[\varphi_{h_R}|W_{R,+}(f)-W_{R,-}(R_h f)|^2]
      \le C_f (R a_R)^{-1/2}.
\tag{2}
$$
这里旋转在测试上，因子正负号由 (1) 对应的 $\cos(\theta_{1,z}-\theta_{0,z}+h_R(z))$ 约定决定。

先在有限横截面的无限时间真空圆柱上证明。记 $V$ 为单点竖边转移的张量积，$B$ 为同层边的指数，$T=e^{B/2}Ve^{B/2}$，$\lambda=\|T\|$，$A_0=T/\lambda$，$\Omega$ 为单位正顶向量。置
$$
 S=V^{1/2}e^{B/2}/\sqrt\lambda,\qquad
 \psi=S\Omega,qquad U f_0(s)=f_0(R_{-h_R}s).
$$
$S^*S=A_0$，$U$ 是酉算子并与 $V$ 对易。加扭角的一步转移正是 $S^*US$。对任意实线性自旋乘子 $W=\sum_z c_z\cdot s_z$ 写 $W'=UWU^*$。对上方层任一乘子 $F$，加权配对的差为
$$
 E[\varphi_{h_R}(W_+-W'_-)F_+]
  = \langle (L_{W'}^*-L_{W'})\psi, U S F\Omega\rangle,\qquad
 L_{W'}=V^{1/2} W' V^{-1/2}.
$$
由 $L_W S=SW$ 及 $U L_W U^*=L_{W'}$ 即得。在下方有附加乘子时用伴随同理。无界逆的使用可先在有限 Fourier 和上核对，再用[一步逆转移](flux/generator.md#一步逆转移)保证以下二阶型有限。

有
$$
 \|(L_{W'}^*-L_{W'})\psi\|^2
 =\langle W'\Omega,(A_0^{-1}+A_0-2)W'\Omega\rangle
 \le C\sum_z |c_z|^2 .
\tag{3}
$$
等式来自 $V e^{B/2}\Omega=\lambda e^{-B/2}\Omega$。最后用 $u^{-1}+u-2\le u^{-1}-u$ 于 $0<u\le1$，再用[同层能量矩](flux/cone.md#同层磁多项式的精确能量矩)的有限截面证明。不同位置在 $A_0^{-1}-A_0$ 的实对称型中交叉为零，单点由逆转移估计一致有界。以上常数不依赖横截面或扭角。

取 $W=W_{R,+}(f)$ 所用乘子，分别令附加乘子为上方 $W$ 及下方 $W'$，两式相减。由 $\|SF\Omega\|\le\|F\Omega\|$，送自由横截面穷竭后，右端至多为 $C_f(Ra_R)^{-1/2}$ 乘未扭转的两层乘子二阶范数和，即得 (2)。固定格距的所有加权配对在此只含有限层的有界连续局部函数。由 $A(R)\gtrsim R^{-1/2}$ 及 $a_R/A(R)\to1$，右边趋零。故在 $\mathcal L$ 下必有
$$
 \Gamma_+=R_{-h}\Gamma_- .
\tag{4}
$$

## 迹律在非恒定转角下互奇异

直接给出区分统计量。取平面内任一单位坐标向量 $e$，使 $\partial_e h$ 不恒零。令 $v=\partial_e h$，$\rho$ 为光滑紧支径向概率密度，$\rho_d(y)=d^{-2}\rho(y/d)$。对二分量场 $Y$ 写
$$
 F_d(Y)=d\int v(x)\det(Y_d(x),\partial_eY_d(x))\,dx,
 \qquad Y_d=\rho_d*Y .
$$
若 $Y=R_\alpha\Gamma$，其中 $\alpha=0$ 或 $-h$，则
$$
 \lim_{d\downarrow0} EF_d(Y)
 =c_\rho\int v\,\partial_e\alpha,\qquad
 c_\rho=\frac1{8\pi}\iint\frac{\rho(u)\rho(w)}{|u-w|}\,du\,dw>0 .
$$
事实上未平滑时两点行列式期望为 $2k(x-y)\sin(\alpha(y)-\alpha(x))$。取两点 $x-du,x-dw$，对角度差作一次 Taylor，积分 $\rho(u)\partial_e\rho(w)(u-w)_j/|u-w|$。对 $w$ 分部积分，再用径向对称，结果为 $\delta_{ej}$ 乘上式双积分的一半。积分奇性在平面上可积。

若 $0<d\le r\le1$，则
$$
 |\operatorname{Cov}(F_d(Y),F_r(Y))|\le C d/r .
$$
对两端平滑核分别施零次或一次导数，阶数为 $m,n$，交叉二点绝对值至多 $C(|x-y|+r)^{-1-m-n}$。在距离大于支撑半径和的两倍时用未平滑核导数；较近时把小尺度一端的导数移至大尺度平滑核与光滑转角因子，利用 $1/|x|$ 的局部积分。Wick 法则使协方差中只留双交叉项，故上界为 $Cdr\int_{\mathbb R^2}(|z|+r)^{-4}dz$。于是 $n^{-1}\sum_{j=1}^n F_{2^{-j}}$ 的方差为 $O(1/n)$。沿 $n=2^m$ 几乎处处收敛至各自的均值极限，两个极限不同，故 $\mu$ 与 $R_{-h}\mu$ 互奇异。

结合 (4) 和两个边缘的绝对连续性，$\mathcal L$ 只能是零测度。所有子列总质量都趋零，证明 (1)。对每个固定 $u\ne0$ 可用 $uh$，故 $\sum_z h_R(z) I_{b_z}$ 模任一固定正周期都趋于均匀分布。先取周期远大于给定有界区间，再令周期趋无穷，得到逃逸结论。

## 谱量的解释

在单层取特征函数会混合全部法向动量。由[纯横向谱上界](step.md#从平面绝对和到各向点态上界)和守恒，面谱 $D(q)=\int\widehat K_{00}(\omega,q)\,d\omega/(2\pi)$ 满足
$$
 0\le D(q)\le C\left[
 |q| b(1/|q|)+ |q|^2\int_1^{1/|q|} b(s)\,ds\right],\qquad 0<|q|<1/2 .
$$
在 $|\omega|\le |q|$ 用横向支配，在较大频率处用 $\widehat K_{00}(\omega,q)\le C |q|^2 b(1/|\omega|)/\omega^2$。故平滑缝方差至多为 $C_h(1+\int_1^R b(s)ds)$。具体地代入 Fourier 窗的任意幂快速衰减，$|q|<1/R$ 时还用 $b$ 的单调性控制积分的增量。因而逃逸强迫积分发散，不能只由此推出 $R b(R)$ 发散。这里的阻碍是单层高频贡献。
