# 接近零质量的重标与非高斯窗口

**研究推导，待复核。** 固定 $\kappa>0$ 和共同的小 $d>0$。用[各层唯一的中心反项](period.md#结论)及同一套小场类与窗口。记 $\epsilon=d5^{-N}$、$g=e\sqrt\epsilon$。$t$ 在原作用中增加 $\frac12 t\epsilon^2\sum\rho_x^2$。这里把[固定质量差](segment.md)中的 $\lambda$ 继续降至电荷平方的量级。出现的参数原点是**校准选择**，没有通过相变或谱隙消失定义它。

## 结论

取一个充分小的固定电荷 $e_\circ>0$。给定 $0<e\le e_\circ$，记
$$
     K=\left\lfloor\log_5(e_\circ^2/e^2)\right\rfloor,\qquad
     \lambda_k=5^{-k},\qquad e_k=e/\sqrt{\lambda_k},\quad
                  e_K\in(e_\circ/\sqrt5,e_\circ].
$$
此页 $K$ 表示增加的步数，原有锐窗常数始终保持不变。沿任何给定的连续子列可继续抽取，并取一个实数
$$
                     t^\diamond_e=4\kappa+O_{\kappa,d}(e^2).
$$
在同一中心反项及同一连续子列上，每个
$$
       \boxed{\quad
              t\le t^\diamond_e-4\kappa\lambda_K^2,\qquad
              \lambda=\sqrt{(t^\diamond_e-t)/(4\kappa)}
                           \ \ge\lambda_K
            \quad}                                                  \tag{1}
$$
都有[联合场、全旋转、非零分离读数及光滑质量响应](segment.md#结论)。原物理谱隙有下界 $c\lambda$，$c>0$ 与 $e,t$ 一致。所留的质量平方距离 $4\kappa\lambda_K^2$ 介于 $4\kappa e^4/e_\circ^4$ 和 $100\kappa e^4/e_\circ^4$ 之间。对具体的 $t^\diamond_e$ 允许依赖子列。

以原单位磁通 $J$ 作尺度 $\lambda$ 的读数，记
$$
 \begin{aligned}
    J_\lambda(h)&=\lambda J_t(h(\lambda\,\cdot)),\\
    Y_\lambda(h)&=\lambda^{3/2}Y_t(h(\lambda\,\cdot)),\qquad
    T_\lambda^\circ(f)=\lambda^{3/2}T_t^\circ(f(\lambda\,\cdot)),\\
    \mathfrak e&=e/\sqrt\lambda,\qquad
                       J_\lambda=\frac{\mathfrak e}{2\pi}Y_\lambda .
 \end{aligned}                                                       \tag{2}
$$
若 $\lambda/e^2\to\infty$，则对每组光滑紧支测试有联合律与全阶矩极限
$$
            (T_\lambda^\circ,Y_\lambda)
                 \Longrightarrow(2\phi_{\sqrt{8\kappa}},Y_{{\rm P},1}),
                     \qquad J_\lambda\longrightarrow0,             \tag{3}
$$
两自由场独立。若 $e=e_\circ 5^{-j/2}$，在尺度 $\lambda_j=5^{-j}$ 上，还可使重标的**单位**磁通联合律精确等于任一预定的 $e_\circ$ 联合连续聚点的磁通律，保留非高斯分离四点。这个后一结论同时匹配整段物理质量，见[固定参考族](#固定参考族)。

## 相邻的中心

为避免混淆，$\mu_{*,N}(e)$ 是每层无限体积的实输入，实际层反项为 $2g^2\mu_{*,N}(e)$。令
$$
   \Delta_{N,k}=\frac{2e^2}{\epsilon}
           \big(\mu_{*,N+k}(e_k)-\mu_{*,N}(e)\big),\qquad
   a_{N,k}=4\kappa(1-\lambda_k^2)+\Delta_{N,k}.                       \tag{4}
$$
在阶数 $N+k$ 的参考模型，格距为 $\lambda_k\epsilon$，最细耦合恰为 $g$。原模型取 $t=a_{N,k}+\lambda_k^2 u$，与参考模型取质量增量 $u$，在相同细边长、相同细变量上的正概率律**相同**。这是[模长势的精确换元](range.md#精确换元)，额外的反项差正好由 (4) 支付。

有与 $k,N$ 无关的常数
$$
     |\Delta_{N,k+1}-\Delta_{N,k}|
                     \le C(e^2/d)\lambda_k\qquad(0\le k<K).         \tag{5}
$$
先在两个层数都容许的同一细环面，用相应有限体积的中心。对 $N+k$ 层那套把最细 $x_0$ 减至原值的 $1/5$，由[真空参数比较](range.md#闭合局部界)保留原中心的有界轨道。和 $N+k+1$ 层从细端开始的前 $N+k$ 步比较。此时两套最细 $g$、$x_0$ 一致，各步 $\chi$ 与核一致，后者由[高度平移](../gauge/restriction.md#无去除区的递推逐步相同)及[核的唯一性](period.md#线性核与复制)。两条轨道都在共同局部界内，因所选 $e_\circ$ 充分小，所有 $e_k$ 对应的 $\ell$ 均够大。[同一数据下质量方向的下界 (2)](stability.md#变量和局部界)遂给
$$
       5^{N+k}|\mu_{*,N+k+1}(e_{k+1})-\mu_{*,N+k}(e_k)|
                       \le C .
$$
此式先对有限中心成立，再用[层中心唯一性](period.md#结论)使两份都沿共同整除列取热力学极限。乘 $2e^2/\epsilon$ 即得 (5)。由 $\Delta_{N,0}=0$，几何求和得 $|\Delta_{N,k}|\le C'e^2/d$。在选窗口、参数类与大 $\ell$ 的次序中，需使用的上界有固定份数。同一份相邻比较反复适用，没有随 $K$ 累积的局部常数。

## 选共同连续子列

对固定 $e$ 取上述 $K$，沿起始连续列继续抽取使 $\Delta_{N,K}\to\Delta_K$。取
$$
        t^\diamond_e=4\kappa+\Delta_K,\qquad
             a_K=t^\diamond_e-4\kappa\lambda_K^2 .
$$
在参考电荷 $e_K$ 的层数 $N+K$ 上，使用[整条负向质量半轴](segment.md#结论)，将上端取为例如 $\kappa$，为零附近留余量。为此 $e_\circ$ 预先取到足够小。继续抽取，使参考场对这个半轴同时有连续极限。对每个原参数 $t\le a_K$，
$$
      u_N(t)=\frac{t-a_{N,K}}{\lambda_K^2}
                  \longrightarrow
         u(t)=\frac{t-a_K}{\lambda_K^2}\le0 .
$$
每个固定 $e$ 下这在 $t$ 紧区间上连同全部导数一致。故 (4) 给原模型在**固定物理 $t$** 上的连续极限。实际热力学层也由 (4) 认同。若先用有限体积的原反项，其差由 (1) 的[中心收敛估计](period.md#结论)趋零，参考层的[冻结估计](freeze.md#结论)允许该差及任意细边长。这里非共同整除的环面也可通过冻结系数的真实有限格作用直接处理。

将参考场记为 $J',Y',T'$。对 $f_{\lambda_K}(x)=f(x/\lambda_K)$，
$$
 \begin{aligned}
 J_t(h)&\ \overset{\rm law}{=}\ \lambda_K^{-1}J'_{u(t)}(h_{\lambda_K}),\\
 (T_t^\circ(f),Y_t(h))
   &\ \overset{\rm law}{=}\ \lambda_K^{-3/2}
      \big((T')_{u(t)}^\circ(f_{\lambda_K}),Y'_{u(t)}(h_{\lambda_K})\big).
 \end{aligned}                                                       \tag{6}
$$
等式同时用于任意有限组槽。若在原模型一个给定质量处固定加法中心，参考侧也在对应的 $u$ 处固定中心。由 (6) 与标量均值导数即得光滑响应并保留所有接触项。特别若起始列已指定 $t=0$ 的磁通聚点，它不会因再抽取改变，$e_\circ$ 可取到使 $a_K>0$，$K=0$ 时 $a_K=0$。

在参考族中，$\sqrt{1-u/(4\kappa)}=\lambda/\lambda_K$。故参考下界 $c\lambda/\lambda_K$ 换回原单位为 $c\lambda$。这一结论包含逐 $e$ 选一套联合族的量词，没有要求任意两条连续子列的 $\Delta_K$ 相同。

## 两个尺度区间

若 $\lambda/e^2\to\infty$，则 $\lambda/\lambda_K\to\infty$，$u\to-\infty$。对 (6) 应用[大负质量的重标](segment.md#质量向负无穷的另一极限)，得到 (3)。原处各个常数在 $e_K\in[e_\circ/\sqrt5,e_\circ]$ 可共用。具体地在参考模型停到
$i=\lceil\log_5(\lambda/\lambda_K)\rceil$，新粗格距仍在 $[d/5,d]$。有效电荷是 $\mathfrak e$，新 $\ell$ 趋于无穷，故[末层的统一估计](uniform.md)及[标量的网格识别](radial.md)适用。对新单位的固定实源，参考模型的源幅度是 $O((\lambda/\lambda_K)^{3/2})$，到参考质量上端的余量是该比例的平方量级，故指数矩仍足够。

对所有 (1) 中的参数，按相同单位读[两窗协方差估计](uniform.md#用两只固定时间窗读全动量误差)，有
$$
  \chi_t=\frac{e^2}{4\pi^2\lambda^2}
                   (1+O(\mathfrak e^2)),\qquad
               c\lambda\le M_{J,t}\le(1+C\mathfrak e)\lambda .       \tag{7}
$$
这里 $\chi_t$ 为单位磁通的低动量二次系数，$M_{J,t}$ 为单流谱底。第一式来自新单位的 $\chi_\lambda=\lambda\chi_t$。第二式用[单流质量谱集中](../gauge/vector.md#命题)给距质量一至多 $C\mathfrak e$ 的谱支撑点，再按尺度换回。按需要先将 $e_\circ$ 进一步取小。特别在 $\lambda/\lambda_K$ 保持在固定紧区间时，单位磁通重标方差可保留严格下界，因为此时 $\mathfrak e$ 也有正下界。没有从 (7) 断言谱底等于所用质量单位。

## 固定参考族

现在固定任意允许的 $e_\circ$ 联合连续子列，令其层号为 $P_l\to\infty$，在 $u\le\kappa$ 的质量半轴上共同取极限。若只指定 $u=0$ 处的聚点，可先由[整段抽取](segment.md#结论)延展到该半轴。对每个整数 $j\ge1$，令
$$
             e^{(j)}=e_\circ 5^{-j/2},\qquad N=P_l-j .
$$
略去有限初段。此时 $K=j$，参考层数恰为 $P_l$。沿 $l$ 对可数个 $j$ 同时对角抽取 (4) 中的 $\Delta_{N,j}$，极限称为 $\Delta^{(j)}$。取
$$
  t_j(u)=4\kappa(1-5^{-2j})+\Delta^{(j)}+5^{-2j}u,\qquad
          |\Delta^{(j)}|\le C(e^{(j)})^2/d .
$$
对每个 $j$，同一层列在所有 $u\le0$ 上同时给出
$$
 \boxed{\quad
      \Big(
       5^{-j}J_{t_j(u)}^{(j)}(h(5^{-j}\,\cdot)),
       5^{-3j/2}(T^{(j)})^\circ_{t_j(u)}(f(5^{-j}\,\cdot))
       \Big)
        \ \overset{\rm law}{=}\
           \big(J'_u(h),(T')_u^\circ(f)\big).
         \quad}                                                      \tag{8}
$$
这是 (6) 的同一参考族版本，实际还能在 $u<\kappa$ 的紧集使用。式 (8) 的尺度固定为 $5^{-j}$，即使 $u$ 改变也不再改这个尺度。

当 $j\to\infty$，$t_j(u)\to4\kappa$，可见单流质量等于 $5^{-j}$ 乘参考质量，$\chi$ 等于 $5^j$ 乘参考系数。质量窗口每单位 $u$ 的宽度恰为 $5^{-2j}=(e^{(j)}/e_\circ)^4$。非零的分离截断四点及全部单位磁通关联随 (8) 保留。这里仍是给定 GG 连续理论的精确重标，尚未取得自旋无序相在同一窗口中的联合律，也没有把 $t^\diamond_e$ 识别为临界点。
