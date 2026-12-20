# 普通平方泡图与荷二磁化率的混合下界

**研究稿，待复核。** 在三维最近邻零场铁磁 XY 的自由磁化率阈值 $\beta_\chi$，先取自由盒热力学极限。$|x|$ 为最大范数，$Q_R=\{|x|\le R\}$，设
$$
 z_x=e^{\mathrm i\theta_x},\quad G(x)=\langle z_0\bar z_x\rangle,\quad
 K(x)=\langle z_0^2\bar z_x^2\rangle,\quad
 \mathcal B_R=\sum_{Q_R} G^2,\qquad
 \mathcal K_R=\sum_{Q_R} K .
$$
不用四点 Wick 反设。令 $\gamma$ 为[普通单份有向流的无穷单端开迹](inversevisit.md)。令 $\gamma'$ 为其独立副本，记
$$
 P(x)=\Pr(x\in\gamma),\qquad
 \mathcal P_R=\mathbb E|\gamma\cap\gamma'\cap Q_R|
             =\sum_{Q_R}P(x)^2 .
$$
此处是独立实验，未将这两条链识别为同一四点展开中的两条链。

## 结论

沿所有整数半径，
$$
 \boxed{\qquad
     \mathcal P_R\le C\mathcal K_R\le C\mathcal B_R,\qquad
     \frac{\mathcal B_R^3\mathcal P_R}{(\log R)^4}\longrightarrow\infty .
 \qquad}                                                            \tag{1}
$$
特别有只含两个二点函数的不等式
$$
 \boxed{\qquad
       \frac{\mathcal B_R^3\mathcal K_R}{(\log R)^4}
                         \longrightarrow\infty .
 \qquad}                                                            \tag{2}
$$
例如在任何 $\mathcal K_R=O((\log R)^{1-\delta})$ 的无穷列上，$\delta>0$ 固定，有 $\mathcal B_R/(\log R)^{1+\delta/3}\to\infty$。这个结论给出荷二质量偏小时普通平方泡图必须增加的量。它与[三标记下界 (1)](threemark.md)的方向不同，两者可同时使用。

## 带负幂的壳比较

写
$$
 a_i=2^{3i/2}G(2^i e_1),\quad v_i=2^{3i/2}\sqrt{K(2^i e_1)},\quad
 V_i=\max_{0\le j\le i}2^{-\eta(i-j)} v_j,\quad
 U_i=2^{-3i/2}\sum_{Q_{2^i}}P(x),\qquad 0<\eta<1/2 .
$$
对任意固定 $0<p<3$，有
$$
 \begin{aligned}
       U_i&\le C_\eta V_i,\\
       \sum_{i=0}^n U_i^{-p/3}&=o\left(\sum_{i=0}^n a_i^p\right),\\
       \left(\frac1{n+1}\sum_{i=0}^n a_i^p\right)^3
       \left(\frac1{n+1}\sum_{i=0}^n v_i^p\right)&\longrightarrow\infty .
 \end{aligned}                                                       \tag{3}
$$
第一、二式还给 $\sum_{i=0}^n V_i^{-p/3}=o(\sum_{i=0}^n a_i^p)$。负幂中保留内层的指数权最大值，最后的正幂式无需此最大值。

对固定 $x$，由[普通单访换向](../switch/visit/ordinary.md)及[负矩文](inversevisit.md)中固定盒的访问时间截断，
$$
              P(x)=\lim_{|b|\to\infty}
                  \frac{\langle z_x^2\bar z_0\bar z_b\rangle}{G(b)}.
$$
在远端可取 $b=2^m e_1$ 使 $a_m$ 为历史纪录。这样的 $m$ 趋于无穷由[严格端点 (1)](strictendpoint.md)保证，按壳求和有 $X_{2^m}\le C2^{3m}G(b)$，$X_r=\sum_{Q_r}G$。故在 $2^j\le |x|<2^{j+1}$ 时，[近腿估计 (1)](nearleg.md)给
$$
                   P(x)\le C_\eta 2^{-3j/2} V_j .
$$
这里 $|x-b|$ 与 $|b|$ 可比，所用尺度比较见[自由态两点估计](../infrared/scale.md)。$P(0)=1$ 可由 $C V_0$ 吸收。用 $V_j\le 2^{\eta(i-j)}V_i$ 对 $j\le i$ 的各壳求和，得到 (3) 第一式。平方求和则给
$$
        \mathcal P_{2^n}\le C_\eta\sum_{i=0}^n V_i^2
             \le C'_\eta\sum_{i=0}^n v_i^2\le C''_\eta\mathcal K_{2^n}.
$$
第二步将最大放大为几何权求和，第三步用[荷二位置比较](../switch/visit/macro.md)于互不相交的一范数壳。任意 $2^n\le R<2^{n+1}$ 可直接以 $j\le n$ 估计 $Q_R$ 而保持右端不变。又 $K\le G^2$ 由[背景 Gram 比较 (2)](../switch/background.md)给出，这就证明 (1) 的上界。

因 $U_i=2^{-3i/2}\mathbb E N_{2^i}$，以 $q=p/3$ 应用 Jensen 和[普通访问数的负矩 (1)](inversevisit.md)得到 (3) 第二式。Hölder 给出
$$
 n+1 \le
       \left(\sum_{i=0}^n U_i^{-p/3}\right)^{3/4}
       \left(\sum_{i=0}^n U_i^p\right)^{1/4} .
$$
于是 (3) 最后一式甚至可用 $U_i$ 代替 $v_i$。要恢复 $v_i$ 只须应用第一式及 $\sum V_i^p\le C_{\eta,p}\sum v_i^p$。

最后在 $p=2$ 时，令 $Z_j$ 为 $P(x)^2$ 在 $2^{j-1}<|x|\le 2^j$ 上的和，$j=0$ 包含整个 $Q_1$。对每壳先作 Cauchy–Schwarz，得到
$$
        U_i\le C\sum_{j=0}^i2^{-3(i-j)/2}\sqrt{Z_j},\qquad
        \sum_{i=0}^n U_i^2\le C\mathcal P_{2^n}.
$$
使用几何卷积的平方和界和 $\sum_{i\le n}a_i^2\le C\mathcal B_{2^n}$ 即得 (1) 第二式，非二进半径只需单调性。由此得到 (2)。

临界性通过严格端点与负矩证明中的浅层反射和单端极限进入。即使有 (2)，$\mathcal K_R$ 和 $\mathcal B_R$ 仍可能同时只有次幂增长。要从普通二点得到非高斯子列，仍缺 $\mathcal B_R\lesssim X_R^2/R^3$ 或能替代它的尺度增长。
