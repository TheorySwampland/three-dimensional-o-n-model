# 磁化阈值与自由态的红外估计

## 结论

沿用 [自由态的两尺度估计](../scale.md) 中最近邻铁磁 XY 模型、$G_\beta$、$Q_R$、$X_R$、$\beta_\chi$、$\beta_m$ 的定义。磁化 $m^+(\beta)$ 由先把盒外所有角固定为零、再令盒增长得到。下列推导暂以未独立复核的研究结果记录。

* 定义 $M_f^2(\beta)=\lim_{R\to\infty}|Q_R|^{-2}\sum_{u,v\in Q_R}G_\beta(u-v)$。极限存在且 $\inf\{\beta:M_f^2(\beta)>0\}=\beta_m$。
* 对每个 $0\le\beta\le\beta_m$，有 $M_f^2(\beta)=0$，且对所有 $1\le r\le R$，$X_R/R^2\le C X_r/r^2$，$G_\beta(x)\le C X_R/R^3$ 当 $|x|_\infty=R$。常数与 $\beta$ 无关。对 $\beta_\chi\le\beta\le\beta_m$，还有 $G_\beta(x)\ge c/(1+|x|_\infty)^2$。
* 在零场压强关于 $\beta$ 可微之处，自由态和固定角边界态的全部有限支撑 $O(2)$ 不变观测量相同，特别有 $M_f^2\ge (m^+)^2$。因此若压强在 $\beta_m$ 可微，则 $m^+(\beta_m)=0$。若发生跳跃，必有最近邻能量跳跃。
* 上述结论**未排除** $\beta_\chi<\beta_m$ 的中间区间。即使两端点不同，自由态在两个端点都具备同一组二点输入，且 [纪录尺度论证](../scale.md) 适用。

与 [Graham，附录 A](https://hexagonmath.org/pdf/2612.03136v1) 的脉络相关，那里用周期红外界和 $m^+=0$ 消除原子，随后用 $d\ge5$ 的平方可积性。以下只做自由态的谱测度推导，在三维处理滑动尺度，不要求平方可积。第二部分从有限图 Ginibre 正系数与方格几何给出边界态比较。

## 去掉绝对可和性条件

先固定 $\beta<\beta_m$。把自由盒外点与同一鬼点用无限强耦合合并，余弦关联由 Ginibre 单调性只增不减。具体在一个更大自由盒中把 $Q_r$ 外点全部合并，取合并极限等于把外点角度统一，由旋转对称再将共同角定为零；再取大盒极限。因此

$$
0\le G_\beta(x)\le m^+_r(\beta)\qquad (x\notin Q_r),
$$

其中 $m^+_r$ 是 $Q_r$ 中心的固定角磁化。由 $m^+_r\downarrow m^+=0$ 得 $G_\beta(x)\to0$。$G_\beta$ 为平移不变协方差核，设其 Bochner 谱概率测度为 $\mu$，约定 $G_\beta(x)=\int e^{ip\cdot x}\,d\mu(p)$。$M_f^2$ 就是 $\mu(\{0\})$，因为归一化立方体字符平均的模平方有界且逐点趋于原点指示函数。这一存在性论证对所有 $\beta$ 有效。

### 谱概率测度的盒构造

上述存在性只需 $G(0)=1$ 和 $G(x-y)$ 的正半定性，也适用于任意有限分量数的归一点积核。记 $B_r=\{0,\ldots,r-1\}^3$，在三维环面 $\mathbb T^3$ 的概率 Haar 测度上取密度
$
         f_r(p)=\frac1{|B_r|}
          \sum_{x,y\in B_r}G(x-y)e^{-\mathrm i p\cdot(x-y)} .
$
在有限正半定矩阵上用向量 $(e^{\mathrm i p\cdot x})_{x\in B_r}$ 即有 $f_r\ge0$。若 $G$ 是实协方差，可分别取余弦、正弦两份二次型相加。由字符正交，
$
     \int_{\mathbb T^3} e^{\mathrm i p\cdot k} f_r(p)\,\frac{dp}{(2\pi)^3}
         =G(k)\frac{|B_r\cap(B_r+k)|}{|B_r|}
         =G(k)\prod_{j=1}^3(1-|k_j|/r)_+ .
$
特别地总质量是一。紧环面上取概率弱聚点，每个固定 $k$ 的字符连续有界，上式给极限字符矩 $G(k)$。三角多项式一致稠密，故极限唯一。也可在每个 $r$ 用 $(\pi/r)\{0,\ldots,2r-1\}^3$ 上的均匀概率替代 Haar。正交条件改成 $x-y\equiv k\bmod 2r$，当 $|k|_\infty<r$ 时仍等价于 $x-y=k$。这一构造允许谱测度有原子。

### 条件一维谱

写 $p=(\omega,q)$，对后两个频率的边缘 $\nu$ 作测度分解 $d\mu=d\mu_q(\omega)\,d\nu(q)$。$\mu_q$ 为条件概率。置

$$
c_n(q)=\int e^{in\omega}\,d\mu_q(\omega).
$$

坐标反射对称性使它们为实数且 $c_{-n}=c_n$，均在同一满测集上成立。对 $h=0,1$、有限实向量 $b$、横向三角多项式 $P$，坐标时间 $0,-1/2$ 的反射正性给

$$
\int |P(q)|^2\sum_{i,j\ge0} b_i b_j c_{i+j+h}(q)\,d\nu(q)\ge 0 .
$$

先取有理 $b$，用三角多项式在 $L^2(\nu)$ 中稠密及 $|c_n|\le1$，再取可数交与连续延拓，得两族 Hankel 矩阵在 $\nu$ 几乎处处半正定。[两尺度估计的正压缩证明](../scale.md) 于是给唯一的 $[0,1]$ 上概率测度 $\rho_q$，$c_n(q)=\int t^n d\rho_q(t)$ 对 $n\ge0$ 成立。核的可测性来自矩的可测性与多项式一致逼近。由所有 Fourier 系数唯一确定有限测度，

$$
\mu_q=\rho_q(\{1\})\delta_0+
   \int_{[0,1)}\frac{1-t^2}{(1-t)^2+2t(1-\cos\omega)}
            \frac{d\omega}{2\pi}\,d\rho_q(t).
$$

原子系数的积分等于 $\lim_{n\to\infty} G_\beta(ne_1)=0$，故条件测度对 Haar 绝对连续。其密度随 $|\omega|$ 递减，乘 $\omega^2$ 后递增。对三个坐标分别成立。

这蕴含 $\mu$ 自身绝对连续。令 $m_i$ 为第 $i$ 个圆的归一化 Haar。先有 $\mu\ll m_1\otimes\mu_{23}$。由 $\mu\ll m_2\otimes\mu_{13}$ 投影得 $\mu_{23}\ll m_2\otimes\mu_3$，最后 $\mu_3\ll m_3$。这个步骤防止未受控制的横向奇异部分混入频率比较。

### 选择离轴代表

写 $\widehat G=f=d\mu/d(m_1\otimes m_2\otimes m_3)$。对任意 $\omega,\omega'\in(0,\pi)$ 且 $\omega\le\omega'$，上面的分解给出纵向切片的版本

$$
f(\omega',q)\le f(\omega,q)\le(\omega'/\omega)^2 f(\omega',q).
$$

此处把条件密度乘以 $\nu$ 的边缘密度，若边缘密度为零则取零函数。不同坐标的代表先只在乘积测度下几乎处处相同。逐个替换坐标，用 Fubini 得对几乎所有正八分区内的点对 $p,p'$，

$$
f(p)\le f(p')\prod_{i=1}^3 \max(1,p'_i/p_i)^2 .
$$

取两点小邻域的平均可把此式扩张到任意两个 Lebesgue 点。因总质量为一及独立符号对称性，有一个正且有限的 Lebesgue 点，故正八分区所有 Lebesgue 点均如此。对数在这些点上局部 Lipschitz，唯一延拓成连续代表。用符号对称得到离坐标平面的全局代表，坐标单调性与上述比值界都对该代表成立。

对 $x_1+x_2$ 为偶数的子格取坐标 $((x_1-x_2)/2,(x_1+x_2)/2,x_3)$。其谱测度是原谱的推前，角坐标为 $(p_1-p_2,p_1+p_2,p_3)$ 模 $2\pi$。其密度在这些角处为

$$
\tfrac12\left(f(p)+f(p+\pi(e_1+e_2))\right).
$$

在此子格沿第一坐标重做条件一维谱论证，所需镜面仍为整格合法镜面，轴向 $G_\beta(n,-n,0)\to0$。在 $0<p_i<\pi/2$ 且 $p_1+p_2<\pi/2$ 内，上式连续，故固定后两角时随 $|p_1-p_2|$ 递减的结论由几乎处处延及处处。若 $a,b,c>0$ 且 $a+b+c<\pi/2$，取 $0<\epsilon<\min(a,b,c)$，用移频项至多为原项及两次合并，得

$$
4 f(a,b,c)\ \ge\ 2 f(a+b-\epsilon,\epsilon,c)\
             \ge\ f(a+b+c-2\epsilon,\epsilon,\epsilon)
             \ge f(a+b+c,\epsilon,\epsilon).
$$

因此 $F(t)=\lim_{\epsilon\downarrow0}f(t,\epsilon,\epsilon)$ 对 $0<t<\pi/2$ 有限，按单调性也可延到 $0<t<\pi$。$F$ 递减且 $t^2F(t)$ 递增。在低频处 $F(|p|_1)/4\le f(p)\le F(|p|_\infty)$，上界在全部离轴点成立。由 [Fejér 核那一步](../scale.md) 原样得到 $X_r\asymp F(1/r)$ 与滑动红外界。若所有有限 $\beta$ 都有 $m^+=0$，则 $G_\beta(x)\lesssim |x|_\infty^{-1}$ 的常数与 $\beta$ 无关，然而固定足够大的 $x$ 时，由单调性和一条 $0\to x$ 路径上的低温极限可知 $G_\beta(x)\to1$，矛盾。故 $\beta_m<\infty$。固定有限和从左取极限可达 $\beta_m$。此时 $G_{\beta_m}(x)\lesssim |x|_\infty^{-1}$，因此 $M_f^2(\beta_m)=0$，并可在该点重新应用上述谱论证。下界取自 [首次越界估计](../scale.md)，只需 $\beta_\chi\le\beta\le\beta_m<\infty$。

## 由局部能量恢复不变观测量

### 在压强可微点比较最近邻

记 $p(\beta)$ 为每个格点的零场极限对数配分函数。自由、固定角边界的压强极限相同，因为边界贡献有界于 $O_\beta(|\partial Q_R|)$，存在性也可由平铺小立方体并估计跨块边得到。两列有限体积压强均凸，在 $p$ 的可微点两列导数都趋 $p'(\beta)$，由左右割线夹逼即可。

自由态的有限 Fourier 矩由 Ginibre 从下穷竭，固定角零边界的余弦 Fourier 矩则从上穷竭。后者用鬼点把任何有限 Fourier 荷补到总荷为零，缩小体积等于先补足外层再把该层全部角固定到鬼点。边界相同的平移穷竭具有相同极限，立方体对称性使不同最近邻方向一致。有限盒一条距边界至少 $s$ 的内边，其最近邻余弦期望夹在对应全空间极限与围绕端点的 $s$ 盒期望之间。于是去掉厚度固定的边界层、先令 $R\to\infty$ 再令 $s\to\infty$，得在压强可微点

$$
p'(\beta)=3\langle\cos(\theta_0-\theta_{e_1})\rangle^f
         =3\langle\cos(\theta_0-\theta_{e_1})\rangle^+ .
$$

### 有限降耦合下的相等传递

设 $F$ 是固定有限组内边，$0\le d_e\le\beta$。在充分大的有限盒里，把内边耦合 $J$ 改成 $J-d$，并令鬼点连接所有出盒边，后者耦合统一从 $0$ 变到 $\beta$。对任意固定内边 $e$，记两边界余弦期望差为 $\Delta_e(J)$。有

$$
0\le \Delta_e(J-d)\le e^{2\sum_{f\in F}d_f}\Delta_e(J).                       \tag{8}
$$

证明时沿鬼边强度积分。被积项是内边 $e$ 的余弦与某条鬼边余弦的协方差，再对所有鬼边求和。将此协方差乘 $Z^2$，就得到全部耦合的非负系数幂级数。事实上如 [双副本 Ginibre 推导](../scale.md)，每个系数为相同正弦乘积的实积分平方乘非负数。故降耦合只会减小分子，而 $Z(J-d)\ge e^{-\sum d_f}Z(J)$，统一于鬼边强度。积分给出 (8)。

在压强可微点，(8) 的右端对每一条固定内边趋零。沿 $J-td$，$0\le t\le1$ 积分对数配分比的导数，得

$$
\left|\log\left\langle e^{-\sum_{e\in F}d_e C_e}\right\rangle_R^+
 -\log\left\langle e^{-\sum_{e\in F}d_e C_e}\right\rangle_R^f\right|
 \le e^{2\sum_{e\in F}d_e}\sum_{e\in F}d_e\Delta_e(J)\longrightarrow0 ,
$$

其中 $C_{uv}=\cos(\theta_u-\theta_v)$。$\beta>0$ 时参数盒有内点，有限维紧支撑变量的 Laplace 变换唯一，故两极限态的 $\{C_e:e\in F\}$ 联合律相同。$\beta=0$ 直接成立。

### 方格确定角差

对任意有限块的角，两个极限态都相对于 Haar 有密度，因为只需条件化块外角度，块上的条件指数权有统一有限上下界。沿任一单位方格给边定向，令 $a_j\in(-\pi,\pi]$ 为顺次四个角差。几乎处处 $a_j\ne0,\pi$ 且 $\sum_j a_j=0\bmod 2\pi$。若还有一组非恒定符号 $\epsilon_j\in\{\pm1\}$ 使 $\sum_j\epsilon_j a_j=0\bmod 2\pi$，则顶点角满足一个非零整数线性组合为零模 $2\pi$，这是零测集。故由四边的余弦恢复四个有向角差时，几乎处处只剩同时反号的选择。两个共边方格必须选择一致的整体符号。在包含给定有限点集、各边长均至少一的立方体中，所有单位方格经共边相连，且每条边属于某个方格。沿生成树积分角差，整个有限点集上的角由有限组最近邻余弦确定至共同旋转或反射。该恢复可测，因为只涉及有限枚举符号与有限次角运算。

因此所有有限支撑的 $O(2)$ 不变观测量在两态下同分布。此处用到了圆自旋与方格几何；固定内边降耦合的正系数论证本身不依赖这个几何。移回 Ising 时，边积沿一棵生成树已足以恢复所有偶观测量。

### 长程有序阈值

在压强可微点，由上述结论和 Jensen 不等式，

$$
|Q_R|^{-2}\sum_{u,v\in Q_R}G_\beta(u-v)
=\left\langle\left||Q_R|^{-1}\sum_{u\in Q_R}s_u\right|^2\right\rangle^+
\ge (m^+(\beta))^2 .
$$

取极限得 $M_f^2(\beta)\ge (m^+(\beta))^2$。由于 $M_f^2$ 随 $\beta$ 递增，而压强不可微点至多可数，对任何 $\beta>\beta_m$，选 $\beta'\in(\beta_m,\beta)$ 的可微点便有 $M_f^2(\beta)>0$。结合前面的上界得阈值相等。若 $\beta=\beta_m$ 且 $p$ 可微，则 $m^+(\beta_m)=0$。这里只排除了不伴随局部能量跳跃的磁化跳跃，尚未证明压强在该点可微，也没有证明 $\beta_m=\beta_\chi$。
