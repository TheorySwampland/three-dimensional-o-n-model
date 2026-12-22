# 有序分支的压强曲率和磁化连续模

取三维最近邻单位球面铁磁，固定有限整数 $N\ge2$，$J$ 是 $\{\beta:m_\beta>0\}$ 中任一紧区间。用 $p(\beta,h)$ 记齐次场 $hT$ 下的体压强，$M_\beta(h)=p_h(\beta,h)$，$M_\beta(0)=m_\beta$。以下为研究推导，待复核。

## 结论

存在 $C>c>0,h_0>0$，使每个 $0\le h\le h_0$，$\beta,\beta'\in J,\ \beta'>\beta$，都有
$$
   c(\beta'-\beta)\le p_\beta(\beta',h)-p_\beta(\beta,h)
                                     \le C(\beta'-\beta).            \tag{1}
$$
特别地，零场每点压强在有序区局部 $C^{1,1}$。对所有固定窗的光滑正交不变读数，其零场均值在 $J$ 上 Lipschitz。还有
$$
 \boxed{\qquad
           \lim_{t\downarrow0}
             \sup_{\substack{\beta,\beta'\in J\\0<|\beta'-\beta|\le t}}
                   \frac{|m_{\beta'}-m_\beta|}{|\beta'-\beta|^{2/3}}
                                      =0 .
       \qquad}                                                       \tag{2}
$$
未得磁化的单调性。特别是当考察一条有序分支是否有有限右端时，(2) 没有给出直到该端点的统一常数。

## 一　均匀二阶估计

在正场偶环面上，以 $U$ 记无向近邻点积之和。由[不变读数 (1)](invariant.md)，
$$
                  c\le V^{-1}\operatorname{Var} U\le C               \tag{3}
$$
在 $hV\ge\sqrt L$ 上成立。下界可给每个偶点的所有邻点求和并条件于奇点。给定奇点后偶点独立，每点自旋在任意单位方向的条件方差一致离零，因为单点密度一致离零。每个邻点和的模平方均值至少为六，因为不同点的点积期望由正展开非负。故得 (3)。在 $\beta$ 上积分后，先固定 $h>0$ 送体积，再令 $h\downarrow0$ 即得 (1)，使用[正场唯一及零场支撑面](../../continuity/face.md)和[零场温度可微性](../../continuity/sphere.md)。对局部不变量取全部平移的平均，导数用 (3) 和同一协方差算子界控制，得到所称 Lipschitz 结论。

对后文还需[首项公式 (1)](coefficient.md)在 $J$ 上的一致性，
$$
               M_\beta(h)-m_\beta=2d_\beta\sqrt h+o(\sqrt h),
           \qquad d_\beta=\frac{N-1}{16\pi}(m_\beta/\rho_\beta)^{3/2}.
                                                                    \tag{4}
$$
这可在该文的证明中直接取 $\beta_j\to\beta\in J$。至 (4) 的块误差常数由[有序紧集的一致性](invariant.md#三体极限和温度的一致性)统一。该文 (5) 后的复域估计不依赖温度，实参数上块横向二点的极限由[变温横向谱和场](../../continuity/thermal-limit.md)给出，盒指示用周期位移界逼近即可。$m,\rho$ 在这里连续且正，故得导数首项沿变温序列成立，再积分得 (4)。

## 二　只比较区间两端的一份平方

写 $s=|\beta'-\beta|$，取 $R=s^{-2/3}$，$h=R^{-2}$。固定 $0<\epsilon<1/4$，环面按边长 $n=\lfloor\epsilon R\rfloor$ 的块铺满，体积先趋于无穷。以
$$
                 G=-\sum_B |z(B)|^2/(2m_\beta |B|)
$$
表示固定使用左端 $m_\beta$ 的测试。因此 $G$ 在区间内对温度没有显式导数。用[小块扣除 (4)](coefficient.md#一在每个小块扣掉横向平方)，在整个区间有
$$
        \limsup_{s\to0}\ \sup_{u\in[\beta,\beta']}
                \limsup_L\frac1{VR}
                       \operatorname{Var}_{u,h}\left(\sum_i T_i-G\right)
                                           \le C\epsilon .           \tag{5}
$$
不妨设 $\beta\le\beta'$。为说明冻结系数的影响，若用 $m_u$，(5) 已由上节的一致性得到。由[纵向方差上界](goldstone.md)及三角不等式，用 $m_u$ 作系数的平方测试方差除以 $VR$ 也有界。两种测试只相差趋于一的倍数，故可冻结。

记 $g_u= \lim_L V^{-1}\mu_{u,h}G$。在有限环面积分温度导数，以 (3)、(5) 及 Cauchy 得
$$
    |M_{\beta'}(h)-M_\beta(h)-(g_{\beta'}-g_\beta)|
                    \le s\sqrt R\,(C\sqrt\epsilon+o_\epsilon(1)).
                                                                    \tag{6}
$$
在固定 $h,n$ 时传积分可直接对方差用反向 Fatou，固定范围测试 $G$ 的每点方差有统一有限界。例如在[带权分部](weighted.md)中对 $G$ 使用块常数和质量项，或直接用[正场单符号方差界 (4)](../center/ghost.md#有实际场的单符号投影)。因此 (5) 的上极限次序足够。

在两端 $u=\beta,\beta'$，
$$
           Rg_u=-\frac{(N-1) R}{2m_\beta |B|^2}\,
                                  \mu_{u,h}\big[Y(B)^2\big]
$$
用一块及一个横轴 $Y$ 计算。对任一使两端温度有共同极限的序列，[变温横向场](../../continuity/thermal-limit.md)给出同一有限极限，因 $\epsilon$ 固定。因此 $R(g_{\beta'}-g_\beta)\to0$。同样由 (4)，$R(M_{\beta'}(h)-m_{\beta'}-M_\beta(h)+m_\beta)\to0$。在 (6) 用 $s\sqrt R=1/R$，再送 $\epsilon\downarrow0$，即得 (2)。
