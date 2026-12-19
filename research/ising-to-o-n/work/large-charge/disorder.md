# 相位曲率的温度下界和一荷能量的逐边导数

[逐边平方公式](harmonic.md)给出的上界中，邻点同号二荷响应是乘子。这里给出相应的下界，二荷响应出现在分母。零场版直接给出四腿行列式与能量导数的比较。最后将它用于题设自由柱的一荷谱。不要求先有大尺度极限。

## 两个投影

取有限铁磁 XY 图，普通边强度 $J_{ij}\ge0$，每个标签 $a$ 以场 $h_x^a\ge0$ 接到点 $x$，所有标签初始角均为零。记
$$
 h_x=\sum_a h_x^a,\quad X_i=\cos\theta_i,\quad Y_i=\sin\theta_i,\quad
 m_i=\langle X_i\rangle,\quad K(i,x)=\langle Y_iY_x\rangle,\quad
 S=\langle\cos(\theta_i-\theta_j)\rangle,\quad
 H=\langle\cos(\theta_i+\theta_j)\rangle .
$$
给定复数速度 $f_a$，置
$$
 w_x=\sum_a h_x^a f_a,\quad U=K w,\quad
 \mathcal V=\tfrac12\sum_{a,b} (h^a)^{\mathsf T}K h^b |f_a-f_b|^2,
 \qquad
 I=\left\langle\sin(\theta_i-\theta_j)\sum_x w_xY_x\right\rangle,\quad
 B=m_jU_i-m_iU_j .
$$
实速度下 $\mathcal V$ 是改变标签角的曲率，$J_{ij} I$ 是[通过边的流](../lee/phase/flow.md)。对任一普通边，
$$
 \boxed{\qquad
 \begin{pmatrix}
 S&m_i m_j&I\\
 m_i m_j&H&B\\
 \bar I&\bar B&\partial_{J_{ij}}\mathcal V
 \end{pmatrix}\succeq0 .
 \qquad}                                                             \tag{1}
$$
例如在分母严格正时，
$$
 \partial_{J_{ij}}\mathcal V\ge
 \frac{|B|^2}{H}
 +\frac{|I-m_i m_j B/H|^2}{S-m_i^2m_j^2/H}.
$$
单独的第一项只需 $H>0$。由 $m=Kh$，对有正磁化的两端它等于
$(m_i m_j)^2|U_i/m_i-U_j/m_j|^2/H$。若 $H=0$ 则 $B=0$，把单独的第一项读成零。

**证明。** 在两份独立样本中写 $\theta=x+y,\ \theta'=x-y$。此满射保持归一化 Haar 测度。令 $Z$ 是单份配分函数，把普通边与标签边统记作 $e$，耦合 $J_e$ 包括 $h_x^a$，$D_e x$ 在标签边上为该格点的角。写
$$
 c_n=\prod_e(2J_e)^{n_e}/n_e!,\quad
 P_n(x;t)=\prod_e\cos(D_e x-t f_e/2)^{n_e},
$$
其中普通边 $f_e=0$，标签边取对应 $f_a$。在测度 $c_n/Z^2$ 下以 $n$ 为变量取内积，第一项共轭。取三个向量
$$
 A_\mp(n)=\int\cos(x_i\mp x_j)P_n(x;0)\,dx,\qquad
 D(n)=2\left.\frac{d}{dt}\int\sin(x_i-x_j)P_n(x;t)\,dx\right|_{t=0}.
$$
由双份展开有 $\|A_-\|^2=S,\ \|A_+\|^2=H$，且
$\langle A_-,A_+\rangle=m_i m_j$，最后一式来自
$\cos(x_i-x_j)\cos(y_i+y_j)$ 的两项分别是 $\cos(\theta_i-\theta'_j)$ 与 $\cos(\theta'_i-\theta_j)$ 的一半。由[逐边平方公式 (1)](harmonic.md)或其中普通边正弦积分的二次展开，$\|D\|^2=\partial_{J_{ij}}\mathcal V$。复数速度在这里按实虚两部分线性延拓，范数平方相加。

为核实交叉项，$D$ 中微分是把一条标签副本换为正弦再乘该标签的速度。取内积后把该副本扣出，$n_e c_n=2h_x^a c_{n-\mathbf1_e}$。故
$$
 \langle A_\mp,D\rangle=
 2\sum_u w_u\,\mathbb E\left[\sin(x_i-x_j)\cos(y_i\mp y_j)\sin x_u\cos y_u\right],
$$
期望为双份同场。用交换 $x,y$ 的对称性和各角层独立反号的对称性，可将右侧改写为
$$
 \sum_u w_u\,\mathbb E\left[
 \big(\sin(x_i-x_j)\cos(y_i\mp y_j)+\sin(y_i-y_j)\cos(x_i\mp x_j)\big)Y_u\right].
$$
取减号时括号是 $\sin(\theta_i-\theta_j)$，取加号时恰是
$Y_i X'_j-Y_j X'_i$，其中 $X'_i=\cos\theta'_i$。两份独立给出 $I,B$，证毕。等价地，在[带标记腿的写法](harmonic.md)中，$d=\sum_\alpha f_{a(\alpha)}(p_{i\alpha}-p_{j\alpha})$ 满足 $[(1+p)d]_{ij}=I$ 和 $[(1-p)d]_{ij}=B$。

## 齐次正场

在 $\mathbb Z^3$ 上先取有限自由盒，最近邻耦合 $b$，固定齐次场 $h>0$。取自由穷竭极限，记
$$
 M_b=\langle X_0\rangle,\qquad H_b=\langle\cos(\theta_0+\theta_{e_1})\rangle,
 \qquad \rho_b=\tfrac12h^2\sum_z z_1^2 K_b(0,z).
$$
对 $0<b_0<b_1<\infty$ 有
$$
 \boxed{\qquad \rho_{b_1}-\rho_{b_0}\ge
 \int_{b_0}^{b_1}\frac{M_b^4}{H_b}\,db .\qquad}                       \tag{2}
$$
给每个格点独立标签并取 $f_x=x_1$。在有限盒对 $b$ 积分时仅保留第一坐标的边，用 (1) 的 $|B|^2/H$ 项。由 $m=Kh$，
$U_i-i_1 m_i=h\sum_x(x_1-i_1)K(i,x)$，固定 $b,h$ 时这个量在深内点趋于零，由[正场指数衰减](../lee/screen.md)与极限核的反射对称性即得。故在边 $j=i+e_1$ 上 $B\to -M_b^2$，$H\to H_b>0$。除以体积取极限，两端曲率由相同的衰减收敛，在非负积分中用 Fatou 即可。

## 零场四腿

有限零场铁磁图中用 $C(\ell)=\langle\exp(\mathrm i\ell\cdot\theta)\rangle$，格点名也表示单位整数荷，$G_{ij}=C(i-j)$。对任意四点有
$$
 \boxed{\quad
 2 C(i+j-x-y)\,\partial_{J_{ij}}G_{xy}
 \ge (G_{ix}G_{jy}-G_{iy}G_{jx})^2 .\quad}                             \tag{3}
$$
可在零耦合处读右导数。为直接保留混合二荷，采用如下通用 Gram 矩阵。对若干逐点模二相同的整数向量 $v_a$，
$$
 L_{ab}=C((v_a+v_b)/2)\,C((v_a-v_b)/2)
$$
半正定。事实上双份角代换给出向量
$n\mapsto\int e^{\mathrm i v_a\cdot x}P_n(x;0)\,dx$ 的 Gram 表示，积分因反号为实数，测度同 (1)。这里 $P_n$ 只含普通边。

令 $v_1=i-j+x-y,\ v_2=j-i+x-y,\ v_3=i+j-x-y$。前两个向量之差的范数平方为
$$
 C(v_1)+C(v_2)-2G_{ij}G_{xy}=2\partial_{J_{ij}}G_{xy}.
$$
与第三个向量的内积是 $G_{iy}G_{jx}-G_{ix}G_{jy}$，得 (3)。这个证明也允许把 $x,y$ 换为任意整数荷向量，只须把 $G_{ab}$ 一律读作 $C(a-b)$。

## 自由柱的一荷能量

固定有限连通横截面 $B_R$，时间边与截面内边均取正耦合，沿时间重复。用[真实转移](../lee/spectrum.md)的 $K_R,\lambda_q,\psi_q,E_q$，其中 $\psi_q$ 为 Fourier 系数正的单位首向量。对横向点 $z$，令 $J_z$ 为该点沿时间重复的整类轴向边的耦合，记
$$
 a_z=\langle\psi_1,z_z\psi_0\rangle,\qquad
 O_z=\langle\psi_1,z_z^2\psi_{-1}\rangle,\qquad z_z(\omega)=e^{\mathrm i\omega_z}.
$$
令 $G_z$ 是无穷长柱真空中该类边的点积。则
$$
 \boxed{\quad
 -\partial_{J_z} E_1\ge
 2G_z\sinh^2(E_1)\frac{a_z^4}{O_z} .\quad}                             \tag{4}
$$
在题设 $\beta_\chi$ 下 $G_z$ 可由仅留该边得到与 $R,z$ 无关的正常数下界。这给出[逐边变分界 (2)](../lee/density.md)中一荷非负导数的定量下界。

具体取时段 $[-N,N]$ 的柱，侧壁自由，端面自旋积分，端层横边半权。用
$x=(-N,o),\ y=(N,o),\ i=(0,z),\ j=(1,z)$，$o$ 为任一固定横向点。固定截面后先令 $N\to\infty$。在 (3) 两侧除以 $G_{xy}^2$。两端到中部的长幂取各自首投影，有
$$
 \frac{G_{ix}G_{jy}-G_{iy}G_{jx}}{G_{xy}}\longrightarrow 2a_z^2\sinh E_1,\qquad
 \frac{C(i+j-x-y)}{G_{xy}}\longrightarrow
 L_z=\frac{\langle\psi_1,z_z K_R z_z\psi_{-1}\rangle}{\lambda_1}>0 .
$$
第一式中两项的时间长度和分别是 $2N-1,2N+1$。第二式左右长段分别传递共轭的一荷，中央的一步完整保留。各端荷与端函数的正重叠在分母约去。类似地，将中央两腿都放在 $i$ 或都放在 $j$，所得比值均趋于 $O_z$。

同一极限中 $(\partial_{J_{ij}}G_{xy})/G_{xy}\to-\partial_{J_z} E_1$。事实上只在中央一步把 $K_R$ 换成 $\partial_{J_z}K_R$，带荷和真空分别给出
$\langle\psi_q,(\partial_{J_z}K_R)\psi_q\rangle/\lambda_q$，$q=1,0$，两者之差正是所称导数，因首值单重。由 (3) 得 $-\partial_{J_z}E_1\ge2a_z^4\sinh^2(E_1)/L_z$。

最后由上节 Gram 矩阵的二阶主子式，
$C(\ell+d) C(\ell-d)\ge C(\ell)^2 C(d)^2$。取 $\ell=i+j-x-y,\ d=i-j$，除以 $G_{xy}^2$ 再取极限，得 $O_z\ge G_z L_z$，即 (4)。

以上估计在任意正耦合下成立。临界点可在 (2) 取 $b_1=\beta_\chi$ 及使用[零剩余刚度](../continuity/onset.md)，这时 $h\downarrow0$ 有整个温度积分趋零。单用此积分没有给出临界端点的幂次上界，(4) 也尚不能排除大量电荷的近线性谱。
