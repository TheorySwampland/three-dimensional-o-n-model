# 正曲率下的径向幂势例子

**范围检验，研究推导待复核。** 以下只构造质量、半径、一次嵌入和磁点标签。没有构造局部磁场、光面测度、楔网或 XY 格点极限。它说明从[严格正的反向曲率](../weakform/velocity.md)到[正振子磁迹判据](../copy/oscillator.md)之间仍须更多输入，并给[一次乘子的幂上界](../weakform/gaussian.md)一个相同阶的例子。与[两份径向质量](../weakform/product.md)相比，曲率下界可以任意接近所需的磁维数阈值。

## 结论

任选
$$
                 0<h<q<d<1/4,\qquad g=\frac{d-q}{1-h}.
$$
存在一族径向算子满足下列各项。

* 一次质量谱为 $m^{2d-1}dm$，标签为常数一。物理伸缩精确，$R$ 的零谱投影为零，$R$ 与一次半径 $R_1$ 满足[同阈值下区间的包含](../atlas/causal.md#三种半径)。
* $H=\mathsf M^2/4,\ Q=R^2$ 满足精确相位二次式，$H$ 相对于 $R$ 有余弦速度 $1/2$。[一阶反向曲率](../copy/harmonic.md)比值的下确界为 $h$，上确界为一。角向弱交换子的最佳相对常数为 $2(1-h)$。
* 正振子 $K=H+Q$ 在磁点上所见的谱底恰为 $q<d$，该点的角向酉作用为乘 $e^{-(d-q)t}$。整个 $d$ 以下还可留下连续的谱。
* 对[质量导数乘子](../weakform/gaussian.md)有
$$
                 b_o(s)\asymp (1+|s|)^{-2h}.
$$
* [对数能量的耦合宽度](transfer.md)在径向全空间为无穷。这里未就一次磁压缩的宽度作断言。

上述现象都可在同一个例子内出现。特别是从径向正曲率推出更快的普遍频率衰减，或直接将正振子门槛从 $d$ 降到任意正数，都不能只用这里成立的关系。

## 两个变量与一个边界值

取
$$
 \mathcal K=L^2(r^{2q-1}dr\,a^{2g-1}da),\quad r,a>0,\qquad
 R=r,\quad Q=r^2,
$$
并在 $\mathcal K$ 上定义闭形式和
$$
       H=H_0+V,\qquad
       H_0[\xi]=\tfrac14\|\partial_r\xi\|^2,\qquad
       V[\xi]=\|a r^{-h}\xi\|^2 .
$$
径向导数取最大弱导数域，允许 $r=0$ 处有任意迹。局部正紧矩形上导数域是通常的一阶域，由闭性和对各正紧矩形取遍得原域闭。两形式有稠密共同域，各自非负。因为 $q>h$，即使 $\xi$ 在近零半径为非零常数、$a$ 有正紧支撑，远端光滑截断后仍在形式域。记 $E=\operatorname{Dom}\sqrt H$。

对一元函数写 $\|\cdot\|_q$ 为 $r^{2q-1}dr$ 范数。由
$$
 |v(r)-v(0)|^2
           \le \frac{r^{2-2q}}{2-2q}\|\partial_r v\|_q^2
$$
可知对几乎处处的 $a$，$\xi(\cdot,a)$ 有迹。确实先对任意两正半径用带权 Cauchy 再取极限。对 $0<r<l$ 加权平均得
$$
  |v(0)|^2\le C_q\left(
           l^{-2q}\|\mathbf1_{r<l}v\|_q^2
                         +l^{2-2q}\|\partial_r v\|_q^2\right).
$$
在 $a\le1$ 时取 $l=1$。在 $a>1$ 时取 $l=a^{-1/(1-h)}$，因 $r<l$ 时 $a^2r^{-2h}\ge l^{-2}$，两项都由 $l^{2-2q}$ 乘该份的能量控制。所以
$$
            \langle\gamma,\xi\rangle
               = c_0\int_0^\infty \xi(0,a)a^{2g-1}\,da             \tag{1}
$$
给出 $E^*$ 中的非零标签。这里用 $g<(1-q)/(1-h)$ 对 $a$ 作 Cauchy，$c_0>0$ 待定。

物理伸缩取
$$
       (S_t\xi)(r,a)
        =e^{((1-h)g-q)t}\xi(e^{-t}r,e^{(1-h)t}a).
$$
直接换元有
$$
    S_t^*HS_t=e^{-2t}H,\qquad S_t^* R S_t=e^t R,\qquad
                      S_t\gamma=e^{dt}\gamma .
$$
令 $\mathsf M=2\sqrt H$，无零谱原子，因为 $V$ 严格正。$\gamma$ 的 $\mathsf M$ 谱测度在有界段有限，且对每个 $b>0$ 有 $\nu_\gamma(bJ)=b^{2d}\nu_\gamma(J)$。在对数轴乘 $e^{-2d x}$ 后是局部有限平移不变测度，故可用 $c_0$ 使其为 $m^{2d-1}dm$。于是
$$
              I f=f(\mathsf M)\gamma
$$
从一次质量空间等距嵌入，先取有界紧谱窗再闭合，且交织质量与伸缩。

## 相位、速度和半径的谱序

由径向导数直接展开有
$$
       H[e^{-isQ}\xi]=H[\xi]+sL[\xi]+s^2Q[\xi],
                \qquad L=i(r\partial_r+q)
$$
在 $E\cap\operatorname{Dom}R$ 按形式解释。对光滑有界实径向函数 $F$，导数模至多一，有
$$
      \Re H(e^{-sF}\xi,e^{sF}\xi)
                    \ge H[\xi]-s^2\|\xi\|^2/4 .
$$
将指数权用在热流上求范数导数，对两段相距 $l$ 的半径支撑给 $e^{-l^2/t}$ 的热核算子界，取 $F$ 为两段间的截断距离再优化 $s$。由[热核到余弦](../action/radial.md#热核的支撑结论)，$\cos(t\mathsf M)$ 在 $r$ 上的传播宽度至多 $|t|$。

现在证
$$
             I\mathbf1_{R_1\le B}\mathcal K_1
                     \subset\mathbf1_{R\le B}\mathcal K ,
               \qquad \mathcal K_1=L^2(m^{2d-1}dm).                 \tag{2}
$$
$\mathcal H_{2d}$ 为[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标)。对 $w$ 光滑支在 $0<r<B$ 的紧段，$f=\mathcal H_{2d}w$ 是偶 Schwartz 函数且普通一维 Fourier 变换支在 $[-B,B]$。为处理 $d<1/2$，给出直接证明。写
$$
      j_d(z)=\sum_{n=0}^\infty\frac{(-z^2/4)^n}{n!(d)_n},\qquad
      (d)_n=d(d+1)\cdots(d+n-1),\quad(d)_0=1 .
$$
系数逐项比较及 beta 积分给
$$
       j_d(z)=j_{d+1}(z)+\frac z{2d}j_{d+1}'(z),\qquad
       j_{d+1}(z)=c_d\int_{-1}^1 e^{izs}(1-s^2)^{d-1/2}ds ,
$$
$c_d$ 使积分在零为一。因此
$$
           f(m)=\frac{2^{1-d}}{\Gamma(d)}
                    \int_0^\infty j_d(mr)w(r)r^{2d-1}dr           \tag{3}
$$
右侧关于 $m$ 的普通 Fourier 变换支在所需区间。实轴上 $j_d$ 和每一固定阶导数至多线性增长。由级数，
$$
          -(\partial_r^2+(2d-1)r^{-1}\partial_r)j_d(mr)
                                        =m^2 j_d(mr).
$$
将此式反复移到 $w$，连同对 $m$ 的各固定次微分给出快速下降。核对 (3) 时只需和 $e^{-\lambda m^2}$ 配对，逐项积分合法，因为 $w$ 紧支、绝对级数增长至多指数乘多项式。结果为 $(2\lambda)^{-d}e^{-r^2/(4\lambda)}$ 与 $w$ 的配对，由高斯全备即得。

因 $f$ 偶，$f(\mathsf M)$ 是 $|t|\le B$ 的余弦积分。对任意支在 $r>B+\epsilon$ 的形式域测试 $\xi$，$f(\mathsf M)\xi$ 支在 $r>\epsilon/2$，其 (1) 为零。于是 $I f$ 支在 $r\le B$。由测试和 $w$ 的稠密性得 (2)。这只用了半径传播及边界标签，没有假设 $I$ 的像约化 $Q$。

## 角向作用与曲率

令
$$
       (U_t\xi)(r,a)=e^{-qt}\xi(e^{-t}r,a).
$$
它是 $L$ 的酉群 $e^{itL}$，并且
$$
            H[U_t\xi]=e^{-2t}H_0[\xi]+e^{-2ht}V[\xi] .
$$
对 $r$ 支撑有界、$\xi\in\operatorname{Dom}H^2$ 的测试，
$$
     \mathcal R(\xi)=\Im L(H\xi,\xi)
                       =H_0[\xi]+h V[\xi].                         \tag{4}
$$
事实上 $\xi$ 在 $L$ 的域中，由紧半径和一阶径向导数即可。上式对 $t$ 在零处的导数由
$$
        H[U_t\xi]-H[\xi]\ge2\Re\langle H\xi,(U_t-1)\xi\rangle
$$
取左右两侧得到。$H\xi$ 有界支撑按有限传播成立。用[余弦平滑及半径截断](power.md#半径传播与低次幂)可延至 $\xi,H\xi\in E\cap\operatorname{Dom}R$。在远离两个端点的紧支光滑张量上，将 $a$ 的支撑送向无穷或零，分别得到比值下确界 $h$ 和上确界一。

在 $x=\log r,\ z=\log a+(1-h)x$ 写成 $dx\,dz$ 范数，波函数乘 $r^q a^g$。记 $P_j=-i\partial_j$。则 $S_t$ 是 $x$ 平移，且
$$
       4R H R=(P_x+(1-h)P_z)^2+(1-q)^2+4e^{2z}.
$$
这个式子在正紧 $r$ 支撑上直接由径向导数得到。作为[闭形式](../modular/pencil.md)的表达，可先截 $a$ 的正紧段，再对 $r$、$a$ 在紧支内光滑化，得到张量核心。故
$$
       b=(1-h)P_z,\qquad C=b^2+(1-q)^2+4e^{2z},\qquad
                  i[b,C]=8(1-h)e^{2z}.
$$
弱形式的核对同[两质量例子](../weakform/product.md#一次项和常数项)，平移 $z$ 时 $C$ 中仅指数势改变。向正无穷平移一份紧支光滑测试即见最佳相对常数 $2(1-h)$。$Z_t=S_{-t}U_t=e^{-itb}$ 给
$$
                        Z_t\gamma=e^{-(d-q)t}\gamma .
$$

## 磁点所见的振子谱底

在紧支和零处常值的光滑函数上，配方给
$$
       H_0[\xi]+Q[\xi]=q\|\xi\|^2+
                          \|(\tfrac12\partial_r+r)\xi\|^2 .
$$
此式延到形式域，直接在 $r$ 上分部积分即可。低端边界 $r^{2q}|v(r)|^2$ 按迹有限趋零，高端先用紧支截断再按图收敛。故 $K\ge q$。取
$$
              \xi_\epsilon(r,a)=c_\epsilon e^{-r^2}
                                      \mathbf1_{0<a<\epsilon}
$$
并归一，有
$$
       K[\xi_\epsilon]-q=V[\xi_\epsilon]=O(\epsilon^2),\qquad
                 \langle\gamma,\xi_\epsilon\rangle=c\epsilon^g
                         \qquad(c>0).
$$
这里势的积分有限用 $q>h$。固定 $l>q$，在 $K>l$ 上 $1+K$ 由 $C_l(K-q)$ 上盖，故 $\|\mathbf1_{K>l}\xi_\epsilon\|_E=O_l(\epsilon)$。由于 $g<1$，此项的磁迹不能抵消全迹。因而每个 $[q,l]$ 上的磁谱质量严格正，谱底就是 $q$。又 $V$ 严格正，$q$ 不是特征值。

事实上任意固定 $a>0$ 上 $K_a=H_0+Q+a^2r^{-2h}$ 有紧预解式。近零端用迹估计及导数积分使单位形式球在 $r<\epsilon$ 的平方范数为 $O(\epsilon^{2q})$，远端用 $Q$，中间用通常的一维紧嵌入。若 $a_2>a_1>0$，取 $K_{a_2}$ 的前 $n$ 个本征向量所张子空间，在该单位球面上势差有严格正下界。按极小极大原理得第 $n$ 个特征值严格递增。故每一固定能级只在可数个 $a$ 上能是特征值，整个直积分没有点谱，磁点在 $[q,d)$ 所见的非零谱测度无原子。

## 频率幂的反向估计

由 (2)、伸缩和实结构可用[解析嵌入与质量差](../atlas/causal.md)的计算，得实偶乘子 $b_o$。令 $\nu=1-d,\ D(s)=(s^2+\nu^2)b_o(s)$。由 (4) 已有曲率比至少为 $h$，故[高斯平均的上界](../weakform/gaussian.md#结论)给 $D(s)\lesssim(1+|s|)^{2-2h}$。为说明适用性，该计算只用一次谱序、伸缩和[带相位的单侧不等式](../weakform/velocity.md#先用等距性再对能量取一侧导数)。在本例该单侧不等式直接来自
$$
         H[\xi]-\mathcal R(\xi)=(1-h)V[\xi]
                   \le (1-h) H[e^{-icQ}\xi]\qquad(c\in\mathbb R).
$$

下证同幂下界。取[一次高斯计算 (3)](../weakform/gaussian.md#一次质量上的四个读数)中的固定宽度一，中心为 $s$，质量波包记为 $v_s$，已用 $I$ 嵌入。具体地，在 $x=\log m$ 坐标，一次向量乘 $e^{dx}$ 后是 $e^{-x}u_s(x)$，$\widehat u_s(l)=(4\pi)^{-1/4}e^{-(l-s)^2/8}$。于是 $H[v_s]=1/4$，$v_s=\mathsf M^{is}v_0$，而
$$
                  Q[v_s]\le Q_1[v_s]\le C(1+s^2).
$$
最后一式由一次质量导数计算。因 $a$ 的乘子与 $\mathsf M$ 强交换，取一段 $a\ge a_0>0$ 使其上 $v_0$ 有正的平方范数 $c_1$，所有 $v_s$ 在该段同样。对这份归一概率用 $y\mapsto y^{-h}$ 的凸性，有
$$
       V[v_s]\ \ge\ a_0^2 c_1
             \left(\frac{Q[v_s]}{c_1}\right)^{-h}
                         \gtrsim(1+|s|)^{-2h}.                     \tag{5}
$$
记 $P_1$ 为[该文](../weakform/gaussian.md#一次质量上的四个读数)的高斯核，$D_1=P_1*D$，$k_2$ 为[两次正卷积](../weakform/gaussian.md#两次正卷积消去虚移)的偶概率密度。按该处 (3)–(4)，
$$
            D_1''(s)=8\big(k_2*(H[v_\cdot]-\mathcal R(v_\cdot))\big)(s)
                          =8(1-h)(k_2*V[v_\cdot])(s).
$$
故 $D_1''(s)\gtrsim(1+|s|)^{-2h}$。由偶性在正轴积分两次，得大 $s$ 时 $D_1(s)\gtrsim s^{2-2h}$。由[一阶导数上界](../weakform/gaussian.md#两次正卷积消去虚移)，$|D_1(s)-D(s)|\le C(1+|s|)$，故同一下界传回 $D$。在紧段 $b_o$ 严格正，否则解析嵌入 $\mathfrak u$ 在内点取单位范数，解析收缩向量恒为同一单位向量，与 (5) 矛盾。于是 $b_o(s)\asymp(1+|s|)^{-2h}$。

## 全空间耦合宽度必无穷

将[对数能量宽度](transfer.md#读数与结论)用于本例的 $H,L$，略去物理 $p$ 条件。若宽度 $D_*<\infty$，取任意 $\xi=F(H)\xi_0$，其中 $F$ 光滑支在有界能段 $H\le B$，允许触及零，$\xi_0\in E\cap\operatorname{Dom}R$。由宽度定义，若 $\eta=G(H)\eta_0$ 的光滑紧能量窗支在 $H>e^{D_*}B$，则 $L(H\eta,\xi)=L(\eta,H\xi)=0$。由 (4) 的极化和 $H(\eta,\xi)=0$，有 $V(\eta,\xi)=0$。此处 $F(H)$ 和 $HF(H)$ 保持 $E\cap\operatorname{Dom}R$，用余弦积分和一次交换子即得。

于是 $V\xi$ 作为 $E^*$ 读数支在 $H\le e^{D_*}B$，因上述 $\eta$ 在高能段的 $E$ 中稠密，先对能量作光滑内截，再用原向量域在 Hilbert 空间稠密即可。此读数因谱支撑有界，必由一个 $E$ 向量给出。可选择 $\xi$ 在 $1<a<2$ 内有非零的边界迹，先取有这种迹的紧支 $\xi_0$，再用 $F(H/n)\xi_0\to\xi_0$ 于 $E$，这里 $F(0)=1$。迹在此 $a$ 段由第一节的估计连续。可是在正半径内部，该 $E$ 向量必等于 $a^2r^{-2h}\xi$，对一份正测度的 $a$ 在 $r\downarrow0$ 时发散，违反 $E$ 的有限迹。矛盾证明 $D_*=\infty$。
