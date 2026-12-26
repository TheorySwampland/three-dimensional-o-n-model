# 共同轨道上的角流读数与相对能量

**研究推导，待复核。** 沿用[共同推进](boost.md)的格点、取限、角流单位和同侧核 $F$。磁质量对 $(m,n)$ 按 $\mu\otimes\mu$ 计，写
$$
       M^2=(P+Q)^2,\qquad
       \omega_{mn}(M)=
          \left(1-\frac{(m+n)^2}{M^2}\right)
          \left(1-\frac{(m-n)^2}{M^2}\right),\qquad M>m+n.
$$
本页的 $M$ 是总三动量的洛伦兹质量。

## 单个标量函数

有实可测函数 $f_{mn}(M)=f_{nm}(M)$，使
$$
 \boxed{
 \begin{aligned}
   F(p,q)&=f_{mn}(M)
            \left[Q-P-\frac{n^2-m^2}{M^2}(P+Q)\right],\\
   d\rho(M)&\ge\frac{dM}{8\pi}
       \iint_{m+n<M}\omega_{mn}(M)|f_{mn}(M)|^2\,d\mu(m)d\mu(n).
 \end{aligned}}                                                     \tag{1}
$$
第一式按两壳乘积测度，第二式在整个有限质量轴上成立。特别有
$$
        \int_0^\infty \frac{dM}{1+M^2}
          \iint_{m+n<M}\omega_{mn}(M)|f_{mn}(M)|^2\,d\mu(m)d\mu(n)
                                     \le 8\pi\,\zeta([0,\infty)).   \tag{2}
$$
无须假定磁质量支撑在有界段内有限。若 $\mu_m,\mu_n$ 是原子权，对**单位**磁腿取 $f$ 时要用 $\sqrt{\mu_m\mu_n} f_{mn}$。例如在[逐质量电荷](spectrum.md#全部切向窗)的条件下且取角流单位一，单位腿的同质量项为一，异质量项为零。单凭 (1) 还没有推出这个常数。

## 连续作用和散度

把 $P=(E_p,-\mathrm i\mathbf p)$ 视作实壳坐标 $(E_p,\mathbf p)$ 的复写法。两个推进、一个空间反射及所有空间转动的协变性都已成立，反射直接用格点立方群及变换唯一性。壳核的零散度为
$$
                        (P+Q)\cdot F(p,q)=0 .
$$
确实在两磁点与角流位置分离的开集，对角流位置用格上分部积分，在极限即是同时平移两磁点的散度为零，由同侧的变换唯一性得上式。对质量的测试亦可先对两个点独立施加 Laplace 多项式，再按[同侧的指数权逼近](boost.md#同侧的壳核)取限。实核给 $\overline F(p,q)=F(\bar p,\bar q)$，其中 $\bar p$ 表动量反向，结合同时反射两切坐标即为洛伦兹实向量。互换两个自旋颜色给 $F(q,p)=-F(p,q)$。

固定两质量，除去零测集，$P+Q$ 为类时，$M>m+n$。对此也包括两腿都无质量的情形，例外是动量同向。固定 $M$ 后推进到总动量静止的参考系，令 $\Theta$ 是第一根腿的方向，第一、二根腿的切动量相反，长度为 $M\sqrt{\omega_{mn}}/2$。稳定这两根腿的反射使 $F$ 没有垂直于 $\Theta$ 的空间分量，散度又使时间分量为零。因此它是 (1) 中中括号的实数倍，倍数只依赖 $M$ 和两个质量。反交换给倍数的对称性。

说明如何在上述论证中使用几乎处处的协变性。固定总切动量 $\mathbf k$，写 $\Lambda=\sqrt{M^2+|\mathbf k|^2}$。先不计 $(2\pi)$，有
$$
          \frac{d^2\mathbf p\,d^2\mathbf q}{4E_p E_q}
                    =\frac{d^2\mathbf k\,dM\,d\Theta}{4\Lambda}.    \tag{3}
$$
事实上给定总能量和动量，用三维 Dirac 约束，因壳测度和三维体积在推进下不变，可以到静止参考系计算。用 $r=|\mathbf p|$ 积能量约束，$d(E_p+E_q)/dr=rM/(E_p E_q)$，故得 $d\Theta/(4M)$，再用 $d\Lambda=M\,dM/\Lambda$。在开域内这也是通常的光滑换元。固定 $(m,n,M)$ 时，$\mathbf k,\Theta$ 正好参数化保时向、保定向的三维洛伦兹群，取单位参考对，先旋到 $\Theta$，再将总动量推到 $\mathbf k$。将 $F$ 用该群元的逆传回，所得函数在几乎所有轨道上按左平移不变。可先取可数稠密子群，再用局部平方可积性把平移等式扩到全群，故轨道内几乎处处为常向量。反射用固定切向镜和同一换元即可。这给出前段的逐轨道表述及可测性。

## 正时间角流谱

取第零分量在切平面的光滑紧支窗 $\xi$ 上积分。由[缝流谱投影](spectrum.md#缝流在两粒子上的投影)的正深度 Gram 步骤，对每个非负紧支连续能量函数 $\varphi$，
$$
 \begin{aligned}
 &\iint |\widehat\xi(\mathbf p+\mathbf q)|^2 |F_0(p,q)|^2
                    \varphi(E_p+E_q)\,d\gamma(p)d\gamma(q)\\
 &\hspace{12mm}\le
     \int\frac{d^2\mathbf k}{(2\pi)^2}|\widehat\xi(\mathbf k)|^2
         \int\frac{|\mathbf k|^2}{2\Lambda}\varphi(\Lambda)d\rho(M).
 \end{aligned}
$$
这里不需要脉冲或质量选择的假设。具体地，在严格正深度 $a_j$ 取缝流的任意有限线性组合，先得到 $\varphi(E)=|\sum c_j e^{-a_j E}|^2$ 的式子，右侧由[角流的固定谱](../../../../phase-diagram/work/neutrality/edge.md)取正时间切向 Fourier 即得。放大角流单位时也有相同公式。再乘正深度指数按 $e^{-E}$ 的多项式逼近即可。

在总动量静止的参考系中，(1) 的中括号只有空间分量，长度为 $M\sqrt{\omega_{mn}}$。推回后其时间分量平方为 $|\mathbf k|^2\omega_{mn}\cos^2\Theta$，角度从 $\mathbf k$ 的方向起算。在 (3) 中积掉 $\Theta$，计入 $(2\pi)^{-4}$，左侧遂与右侧同形，质量测度换为 (1) 第二式的右端。固定 $\mathbf k\ne0$，用窗的 Fourier 平方集中就给所需测度比较。为说明连续性，左侧候选质量测度在每个有界段上有限，由 (3)、(1) 首式及[壳平方积分](boost.md#同侧的壳核)限制 $1\le|\mathbf k|\le2$ 即知。

## 再取一次共同转角平均

有个直接的范数后果。仍取[同侧](boost.md#同侧的壳核)，把两根磁腿各放在距同一镜面 $\epsilon>0$ 的一条直线上，线的切向为第一轴，第二切坐标为零。各沿直线用固定实光滑紧支窗 $g,h$ 平均，对每根腿可独立选单位磁质量原子。成对读数在反射空间中的范数一般会随 $\epsilon\downarrow0$ 增长。若只与**旋转协变向量**配对，可以先把两腿张量投到共同旋转的 $0,\pm1$ 三个谐波，其范数则一致有界。此处也允许原子质量趋于零。

具体地，设两根壳向量的积为
$$
   W(p,q)=e^{-\epsilon(E_p+E_q)}
                      \widehat g(p_1)\widehat h(q_1).
$$
对切向转动 $R_\theta$ 考察 $\langle W,W(R_\theta p,R_\theta q)\rangle$。每根腿的因子在取绝对值后至多为
$$
       C\int_{\mathbb R^2}
           \frac{(1+|p_1|)^{-3}(1+|p_1\cos\theta+p_2\sin\theta|)^{-3}}
                {|\mathbf p|}\,d^2\mathbf p
                \le C'(1+|\log|\sin\theta||).
$$
在 $|\mathbf p|\le 2$ 直接积，外侧用 $1/|\mathbf p|\le1/|p_2|$ 于 $|p_2|\ge1$，积 $p_1$ 后另得 $C(1+|p_2\sin\theta|)^{-3}$。两根的乘积可积于转角，按 Fourier 投影公式即得。对于同一固定深度的**一点**角流，可先乘入正深度指数使它在壳上平方可积，再应用此投影。若角流本身另有切向位置窗，该窗也要一起转动，不能无条件把其所带的高谐波扔掉。
