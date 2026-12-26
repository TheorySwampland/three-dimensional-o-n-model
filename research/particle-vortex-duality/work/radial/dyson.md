# 次指数能量界下的扩维波数据

**研究推导，待复核。** 用[单外腿交换子](causal.md)的 (2)–(4)，$p=(m,\mathbf0)$。本页给出本问题中 Jost–Lehmann–Dyson 表示所需的 Cauchy 数据。核心是先在光锥旁作实推动，再付 Gevrey 截断的代价。只对固定紧动量集要求数据估计，不作全局温和假设。辅助波的几何沿用[因果频谱引理](../thermal/commutator.md#从一段类时线向双锥传播)。

## 结论

以 $U$ 表 $C_p$ 或 $D_p$ 任一分量，固定
$$
 \gamma=13/25,\qquad \beta=10/9,\qquad \alpha=1/\beta=9/10 .
$$
对 $k$ 的紧支 Gevrey 阶 $\beta$ 测试，置
$$
      W(k,z)=\mathcal F_{X\to k}
              [U(X)\cos(z\sqrt{X^2})],\qquad z\in\mathbb R .
\tag{1}
$$
根号中的 $X^2=t^2-|\mathbf x|^2$，余弦按整幂级数。该式能以因果锥附近的分割定义。它光滑依赖 $z$，解
$$
   (\partial_{k^0}^2-\Delta_{\mathbf k}-\partial_z^2)W=0,\qquad
              W(k,0)=\widehat U(k),\qquad W_z(k,0)=0.
\tag{2}
$$
在固定紧集及固定导数常数 $B$ 上，记
$\|\varphi\|_B=\sup_\ell\|\partial^\ell\varphi\|_\infty/
       (B^{|\ell|}(|\ell|!)^\beta)$，有
$$
       |\langle W(\cdot,z),\varphi\rangle|
          \le C_B\|\varphi\|_B\exp(C_B(1+|z|)^{4/5}).
\tag{3}
$$
任意固定阶偏导数亦然。

取 $0<\delta<\min(m/4,(m'-2m)/2)$，在四维扩充动量空间取图
$$
  u^0=\ell(r)=m-\sqrt{\delta^2+(1-4\delta^2/m^2)r^2},\qquad
       r=|\mathbf u|,\qquad \kappa\in\mathbb R
\tag{4}
$$
其中 $\kappa$ 是图上的附加坐标。此图有一致类空斜率。$W$ 的值和法向导数在图上为 Gevrey 测试的连续泛函，在 $\kappa$ 的单位窗上有 (3) 同阶界。两份数据均支在
$$
  0\le r\le m/2,\qquad u,\ v=p-u\in\overline V^+,\qquad
 0\le v^2\le\delta^2,\qquad
 \begin{cases}
       |\kappa|\ge m-\delta & (C_p),\\
       |\kappa|\ge 2m-\sqrt{u^2}\ge m+\delta & (D_p).
 \end{cases}
\tag{5}
$$

## 余弦乘子的估计

设 $\|\varphi\|_B\le1$。其 Fourier 变换 $\eta$ 在复点有
$$
             |\eta(X+iY)|\le C_B e^{-c_B|X|^\alpha+C|Y|}.
$$
在模最大的坐标对 $\varphi$ 分部积分，取阶数 $c_B|X|^\alpha$ 即可。置 $K=1+|z|$，$a=K^{-1/5}$。在 $|t|\lesssim a$ 的锥尖用直径 $O(a)$ 的盒。其余用 $|t|\asymp L\ge a$ 的二进层，接着按
$$
        X^2\asymp d^2,\qquad a\lesssim d\lesssim L
$$
二进分层，贴光锥的一层 $|X^2|\lesssim a^2$ 取 $d=a$。每层再把方向分成角宽 $d/L$ 的片。$d\asymp L$ 时可不分角。在时间的两侧按 $\mathbf x/t$ 选定空间轴。用固定 Gevrey 平顶窗之差作分割，$X^2$ 只需在 $-C a^2$ 以上延拓，分割和在整个闭因果锥邻域为一。

沿片中心方向作实推动，倍率 $D=L/d$，把大的光向分量除以 $D$，小的乘以 $D$。片内原来两光向分量分别为 $O(L)$ 和 $O(d^2/L)$，横向为 $O(d)$。故在新坐标 $X'$ 是直径 $O(d)$ 的盒，$p'$ 的大小为 $O(D)$。在 $X'/d$ 中所有窗的 Gevrey 常数一致。确实 $t/L$ 是有界线性函数，$X^2/d^2$ 是固定二次式，角片在 $d/L$ 小时可取垂直分量除以平行分量再乘 $L/d$，分母除以 $L$ 有正下界。这些函数在固定复邻域有界，复合固定 Gevrey 窗保留导数界。每层片数至多 $C(1+L/d)$。

在推动后的片内给 $\eta$ 求 $n$ 阶导数，用 Cauchy 半径 $c\min(d,n/D)$，复扰动在原坐标至多 $cL$，得上界
$$
           C^{n+1}(D+n/d)^n e^{-c_B L^\alpha}.
$$
若 $X^2\asymp d^2$ 且远离锥面，根号在半径 $c d$ 内有界一阶导数，取半径 $c\min(d,n/K)$ 得余弦导数界 $C^{n+1}(K+n/d)^n$。锥尖和贴锥一层直接在半径 $c a$ 用整函数界，代价 $C^{n+1}n!a^{-n} e^{C K a}$。分割窗的 $n$ 阶导数至多 $C^{n+1}(n!)^\beta d^{-n}$。因而整份乘积的 Fourier 变换及固定阶导数，除去 $L,d,K$ 及其倒数的固定多项式因子，至多为
$$
       C e^{C K a-c_B L^\alpha}
       \begin{cases}
          1 & |\xi|\le C_B(K+D),\\
          e^{-c_B(d|\xi|)^\alpha} & |\xi|> C_B(K+D).
       \end{cases}
$$
这里 $\xi$ 与 $X'$ 配对。第二行取 $n$ 为 $c_B(d|\xi|)^\alpha$ 的整数部，在模最大方向分部积分。角片端点处只对光滑乘积求导。

按[外腿的局部界 (4)](causal.md#固定外动量的界)在新坐标按单位盒求和，变换流指标至多多一份 $D$ 的幂。最坏指数为
$$
   C K a + C K^\gamma + C (L/d)^\gamma
        + C_B d^{-\alpha\gamma/(\alpha-\gamma)}-c_B L^\alpha .
$$
用 $d\ge a$，以最后一项的一半吸收第三项，附加代价至多 $C_B a^{-\alpha\gamma/(\alpha-\gamma)}$。因为
$\alpha\gamma/(5(\alpha-\gamma))<4/5$，按 $L,d$ 及角片求和即得 (3)。锥尖取 $L=d=a,\ D=1$ 同理。固定阶偏导只添多项式，可在同一估计中吸收。

每片均在真实因果分布上测试，分割求和绝对收敛。两个选择可用共同细分比较，在固定 $z$ 紧集取同一个 $a$，分割的差在锥支撑附近消失。$z=0$ 时尾和也按原坐标的 Gevrey 测试拓扑和 Fourier 衰减收敛。例如取 $a=1$，上面在推动后估出的尾和同样控制乘一份 $|t|\le L_0$ 平顶窗的误差，先在有界时间锥内撤去分割，再令 $L_0$ 趋于无穷。故 (2) 由乘法恒等式成立。

## 在类空图上读数据

这里不能直接把任意 Gevrey 泛函限制在超曲面上。先在 $k$ 中用紧支 Gevrey 近似单位卷积 $W$，得光滑波 $W_\epsilon$。在图 (4) 的紧片上取测试，用它作另一光滑波 $V$ 的值或法向导数，另一数据取零。用相应的面积因子把测试写成图内积的形式。两波的守恒通量
$$
       \int_{\Sigma} (W_\epsilon\,\partial_n V
                          -V\,\partial_n W_\epsilon)\,dS
$$
可换到任一张平行图 $u^0=\ell(r)+h$。在 $h$ 的小固定区间按一枚光滑 Gevrey 概率密度平均，右边即成为对 $W_\epsilon$ 及一阶导数的体测试。有限传播使支撑只扩大固定量。

说明这里所用的测试界。类空图的普通光滑 Cauchy 解可由平直波的 Kirchhoff 核和 Green 公式取得，也可用局部能量法。图坐标 $(h,\mathbf u,\kappa)$ 中方程对 $\partial_h^2$ 的系数为 $1-|\nabla\ell|^2>c$，其余为含至多一次 $\partial_h$ 的一、二阶导数，系数实解析且在指定紧片的复邻域有界。两个初值给切向 $n$ 阶导数界 $C^{n+1}(n!)^\beta$。方程递推给 $j$ 次 $\partial_h$、$n$ 次切向导数界
$C_0 C_1^{n+j}C_2^j((n+j)!)^\beta$。确实分给系数的 $l$ 次导数付 $C^{l+1}l!$，与二项系数及余下阶乘相乘至多再付 $C^{l+1}$，取 $C_1>2C$，固定多项和再由减少一次法向阶所省的 $C_2$ 吸收。换回平直导数仍有同阶界。对平直常系数导数逐个用波能量穿过两张平行图，法向通量与所有一阶导数平方和一致等价，零阶范数另由积分控制。再用固定阶 Sobolev 界即得体测试的 Gevrey 界，常数对 $\kappa$ 平移不变。

由 (3) 收敛得到两份数据及所述估计。在以上平均公式内让卷积转给测试，导数常数放大固定倍后有测试范数收敛。反过来，按 Green 公式从该图恢复 $z=0$ 的 $W$。核是
$$
         \frac1{2\pi}\operatorname{sgn}(k^0-u^0)
             \delta\big((k-u)^2-\kappa^2\big)
\tag{6}
$$
以及对源点的一次法向导数，号数按上式通量选择。可先对光滑波使用公式。若支撑避开 $\kappa=0$，将 (6) 与 $k$ 的紧支 Gevrey 测试配对后，沿 $k^0=u^0\pm\sqrt{|\mathbf k-\mathbf u|^2+\kappa^2}$ 积分，所得函数在相关紧片保持 Gevrey 阶，故可取极限。下节同时给出卷积波在所需紧片中一致避开 $\kappa=0$。

## 数据的支撑

令 $a_-=m$ 或 $m'$ 分别对应两波。由 (3) 的[轴上谱支撑](causal.md#外腿协变性)，$z=0$ 时波及所有导数在
$$
        m-\sqrt{r^2+a_-^2}<u^0<\sqrt{r^2+4m^2}
$$
中消失，卷积波只需两端留固定正余量并取 $\epsilon$ 充分小。由[类时线上的全阶零点](../thermal/commutator.md#从一段类时线向双锥传播)，波在下列开区中消失，
$$
 m-\sqrt{r^2+(a_--|\kappa|)_+^2}<u^0
              < \sqrt{r^2+(2m-|\kappa|)_+^2}.
\tag{7}
$$
事实上右边是 $\sqrt{|\mathbf a|^2+4m^2}-\sqrt{|\mathbf a-\mathbf u|^2+\kappa^2}$ 对 $\mathbf a$ 的上确界，先取径向同向再求极值。左边同理。严格不等式允许选取轴上间隙内一下一上两个端点，使目标点在其开双锥内。连接两端的类时线也在轴上间隙内，因为两条边界图是 $1$-Lipschitz。对每个紧子集可用有限覆盖。

在 (4) 上，$r>m/2$ 时有 $m-r<u^0<r$，由 (7) 全部消去。$r\le m/2$ 时有 $u^0\ge r,\ m-u^0\ge r$ 及 $v^2=\delta^2(1-4r^2/m^2)$。要出 (7)，必须
$$
       |\kappa|\ge 2m-\sqrt{u^2}\qquad\text{或}\qquad
       |\kappa|\ge a_--\sqrt{v^2}.
$$
第一项至少 $m+\delta$。对 $D_p$，第二项严格大于 $2m$，故总有第一项。对 $C_p$，第二项至少 $m-\delta$。这就给出 (5)。这里仅最后一步使用了 $m'>2m$。
