# 镜面首达的算子绝对值及逼近代价

研究推导，待复核。接续[镜面荷的和差矩阵](cut.md)和[正子算子比较](dominate.md)。一份普通开迹先到达镜面时，只有带荷的一侧受到削弱。这时和差矩阵一般不再正半定。下面可把它的绝对值精确算出。得到一族具体的正算子，范数已足以检验假设温带。要比较的是各个算子分别能否被同一镜面矩阵近似支配。

## 只须互换两张无源图

取[单份首次到达式 (2)](../erosion/once.md#有限图上的分离)。按各自原始的二范数归一化 $U,Z$，记它们的 Fourier 表为 $u,\Omega$，记首达系数 $A_i$ 除以 $\|U\|_2$ 后的 Fourier 表为 $v_i$。故
$$
       u=\sum_{i\in D} S_i v_i,\qquad q=\sum_i\|v_i\|^2
                       \ge 1/\|G_{DD}\| .
$$
$v_i$ 是非负的偶表，为若干削弱过的无源半图配分的正混合，允许积分。还有 $q\le1$，因内积中无负项。沿用[和差重排](cut.md#边界-fourier-表) $\mathcal W$、$R_i s=2e_i-s$ 诱导的反射与净荷乘子 $D_i$。在 $\ell^2(E_1)$ 上置
$$
 X=\mathcal W(u,\Omega),\quad
      C_i=\mathcal W(S_i v_i,\Omega),\qquad P_i=\mathcal W(S_i\Omega,v_i).
$$
则有
$$
 \boxed{\qquad
       X=\sum_i C_i,\quad P_i=C_i R_i=R_i C_i=|C_i|,\quad
       Y_i=\tfrac12(P_i+C_i)\succeq0,\quad R_iY_i=Y_i .
       \qquad}                                                       \tag{1}
$$
并且
$$
 \begin{aligned}
    \tfrac12 q\le \sum_i\|Y_i\|_{\rm HS}^2&\le q,\qquad
        \sum_iY_i\succeq X,\\
    \left\|\sum_i Y_i\right\|_{\rm HS}^2&\le \|G_{DD}\|q,\qquad
    \|Y_i\|_{\rm HS}^2=\tfrac12(\|v_i\|^2+\langle\Omega,v_i\rangle^2).
 \end{aligned}                                                       \tag{2}
$$

确实，反射使和、差两表互换，只用到了偶性和 $s\equiv r\bmod 2$。要证 $P_i\succeq0$，先固定削弱后的各边 $J'_e\le J_e$，去掉两指标相同的平移 $e_i$。对应的双角函数是强图在和角、弱图在差角的乘积，面外也按和差角作变量。每条边的指数因此为
$$
      (J_e+J'_e)\cos d_e\alpha\cos d_e\gamma
        -(J_e-J'_e)\sin d_e\alpha\sin d_e\gamma.
$$
将第二份角反号，展开即为非负系数乘实函数的自外积之和。面外积分仍为这种和。这里第二份角的反号正是取 Fourier **矩阵**时第二个指标的共轭，故矩阵半正定。再取正混合即可。$C_i$ 自伴，$C_i^2=P_i^2$，因而 (1) 成立。

两张算子的范数都是 $\|v_i\|$，两者内积等于 $\langle\Omega,v_i\rangle^2$。正部 $Y_i\succeq C_i$，相加得下界。又 $Y_i\preceq P_i$，而
$$
            \langle P_i,P_j\rangle
                  =G_{DD}(i,j)\langle v_i,v_j\rangle,
$$
得到 (2) 的上界。特别不必要求首达恰好落在某个指定点的概率已有正下界。

## 支配可以带误差

取任意 $t\ge1$。逐点选 $0\preceq Z_i\preceq tX$，不要求 $R_iZ_i=Z_i$，置
$$
       d_t^2=\sum_i\|Y_i-Z_i\|_{\rm HS}^2.
$$
若各点总边强有统一上界，则对所有 $K\ge2$，
$$
 \boxed{\quad
     \sqrt{q/2}\ \le t\sqrt{H_D}
              + C t\sqrt{|D|}\,e^{-K}
              + C(1+K)\,[d_t+\sqrt{d_t\sqrt q}] .
       \quad}                                                       \tag{3}
$$
事实上可把最后一项改为 $C(1+K)^2 d_t$。下面给两种直接估计。

用 $\tilde D_i=1+\max(-K,\min(K,D_i-1))$，则 $\tilde D_i$ 在反射不变空间内压缩为一。因此 $\operatorname{tr}(\tilde D_iY_i\tilde D_iY_i)=\|Y_i\|_{\rm HS}^2$。同[正子算子 (1)](dominate.md#各点分别作正算子比较)，
$$
      \operatorname{tr}(\tilde D_i Z_i\tilde D_i Z_i)
                \le t^2\operatorname{tr}(\tilde D_i X\tilde D_i X).
$$
右边逐点除掉 $t^2$ 后开方，与 $\|X^{1/2}D_iX^{1/2}\|_{\rm HS}$ 的差至多 $C e^{-K}$。的确对 $B=D_i-\tilde D_i$，
$$
   \operatorname{tr}(B X B X)\le \operatorname{tr}(B^2 X^2)
           = \mathbb E\,B(n_i+m_i)^2 ,
$$
$n,m$ 独立取 $u^2,\Omega^2$。两表在整个镜像图中是带荷及无源净流在单个半图的边界读数。它们在一点的任意固定指数矩一致有界，由[单边乘常数估计](cut.md#与温度导数的关系)直接对该点接触的全部边使用即可。

将上面第一条迹等式中的 $Y_i$ 逐个换成 $Z_i$，总误差至多
$$
             (1+K)^2d_t(2\sqrt q+d_t).
$$
先对 $X$ 的诸项用二范数三角，再用 $\sqrt{x+y}\le\sqrt x+\sqrt y$ 即得 (3)。或者若 $d_t\le\sqrt q$，将平方之差除以两边平方根之和，此和至少为 $\sqrt{q/2}$，得到所说的 $C(1+K)^2d_t$。$d_t>\sqrt q$ 时该估计显然。若 $Z_i$ 已有反射不变性，则不需要截断，直接由[原比较 (1)](dominate.md#各点分别作正算子比较)得到 $\sqrt{q/2}\le t\sqrt{H_D}+d_t$。

## 对柱的限制

固定宽度 $R$，令两枚源远离镜面。$X,u,\Omega$ 都有强极限。各个 $S_i v_i$ 逐项夹在零和 $u$ 间，因而可沿共同子列在二范数收敛。(1)–(3) 仍成立，且 $q$ 在不同子列都至少为 $\|G_{DD}\|^{-1}$。

在[假设的开温带](cut.md#无限柱推论)中几乎每个逆温度，沿二进 $R$，若 $0<\delta<(p-1)/2$，则对 $t=R^\delta$，所有这样的首达分解均有
$$
       \boxed{\qquad
       \inf_{0\preceq Z_i\preceq tX}
             \sum_i\|Y_i-Z_i\|_{\rm HS}^2
             \ \ge\ \frac{c}{\log^4 R}\sum_i\|v_i\|^2 .
             \qquad}                                                \tag{4}
$$
若限定 $R_i Z_i=Z_i$，可去掉对数。这里 $p>1$ 来自[普通二点严格幂](../xy/endpoint.md)。确实 $t^2 H_D\|G_{DD}\|\to0$。取 $K=10\log R$，使用 (3) 后的线性误差式即得。此处算出了首达的正部及必要的逼近误差，尚无独立的逼近上界。
