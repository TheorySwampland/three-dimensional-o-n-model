# 二倍荷阈值以内的质量多项式与对数容量

**研究推导，待复核。** 用[真实磁通的荷交换子](../mass/flux.md#结论)和[定量波传播](../thermal/propagate.md#低阶圆谐由轴上的导数直接给出)。取相同的齐次 GG 连续点词极限，$\rho$ 为[真空磁通的正质量测度](../gauge/spectrum.md#从法向读数取零横动量)。设
$$
       m_J=\inf\operatorname{supp}\rho>0,\qquad
       B=\inf_{b\in\mathbb Z\setminus\{0\}}m_b .
$$
特别可取普通 GG 有隙配平点。$m_b$ 由[点单极率](../mass/packet.md#结论)读出。这里 $\rho$ 的自变量 $M$ 是质量，下文另用平方质量 $s=M^2$。

## 结论

任取 $d>2B$，记 $\nu$ 为 $\rho|_{[0,d]}$ 在 $M\mapsto M^2$ 下的推前。则有 $K_d<\infty$，对每个 $n\ge0$ 及所有复系数成立
$$
 \boxed{\qquad
       \int\left|\sum_{j=0}^n a_j s^j\right|^2d\nu(s)
                       \ge e^{-K_d(n+1)}\sum_{j=0}^n |a_j|^2 .
       \qquad}                                                     \tag{1}
$$
因此在零点评价的 Christoffel 函数至少为 $e^{-K_d(n+1)}$。常数依赖该理论、单位和 $d$，不要求在 $d\downarrow 2B$ 时有界。

* $\operatorname{supp}\rho\cap[0,d]$ 有**正对数容量**。若 $(0,2B)$ 中支撑的每个紧子段均为零对数容量，则 $(2B,d)$ 中已有正对数容量。特别适用于 $m_J=2B$ 或下方只有可数个支撑点。
* 对任何 $n$ 个质量，删去各自半径 $e^{-K'_d(n+1)}$ 的邻域，$[0,d]$ 中仍有至少 $e^{-K'_d(n+1)}$ 的 $\rho$ 质量。$K'_d$ 是另一固定常数。

这比任意给定有限集合之外仍有支撑点多了质量和分布两种限制。仍允许纯点测度在正容量集上稠密，也未给出对 Lebesgue 测度的绝对连续性。

## 只需一个近零交换子

固定 $b\ne0$ 及 $a$，使 $m_b<a<d/2$。用[涂抹后的两种排序 (9)](../mass/flux.md#固定一侧的能量权)，按该页末节取足够小的外能动量窗。得到时空上的有界光滑函数 $C(Y)$，$Y=(t,x,y)$，各固定阶导数有界。它具有以下性质。
$$
  \begin{aligned}
     \operatorname{supp} C
          &\subset\{\max(|x|,|y|)\le |t|+r\},\qquad r<\infty,\\
       \int C(t,x,y)\,dx\,dy&=c_*\ne0 .
  \end{aligned}                                                     \tag{2}
$$
记 $q=(\omega,k,h)$，$s(q)=\omega^2-k^2-h^2$，Fourier 符号为 $e^{i\omega t-ikx-ihy}$。第二种排序的谱只在 $\omega\le a-|k|$。故在
$$
                         a-|k|<\omega<d
$$
内，$\widehat C$ 只来自第一种排序，在紧集 $D$ 上为复测度，并且
$$
         \int_D |P(s(q))|\,d|\widehat C|(q)
                              \le C_D\|P\|_{L^2(\nu)} .             \tag{3}
$$
确实第一项是单次流作用于真空和固定向量之间的谱测度。按[法向真空平方谱 (4)](../mass/flux.md#两种单场的能量界)和 Cauchy–Schwarz，限制在 $D$ 后右端只需有限的横动量体积和有界因子。这里 $D$ 紧含于所写开区。以下不需要关于大能量真空谱尾的估计。

取
$$
     a<a'<c<d'/2<d/2 ,
$$
再取足够大的 $K$ 使 $K^2+c^2<(K+c-a')^2$。在平面 $h=0$ 内取两条线段
$$
              (a'-K,\pm K,0)\ \longrightarrow\ (d',0,0).
$$
各在 (3) 的开区内。取对称小频率球 $U$，使两段加 $\overline U$ 仍在该区，且 $|s(q)|<m_J^2/2$ 于 $\overline U$。由 (2)，$\widehat C$ 在任意原点邻域不恒为零，见[零动量和局部荷](../thermal/commutator.md#零动量与局部荷)。故可取支撑在 $\tfrac12 U$ 的一枚 Gevrey 阶 $1<\beta<2$ 的小窗 $\varphi$，使
$$
                       (\widehat C*\varphi)(0)\ne0 .                \tag{4}
$$
普通光滑窗与紧支 Gevrey 近似单位卷积即可取得。

## 多项式和两次平滑

给定 $n\ge1$ 和任意 $s_i\in[m_J^2,d^2]$，允许重复，置
$$
          P_n(s)=\prod_{i=1}^n (1-s/s_i),\qquad
       \mathcal D=-\partial_t^2+\partial_x^2+\partial_y^2 .
$$
我们先证明对这类多项式有 $\|P_n\|_{L^2(\nu)}\ge e^{-C n}$，只需对充分大的 $n$ 证明。

令 $L\ge2$ 为稍后选取的整数。写 $\zeta_m$ 为 $m$ 份概率密度的卷积，每一份均匀分布在原点中心、边长 $\sigma/m$ 的立方上。取 $\sigma$ 固定且足够小。置
$$
     \varphi_n=\varphi*\zeta_{5n}*\zeta_{(L+2)n},\qquad
                  \xi_n(q)=\frac{\varphi_n(q)}{P_n(s(q))} .
$$
两窗支撑都在 $U$ 内，分式只在 $U$ 读取，外面补零。每组卷积的方差为 $O(1/m)$，故 $\varphi_n\to\varphi$ 于紧支光滑测试拓扑。记 $\eta_n$ 为 $\xi_n$ 的逆 Fourier 变换，常数取成 $\widehat{\eta_n F}=\xi_n*\widehat F$。则
$$
          \widehat{\eta_n P_n(\mathcal D)C}(0)
                           =(\widehat C*\varphi_n)(0) .             \tag{5}
$$
用到了 $s(-q)=s(q)$，没有在高能带上除多项式。

给出两项平滑估计，第一项的常数 $A$ **与 $L$ 无关**。对 $|\alpha|\le2n$，
$$
     |\partial_Y^\alpha\eta_n(Y)|
        \le A^n (1+|t|/n)^{-5n}\exp(-a_1 |t|^{1/\beta}),
              \qquad a_1>0 .                                      \tag{6}
$$
而对 $j\le (L+2)n$ 有
$$
                     \|\nabla^j\xi_n\|_\infty
                             \le A_L^n(A_L n)^j .                  \tag{7}
$$
证明如下。在 $\overline U$ 的固定复邻域，$q^\alpha/P_n(s(q))$ 的模至多 $A^n$，故其 $l$ 阶导数至多 $A^{n+l} l!$。每个小立方密度的一次偏导总变差至多 $2m/\sigma$，在 $\zeta_m$ 上作至多 $m$ 次导数时分给不同因子。于是对 $0\le j\le5n,\ h_1\ge0$，
$$
       \|\partial_\omega^{j+h_1}(q^\alpha\xi_n)\|_{L^1}
               \le A^{n+h_1}(A n)^j(h_1!)^\beta .
$$
确实前 $j$ 次分给解析因子和第一组卷积，后 $h_1$ 次分给解析因子和 $\varphi$，用 $(i+l)!\le 2^{i+l}i!l!$ 分开两批，第二组只用质量一。对 $\omega$ 分部积分，取 $j=0$ 或 $5n$，再优化 $h_1$ 给 (6)。改用第二组卷积支付全部 $j\le(L+2)n$ 次偏导，得 (7)。两次平滑使提高轴上可用的导数阶数时不改变 (6)。

## 波方程上压低角频

取扩维波
$$
   W(\omega,k,z)=\int_{\mathbb R^3}
      P_n(\mathcal D)C(Y)\,\eta_n(Y)
          e^{i\omega t-ikx}\cos\!\left(z\sqrt{t^2-x^2}\right)dY .
$$
余弦按整级数读取。由 (2)、(6)，$W$ 光滑且
$$
     W_{\omega\omega}=W_{kk}+W_{zz},\qquad W_z|_{z=0}=0 .
$$
$z=0$ 时即 (5) 左端的 Fourier 函数在 $h=0$ 上的限制。对 $W$ 和每个一阶导数分别记作 $f$。由 (3)、(7)，沿上述两根线段，$z=0$ 处有
$$
      |\partial^j f|\le A_L^n(A_L n)^j \|P_n\|_{L^2(\nu)}
                                         \qquad(j\le Ln),          \tag{8}
$$
包括 $z$ 导数，因偶数阶可用波方程换成 $\omega,k$ 导数，奇数阶为零。卷积只读两根线段加 $\overline U$，故 (8) 的常数与多项式选根无关。

与[两根轴线的洛伦兹变换](../thermal/propagate.md#扩维与两根轴线)相同，$\omega=c$ 时 $k^2+z^2\le c^2$ 的全圆盘在这两段的开双锥之并中。上端由 $d'-c>c$，下端选择 $\pm k\ge0$ 后由 $K$ 的选择得到。在每个目标点，选其中一根线变到直立轴，写新坐标为 $(T,X,Z)$。取 $X=R\cos\theta,\ Z=R\sin\theta$，则 $[T-R,T+R]$ 都在该轴段内。变换及全部所需半径有固定界。写 $u_l(T,R)$ 为 $f$ 在新圆周的 Fourier 系数。由[低阶圆谐公式 (4)](../thermal/propagate.md#低阶圆谐由轴上的导数直接给出)及 (8)，$m=|l|\le Ln$ 时
$$
     |u_l(T,R)|
        \le \frac{(A_L n)^m}{m!}\,A_L^n \|P_n\|_{L^2(\nu)} .
$$
这里 $1/m!$ 来自圆心 Taylor 系数，求和后得到
$$
         \sum_{|l|\le Ln}|u_l(T,R)|
                    \le e^{C_L n}\|P_n\|_{L^2(\nu)} .              \tag{9}
$$

## 高角频不付多项式的阶乘代价

关键是高频余项不能使用 $C$ 的 $2n$ 阶导数上界。先把 $P_n(\mathcal D)$ 全部分部积分到 $\eta_n$ 与余弦核上。可在 (2) 的支撑外加固定宽的光滑截断，令它在该支撑一邻域为一。截断导数没有贡献，积分只需沿 (2) 的支撑估计。要证
$$
          \sup_\theta|\partial_\theta^n f(T,R\cos\theta,R\sin\theta)|
                                \le (A_* n)^n                       \tag{10}
$$
且 $A_*$ 与 $L$ 无关。

记核为 $B=e^{i\omega t-ikx}\cos(z\sqrt{t^2-x^2})$，连同对原来的一项参数 $\omega,k,z$ 作一次求导的三个版本。对每个固定实 $Y$ 在 (2) 的锥内，取
$$
                   h=\frac n{n+|t|},\qquad \tau=nh .
$$
把圆周角放宽到复距 $h$，把 $Y$ 的各分量放宽到复距 $\tau$。还可对原参数之一另加复距 $h$ 的微扰来读那一次偏导。频率的模有固定界，虚部为 $O(h)$，故指数的模至多 $e^{C n}$。根号内从实数 $t^2-x^2$ 改变至多 $C(\tau(1+|t|)+\tau^2)\le C'n^2$，原实数的负部至多 $C(1+|t|)$。因此复根的虚部模至多 $C(n+\sqrt{1+|t|})$，实部模至多 $C(n+|t|)$。余弦的模至多
$$
                        \exp(C n+C\sqrt{1+|t|}) .
$$
这一步只估计整函数的值，不作全域选支。对那一次参数偏导另付至多 $h^{-1}$。

对物理导数 $j\le 2n$ 和角导数 $n$ 次同时作 Cauchy 估计。因 $j!\tau^{-j}\le (2/h)^j$，有
$$
       |\partial_Y^j\partial_\theta^n B|
           \le (C n)^n h^{-n-j-1}\exp(C\sqrt{1+|t|}) .
$$
$P_n(\mathcal D)$ 展开后的系数绝对值和至多 $(1+3/m_J^2)^n$，Leibniz 项数也只按指数增长。乘 (6) 后的 $h^{5n}$ 足以抵消所有 $h$ 的负幂，且 $e^{-a_1|t|^{1/\beta}}$ 支付平方根指数和锥截面的体积。只取 $\|C\|_\infty$ 即得 (10)。

于是 $n\ge2$ 时
$$
          \sum_{|l|>Ln}|u_l(T,R)|\le C L(A_*/L)^n .
$$
先固定整数 $L>2A_*$。将此式与 (9) 合并，得到整个圆盘上对 $W$ 和一阶导数的控制。由[波的圆盘回代](../thermal/propagate.md#回到零频率)，
$$
       |W(0,0,0)|\le e^{C'_L n}\|P_n\|_{L^2(\nu)}+C'_L 2^{-n}.
$$
左端按 (4)、(5) 趋到严格正数，证得所需多项式下界。特别排除任何一个次数的此类多项式范数为零，否则只须用重复的根补高次数。固定有限多个小次数时，根表紧性补足正的统一下界。

## 从多项式到质量分布

设 $\pi_j$ 为 $\nu$ 的 $j$ 阶正交多项式，取常数项为一。前段已排除有限支撑，故所有次数都存在，且根全在 $[m_J^2,d^2]$ 内。确实若内区变号根少于 $j$ 个，乘以对应一次因子的积将定号，违反与低次多项式的正交。因而 $\|\pi_j\|_{L^2(\nu)}\ge e^{-C(j+1)}$，系数的绝对值和至多 $(1+m_J^{-2})^j$。把一般多项式在 $\pi_j/\|\pi_j\|$ 上正交展开，用 Cauchy–Schwarz 控制系数向量即得 (1)。

取 $\mathcal K=\operatorname{supp}\nu$。其 $n+1$ 阶矩阵由 (1) 得行列式下界 $e^{-K_d(n+1)^2}$，而按行列式展开，该行列式为
$$
        \frac1{(n+1)!}
               \int\prod_{i<j}|s_i-s_j|^2\,\prod_{i=0}^n d\nu(s_i).
$$
故在 $\mathcal K$ 可选 $n+1$ 点，使 $\sum_{i\ne j}\log(1/|s_i-s_j|)\le C(n+1)^2$。等权经验测度的任一弱聚点都有有限对数能。先给对数核作上截断，传极限时对角贡献消失，再放开截断即可。按 $M=\sqrt s$ 拉回只改一个有界核，所以原质量支撑也有正对数容量。有限能概率不在零容量紧集上给正质量，否则限制归一后仍有有限能。因此可删去可数个这样的紧集，包括个别端点。若要取得开段内的正容量紧集，再从内部作紧耗尽。

最后给定 $n$ 个质量，可先投影到 $[m_J,d]$，对投影的平方取为 $P_n$ 的根。整个区间 $|P_n(M^2)|\le C^n$，在任一质量的半径 $\delta$ 邻域则至多 $C^n\delta$。由 (1) 且常数项为一，取 $\delta=e^{-K'_d(n+1)}$ 并增大 $K'_d$，便得开头第二项。
