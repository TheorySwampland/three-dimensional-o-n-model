# 有序相慢变外场的非线性变分式与各阶变温

三维最近邻单位球面，任意 $N\ge2$。固定有序集内紧区间 $J$，$\beta\in J$，纵轴 $e$，横向基向量 $Y$。令 $h=R^{-2}$，$D=\partial_\beta$，$m=m_*(\beta)$，$\rho$ 为零场刚度。以下推导依赖[有序区任意阶变温](smoothness.md)，待复核。

## 结论

在固定的物理周期盒 $\mathbb T_a^3=(\mathbb R/a\mathbb Z)^3$ 上，用 $\mathrm{Av}$ 表示归一化体积积分。给定任意固定有限维的实三角多项式向量空间，$g$ 在其中，系数充分小。取 $aR=L$ 为整数，在无限格上施加周期场 $H_x=h(e+g(x/R))$，记每点压强为 $p_\beta(H)$。则
$$
 \boxed{\quad
    \lim_{L\to\infty}\frac{p_\beta(H)-p_\beta(h e)}h
       =\max_{\substack{n\in H^1(\mathbb T_a^3;\mathbb R^N)\\ |n|=1}}
          \mathrm{Av}\Big[m(e+g)\cdot n-m
                       -\frac\rho2\sum_{\alpha=1}^3
                                            |\partial_\alpha n|^2\Big].
 \quad}                                                            \tag{1}
$$
最大点唯一，是从 $n=e$ 开始的光滑解。该式对 $J$ 及一个固定的小系数闭球一致，允许对 $g$ 的系数求任意固定阶导数。

令两边在 $g=0$ 处对任意给定的 $j\ge1$ 枚场波分别求一次导数，记所得两量为 $C_j,C_j^*$。则
$$
  \boxed{\qquad
            |D^k(C_j-C_j^*)|\le C_{k,j,\epsilon}R^{-1+\epsilon}
          \qquad(k\ge0,\ \epsilon>0).
  \qquad}                                                          \tag{2}
$$
这里实正弦、余弦可分别用复指数极化。$D$ 保持 $h$ 及各频率不动。对任意有界的连续缩放频率也有同一系数结论，下面直接证明这种形式。这里未对整个非线性极限在非零 $g$ 上断言温度微分交换。

## 场波系数满足的方程

先在体量上取齐次场。记第 $l$ 枚场腿为 $f_l(x)=b_l e^{\mathrm i q_l\cdot x}$，$b_l$ 为任一内轴。以 $S_l=\sum_x f_l(x)\cdot s_x$ 记对应的单腿。取 $\sum q_l=0$，且 $P=\max_l R|q_l|$ 有固定上界。记
$$
        C_j(\boldsymbol q)=\frac{h^{j-1}}V
                                    \kappa_h(S_1,\ldots,S_j),
$$
在无限图上指相对位置和。$j=1$ 时为相应分量均值。使用[体量和频率规则](motion.md#体量与插值规则)，$C_j$ 及所有需要的导数都有关于 $R$ 的多项式粗界，适用于所取的连续频率。为简写下标，对标签集 $I$，写 $C(I,b)$ 表示在 $I$ 之外加一腿，方向 $b$，频率 $-\sum_{l\in I}q_l$。

给 $H=h(e+\sum t_l f_l)$，令 $a_x=\mu_H s_x$，记
$$
      B_j=\left.\partial_{t_1}\cdots\partial_{t_j}
                       \frac1{2V}\sum_x a_x\cdot a_x\right|_{0}.
$$
由[均值平方的所有温度阶数 (5)](smoothness.md#为什么保留当前中心)及[零阶 (3)](slope.md#一对场波作用在均值平方上)，
$$
               |D^k B_j|\le C_{k,j,\epsilon} R^{-1+\epsilon}
                                    \qquad(j\ge1).                  \tag{3}
$$
每个非空标签组打在均值上时，只留下合计相位，系数正是 $C(I,b)$。故
$$
  B_j=M(h\partial_h-j+1)C_j+
       \frac12\sum_{\varnothing\ne I\subsetneq [j]}
                       \sum_b C(I,b) C(I^c,b).                      \tag{4}
$$
第一项为全部导数作用在一侧，$M=\mu_h(e\cdot s_0)$。对 $j\ge3$ 分出单元素组，得到
$$
 \begin{aligned}
       (h\partial_h-a_j)C_j
             &=\frac{B_j}M-\frac1{2M}
                \sum_{2\le |I|\le j-2}\sum_b C(I,b) C(I^c,b),\\
       a_j&=j-1-\sum_l\frac{hQ_{b_l}(q_l)}M\ \ge -1 .
 \end{aligned}                                                      \tag{5}
$$
各组内轴求和取全部 $N$ 根。$Q_b$ 是单分量中心化谱，其上界 $M/h$ 来自纵横比较和 Ward 行和。右端的乘积只含比 $j$ 小的系数。**允许 $a_j$ 等于负一**，这正是处理高次横向波时要多扣除一个二阶频率多项式的原因。

## 变分式的系数

在单位方向 $e$ 附近，以 $u$ 为横向场坐标，写 $n=(\sqrt{1-u\cdot u},u)$，取正的平方根分支。变分方程是
$$
             \rho\Delta n+m(e+g)=\lambda(y)n .
$$
在 $u=0,g=0$ 时，将方程投到切向后的负线性化为 $m-\rho\Delta$。从 $H^{s+2}$ 到 $H^s$，取整数 $s\ge3$，这是有界同构，逆在 $J$ 上一致有界。局部解析隐函数定理给小 $g$ 的解，光滑性也可逐阶由 Fourier 方程求得。对充分小的实 $g$，$\lambda=m(e+g)\cdot n-\rho|\nabla n|^2$ 一致为正。当改取任意允许的 $n'$，目标增量精确等于
$$
          -\tfrac12\mathrm{Av}\left[
               \lambda |n'-n|^2+\rho|\nabla(n'-n)|^2\right].
$$
这由分部和 $n\cdot(n'-n)=-|n'-n|^2/2$ 得到，证明了最大性和唯一性。

将系数函数延至任意实缩放频率 $p_l=R q_l$，只须按上式在 $g=0$ 逐阶展开。每次乘积使用合计频率，解线性方程时乘 $(m+\rho |p|^2)^{-1}$。因此每个固定阶系数都是频率的光滑函数，温度导数在紧集上一致有界。可先取有共同周期的频率再连续延拓。一次变分对 $g$ 的系数由 $m n$ 给出。特别地
$$
   C_1^*=m(e\cdot b_1),\qquad
   C_2^*(p,-p)=\frac{m^2}{m+\rho |p|^2}
                          \big[b_1\cdot b_2-(b_1\cdot e)(b_2\cdot e)\big].
$$
对这份解精确地有 $B_j^*=0$，因为 $|mn|^2=m^2$ 在每处恒定。公式 (4)、(5) 同样成立，把 $M$ 换成 $m$，$hQ_b$ 换成相应的 $C_2^*$，$h\partial_h$ 仍保持未缩放的 $q_l$ 不动。为核对带 $h$ 导数的项，可在未缩放的空间坐标上写泛函为
$$
      \mathrm{Av}\big[m H\cdot n-\tfrac\rho2|\nabla n|^2\big] .
$$
这里先不扣去常数 $hm$，其场导数自然给 $mn$。施加上述 $H$ 后再除以 $h$，改到长度缩小 $R$ 倍的坐标，即得所用系数；额外的一枚常量纵场腿正是关于 $h$ 的实际导数。

## 低到二次的动量多项式

设 $E_j=C_j-C_j^*$，下面对 $j$ 归纳证明 (2)。$j=1$ 及二阶横向已经由[有序区光滑性 (2)、(3)](smoothness.md#结论)给出，二阶纵向用[一枚单腿 (1)](reading.md#结论)取 $F=T$。同样的界在这些差上多作一次 $h\partial_h$ 后仍成立，由 (4) 及 (3) 可见。

在第 $j\ge3$ 阶，先设某一枚 $q_l=0$。若该腿为纵向，有
$$
           C_j=(h\partial_h-j+2)C_{j-1},
$$
右边去掉该腿。若为横向 $Y$，共同旋转给出
$$
     C_j=\sum_{v\ne l}
           C_{j-1}(\text{去掉 }l,\,
                     s^{b_v}\text{ 换为 }\mathcal R_Y s^{b_v}).
$$
这里 $\mathcal R_Y$ 使 $Y$ 分量变为纵分量，使纵分量变为 $-Y$，其余给零。两式对变分系数也成立。因此由归纳，任一枚动量为零的子空间上有 (2) 的全阶估计。对此界在子空间内取固定阶缩放频率导数，仍只损失任意小幂，见[相对位置插值](motion.md#体量与插值规则)。

令 $\mathcal T$ 取在原点到二次的动量 Taylor 多项式。在 $\sum_l p_l=0$ 上，$\mathcal T E_j$ 完全由上述限制确定。确实以 $p_1,\ldots,p_{j-1}$ 作独立变量，空间反演使一次项消失，立方对称性使二次项是各 $p_v\cdot p_w$ 的线性组合。每个对角项用只留两枚相反动量的限制读出。对 $v\ne w$，令 $p_v=-p_w$，其它全取零，就能再求出每个非对角系数，此时第 $j$ 枚动量为零。这也适用于 $j=3$。故在每个 $P$ 有界区域，
$$
            |D^k\mathcal T E_j|\le C_{k,j,\epsilon}R^{-1+\epsilon}.   \tag{6}
$$

## 允许二次增长的积分

对 (5) 的两种版本作差，先按 $j$ 再按温度阶数 $k$ 归纳。得到
$$
        (h\partial_h-a_j)D^k E_j=S .
$$
右端在 $P$ 有界的任一固定范围至多为 $C_\epsilon R^{-1+\epsilon}$，因为 (3) 已知，乘积项用较小的 $j$，系数差用已证的 $j=2$，温度导数打在 $a_j$ 时所乘的 $E_j$ 项温度阶数更小。$a_j$ 及所需的固定阶温度导数至多为 $C_\epsilon R^\epsilon$。所有这些估计都可对缩放频率再作固定阶导数。

令 $Z=(1-\mathcal T)D^k E_j$。$\mathcal T$ 也可解释为对未缩放频率 $q_l$ 取 Taylor 多项式，故与定 $q$ 的 $h\partial_h$ 对易。$Z$ 的低阶系数为零，因而
$$
       (h\partial_h-a_j)Z
            =(1-\mathcal T)\big[S+a_j D^k\mathcal T E_j\big].
$$
由 (6)、四阶频率导数及反演，右端至多为 $C_\epsilon P^4 R^{-1+\epsilon}$。从充分大的固定 $R_0$ 保持 $q_l$ 不动，对 $r=h^{-1/2}$ 积分。因 $a_j\ge-1$，最坏的传播因子为 $(R/r)^2$。起点处由四阶光滑性得 $|Z|\le C(P R_0/R)^4$，故
$$
    |Z|\le C P^4 R^{-2}
       +C_\epsilon\int_{R_0}^R (R/r)^2(P r/R)^4 r^{-1+\epsilon}
                                                   \frac{dr}r
          \le C'_\epsilon P^4 R^{-1+\epsilon}.
$$
与 (6) 合用即证 (2)。多取一次 $h\partial_h$ 的版本直接由 (5) 传递，完成归纳。

## 由系数到小实场

对定 $L$ 的周期场，先在边长为 $L$ 倍数的周期立方格上取配分比对数，按 $h V$ 除。在足够小的固定复系数多圆盘内，沿 $e$ 的场实部大于其余分量的虚部范数，故由[锥管无零性](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)可从零参数取对数。对数实部上界为 $C h V$，因为每点作用的改变至多 $C h$。沿圆盘射线用实部界，缩小圆盘后归一化函数模有一致常数界。对实参数的体极限由有限程周期作用拼盒得到，复紧集也一致收敛，由正规族及实开集的唯一性即可。其在原点的各阶导数与齐次场连接函数的体量相同，固定 $h>0$ 先取有限阶即能应用[体量比较](motion.md#体量与插值规则)。

对给定的有限组三角多项式，固定次数的各场波在 $L$ 充分大时不发生总动量折回，因此 (2) 适用于全部固定阶 Taylor 系数。式 (1) 右端已在同样的小参数域解析。再缩小一次圆盘，由一致的级数尾和各固定阶系数的一致收敛，得到 (1) 的结论。
