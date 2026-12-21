# 普通桥的非负时间迫使二荷响应只有一个磁方向

**研究推导，待复核。** 三维最近邻临界自由 XY。核心输入是[多质量链公式 (3)](../branch/chain.md#链公式)。它涉及二荷的任意固定阶连通插入，单靠三点的质量谱不能代替它。其余部分只用普通桥时间矩、二点和三点的核不等式。[第二次插入](../branch/rankone.md)将在此基础上处理链中间的方向，[跨层事件](screen.md)只用本页的端部公式。

## 输入

记 $G_{\rm lat},K_{\rm lat}$ 为点积及二荷二点。取磁高斯极限列，$g_R=G_{\rm lat}(Re_1)$、$b_R=\sqrt{K_{\rm lat}(Re_1)}$，假定有 $3/2<\rho<2$ 使
$$
                    b_s/b_R\le C_0(R/s)^\rho\quad(1\le s\le R).
$$
普通场与二荷场的读数分别为 $Z=z/\sqrt{g_R}$、$U=z^2/b_R$，置 $X=\sqrt2\operatorname{Re} Z$、$D=\operatorname{Re}U$。取分离点词的共同极限，写 $G(|a-b|)=\langle X(a)X(b)\rangle$，以下连续距离均为欧氏长度。

具体使用的链公式如下。设 $\mathfrak h=\int^\oplus\mathfrak k_m\,d\varrho(m)$ 是质量 $m\ge0$ 上的实 Hilbert 空间直积分，$Y(r)$ 为乘子 $e^{-mr}/r$。取可测向量 $e(m)$，其平方长度乘 $d\varrho$ 为磁质量谱 $d\mu$，故 $G(r)=\langle e,Y(r)e\rangle$。要求 $\int (1+m^2)^{-1}d\mu<\infty$。允许 $e$ 不在 $\mathfrak h$ 内。另有实对称算子核 $A(m,n)=A(n,m)^*$ 满足
$$
       \int_{[0,M]^2}\|A(m,n)\|_{\rm HS}^2\,d\varrho(m)d\varrho(n)
                    \le C M^{2\rho-2}\qquad(M\ge1).                 \tag{1}
$$
在互异点上，对每个 $k\ge1$ 有
$$
 \operatorname{cum}(X(a),X(b),D(x_1),\ldots,D(x_k))
  =\sum_{\pi\in\mathfrak S_k}
      \langle e,Y(r_0) A Y(r_1) A\cdots A Y(r_k)e\rangle,             \tag{2}
$$
其中 $r_0,\dots,r_k$ 为 $a,x_{\pi(1)},\ldots,x_{\pi(k)},b$ 相邻距离。

对非负光滑紧支窗 $f,g$，取经 $f(a/R)g(b/R)/(R^6 g_R)$ 混合的[普通桥测度](../speed/prefix.md)，只除真空配分，总质量趋于 $\langle f,G g\rangle$。$T_x$ 是桥在 $x$ 的实际时间，包括重访。给有界开集 $E$，边界 Lebesgue 零测，置
$$
                    T_E=\frac1{R^3 b_R}\sum_{x\in RE} T_x .
$$
由[实际时间版本 (7)](../branch/chain.md#实际时间的幂)，普通桥的时间矩满足
$$
   \lim_R\int T_E^k\,d\Pi_{fg}
        =\int f(a)g(b)\int_{E^k}\operatorname{cum}(X(a),X(b),
                       D(x_1),\ldots,D(x_k))\,d^k x\,da\,db .        \tag{3}
$$
两磁窗及 $E$ 可相互交叠。引文的分格递推已排除对角贡献。用光滑窗夹逼开集时，边界薄层由一阶矩绝对连续与总时间高阶界去掉即可。各阶矩只在固定阶使用。以下先把 (3) 写成算子幂，再用真实时间的非负性。

## 一个紧自伴算子

在 $\mathcal H=L^2(E;\mathfrak h)$ 上记 $K$ 为逐质量作用的正算子，$K_m$ 是 $Y_m(|x-y|)$ 限制在 $E$ 上。由全空间 Fourier 变换及行和，
$$
     K_m>0,\qquad \|K_m\|\le C_E (1+m^2)^{-1}.
$$
严格正号指核空间平凡。$A$ 只作用于质量槽，置
$$
               T=K^{1/2} A K^{1/2}.
$$
这是有界紧自伴算子。事实上
$$
        \int\frac{\|A(m,n)\|_{\rm HS}^2}{(1+m^2)(1+n^2)}
                                        d\varrho(m)d\varrho(n)<\infty
$$
由 (1) 按 $\max(m,n)$ 分壳求和，正好用到 $\rho<2$。两端乘 $K_m^{1/2},K_n^{1/2}$ 后可用这个平方可积标量核估计算子范数。每个 $K_m$ 在有界空间区域上为紧算子，故在两个质量都截断以后可同时用有限维空间投影逼近，利用 $K_m$ 关于 $m$ 的算子连续性。有限维空间投影后是 Hilbert–Schmidt 算子，再去掉质量截断即可。这里没有说 $T$ 本身的 Hilbert–Schmidt 范数有界。

定义 $\psi_f\in\mathcal H$ 为满足
$$
      (K^{1/2}\psi_f)_m(x)
         =e(m)\int Y_m(|x-a|)f(a)\,da=:u_{f,m}(x)
$$
的唯一向量。其存在性及 $\|\psi_f\|^2\le\langle f,G f\rangle$ 来自每一质量的全空间协方差 Cauchy–Schwarz，对 $E$ 上任一测试 $h$ 有
$|\langle h,u_f\rangle|^2\le\langle h,K h\rangle\langle f,Gf\rangle$。由 (2) 得
$$
          \boxed{\quad
        \lim_R\int T_E^k\,d\Pi_{fg}
                    = k!\langle\psi_f,T^k\psi_g\rangle\quad(k\ge1).
                  \quad}                                           \tag{4}
$$
为核对算子积分，可先截断质量。对全链取模，将每个 $A(m,n)$ 换成其 Hilbert–Schmidt 范数，将 $e(m)$ 换成长度，$Y_m$ 已经非负。两个端段对 $x\in E$ 的二范数至多 $C_f\|e(m)\|/(1+m^2)$ 和相应的 $g$ 界，用有界窗及 Yukawa 行和即可。中间每段用 $K_m$ 的行和界。按上式的加权核平方可积性，积分绝对收敛。对 $E^k$ 积分后每个排列给同一项。

## 负谱不可能被磁端看见

先用 $f=g\ge0$。设 $d\sigma_f(\lambda)$ 为 $T$ 在 $\psi_f$ 处的正谱测度。在实线上造下列有限正测度，
$$
      \big(\langle f,G f\rangle-\|\psi_f\|^2\big)\delta_0
        +\int {\cal L}(\lambda Z_0)\,d\sigma_f(\lambda),
                \qquad Z_0\sim\operatorname{Exp}(1).
$$
$\lambda$ 暂允许为负。此测度包含零阶在内的全部矩，正好是 (4) 的极限矩。因 $T$ 有界，测度有原点邻域的指数矩，由矩唯一确定。另一方面，原来的 $T_E$ 非负，二阶矩紧性与各阶一致可积性使任何弱极限都有这同一组矩。因此
$$
             \boxed{\qquad
             \mathbf1_{(-\infty,0)}(T)\psi_f=0 .
                         \qquad}                                  \tag{5}
$$
对实或复变号的 $f$ 分解后由线性仍成立。这一步不使用负权下的路径概率，也不要求已证明 $A$ 在所有隐含方向上的正性。

## 三点及全部后续插入的端部

由 (5)，对任意实 $f$ 有 $\langle\psi_f,T\psi_f\rangle\ge0$。取 $E$ 为原点附近缩小的球，(4) 的 $k=1$ 或定义给出
$$
       \iint f(a) f(b)\langle e,Y(|a|) A Y(|b|) e\rangle\,da\,db\ge0 .
$$
这里 $f$ 支在原点之外，核由指数阻尼及 (1) 连续。另一方面由[三点的背景核符号 (3)](../spectrum/charge.md)或直接由[格点半正定差 (2)](../../switch/background.md)取极限，在 $\int f(a)G(|a|)\,da=0$ 时同一式左侧非正。使用格点符号时可先用一个正小窗修正系数，使每个格距严格正交。普通腿可重合的连续对角用[同号连续性](../../large-charge/collisionlimit.md#反射给出连续对角与局部强收敛)，也可以先取积分去掉对角。因此这个正核只能秩至多一。即存在 $c\ge0$ 使
$$
      \boxed{\quad \langle e,Y(r) A Y(s)e\rangle=c G(r)G(s)
                                \qquad(r,s>0).\quad}                 \tag{6}
$$
这里 $X=\sqrt2\operatorname{Re} Z$、$D=\operatorname{Re}U$，故原复三点 $J$ 是左侧的两倍。由[同号三点的非零性](../spectrum/charge.md#谱中必有的部分)有 $c>0$。这个结论不要求磁质量谱本身只有一个点。

还可将 (6) 中一侧的磁腿去掉。取 $f$ 如上且 $\int f(a)G(|a|)\,da=0$，$E=B_l(0)$。由 (6) 及外窗分离，
$$
    \langle\psi_f,T\psi_f\rangle=c\int_E |G f|^2=O_f(l^5).
$$
由 (1) 及 $\|K_m\|\lesssim\min(l^2,(1+m^2)^{-1})$，有 $\|T\|=o(1)$。所以 (5) 给
$\|K^{1/2} A u_f\|^2=\|T\psi_f\|^2\le\|T\|\langle\psi_f,T\psi_f\rangle=o(l^5)$。限制左边的质量到任意紧区间，若 $A u_f(0)$ 在那里非零，改用 $x=l x'$、$y=l y'$ 后，除以 $l^5$ 的极限是
$$
    \int_{B_1^2}\frac{dx'\,dy'}{|x'-y'|}
                          \|\mathbf1_{[0,M]} A u_f(0)\|^2>0 ,
$$
由 $u_f$ 的指数衰减和局部连续性即得，矛盾。于是有一个与 $r$ 无关的可测向量场 $v$ 满足
$$
           \boxed{\qquad A Y(r)e=v G(r)\qquad(r>0).\qquad}           \tag{7}
$$
等式在每个有界质量区间的平方可积空间成立。对 $f$ 逼近点源，或用带固定正窗的投影，均能得到同一 $v$。因此每个链项的两个最外侧磁端，对相邻标记的依赖都恰好是单个 $G$，即使中间存在其它一粒子方向。
