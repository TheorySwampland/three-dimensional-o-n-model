# 一个带非零磁迹的输入就够

**条件定理，研究推导待复核。** 取三维零场自由 XY 的 W 及[单侧等距半群](../weakform/semigroup.md)的条件。此处用
$$
       H=\mathsf M^2/4,\quad Q=R^2,\quad
       E=\operatorname{Dom}\sqrt H,\quad d=\Delta-1/2,\quad
          \lambda=2(1-d).
$$
$S_t$ 是质量重数上的物理伸缩，$U_t=S_t Z_t$ 为该处向外等距半群，$Z_t$ 由 $b=B/2$ 产生。允许 $H[Z_t v]\le e^{K_0t}H[v]$ 中的 $K_0>\lambda$，只要求有限。$I$ 为[第一分量的一次嵌入](../atlas/causal.md#三种半径)，$\gamma=I1$ 用 $E^*$ 读，$E$ 的图范数平方为 $\|v\|^2+H[v]$。

## 一个输入的判据

若有任意一枚 $v=Ih\in E$，满足
$$
 \boxed{\qquad
     \langle\gamma,v\rangle\ne0,\qquad
             \int_0^\infty e^{-\lambda t}H[Z_t v]\,dt<\infty ,
       \qquad}                                                       \tag{1}
$$
则全阶磁共形。第一条即 $\int_0^\infty h(m)m^{2d-1}dm\ne0$。不要求后续轨道留在一次空间，亦不要求一批输入的图稠密性。条件中的积分域还可用其 $E$ 图闭包。这里没有使用压强。

事实上，令 $\mathcal E$ 为积分有限的 $E$ 向量所成的线性空间，$\Pi=II^*$ 表一次空间投影。只须
$$
              \inf_{\substack{v\in\mathcal E\\\langle\gamma,v\rangle=1}}
                       \|(1-\Pi)v\|_E=0 .                           \tag{2}
$$
见末节。与[一枚真实热腿](mixed.md)不同，本页使用 $b$ 在角形式域的算子表示。尚未从 W 得到这项单侧有限界或所需输入。

## 在较小空间取得热高斯

设 $\mathcal L=\overline{\mathcal E}$ 为原 Hilbert 范数的闭包，先只用 $\gamma|_{\mathcal E}\ne0$。按[积分闭形式 (2)](../modulus/integrable.md#闭形式和单向收缩)，取
$$
        A[v]=\frac{\epsilon H[v]+
                \int_0^\infty e^{-\lambda t}H[Z_t v]\,dt}
                               {\epsilon+\lambda^{-1}},
       \qquad v\in\mathcal E,\quad\epsilon>0
$$
且 $\epsilon(K_0-\lambda)\le1$。这是 $\mathcal L$ 上的稠定非负闭形式，$\mathcal E=\operatorname{Dom}\sqrt A$，$H\le C A$ 于此域。$S_t$ 双向保持 $\mathcal E$，$Z_t,U_t$ 正向保持它，且
$$
       A[S_t v]=e^{-2t}A[v],\qquad
       A[U_t v]\le e^{-2dt}A[v]\qquad(t\ge0).
$$
由[径向乘子的图界](../modulus/integrable.md#当形式域变小时的乘子和传播)，$\mathcal L$ 约化 $R$。因此[积分能量的低谱与参照高斯](../modulus/integrable.md#从参照磁迹回到真实能量)的证明直到在 $\mathcal E$ 上认出真实能量配对均可使用。具体地，半径相位的一次、二次项和余弦有限传播在 $\mathcal L$ 上按同一证明成立，$\mathcal E\subset E$ 给磁迹连续性，$\gamma|_{\mathcal E}\ne0$ 保证重建的谱有正权。在取参照高斯取等以前均不要求 $\mathcal E$ 在 $E$ 图稠密。记 $w_s=e^{-sA}\gamma$。由[取等后的磁高斯](../modulus/rebuild.md#参照高斯必须取等)，
$$
 \begin{aligned}
       w_s&=(t/s)^d e^{-(1/s-1/t)Q}w_t\qquad(0<s<t),\\
       H(v,w_s)&=\langle v,A w_s\rangle\qquad(v\in\mathcal E),\\
       H[w_t]&\le C A[w_t]\le C't^{-d-1}.
 \end{aligned}                                                       \tag{3}
$$
其中第二式可直接将第一式的高斯移过 $A-H$，用第三式令 $t\to\infty$ 得到。以下不把第二式按稠密性放到全域。

## 弱生成元在这枚高斯上取值于较小空间

令 $iL$ 是 $U_r$ 的正时生成元，$L$ 对称，不要求自伴。$R=0$ 部分 $U_r$ 为恒等。由 (3) 的高斯公式和 $S_r w_t=e^{dr}w_{e^{2r}t}$，在正半径 $x=\log R$ 上有
$$
             w_s(x)=s^{-d}e^{d x}e^{-e^{2x}/s}\eta                 \tag{4}
$$
其中 $\eta$ 是同一枚角向量。事实上 $s^d e^{Q/s}w_s$ 在有限半径上与 $s$ 无关，经 $S_r$ 变换乘 $e^{dr}$，去掉 $e^{d x}$ 后为平移不变函数。$R=0$ 上该向量必须为零，否则在此酉伸缩将一枚非零有限范数向量乘 $e^{dr}$。

由 $w_s\in E$，用正半径紧段的光滑乘子局部化 (4)，[正半径的闭形式](../modular/pencil.md#闭包和紧支撑)给 $\eta\in\mathcal D$。具体地，截后的非零标量函数有平方可积的一阶导数，在 Fourier 端用 $C\le2 A_\tau+2\tau^2$ 得 $\eta$ 具有有限 $C$ 形式能量。由[单侧界的算子表示](../weakform/return.md#等价条件)，$\eta$ 在 $b$ 的域中。故 (4) 属于 $L$ 的算子域，$L=-P-b,\ P=-i\partial_x$。因 $\mathcal L$ 在 $U_r$ 下正向不变，$Lw_s$ 作为右差商极限属于 $\mathcal L$。此外 $Qw_s\in\mathcal L$。

## 将第一槽放到全域

取 $v\in E$ 支在有界半径，令 $u=1/s-1/t>0$。将[半径相位二次式](drift.md#加权后的一步)延拓至虚参数 $-iu$，有
$$
 \begin{aligned}
   H(v,w_s)={}&(t/s)^d H(e^{-uQ}v,w_t)\\
              &+(t/s)^d
                 \big\langle e^{-uQ}v,(-iu L-u^2Q)w_t\big\rangle\\
         ={}&(t/s)^d H(e^{-uQ}v,w_t)
                   +\langle v,(-iu L+u^2Q)w_s\rangle .             \tag{5}
 \end{aligned}
$$
第一式可先将第二槽光滑截在稍大的半径段上，用质量形式的支撑局域性。一次项的配对用[弱导数 (4)](drift.md#径向一次项)的正时版本，因第二槽在生成元域内，所得确为 Hilbert 配对。第二式用 $[L,Q]=2iQ$ 在 (4) 的微分表达式上直接计算。

令 $t\to\infty$，(5) 首项由 (3) 及高斯乘子图界为 $O_{v,s}(t^{(d-1)/2})$。因此
$$
         H(v,w_s)=\langle v,z_s\rangle,\qquad
                   z_s=(-i L/s+Q/s^2)w_s\in\mathcal L .
$$
由半径截断的图逼近放到全部 $v\in E$。与 (3) 的第二式在 $\mathcal E$ 上比较，因为 $A w_s$ 和 $z_s$ 同在 $\mathcal L$ 内，得
$$
                   H w_s=A w_s,\qquad e^{-rH}w_s=w_{s+r}.
                                                                    \tag{6}
$$
这次只用了 $\mathcal E$ 在 $\mathcal L$ 的 Hilbert 范数稠密性。热初值还需要另行识别。

## 只在一次空间比较初值

由 (6)，$w_s-w_t$ 在 $E^*$ 中的范数等于它在 $\mathcal E^*$ 中的范数。确实两种对偶范数平方分别对 $e^{-rH/2}$ 和 $e^{-rA/2}$ 作用后的范数平方乘 $e^{-r}$ 积分，而两个被积函数相同。故 $w_s$ 在 $E^*$ 中有极限 $\gamma_0$，其在 $\mathcal E$ 上等于 $\gamma$，且 $w_s=e^{-sH}\gamma_0$。它与 $\gamma$ 一样满足 $S_t\gamma_0=e^{dt}\gamma_0$。

因此在第一磁分量的一次空间上 $\Pi\gamma_0=c\gamma$。这里 $\Pi$ 约化 $H$ 和 $S_t$，故作用连续延至 $E^*$。在 $m$ 表示中，一次对偶向量用 $(1+m^2/4)^{-1}m^{2d-1}dm$ 下的平方可积函数表示，所给齐性恰使函数在 $\log m$ 上平移不变，故为常数。若 (1) 成立，用那枚 $v$ 在两条初值上配对即得 $c=1$。若用 (2)，则在该式的每个 $v$ 上有
$$
           |1-c|\le\|\gamma_0\|_{E^*}\|(1-\Pi)v\|_E ,
$$
同样有 $c=1$。

最后由 $w_s\in\mathcal E$，
$$
    \langle\gamma_0,e^{-sH}\gamma_0\rangle
       =\langle\gamma,e^{-sH}\gamma_0\rangle
       =\langle\gamma,e^{-sH}\gamma\rangle .
$$
中间一步用 $\Pi\gamma_0=\gamma$。于是 $e^{-sH/2}(\gamma_0-\gamma)=0$，两枚初值相同。真实磁高斯就是参照高斯，用[半径取等的共形结论](../modulus/rebuild.md#参照高斯必须取等)得证。
