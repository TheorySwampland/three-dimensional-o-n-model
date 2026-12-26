# 软钉粗标量的平面波响应

**研究推导，待复核。** 沿用[小正频率](twist.md#线性相位和结论)和[未折叠经典站能量](action.md#尺度与结论)，粗环面边长 $n$，$s=5^{N-h}$，$m=\sqrt{2B}\,g$。本页只算一个确定的实高斯积分。标量的两个实分量组成一个单位电荷复标量。$a$ 为粗格距，固定实向量另记 $b$。

## 自由角核与线性方程

对实际角表 $A$ 定义两个实分量的矩阵
$$
     H(A)=\sum_q \partial_Y^2\mathcal E_q(0,A)+m^2 I,\qquad
     H=H(0),\qquad G=H^{-1}.
$$
这里使用经典能量，包括细格的负质量，$m^2 I$ 只加在终点。$H$ 和[逆测试](inverse.md)使用的矩阵不同。对 $|b|\le1$，取一轴 $j$ 和该轴的非零周期动量 $p$，$0<|p|\le m$。记
$$
  W_{x,i}=b_i e^{ipx_j},\qquad Q_p=H'(0)[W],\qquad
  D_p=H''(0)[\bar W,W] .
$$
实矩阵的方向导数对测试作复线性延拓。记归一的高斯角响应为
$$
         \mathcal P_n(p,b)=\frac1{2n^3}
              \operatorname{Tr}\big(D_pG-Q_p^*GQ_pG\big).            \tag{1}
$$
若测试为实表，这是 $n^{-3}$ 乘负对数配分的角二阶导数。复表则对实虚两份方向相加。经典常数和纯 Maxwell 部分均不在这个高斯积分内。

由[合并软钉的无质量核](../gauge/green.md#粗协方差和插值)，$H$ 在两个分量上是同一个平移不变实核，且
$$
 H=A_s+m^2I+E,\quad |E(x,y)|\le C a^2 e^{-c d(x,y)},\qquad
 c(D^*D+m^2)\le H\le C(D^*D+m^2).
$$
$A_s$ 为零质量核，$D$ 是普通差分。此处 $a^2=o(m^2)$。按[站项导数](action.md#局部导数与纯角项)，各固定阶角导数核在两标量坐标和所读键间有统一可和指数尾。全局旋转使矩阵与每站的四分之一转动 $J_0$ 交换，电荷共轭使奇数次角导数为实空间核乘 $J_0$，偶数次为实空间核乘单位阵。$Q_p$ 对两标量指标按实坐标转置对称，其 $J_0$ 前的空间核反对称。

取唯一解
$$
                      H F_p+F_p H=Q_p .                             \tag{2}
$$
它对实坐标转置仍对称。若 $Z$ 的律为协方差 $G$ 的中心高斯，则 $F_p Z$ 是角二次读数 $Z^{\mathsf T}Q_p Z/2$ 的[梯度方程](inverse.md#边界上的梯度方程)在整空间中的解，因为线性向量上有 $\mathcal L(F_p Z)=F_p H Z$。等价地，
$$
  \operatorname{Tr} F_p^* Q_p G
      =\operatorname{Tr}(F_p^*F_p+F_p^*H F_pG)
      =\tfrac12\operatorname{Tr} Q_p^*GQ_pG .                      \tag{3}
$$
第一式由 (2)，第二式把 $H$ 正交对角化，在两个频率槽换位取平均即可。

## 解的一致界

设 $P_E$ 为任意站集 $E$ 的投影。以下常数独立于 $s,m,b$，用 $nm\ge1$。有
$$
 \begin{aligned}
 \|F_p\|&\le C/m,\qquad
        \|H^{1/2}F_p\|+\|F_pH^{1/2}\|\le C,\\
 \sup_x\|(F_p G F_p^*)_{xx}\|&\le C/m,\qquad
       \|P_E F_p\|_{\mathfrak S_4}^4\le C|E|/m,\\
              \|F_p(x,y)\|&\le C m^{-5} e^{-c m d(x,y)} .
 \end{aligned}                                                     \tag{4}
$$
写 $\lambda(k)$ 为 $H$ 的单分量乘子。共同平移两端，$Q_p$ 只乘平面波相位，故将 $k$ 送到 $k+p e_j$，而 (2) 中的除数为 $\lambda(k)+\lambda(k+p e_j)$。分子范数至多 $C(|k|+|p|)$，因在 $k=p=0$ 由平移不变和空间反对称为零，逐个位置乘子与一的差由指数矩控制。$|k|$ 按最近的周期代表取。由 $\lambda(k)\asymp m^2+|k|^2$ 得第一行。第二行第一项由[三维频率和](trace.md#线性源与三维迹)对 $(|k|^2+m^2)^{-2}$ 求平均。第二项用 $F_pF_p^*\le CG$ 及 $\operatorname{Tr}[(P_E G P_E)^2]\le C |E|/m$。

第三行可在矩阵对的坐标空间对 $X\mapsto H X+XH$ 应用[指数共轭](inverse.md#不随体积增长的粗界)。以所读 $(x,y)$ 为中心，乘权 $e^{-c m(d(x,v)+d(y,w))}$ 到矩阵坐标 $(v,w)$。共轭后对称部分仍至少 $c'm^2$，因为核有统一指数矩，加权对称误差由 $\cosh-1$ 给出。源矩阵满足 $|Q_p(v,w)|\le C e^{-c' d(v,w)}$。权中先提出 $e^{-c m d(x,y)/2}$，余下权的平方和的平方根至多 $C m^{-3}$，故得第三行。$G$ 本身有 $C m^{-2}e^{-c m d(x,y)}$ 界。

## 质量尺度的精确极限

取 $0<\eta<1$，令 $p$ 为最接近 $\eta m$ 的周期频率。则先送体积，再送 $N$，最后令 $h\to\infty$，有
$$
     \boxed{\quad
       m^{-1}\mathcal P_n(p,b)\ \longrightarrow\
         |b-b_je_j|^2\Pi_1(\eta^2),\qquad
       \Pi_1(x)=\frac1{2\pi}\int_0^1
                    \big(\sqrt{1+t(1-t)x}-1\big)\,dt .
       \quad}                                                       \tag{5}
$$
可以只取上述顺序的上、下极限，误差在 $|b|\le1$ 上一致。特别 $\Pi_1(x)/x\to1/(24\pi)$。

**规范等式。** [经典站能量的规范不变性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L32-L46)在零标量取二阶导，得到
$$
            H(A+D\lambda)=e^{-i\lambda}H(A)e^{i\lambda}
$$
按一个复分量读取。只需对足够小的实数据成立，新增质量与站点相位交换。故每个有限环面的对数行列式 Hessian 都消去实梯度，复化后也成立。$p\ne0$ 时 $e^{ipx_j}e_j$ 是梯度，故可删去 $b_j$。

固定 $s,h$，先取任意环面子列的局部系数极限。核到各槽有统一指数尾，所以可抽取逐点极限，Fourier 和与各固定阶频率导数由同一指数矩控制。$H$ 的极限为无限格的相应软钉核加 $m^2I$，由周期化得到，不需其它导数的极限唯一。此时常角 $t b$ 对应 $\lambda_x=t\,b\cdot x$。严格地说，在有限环面先取与线性函数在越来越大立方内一致、斜率有界的实表，在 $t=0$ 求导，固定两标量位置后按角槽的指数尾传给极限。由此常角的第一、二阶导数在频率侧分别为 $b\cdot\nabla\lambda(k)$ 和 $(b\cdot\nabla)^2\lambda(k)$。这里 $\lambda(k)$ 仍指 $H$ 的乘子。

**频率展开。** 在一个复分量上，记 $\Gamma(p,k)$ 为 $Q_p$ 把 $k$ 送到 $k+p e_j$ 的系数，$D_p$ 的乘子记作 $d_p(k)$。实坐标复化后两份共轭电荷的 $Q_p$ 只差一个负号，$D_p$ 相同，故 (1) 中的 $1/2$ 正被抵消。设 $k_\pm=k\pm p e_j/2$。按 Riemann 和取体积极限得
$$
         \int_{[-\pi,\pi]^3}
               \left\{\frac{d_p(k)}{\lambda(k)}
                     -\frac{|\Gamma(p,k_-)|^2}
                             {\lambda(k_-)\lambda(k_+)}\right\}
                                 \frac{d^3k}{(2\pi)^3}.             \tag{6}
$$
$p=0$ 时由上一段两个导数公式，整个积分为 $(b\cdot\nabla)^2\log\lambda(k)$ 的积分，即零。$d_p(k)$ 关于 $p$ 偶，因为两个方向槽对称。第二项的分子亦关于 $p$ 偶，由 $Q_{-p}=Q_p^*$。于是从 (6) 减去 $p=0$ 的同式，第一项的差为 $O(p^2)$。

在零频率附近，一致地有
$$
 \begin{aligned}
      \lambda(k)&=m^2+|k|^2+O(|k|^4+a^2),\\
      \Gamma(p,k_-)&=2b\cdot k
                 +O\big((|k|+|p|)^2+a^2|k|\big).
 \end{aligned}
$$
首式中二次项的系数来自[粗协方差公式](../gauge/green.md#粗协方差和插值)。在去掉细负质量时，$s p_s\mathcal L^{-1}p_s^*$ 的主频贡献为 $s^{-2}|\operatorname{avg}_{x\in[0,s)^3}e^{ik\cdot x/s}|^2/\widehat{\mathcal L}(k/s)$，故固定 $s$ 时乘 $|k|^2$ 趋一，其余折回频率在零点有界。对逆核使用实对称及统一指数尾，四阶误差对 $s$ 一致。负质量的核差及其固定阶频率导数均为 $O(a^2)$，一阶导数在零点为零。对第二式，$p=0$ 已由常角公式确定。另有 $\Gamma(p,k_-)=-\Gamma(p,-k_+)$，因一角导数在一个复分量上是纯虚反对称核的线性组合，按两标量位置换位即得。故居中后在 $k=0$ 恒为零。混合频率导数的一致界给所写余项。

**积分。** 第二项作差后，在 $|k|\ge2|p|$ 的绝对值至多 $C p^2/(m+|k|)^4$。用偶性及二阶导数界即可，因 $\Gamma$ 的大小至多 $C(|k|+|p|)$，$\nabla\lambda$ 至多 $C|k|$，两者固定阶导数有界。将 $k=m y$，取 $p=\eta m$。除以 $m$ 后，$|y|\ge R$ 的尾至多 $C\eta^2/R$，在有界区由上述展开传入积分，得
$$
 4\int_{\mathbb R^3}(b\cdot y)^2
     \left\{\frac1{(1+|y|^2)^2}
        -\frac1{(1+|y-\eta e_j/2|^2)(1+|y+\eta e_j/2|^2)}\right\}
                          \frac{d^3y}{(2\pi)^3}.
$$
此处 $b_j=0$。如[无质量平面波的计算](../gauge/vertex.md#无质量的键角二次型)，用 $\int_0^1(ta+(1-t)b')^{-2}dt=1/(ab')$ 合并第二项分母，沿 $e_j$ 平移。可先截在大球，平移的一阶边界积分由奇性为零，二阶代价 $O(R^{-1})$。沿 $b$ 方向分部积分后只需
$$
    \int\left(\frac1{1+|y|^2}-\frac1{M^2+|y|^2}\right)
                         \frac{d^3y}{(2\pi)^3}=\frac{M-1}{4\pi},
       \qquad M^2=1+t(1-t)\eta^2 .
$$
乘回 $2|b|^2$ 并对 $t$ 积分即得 (5)。此计算没有在零质量有限环面上求奇异的行列式。
