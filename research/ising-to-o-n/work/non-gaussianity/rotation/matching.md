# 双角计数上的源端匹配矩阵

**研究推导，待复核。** 先取[双角恒等式](current.md)的任意有限圆周图和正实场 $tX_f$。$a$ 是固定的平方半径表。$b$ 遍历[给定计数](current.md#给定同一份边计数) $n$ 的全部源边副本，位置为 $i_b$；同一位置的不同副本分开编号。记 $r_b=r(i_b)$。所有源边取相同的角差方向，给定 $n$ 后抽一份条件平衡符号 $\sigma$。定义
$$
        P_{bc}=-\mathbb E[\sigma_b\sigma_c\mid n]\quad(b\ne c),
                       \qquad P_{bb}=0 .
$$
则 $P$ 是非负对称随机矩阵，每行和一。无源端时按空矩阵理解。

确实给定平衡方向后，在每个内部顶点均匀配对入边与出边，外点不配。各点可用配对数是度数一半的阶乘，只依赖计数。忘掉取向以后，每种无向配对按每条圈两种方向加权，各条外端间的路也各有两种方向，其条数固定。再给定这些无向接合，所有路径和闭圈的两种方向独立。因此两个不同源端若配成同一条路，符号必相反，否则符号独立。$P_{bc}$ 正好是这两个副本配成同一条路的概率。还可读出
$$
       V_n(\theta,\varphi)
               =N(\theta\varphi)-\sum_{b,c}P_{bc}\theta_b\varphi_c .
$$

## 三个有限图恒等式

沿用 $m(r)=\langle X_r\rangle_a$、$C(r,s)=\langle Y_rY_s\rangle_a$，这里的角图总有同一 $t X_f$。对任意实表 $r,s,\theta,\varphi$，记 $h=f\theta,\ k=f\varphi$。有
$$
 \boxed{\begin{aligned}
       \mathbb E_n\sum_{b,c}P_{bc}r_b s_c
          &=2t^2 C(fr,fs),\\
       \mathbb E_n\sum_{b,c}P_{bc}^2r_b s_c
          &=2t^2\operatorname{Cov}_a(X_{fr},X_{fs}),\\
       \mathbb E_n\sum_b r_b (P\theta)_b(P\varphi)_b
          &=2t^2\operatorname{Cov}_a(X_{fr},X_{f\theta\varphi})\\
          &\quad -2t^3\operatorname{cum}_a(X_{fr},Y_h,Y_k).
 \end{aligned}}                                                       \tag{1}
$$
平方 $P_{bc}^2$ 是逐项平方，第三行则读同一行的两个输出。第一、二行尤其给 $0\le\operatorname{Cov}_a(X_{fr},X_{fs})\le C(fr,fs)$ 于 $r,s\ge0$。

为证，给定计数后取独立的第二份符号 $\sigma'$。用[双角的两份展开](current.md#给定同一份边计数)，在一枚源边副本上分别插入符号、第二份符号或乘积。记两份新角为 $\xi,\eta$，原来的独立两角为 $\xi+\eta,\xi-\eta$，实际自旋分别写 $X,Y$ 与 $X',Y'$。选定一枚带编号的源端并对该副本求和，恰从指数级数提出一份作用。该位置的三种插入给
$$
 \begin{array}{c|c}
       \text{插入}&\text{在原来两份角上提出的因子}\\ \hline
       \sigma_b &\mathrm i\,t f_{i_b}(Y_{i_b}+Y'_{i_b})\\
       \sigma'_b&\mathrm i\,t f_{i_b}(Y_{i_b}-Y'_{i_b})\\
       \sigma_b\sigma'_b&t f_{i_b}(X_{i_b}-X'_{i_b})
 \end{array}
$$
例如余弦的两个 Fourier 符号加权后为 $\mathrm i\sin$，所以第三行把 $2\cos\xi\cos\eta$ 换成 $-2\sin\xi\sin\eta$。任意数目**不同副本**的有序求和对应于因子相乘，包括几个副本处在同一个格点。

第一行 (1) 用两个 $\sigma$ 并取负号，第二行各用 $\sigma\sigma'$。第三行先将输出的两个副本号相同的项归为第二行。剩下三个互异副本分别放 $\sigma\sigma',\sigma,\sigma'$。两份物理角独立，所有单根横向期望为零，所得恰为第三行累积量项。这个证明不在同一试验中假设两份符号产生同样的无向配对。

## 给定恒定角图以外的均方行差

以下取[条件响应](projection.md)的原图振幅律与可积纪录。$r,s,\theta,\varphi$ 为宏观固定实光滑表，$f$ 含普通格点单位。记 $q=(G*h)/p$，$p=G*f$。所有等式在每个固定 $t$ 的热力学、格距极限的共同聚点上取值。取[放大误差](rate.md#固定场强的平方等式)中单一 Yukawa 核和紧支 $q$，$u=L(pq^2)$，$A=f\theta^2$。则
$$
 \boxed{\begin{aligned}
      \mathbb E_t\mathbb E_n\sum_{b,c} r_b s_c P_{bc}^2
          &=2\langle S_{fr},S_{fs}\rangle,\\
      \mathbb E_t\mathbb E_n\sum_b r_b
                    \big((P\theta)_b-q(i_b/R)\big)^2
          &=2\langle S_A,S_{fr}\rangle-2\langle B_{fr},tR\rangle.
 \end{aligned}}                                                       \tag{2}
$$
$R$ 在 $i_b/R$ 处是格距定标半径，$tR$ 在内积内表示[误差变量](rate.md)乘场强。第一式其实无须单一核或紧支 $q$ 的限制。第二式的固定场证明为，在 (1) 第三行用 $\varphi=\theta$，再用第一行及 $\mathbb E_n N(rq^2)=2t m(frq^2)$ 展开平方。恰给
$$
 \begin{aligned}
      2\langle S_A,S_{fr}\rangle
       -2t^3\mathbb E_t\operatorname{cum}_a(X_{fr},Y_h,Y_h)
                      -2t^2\int fr p q^2 .
 \end{aligned}
$$
按[误差的磁投影 (4)](rate.md#固定场强的平方等式)即得 (2)。两式的右边对所有 $t\ge1$ 有统一绝对界。特别，源端数期望为 $2t^2 G(f,f)$，按端点计的行均方误差除以这个数以后为 $O(t^{-2})$。

只需行差除以 $t^2$ 趋零时，允许**任意**正 Yukawa 混合核及任意固定受控 $h=f\theta$。直接用 (1) 及[条件纵场导数](../longitudinal/change.md#结论)，上式的第二项除以 $t^2$ 趋于 $2\int fr p q^2$，首项除以 $t^2$ 消失。对无符号限制的 $\theta,\varphi$ 可极化。

## 匹配平方的正超额

令 $r,s$ 为非负紧支光滑表，各自支在 $\{f>0\}$ 内。在一般混合核上，
$$
    \liminf_{t\to\infty}\liminf_{\rm 格距}
                 2\langle S_{fr},S_{fs}\rangle
          \ge \iint r(x)s(y)\frac{f(x)f(y)}{p(x)p(y)}
                                       G(x-y)^2\,dx\,dy .            \tag{3}
$$
这条逐窗正性也适用于支撑不交的 $r,s$。具体令 $\gamma_t=(2t^2)^{-1}\sum_b\delta_{i_b/R}$。对每个固定光滑窗 $v$，其读数趋于 $\int vfp$，二阶范数收敛。确实计数条件均值是 $m(fv)/t$，用原磁矩和 Jensen；条件方差用[计数方差 (3)](current.md#源边上的任意有号测试)。对任意光滑紧支双变量 $d$，对 $(P_{bc}-d(i_b/R,i_c/R)/(2t^2))^2$ 乘 $r_b s_c$ 求和取期望。线性项用 (1) 和磁 Wick，末项用 $\gamma_t\otimes\gamma_t$。可先对有限个乘积窗使用，再按紧集一致逼近，所需总质量由 $P$ 行和和计数二阶矩控制。于是下界为
$$
          \iint r(x)s(y) f(x)f(y)
                 \{2 d(x,y)G(x-y)-d(x,y)^2 p(x)p(y)\}\,dx\,dy .
$$
在所用紧集 $p$ 严格为正，$G^2$ 局部可积，按二阶逼近取 $d=G(x-y)/(p(x)p(y))$ 即得 (3)。差值正好是上述平滑基准匹配以后剩下的均方偏差。该正性补充[条件角图的横向 Wick 分解](../longitudinal/conditional.md#结论)，后者直接给的是协方差型的半正定性。
