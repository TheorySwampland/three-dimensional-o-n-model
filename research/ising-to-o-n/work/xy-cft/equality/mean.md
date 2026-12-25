# 只在一次磁向量上取一个角均值

**研究推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 取一份磁场子列极限。假设实分量二点为 $C\delta_{ij}|x-y|^{-2\Delta}$ 且无接触项，$C>0$，$1/2<\Delta<1$。不预设高阶尺度律。使用[强局域磁代数](../modular/local.md)、[双锥的一次空间](../modular/projection.md)和[一枚外腿的相位](../modular/phase.md)。下面给出从圆盘模读数到共形性的缩短步骤，尚需格点上的角比较。关键在于二点已知时可将整个角比较减掉一次磁场的精确答案，剩下一份非负量。

[Huang 第 23 章](https://hexagonmath.org/pdf/2612.02399v2)对全部内部词向量使用截断圆锥的模生成元、两个方向的 Abel 反演及小盘上的单腿估计。[Ising II 的双向条件](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Diamond/ConeComparison.lean)也包含两端的角比较。以下只取一次磁向量、一向的角平均上界和一个固定有限的远端区间。不必识别任何截断圆锥的模群，更不假设整个过去锥上的真空分离性。

## 读数和一条充分条件

在实时间真空表示中取 $\xi=\phi^1(f)\Omega$，$f$ 实、光滑、支在 $|t|+|x|<R$ 内，$R>0$ 固定。对 $a,b>R$，$O(a,b)$ 为两尖 $(-a,0),(b,0)$ 的开放双锥，$E(a,b)$ 为 $M(O(a,b))_{\rm sa}\Omega$ 的实闭包。以 $E_1(a,b)$ 记只取支在同一双锥内的第一分量实一次磁窗所得实闭包。真空希尔伯特空间的复内积在第二槽线性。标准实空间的模形式记为
$$
 k_E(\xi)=-\frac{1}{2\pi}\langle\xi,\log\delta_E\,\xi\rangle.
$$
一次空间的模算子在一次磁向量的复闭包 $\mathcal H_1$ 内取。记 $\mathcal E=\langle\xi,H\xi\rangle$，$e^{itH}$ 为时间平移。

假设对每枚上述 $\xi$ 有一组可测标量上盖 $F(a,b)$ 满足
$$
 F(a,b)\ge k_{E(a,b)}(\xi),                                           \tag{1}
$$
以及对某个 $Y>R$ 和一列 $a\to\infty$，取 $L=a+Y$，
$$
 \boxed{\quad \int_Y^\infty F(a,b)\,
       \frac{\sqrt L\,db}{\pi(a+b)\sqrt{b-Y}}
       \le\frac{L\mathcal E}{2}+o(L^{-1/2}).\quad}                   \tag{2}
$$
(1) 在各列及几乎处处 $b>Y$ 成立即可。$Y$ 可以固定为仅依赖 $R$ 的数。**则这份磁场的全部分离核共形，且全场律伸缩协变。** 事实上可只取大于 $Y$ 的任意一个固定 $b_0$ 作过去尖锥的顶点。

## 两层正差

对任意闭实线性子空间 $E$，包括不标准的情形，定义闭实线性关系
$$
 \mathcal G_E=\{(u+iv,u-iv):u,v\in E\}.
$$
在两槽权为 $s,1$ 的实直和空间中，把 $(\xi/s,0)$ 投到 $\mathcal G_E$，首坐标记 $R_E(s)\xi$。对标准空间这是 $(s+\delta_E)^{-1}\xi$，也适用于在较小复空间中标准且 $\xi$ 属于该复空间的情形。对 $E\subset F$，
$$
 \langle\xi,(R_F(s)-R_E(s))\xi\rangle
      =\|\operatorname{proj}_{\mathcal G_F}(\xi/s,0)
               -\operatorname{proj}_{\mathcal G_E}(\xi/s,0)\|_{s,1}^2. \tag{3}
$$
式左取实内积，标准情形复内积值亦为实数。定义右端关于 $s>0$ 的积分为 $J(F,E;\xi)$。由对数的预解式积分，
$$
      k_F(\xi)-k_E(\xi)=J(F,E;\xi)/(2\pi)\ge0
$$
对两个标准空间及有限绝对一阶矩成立。双锥中这里的矩有限，下端由 $\xi\in E$ 给出 $\langle\xi,\delta_E\xi\rangle=\|\xi\|^2$；上端可比较包含双锥的楔形，楔形模生成元为 Lorentz 推进，紧支光滑一次磁向量在其定义域内。也可由 (1)–(2) 只在需要的几乎处处半径取得有限性。

一次空间的双曲时间给出精确值
$$
 F_1(a,b)=k_{E_1(a,b)}(\xi)
      =\frac{ab\mathcal E+(b-a)d-c}{a+b}.                            \tag{4}
$$
这里 $d,c$ 是与 $a,b$ 无关的实数。确实由[一次模流 (4)–(5)](../modular/projection.md)在单位双锥取双曲时间导数，再移到中心 $(b-a)/2$、半径 $(a+b)/2$ 的双锥，作用在点场真空向量的微分为
$$
 \frac{ab\partial_t+(b-a)(t\partial_t+x\cdot\nabla+\Delta)
       -[(t^2+|x|^2)\partial_t+2t(x\cdot\nabla+\Delta)]}{a+b}.
$$
作用在测试上取转置，乘 $-i$ 后与 $\xi$ 配对即 (4)。只对一次空间使用二点的变换律。于是由 (1)、(3)
$$
 0\le J(E(a,b),E_1(a,b);\xi)\le2\pi(F(a,b)-F_1(a,b)).                \tag{5}
$$

## 从角均值取出一个固定区间

(2) 中的权是 $v=1/(a+b)$ 在 $0<v<1/L$ 上的反正弦分布 $dv/(\pi\sqrt{v(1/L-v)})$，所以 $\mathbb E v=1/(2L)$。将 (4) 写为 $a\mathcal E+d-(a^2\mathcal E+2ad+c)v$，其平均恰为
$$
 \frac{L\mathcal E}{2}-\frac{Y^2\mathcal E-2Yd+c}{2L}.
$$
故 (5) 右端对这一概率权的平均为 $o(L^{-1/2})$。对每个固定紧区间 $J_0\subset(Y,\infty)$，该权的密度下界是 $c_{J_0} L^{-1/2}$，得
$$
     \int_{J_0} J(E(a,b),E_1(a,b);\xi)\,db\longrightarrow0 .           \tag{6}
$$

固定 $b>Y$，令 $E^-(b)$ 为支在过去锥 $t+|x|<b$ 的自伴磁词作用在真空上的实闭包，$E_1^-(b)$ 为一次版本。相应双锥空间随 $a$ 增大穷尽这些锥空间，因为每个紧支都被某个双锥包含。两图投影因此强收敛，对每个 $s>0$ 成立。用 Fatou 和 (6)，几乎每个 $b>Y$ 有 $J(E^-(b),E_1^-(b);\xi)=0$。可测性也可在 (3) 两个单调项上分别取得。投影随 $s>0$ 连续，由紧区间上等价范数的变分公式或最小二乘的正规方程即得。

在 $s=1$，图的两槽分别为 $(p_E\xi-i p_E i\xi)/2$ 与 $(p_E\xi+i p_E i\xi)/2$，$p_E$ 为实正交投影。因此
$$
             p_{E^-(b)}i\xi=p_{E_1^-(b)}i\xi .
$$
对可数稠密实窗先取共同的 $b$，更换 $b$ 时用时间平移的强连续性即得每个 $b>Y$。也可只保留共同的一个 $b$。由于两个投影在 $\xi$ 上本来就相同，而小双锥内一次磁向量的复张成在 $\mathcal H_1$ 中稠密，投影在 $\mathcal H_1$ 上相同。这里允许 (2) 的逼近列依赖于 $\xi$。

过去锥一次空间与 $e^{-i\pi\Delta}\phi^1(q)\Omega$ 在实辛形式下正交，$q$ 严格位于锥尖的未来，按实窗涂抹。这直接来自两点的类时相位，或由[未来锥的式 (2)](../modular/cone.md)作时间反演。投影相同，故对过去锥内任意自伴磁词 $P$ 也有
$$
          e^{-i\pi\Delta}\langle P\Omega,\phi^1(q)\Omega\rangle
                   \in\mathbb R .
$$
平移锥尖到单位双锥上端点，正好是[类时检验 (1)](../modular/phase.md)，由[双锥投影与单场传全词](../modular/projection.md)即得共形。这里不需要整个过去锥代数标准，也没有把高阶尺度律当成输入。

## 适用范围

(2) 只是**单向上界**。计算仅用一次空间在此权下的平均与楔形上界相差 $O(1/L)$，而固定区间的概率为 $L^{-1/2}$ 量级。若只在某一列尺度上观察到 $t^{p+o(1)}$ 的二点盒质量，尚不能使用 (4)。已知的非高斯复返场仍缺精确幂律或相应替代下界。
