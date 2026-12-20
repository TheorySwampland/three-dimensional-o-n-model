# Q1　固定单轴振幅后的严格磁化增益与变温熵

取 $N\ge3$，$\alpha<\theta$ 在正紧区间 $J$ 内，$\Delta=\theta-\alpha$。把平移不变压强记为 $p(\beta,h)$，正场沿 $X$ 轴，零场能量导数 $e_\alpha=\partial_\beta p(\alpha,0)=3\nu_\alpha(s_0\cdot s_{e_1})$。置
$$
 B_{\alpha,\theta}=p(\theta,0)-p(\alpha,0)-\Delta e_\alpha,\qquad
 I_\theta(x)=\sup_{q\ge0}\{qx-p(\theta,q)+p(\theta,0)\}.
$$
本页 $I_\theta$ 是**磁化**的凸代价，区别于[长环代价](rate.md)。

在体积 $V=n^3$ 的偶环面上令 $\lambda_{\beta,h,n}$ 为未缩放的单轴振幅 $r_i=|X_i|$ 的联合分布。取 $h_n=n^{-1/2}$，写
$$
 H_{\alpha,\theta}=\liminf_{n\to\infty}
        V^{-1}D(\lambda_{\alpha,h_n,n}\ \|\ \lambda_{\theta,h_n,n}),
$$
$D$ 为相对熵。只保留每点一个实数，所有符号和其余 $N-1$ 分量都积分掉。

**定理。** 存在只依赖 $N,J$ 的 $c_1,c_2>0$ 使
$$
 \boxed{\qquad
 I_\theta(e^{c_1\Delta}m_*(\alpha))
            \le H_{\alpha,\theta}\le B_{\alpha,\theta}-c_2\Delta^2 .
 \qquad}                                                             \tag{1}
$$
若 $\chi_\theta=\sum_x g_\theta(x)<\infty$，必有
$$
 \boxed{\quad
        N e^{2c_1\Delta}m_*(\alpha)^2
           \le 2\chi_\theta H_{\alpha,\theta}
           \le 2\chi_\theta(B_{\alpha,\theta}-c_2\Delta^2).
       \quad}                                                        \tag{2}
$$
与直接将旧温度 Gibbs 态代入新温度的压强变分式相比，磁化一侧多了严格的相对增益，另一侧扣除了条件自由度本来就能提供的热响应。下文还给出整项扣除公式。当 $\alpha$ 有序而 $\theta$ 无序时，(1) 的左端严格正，因 $p(\theta,\cdot)$ 在零点的右导数为零。

## 一　冻结振幅边缘，重新抽取其它全部变量

固定有限图上的场 $0<h\le1$，下文图取上述偶环面，边长至少四。写 $\lambda=\lambda_{\alpha,h,n}$。对 $t\in[\alpha,\theta]$，先按 $\lambda$ 取 $r$，再用 $(t,h)$ 的真实条件律重采所有其余变量，记所得律为 $\rho_t$。给定 $r$，
$$
 s_i=(r_i\sigma_i,\sqrt{1-r_i^2}\,\omega_i).
$$
符号 $\sigma$ 的条件律为键强 $t r_i r_j$、场 $h r_i$ 的铁磁 Ising，和 $\omega$ 的球面条件律独立。写 $M_i,C_{ij}$ 为此符号系统的一点均值、未截断二点，均依赖 $r,t$。定义
$$
                  M(t)=V^{-1}\sum_i\mathbb E_\lambda r_i M_i .
$$
则在全段有
$$
                             M'(t)\ge c_1 M(t).                       \tag{3}
$$

确实，逐边求导，每个贡献由符号 Griffiths 不等式非负。对边 $ij$ 只留下两端贡献，乘体积后的被积函数为
$$
     r_i r_j\{r_i(M_j-C_{ij}M_i)+r_j(M_i-C_{ij}M_j)\}.
$$
两括号分别非负。由于单点条件场绝对值至多 $D_0=6\max J+1$，有 $C_{ij}\le\tanh D_0$。所以在 $r_i,r_j\ge1/2$ 时，上式至少为
$$
                    2^{-3}(1-\tanh D_0)(M_i+M_j).
$$

给定其余振幅，$\lambda$ 下任一坐标至少为 $1/2$ 的条件概率都至少为
$$
        b=e^{-2D_0}\,\sigma_{N-1}(|X|\ge1/2)>0 .
$$
这里 $\sigma_{N-1}$ 为单位球面概率，先给定其余完整自旋，比较单点密度，再对其余振幅作条件期望即可。另一方面，$M_i$ 随每个 $r_j$ 非降，因为所有符号耦合和外场都非降。用单变量的同向函数协方差非负，依次去掉两个阈值指标，得
$$
 \mathbb E_\lambda [\mathbf1_{\{r_i,r_j\ge1/2\}}M_i]
           \ge b^2\mathbb E_\lambda M_i\ge b^2\mathbb E_\lambda r_i M_i.
$$
第二次去指标时使用的是原来的条件分布，第一次的估计已还原为无该指标的全期望。这一步不要求 $\lambda$ 联合满足格条件。求和得 (3)，例如可取 $c_1=6b^2(1-\tanh D_0)/8$。故新律 $\rho_\theta$ 的磁化至少是原磁化的 $e^{c_1\Delta}$ 倍。

## 二　相对熵只剩下一个振幅边缘

用 $\mu_{t,h,n}$ 记全自旋 Gibbs 律，$U=\sum_{ij}s_i\cdot s_j$ 每条无向键计一次。直接分解密度有
$$
 \begin{aligned}
 D(\rho_\theta\|\mu_{\theta,h,n})
     &=D(\lambda\|\lambda_{\theta,h,n})\\
     &=D(\mu_{\alpha,h,n}\|\mu_{\theta,h,n})
         -\int_\alpha^\theta(\theta-t)
              \mathbb E_\lambda\operatorname{Var}_{t,h,n}(U\mid r)\,dt .
 \end{aligned}                                                       \tag{4}
$$
最后一步是相对熵链式公式，对每份固定 $r$ 的条件对数配分作 Taylor 积分。这里条件均方差用整个新温度的条件律，外面的振幅平均始终用旧温度。

两部分能量给定 $r$ 独立，保留符号方差就有体积下界。给定奇点符号，偶点相互独立，每个条件方差至少 $\operatorname{sech}^2 D_0$。故
$$
 \begin{aligned}
 \operatorname{Var}_{t,h,n}(U\mid r)
 &\ge \operatorname{sech}^2 D_0
       \sum_{i\ {\rm 偶}} r_i^2\left\langle
                  \left(\sum_{j\sim i}r_j\sigma_j\right)^2\right\rangle\\
 &\ge \operatorname{sech}^2 D_0\sum_{ij}r_i^2r_j^2 .
 \end{aligned}
$$
第二步只用符号二点非负。按上一节条件概率界，$\mathbb E_\lambda r_i^2r_j^2\ge b^2/16$。由此 (4) 扣除的量至少 $c_2 V\Delta^2$，可取 $c_2=3b^2\operatorname{sech}^2 D_0/32$。

## 三　取极限

记每点周期压强为 $p_n$。取 $h=h_n$。按有界切边代价，$p_n(t,h)-p(t,h)=O_J(1/n)$。在 $0,h_n,2h_n$ 用割线，原磁化趋于 $m_*(\alpha)$。零场压强对逆温可微，见[球面分类](../continuity/sphere.md)，故对温度也用割线可知
$$
  V^{-1}D(\mu_{\alpha,h_n,n}\|\mu_{\theta,h_n,n})
  =p_n(\theta,h_n)-p_n(\alpha,h_n)-\Delta\partial_\beta p_n(\alpha,h_n)
             \longrightarrow B_{\alpha,\theta}.
$$
这证明 (1) 右端。对任意固定 $q>0$，相对熵变分不等式给出
$$
 V^{-1}D(\rho_\theta\|\mu_{\theta,h_n,n})
     \ge(q-h_n)M(\theta)-p_n(\theta,q)+p_n(\theta,h_n).
$$
由 (3)–(4) 取下极限再对 $q$ 取上确界即得 (1) 左端。$q=0$ 的零值可由连续性补入。

若 $\chi_\theta$ 有限，由[切面收缩](susceptibility.md)在周期图有统一指数衰减，周期点积磁化率趋于 $\chi_\theta$。在[单侧荷源 (2)](charge.md)中取两种源都为 $q/2$，得到
$$
            p(\theta,q)-p(\theta,0)\le q^2\chi_\theta/(2N).
$$
优化即 (2)。

## 四　正场斜率和振幅协方差的两个判据

为了在磁化率不可和时也写出跨温度的下界，令
$$
 d_t(q)=\frac{p(t,q)-p(t,0)}q,\qquad
 \Omega_J(q)=\sup_{t\in J,\ 0<v\le q}[d_t(q)-d_t(v)] .
$$
这是只用压强割线的量。它随 $q\downarrow0$ 趋零，因为各 $d_t(q)$ 单调降至 $m_*(t)$，而后者在紧区间连续，用 Dini 定理。由 (1) 对每个 $q>0$ 有
$$
 \boxed{\quad m_*(\theta)\ge e^{c_1\Delta}m_*(\alpha)
      -\inf_{q>0}\big[H_{\alpha,\theta}/q+\Omega_J(q)\big].\quad}      \tag{5}
$$
确实 $q e^{c_1\Delta}m_*(\alpha)-H_{\alpha,\theta}\le qd_\theta(q)$，再用 $d_\theta(q)-m_*(\theta)\le\Omega_J(q)$。因此给定覆盖候选对的区间，若能把右侧损失控制到严格小于第一项，即可排除该对。单用连续性没有给出所需速率。

还可在原有限图上直接识别必须发生的相对负响应。令 $S=\sum_i X_i$，现在振幅与条件律都在同一 $(t,h,n)$ 处，写
$$
 P_t(r)=\mathbb E(S\mid r),\quad Q_t(r)=\mathbb E(U\mid r),
 \qquad m_{t,h,n}=\mathbb E S/V .
$$
总协方差公式的条件项恰为第一节在固定当前边缘时求出的导数。因此
$$
 \partial_t\log m_{t,h,n}
   \ge c_1+
    \frac{\operatorname{Cov}_{\lambda_{t,h,n}}(P_t,Q_t)}
         {V m_{t,h,n}} .                                             \tag{6}
$$
若 $m_*(\alpha)>0=m_*(\theta)$，则沿 $h=h_n$，
$$
 \int_\alpha^\theta
       \frac{-\operatorname{Cov}_{\lambda_{t,h_n,n}}(P_t,Q_t)}
            {V m_{t,h_n,n}}\,dt
 \ge c_1\Delta+\log\frac{m_{\alpha,h_n,n}}{m_{\theta,h_n,n}}
 \longrightarrow+\infty .
$$
这里保留带符号的积分。有别于[全坐标环带分解](annulus.md)，它只读一个轴的绝对值，扣去的条件响应至少给固定正的相对增益。只须沿任一无穷子列把左侧从上方控制在常数内。困难在于 $Q_t$ 既含增强的纵轴符号能量，又含剩余球面系统的能量，二者随振幅的变化方向可能相反。试验态 $\rho_\theta$ 的严格增益本身无法决定真实 Gibbs 磁化的变化。
