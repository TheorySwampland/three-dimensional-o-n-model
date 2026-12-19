# 中性压强差与逐点条件扭矩

沿用[零角压强差](force.md)的记号。横截面 $B_R=[-4R,4R]^2\cap\mathbb Z^2$ 有 $M$ 个点，侧面自由，时间步为原格点的一层。角积分用概率 Haar 测度 $d\sigma(\theta)=d\theta/(2\pi)$。传递核为

$$
K(x,y)=\exp\!\left(\frac{U(x)+U(y)}2+
 \beta\sum_{i\in B_R}\cos(x_i-y_i)\right),\qquad
U(x)=\beta\sum_{\langle i,j\rangle\subset B_R}\cos(x_i-x_j).
$$

记 $\lambda_0$ 为最大特征值，$\psi_0>0$ 为相应的单位特征函数。两端都固定为角零时 $Z_j(0)=K^j(\mathbf0,\mathbf0)$。定义

$$
D_j=\log\frac{Z_j(0)}{\lambda_0^j\psi_0(\mathbf0)^2},
\qquad
\Pi_j=p+f_j-f_{j+1}
 =\lim_{R\to\infty}\frac{D_j-D_{j+1}}{M},
$$

其中 $p=\lim_R M^{-1}\log\lambda_0$，$f_j=\lim_R M^{-1}\log Z_j(0)$。下文使用 $\Pi_j$ 非负且递减，以及[同页](force.md)在亚临界温区给出的刚度判据。以下有限截面等式独立于那个判据。

## 单步相对熵

取 $n\ge2$。在时间 $0,\ldots,2n+1$ 的两端零角柱中，记第 $n,n+1$ 层为 $X,Y$，联合律为 $\nu$。给定 $X=x$，把 $Y$ 的条件律记为 $Q_x$。另一个条件律 $P_x$ 是同一自由横截面的无限长平稳柱中，已知上一层为 $x$ 后下一层的分布。它也可以从右侧取自由末端、令自由末端趋于无穷得到。定义

$$
\mathcal H_n(R)=
\int \mathrm{KL}(Q_x\Vert P_x)\,\nu_X(dx),
\qquad
\mathrm{KL}(Q\Vert P)=\int\log(dQ/dP)\,dQ .
$$

有精确夹逼

$$
 D_{2n+1}-D_{2n+2}\ \le\ \mathcal H_n(R)\ \le\ D_{2n}-D_{2n+1}.
 \tag{1}
$$

证明如下。记 $d\omega$ 为层上的乘积 Haar 概率测度，令

$$
\pi(dx)=\psi_0(x)^2\,dx,\qquad
P_x(dy)=\frac{K(x,y)\psi_0(y)}{\lambda_0\psi_0(x)}\,dy,
\qquad
h_j(x)=\frac{K^j(\mathbf0,x)}{\lambda_0^j\psi_0(\mathbf0)\psi_0(x)}.
$$

这里 $dx,dy$ 均取 $d\omega$。有限截面上核连续且严格正，最大特征值单重，末端向量与 $\psi_0$ 的内积为正，故长幂给出上述平稳柱。令 $P$ 作用于函数，直接相乘有 $Ph_j=h_{j+1}$ 及 $\int h_i h_j\,d\pi=e^{D_{i+j}}$。于是

$$
\begin{aligned}
\nu(dx,dy)&=e^{-D_{2n+1}}\pi(dx)P_x(dy)h_n(x)h_n(y),\\
\nu_X(dx)&=e^{-D_{2n+1}}h_n(x)h_{n+1}(x)\pi(dx),\\
Q_x(dy)&=P_x(dy)\,h_n(y)/h_{n+1}(x).
\end{aligned}
$$

因 $\nu$ 对换两层不变，$\mathcal H_n(R)=\mathbb E_{\nu_X}\log(h_n/h_{n+1})$。比值及其倒数在 $\nu_X$ 下的均值分别为 $e^{D_{2n}-D_{2n+1}}$ 和 $e^{D_{2n+2}-D_{2n+1}}$。各用一次 Jensen 不等式得到 (1)。特别地

$$
 \Pi_{2n+1}\le \liminf_R\mathcal H_n(R)/M
 \le \limsup_R\mathcal H_n(R)/M\le \Pi_{2n}.
 \tag{2}
$$

## 只读一个自旋的条件扭矩

给第 $n+1$ 层任取一个确定的格点顺序。对该层的点 $u$，共同条件 $b$ 为整层 $X$ 及 $Y$ 中在 $u$ 之前的角。用 $\nu$ 产生 $b$，在相同 $b$ 下分别从 $Q_x,P_x$ 取 $\theta_u$ 的条件密度 $q_b,p_b$，均相对 $d\sigma$。两种后续模型都用各自的正连续条件密度，故即使历史来自另一个模型，以下条件期望仍有确定的版本。固定 $\theta_u=\theta$ 以后，用 $\langle\cdot\rangle_{Q,b,\theta}$ 和 $\langle\cdot\rangle_{P,b,\theta}$ 表示两者的条件期望。令 $N_u$ 为 $u$ 尚未给定角度的近邻，即同层的后续近邻和下一层的轴向近邻。定义

$$
J_b(\theta)=\sum_{z\in N_u}\left[
 \langle\sin(\theta_z-\theta)\rangle_{Q,b,\theta}
 -\langle\sin(\theta_z-\theta)\rangle_{P,b,\theta}
 \right].
$$

每项只需未给定近邻的两个自旋分量的条件均值。这里把键强 $\beta$ 留在 $J_b$ 外。对 $\theta$ 求导，两个图已固定近邻的贡献逐项抵消，得到

$$
\partial_\theta\log(q_b/p_b)=\beta J_b(\theta).
\tag{3}
$$

有限柱中求导只涉及至多六条键。无限柱中也可先给定除 $u$ 外所有自旋，使用单点 Gibbs 条件律后再对剩余近邻积分，其密度及一阶导数有统一上界，所得同为 (3)。侧壁缺失的边在两图中同时缺失。因 $n\ge2$，$u$ 没有直接接到右端固定层的键。

对零均值圆周函数写

$$
\widehat J(k)=\int e^{-ik\theta}J(\theta)\,d\sigma(\theta),
\qquad
\|J\|_{\dot H^{-1}}^2=\sum_{k\ne0}\frac{|\widehat J(k)|^2}{k^2}.
$$

式 (3) 保证 $J_b$ 的零模消失。对任意 $0<\beta\le\beta_\chi$，一致有

$$
 \mathrm{KL}(q_b\Vert p_b)\asymp
 \operatorname{Var}_{\sigma}\!\left(\log(q_b/p_b)\right)
 =\beta^2\|J_b\|_{\dot H^{-1}}^2 .
 \tag{4}
$$

事实上，单点给定全部近邻后密度为 $e^{h\cdot s(\theta)}/I_0(|h|)$，其中 $s(\theta)=(\cos\theta,\sin\theta)$，$|h|\le6\beta$。部分条件化仅取这类密度的概率混合。于是 $q_b,p_b$ 均在 $[e^{-12\beta_\chi},e^{12\beta_\chi}]$。置 $r=q_b/p_b$，由 $r\log r-r+1\asymp(r-1)^2$ 得

$$
 \mathrm{KL}(q_b\Vert p_b)\asymp \operatorname{Var}_{p_b d\sigma}(r)
 \asymp \operatorname{Var}_{\sigma}(\log r).
$$

最后一步把方差写成两个独立样本之差的平方均值的一半，同时使用密度比较和 $\log$ 在 $r$ 的值域上导数的正上下界。再用 (3) 和 Parseval 即证 (4)。

记

$$
 \mathcal J_n(R)=\frac{\beta^2}{M}\sum_{u\in Y}\mathbb E_{b\sim\nu}\|J_b\|_{\dot H^{-1}}^2 ,
 \qquad
 \mathcal L_n(R)=\frac{\beta^2}{M}\sum_{u\in Y}\mathbb E_{b\sim\nu}\|J_b\|_{L^2(d\sigma)}^2 .
$$

对 $Q_x,P_x$ 按上述顺序用相对熵链式法则，再平均 $x$，有

$$
 \mathcal J_n(R)\asymp \frac{\mathcal H_n(R)}M
 =\frac1M\sum_{u\in Y}\mathbb E_{b\sim\nu}\mathrm{KL}(q_b\Vert p_b).
 \tag{5}
$$

比较常数不依赖顺序、截面、$n$ 或历史。故结合 (2) 与[中性压强差判据](force.md)，临界刚度一致有界等价于

$$
 \boxed{\displaystyle
 \sup_{0<\beta<\beta_\chi}\sup_{n\ge2}
 n^3\limsup_{R\to\infty}\mathcal J_n(R)<\infty .}
 \tag{6}
$$

可先固定任意一套顺序使用 (6)，也可对所有顺序取上确界。逆向只得到奇指标 $\Pi_{2n+1}$ 的界时，由递减性控制下一偶指标即可，有限个小指标由有界键能控制。这里先固定 $\beta,n$ 令自由截面增长，随后要求亚临界一致。临界温度的作用在所引判据中，有限截面相对熵恒等式本身对任意有限正温度参数都成立。

## 直接取扭矩均方的代价

常数 $c,C>0$ 只依赖 $\beta_\chi$。对任意整数 $K_*\ge1$ 有

$$
 \mathcal J_n(R)\le \mathcal L_n(R)
 \le C(1+K_*^2)\mathcal J_n(R)+C e^{-cK_*\log(K_*+1)}.
 \tag{7}
$$

第一式由零模消失。第二式中，利用上述混合表示和 Bessel 级数，对 $k\ge1$ 及 $a=q_b,p_b$ 有

$$
 |\widehat a(\pm k)|\le I_k(6\beta_\chi)
 \le e^{9\beta_\chi^2}\frac{(3\beta_\chi)^k}{k!}.
$$

密度一阶导数亦一致有界。故写 $d=q_b-p_b$，用 (3) 得

$$
 \beta^2\|J_b\|_2^2\le C\big(\|d\|_2^2+\|d'\|_2^2\big)
 \le C(1+K_*^2)\|d\|_2^2+C e^{-cK_*\log(K_*+1)} .
$$

末步在 $|k|\le K_*$ 用 Parseval，余下的 $k^2|\widehat d(k)|^2$ 用阶乘尾求和。由 (4) 的证明有 $\|d\|_2^2\asymp\mathrm{KL}(q_b\Vert p_b)$。逐点平均即得 (7)。

因此若能在 (6) 中直接把 $\mathcal J_n$ 换成 $\mathcal L_n$ 并证明相同上界，也足以完成目标。反向在 (7) 取 $K_*=\lceil C_0\log n/\log\log n\rceil$，对足够大的 $n$ 及足够大的常数 $C_0$，(6) 推出

$$
 \sup_{0<\beta<\beta_\chi}\limsup_{R\to\infty}\mathcal L_n(R)
 \le \frac C{n^3}\left(\frac{\log n}{\log\log n}\right)^2 .
$$

本页未证明 (6) 所需的三次衰减。缺少的估计已具体化为在同一层逐点给定一部分真实自旋后，远端钉扎与自由延伸造成的近邻条件均值差。
