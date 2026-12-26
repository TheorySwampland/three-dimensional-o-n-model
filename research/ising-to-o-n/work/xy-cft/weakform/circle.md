# 整锥光面切口的全 Lorentz 协变

**研究推导，待复核。** 在三维零场自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)，使用[磁外网的局域定义](../pulserow/join.md#时空中的同一代数)及[截锥等于外楔交 Ap37](../aperture/quadratic.md#结论)。$\mathcal N$ 取该磁外网，不把它换成原磁网。下文沿用[外整锥光面探测器](../atlas/detector.md)的符号，特别 $u=t+x,\ v=t-x$，与 Ap37 的 $v$ 反号。

## 几何切口

对 $z\in\mathbb R\cup\{\infty\}$ 取单位圆方向及其未来光状泛函
$$
      n(z)=\left(\frac{z^2-1}{1+z^2},\frac{2z}{1+z^2}\right),\qquad
      \ell_z(X)=t+n_1(z)x+n_2(z)y
                   =\frac{v+2zy+z^2u}{1+z^2}.
$$
在 $z=\infty$ 取连续值。任意实连续 $g$ 定义
$$
             C_g=\{X:\ell_z(X)+g(z)<0\text{ 对所有 }z\}.
$$
令 $N_0$ 是外整过去锥代数，$s$ 为其标准投影，$\mathsf E$ 为[圆周能量 (1)](../atlas/detector.md#结论)。则
$$
 \boxed{\quad
    N_0=\mathcal N(C_0),\qquad
        s\mathcal N(C_g)s=e^{-i\mathsf E(g)} sN_0s\, e^{i\mathsf E(g)},
        \qquad s_{\mathcal N(C_g)}=s .
      \quad}                                                        \tag{1}
$$
对任意保时向连通 Lorentz 变换 $\Lambda$，以
$$
       \ell_z(\Lambda X)=c_\Lambda(z)\ell_{\beta_\Lambda(z)}(X),
        \qquad c_\Lambda(z)>0,\qquad
        g^\Lambda(z)=g(\beta_\Lambda(z))/c_\Lambda(z)
$$
定义 $g^\Lambda$。则 $s$ 与 $\Lambda$ 的酉实现交换，且在标准部分有
$$
              \boxed{\quad
          U(\Lambda)\mathsf E(g) U(\Lambda)^*
                                  =\mathsf E(g^\Lambda).
                      \quad}                                       \tag{2}
$$
这包括移动 $\infty$ 的 Lorentz 变换。因此[模偏移](../atlas/spectrum.md#两个切面的归一) $B_\infty$ 在标准部分与全 Lorentz 群强交换。

## 先取有界的光面表

设 $h(z)=(1+z^2)g(z)$ 在实轴有界且 Lipschitz，$c\ge\operatorname{Lip}(h)^2/4$。按[有限切口的递增并](../atlas/detector.md#递增性与退化部)取
$$
       f_{L,h}(y')=(y')^2/L+h(y'/L)+c/L,\qquad
       N_{L,h}=T_u(-L)\mathcal A_{f_{L,h}}T_u(L).
$$
由 Ap37，这是 $\mathcal N$ 在以下开区的值，
$$
      u>-L,\qquad v<
       \inf_{z'\in\mathbb R}
          \left(-L(z')^2-h(z')-c/L+\frac{(y-L z')^2}{L+u}\right),
$$
取所示不等式集合内部。代 $z'=z+(y+uz)/L$，恰有
$$
  L(z')^2+h(z')+c/L-\frac{(y-Lz')^2}{L+u}
      =2yz+uz^2+h(z')+\frac{(y+uz)^2+c}{L}
      \ge 2yz+uz^2+h(z).
$$
右侧的上确界有限需要 $u\le0$，开区内必有 $u<0$。故每个有限切口都在 $C_g$ 内。反向对 $C_g$ 任一紧子集，$u$ 有严格负上界。在原 $z'$ 坐标，所取上确界的函数为
$$
          \frac{uL}{L+u}(z')^2+\frac{2Ly}{L+u}z'
                                     -\frac{y^2}{L+u}+h(z')+c/L .
$$
极大值可在同一紧段取到，那里一致趋于 $2yz'+u(z')^2+h(z')$。故该紧子集终将落在有限切口内。由 $\mathcal N$ 按紧内双锥生成，$\bigvee_L N_{L,h}=\mathcal N(C_g)$。取 $h=0$ 得 (1) 首式；一般情形由[有限表的模平移 (2)](../atlas/detector.md#结论)得其余两式。

任一仿射方向表 $g_a(z)=\ell_z(a)$ 有
$$
     C_{g+g_a}=C_g-a,\qquad
              \mathsf E(g_a)=a_u P_u+a_v P_v+a_y P_y .
$$
后一式由圆周能量三个矩，故 (1) 对加上此类表保持成立。若 $g$ 在圆周光滑，先减去 $g_a$ 匹配其在 $\infty$ 的值和一阶导数；此时乘 $1+z^2$ 的余项有界且 Lipschitz。一般连续 $g$ 可用一致趋于 $g$ 的光滑上逼近 $g_n$。因 $\mathcal N$ 按紧内双锥生成，每个紧内双锥终将包含于 $C_{g_n}$。由常值表的双侧夹逼，各代数有相同标准投影 $s$。$e^{-i\mathsf E(g_n)}$ 强星趋于 $e^{-i\mathsf E(g)}$，由共同正谱和一致逼近即得。先把固定紧内双锥的元素搬回 $sN_0s$ 取极限，再把 $sN_0s$ 的元素向前搬到 $s\mathcal N(C_g)s$，得 (1)。

## 由区域协变读回探测器

$\Lambda C_g=C_{g^\Lambda}$。$\mathcal N$ 的定义对整个 Poincaré 群协变，故 $N_0$ 在 $\Lambda$ 下不变，$s$ 及标准部分的模对象均与其交换。设 $V_g(r)$ 为 $s\mathcal N(C_g)s$ 的模群，归一为 $\Delta^{-ir/(2\pi)}$。由 (1) 和[圆周能量的模伸缩](../atlas/detector.md#结论)，
$$
          V_g(r)V_0(-r)=e^{-i(1-e^{-r})\mathsf E(g)} .
$$
两边以 $\Lambda$ 共轭，模群按几何区域变换，得到 (2) 的群等式，参数含零邻域，故生成元相同。

每个固定方向 $\omega$ 都有 $\mathsf E(\{\omega\})=0$。事实上在总能量有界谱段，$\mathsf E$ 是有界正算子值测度。每个固定输入的标量测度至多有可数个原子，取可数稠密输入再穷竭能带，非零单点算子至多可数。因空间转动有传递性，(2) 迫使此集合为空。这并未禁止共同谱点上的随机方向原子。

## 休止系中的条件角平均

在类时谱取[标准化形状](../atlas/spectrum.md#两个切面的归一) $\sigma_\infty$。由 $\mathsf E(\{\infty\})=0$，它的二阶矩几乎处处恰为一。对任一均值零、二阶矩一的 $\sigma$，置
$$
            \varepsilon_\sigma(dz)=\tfrac12(1+z^2)\sigma(dz)
$$
按 $n(z)$ 推到圆周。这是重心在零的概率。若用 $\eta(d\sigma,d\lambda)$ 表[在磁一次空间上的标准联合律](../atlas/spectrum.md#结论)，则条件于几乎每个 $\lambda$，$\varepsilon_\sigma$ 的分布在全部圆周旋转下不变。特别对任意有界 Borel $f$，
$$
 \boxed{\quad
       \mathbb E_\eta[\sigma(f)\mid\lambda]
                    =\int_{\mathbb R}\frac{2 f(z)}{\pi(1+z^2)^2}\,dz .
      \quad}                                                        \tag{3}
$$
同样适用于 $d\rho=e^{-\pi\lambda}d\eta$。若标准份额为零，这里按有限测度积分恒等式读。

为证旋转不变性，在休止动量 $p=m/2,\ k=0$ 处，$\varepsilon_{\sigma_\infty}=\mathsf E/m$。一般动量按保持 $\infty$ 的推进及零向旋转送回休止系，方向实坐标变为 $(z-k/(2p))/(m/(2p))$，由[仿射协变 (7)](../atlas/detector.md#切口的几何协变)及归一形状公式，这份概率正是送回后的能量除以 $m$。也可由 (2) 直接核对。选这一连续的休止系截面后，任意 $\Lambda$ 对归一形状的作用就是两端送回休止系后的空间旋转，因为两次送回的差保持休止动量。

在一次空间上 $\sigma_\infty,B_\infty$ 的联合谱压缩为与动量无关的有限律 $\eta$，这一点先用保持 $\infty$ 的共同群即可。对圆周概率的连续测试及 $\lambda$ 的有界连续测试，以 (2) 和 $B_\infty$ 协变作比较，故 $\eta$ 对上述依动量的旋转不变，先对几乎处处动量成立。休止截面连续，圆周旋转连续作用在概率空间上，故可在任一类时动量读取。特别取休止动量及任意纯空间旋转，得到所称结论。这里对圆周概率测试可直接用共同谱可测函数，因为在标准形状空间上 $\sigma\mapsto\varepsilon_\sigma$ 为 Borel 映射。取条件平均，圆周上的平均概率是 Haar 测度 $dz/(\pi(1+z^2))$，乘 $2/(1+z^2)$ 即给 (3)。

由[大频率的形状交织](timelike.md#结论)，(3) 也给标准磁通道在任何固定正比值频窗中实际形状读数的极限均值。没有把形状的全部分布替换成这个均值。
