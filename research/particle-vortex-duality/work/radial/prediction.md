# 一个片上强度的预测误差限制中性余谱

**研究推导，待复核。** 固定普通有隙 GG 配平点。沿用[单一片上强度](plane.md#结论)的 $s,\sigma>0$、$t_0>s$ 和平面内非零位移 $a$，定义
$$
                  I_b(t,x)=|Z(t,x+b)+i Z(t,x)|^2,\qquad
                  I=I_a(t_0,0).
$$
$Z$ 是用相对高度 $s$ 的附着角再作二维高斯平滑，全部统计量在[同一正概率](../lattice/phase.md)中读取。令
$$
 \begin{aligned}
     \mathcal G_l&=\sigma\{B(\operatorname{curl} h):
                                 h\in C_c^\infty(t>-l)\},\\
     \varepsilon(l)&=\| I-\mathbb E(I\mid\mathcal G_l)\|_2 ,
                                                   \qquad l\ge0.
 \end{aligned}
$$
实际反射空间中令 $\mathcal R=\mathcal H_0\ominus\mathcal V$，$m_{\mathcal R}=\inf\operatorname{spec}(H|_{\mathcal R})$，空空间取 $+\infty$。

## 结论

有
$$
       \boxed{\qquad
          \limsup_{l\to\infty} \frac1l\log\frac1{\varepsilon(l)}
                                               \le m_{\mathcal R}.
       \qquad}                                                       \tag{1}
$$
左边不需读取任意高阶涡线角核。$\|I\|_2^2$ 是四点带确定磁源，投影部分只用两点带任意旋度源及无荷律。零误差时对数取 $+\infty$。若左边为无穷，真实零荷点词空间等于磁通真空空间，此时只要纯两点旋转就有[全阶混合核的旋转](sector.md#结论)。若存在磁通真空以外的零荷向量，则对每个 $\delta>0$ 必有
$$
                \varepsilon(l)\ge c_\delta
                                e^{-(m_{\mathcal R}+\delta)l}.
$$
此外同一强度生成的反射读数有一个给右边的精确公式，见末节。尚未从 GG 估计取得 (1) 左边的严格正下界。

## 片上角的阶数界

记 $p=\Delta_1$。任意固定 $x,t$ 的 $Z$ 有某个 $\beta<1$ 满足
$$
                           \|Z(t,x)\|_k\le C k^\beta .             \tag{2}
$$
先在片上考虑未附着的 $V$，按[物理尺度矩增长](../lattice/phase.md#单位荷的矩增长)取偶数 $k$、空间小片直径 $r=k^{-29/4}$。若测试在片上上界一，支撑于一个这样的小片，所得读数的 $k$ 阶范数至多
$$
                   C r^{2-p} k^{(2+1/\gamma)p}
                               \qquad(p<\gamma<1).                 \tag{3}
$$
确实[小簇余因子](../lattice/cluster.md#结论)有统一上界。将片放大到固定大小，[行列式的上界](../lattice/vortex.md#单位荷的矩确定性)为
$C^k k^{2pk}\prod_i(1\wedge\delta_i)^{-p}$。在二维上估计乘积积分，用
$$
        \left[\int\prod_i
              (1+\sum_{j\ne i}|x_i-x_j|^{-\gamma})\right]^{p/\gamma}
                               \le C^k k^{pk/\gamma}
$$
并将参考面积归一。展开至多 $k^k$ 项，树叶逐次可积，任意有向圈先积去一个顶点的两条边，用 $2\gamma<2$，其余成为树。缩回给 (3)。这里选择略小于一的 $\gamma$ 是为了允许同一对顶点互选。

在每个小片的单位坐标 $w$ 上，将平面相位乘光滑截断后作 Fourier 展开。相位本身模一，任意固定阶 $m$ 的 $w$ 导数在 $L^{2k}$ 中至多 $C_m(1+r\sqrt{k})^m$，由[平面源投影 (4)](boundary.md#平面的谐延拓)及 $B$ 的次高斯矩。于是 Fourier 系数的 $L^{2k}$ 范数按频率可和且和有统一上界。每个确定 Fourier 测试用 (3)，以 $2k$ 代 $k$，片径只差固定因子。用 Hölder 并将高斯测试按片上界相加，共付 $C r^{-2}$。因此 (2) 可取
$$
                        \beta=(29/4+2+1/\gamma)p<1 ,
$$
只须 $\gamma$ 足够接近一，因 $41p/4<1$。

## 一份嵌套的反射空间

置
$$
   \mathcal A=\mathcal G_0\vee
        \sigma\{ I_{\pm a}(t,x): t\ge t_0,\ x\in\mathbb R^2\}.
$$
对 $L^2(\mathcal A)$，[附着角反射等距](boundary.md#结论)在通常概率范数下延成收缩
$$
                  \mathscr J:L^2(\mathcal A)\longrightarrow\mathcal H_0,
                     \qquad\overline{\operatorname{ran}\mathscr J}
                                         =\mathcal H_0 .            \tag{4}
$$
其在 $L^2(\mathcal G_0)$ 上的闭像为 $\mathcal V$。这里的等距指对反射半范数等距。

先考虑各强度的多项式乘有界 $\mathcal G_0$ 读数。任一有限积均在[互离附着词](boundary.md#结论)的概率二阶闭包中。具体先截断高斯，每一固定片的涂抹可由法向越来越窄的涂抹逼近，按[片上矩](plane.md#片上读数及聚类)对每个固定阶收敛。各平面可先换为一张共同的正时间平面，差相位属于 $\mathcal G_0$，由[平面变换式 (3)](plane.md#换到共同平面)。切去各对位置在对角小邻域的部分，误差在二阶范数下趋零。确实位置依赖相位先按光滑随机系数在整个积盒 Fourier 展开，系数按四阶范数可和，再对确定的限制测试和 $V$ 的乘积用四阶矩的碰撞支配。该支配在片上亦成立。于是分割到互离小窗即可，随机系数可截成有界 $\mathcal G_0$ 读数。反射配对按概率二阶范数连续，故多项式部分有所述收缩。

这些多项式在 $L^2(\mathcal A)$ 稠密。为证，若 $Y$ 与它们正交，固定有限个强度 $I_i$ 及有界 $\mathcal G_0$ 读数 $p_0$。将 $Y p_0$ 加权的复测度推到 $(\sqrt{I_i})_i$，各坐标再独立随机取正负号。全部矩为零，且由 (2) 和 Cauchy–Schwarz 有绝对指数矩，故特征函数恒零。平方映回即得 $Y$ 与一切这样的柱读数正交。故 $Y=0$。这也解释此处选择非负强度的理由。

最后按[同一位移的恢复](plane.md#一个空间间距足以比较不同的时刻)，在 $t\ge t_0$ 的全部中性附着词对 $\mathcal A$ 可测。共同平面可取在任何低于相应点表的正时刻。将[满射性 (1)](onto.md#结论)中的每一份制备都向正时间平移同一个 $b>t_0$，成为这里的读数。其像是原像乘 $e^{-bH}$，仍张成稠密子空间，得到 (4)。特别对 $S_l$ 表示的正时间平移有
$$
                      \mathscr J S_l=e^{-lH}\mathscr J .           \tag{5}
$$
可先在点词上作平移，再用概率二阶连续性。

## 预测误差

取有限个强度 $I_i=I_{\pm a}(t_i,x_i)$，$t_i\ge t_0$。由平移和保持时间的立方半周转动，
$$
            \|I_i-\mathbb E(I_i\mid\mathcal G_l)\|_2
                                      \le\varepsilon(l).
$$
因为向后增加时间只扩大可用的相对半空间。对
$F=p_0\,\Phi(I_1,\ldots,I_k)$，取 $p_0$ 有界且 $\mathcal G_0$ 可测，$\Phi$ 为有界 Lipschitz 函数。逐个把强度换成其条件期望，所得变量属于 $L^2(\mathcal G_l)$，与 $F$ 的二阶距离至多 $C_F\varepsilon(l)$。将其向正时间平移 $l$ 后，属于 $L^2(\mathcal G_0)$。若 $P_{\mathcal R}$ 为真实余空间的投影，(4)–(5) 即给
$$
                 \|e^{-lH}P_{\mathcal R}\mathscr J F\|
                                      \le C_F\varepsilon(l).        \tag{6}
$$
这些 $F$ 线性张成概率二阶稠密空间。若 $\mathcal R\ne0$，则对任一 $\delta>0$，必有某份 $F$ 使 $P_{\mathcal R}\mathscr J F$ 在能量低于 $m_{\mathcal R}+\delta$ 的部分非零。用这份 $F$ 在 (6) 给出 (1) 及其后下界。此处没有在除去片上高斯核或作随机比值时放大预测误差。

## 精确的谱底公式

对 (4) 的正侧变量，记反射半范数为 $\|\cdot\|_\Theta$。定义
$$
     d(l)=\sup_{\substack{F\in L^2(\mathcal A)\\ \|F\|_2\le1}}
                       \inf_{p_0\in L^2(\mathcal G_0)}
                                   \|S_l F-p_0\|_\Theta .
$$
由 (4)，内层恰为 $\|e^{-lH}P_{\mathcal R}\mathscr J F\|$。所以
$$
            d(l)\le e^{-m_{\mathcal R}l},\qquad
            \lim_{l\to\infty}\frac{-\log d(l)}l=m_{\mathcal R}.
$$
下界仍选 (6) 下方那一份 $F$，先按常数归一。上确界亦可限于这一类有界柱函数的有限和。若 $\mathcal R=0$，则 $d$ 恒零。本式和 (1) 分开了通常概率预测与反射空间的最优预测。
