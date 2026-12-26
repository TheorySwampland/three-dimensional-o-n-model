# 长时间周期的真实能量差与非角向谱隙

研究推导，待复核。取[固定截面的压强](shape.md)的三维最近邻球面模型，$2\le N<\infty$ 固定，截面 $\mathbb T_L^2$，$L$ 为二次幂，$B=L^2$。固定有序点，$m=m_*(\beta)>0$，$\rho$ 是体刚度。单步转移 $K$，首值 $\lambda$，首函数共轭 $P$ 为平稳真空链，单层律 $\pi$，层均值 $M$，层均值方向 $n=M/|M|$ 在零测集上任选。令
$$
       Qf=\pi(f\mid n),\qquad
       \mathcal D(f)=\langle f,(1-P)f\rangle_\pi .
$$
$Q$ 取全部球谐，含常数。一个固定平面上的整数荷 $q\ge0$ 的最高特征值为 $\lambda_q$，$E_q=\log(\lambda/\lambda_q)$。置 $c_q=q(q+N-2)$，$h_q=\dim\mathcal H_q(S^{N-1})$。

## 结论

有以下由真实截面决定的谱隙，
$$
 \boxed{\quad
      \lim_L L\inf_{\|f\|_2=1,\ Q f=0}\mathcal D(f)=2\pi .
      \quad}                                                         \tag{1}
$$
更具体地，$P$ 包含每阶球谐各一份、特征值 $e^{-E_q}$。在这些副本的正交补中，最小的 $-\log P$ 特征值也为 $(2\pi+o(1))/L$。对每个固定 $0<a<2\pi$，充分大 $L$ 后，$-\log P<a/L$ 的整个谱恰由 $E_q<a/L$ 各带重数 $h_q$ 组成。

对整数时间周期 $l\ge 2L$，记每点能量 $e(l)= (lB)^{-1}\partial_\beta\log\operatorname{Tr}K^l$，每点真空能量 $e(\infty)=B^{-1}\partial_\beta\log\lambda$。令
$$
        R(l)=\sum_{q\ge0} h_q e^{-l E_q},
         \qquad w_q(l)=h_q e^{-l E_q}/R(l).
$$
任取 $a<2\pi$ 且 $a>0$，有
$$
 \boxed{\begin{aligned}
    \operatorname{Tr}P^l&=R(l)+O_a(L^d e^{-a l/L}),\\
    lB[e(l)-e(\infty)]
       &=-l\sum_{q\ge0}w_q(l)\,\partial_\beta E_q
                            +O_a(l B L^d e^{-a l/L}) ,
                  \qquad d=(N-1)/2 .
 \end{aligned}}                                                       \tag{2}
$$
这是对实际有限尺寸能量的估计，误差已计入体积。当 $L\log L\ll l\ll B$ 时，余量小于任意固定负幂，且对任意两个有序端点 $\alpha,\gamma$，
$$
       \lim_L\int_\alpha^\gamma l B[e(l)-e(\infty)]\,d\beta
                           = d\log(\rho_\gamma/\rho_\alpha).          \tag{3}
$$
允许端点间经过无序温度，(3) 只用两端配分。用 $l$ 与 $2l$ 两个有限周期比较时，右边减半。另在每个固定有序点
$$
     l\sum_q w_q(l) E_q\longrightarrow d,\qquad
     w_q(l)\ \text{对应的 }q\sqrt{l/B}
           \ \Longrightarrow\ \text{密度正比于 }x^{N-2}e^{-x^2/(2\rho)}
                                \mathbf1_{x>0}.                     \tag{4}
$$
若 $l/B\to u>0$，则 $\operatorname{Tr}P^l\to\sum_{q\ge0}h_q e^{-u c_q/(2\rho)}$。这是推导能量差时的副产物。这里仅处理二次幂宽度。

## 在方向投影上用尽热迹的主项

取[固定截面的热迹式 (1)](shape.md#结论)，写 $C_\rho=\rho^d/c_N$，$c_N=2^{(N-3)/2}\Gamma(N/2)/\sqrt\pi$，固定整数 $r\ge1$。有
$$
 \begin{aligned}
    \lim_L(r/L)^d\operatorname{Tr}P^{rL}
                 &=C_\rho e^{d B_r},\\
    B_r&=-2\sum_{k\in\mathbb Z^2\setminus\{0\}}\log(1-e^{-2\pi r|k|})
                 \sim 8 e^{-2\pi r}\qquad(r\to\infty).
 \end{aligned}                                                       \tag{5}
$$
先证
$$
           \liminf_L(r/L)^d\operatorname{Tr}(Q P^{rL})\ge C_\rho.
                                                                         \tag{6}
$$
取球面概率测度上的实正交归一基 $Y_{q,b}$。在真空下写 $u_L^2=\pi|M|^2\to m^2$，以
$$
                 f_{q,b}=\frac{|M|}{u_L}Y_{q,b}(n)
$$
作试验。每个 $f_{q,b}$ 范数一，到 $Y_{q,b}(n)$ 的二阶距离为 $o(1)$，误差与 $q,b$ 无关。这由内部旋转不变以及 $|M|\to m$ 的均方收敛得到，后者也在下一节说明。取 $j=\lfloor\sqrt L\rfloor$。由[球谐弦长界 (6)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/spectrum.md#二从一阶升到任意阶)和[次面积时间的层增量系数 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#定理)，对 $q\ge1$，
$$
 \begin{aligned}
     1-\langle f_{q,b},P^j f_{q,b}\rangle
        &\le \frac{c_q}{2(N-1)u_L^2}\,\mathbb E|M_j-M_0|^2\\
        &=(1+o(1))\frac{c_q j}{2\rho B}.
 \end{aligned}
$$
确实把 $Y_{q,b}$ 在 $b$ 上组成归一评价向量，乘模长的延拓仍有 Lipschitz 常数 $\sqrt{c_q/(N-1)}$，而单个 $b$ 的二阶读数由旋转不变等于其平均。对谱测度用 Jensen，
$$
   \langle f_{q,b},P^{rL} f_{q,b}\rangle
      \ge\langle f_{q,b},P^j f_{q,b}\rangle^{rL/j}
      \ge \exp[-r c_q/(2\rho L)]-o(1)
                        \qquad(1\le q\le D\sqrt{L/r}).
$$
这里 $D$ 任意固定，误差一致。换回 $Y_{q,b}(n)$，求和后放开 $D$。因 $h_q\sim2q^{N-2}/(N-2)!$，得到的积分为
$$
           \frac2{(N-2)!}\int_0^\infty x^{N-2} e^{-x^2/(2\rho)}\,dx
                      =C_\rho .
$$
故有 (6)。尤其方向投影以外的热迹上极限乘 $(r/L)^d$ 至多为 $C_\rho(e^{d B_r}-1)$。

## 小能量乘权下的层长度

若 $\|f\|_2=1$，$\mathcal D(f)=o(1)$，则
$$
                     \pi[|f|^2(|M|-m)^2]=o(1).                       \tag{7}
$$
这是[低能层长度](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/isolation.md#一任意低能向量下的整层均值)的同一论证，给出能带放宽的细节。先按谱截到 $1-P\le\epsilon_L$ 并归一，取 $\epsilon_L\downarrow0$ 且 $\mathcal D(f)/\epsilon_L\to0$，改变二阶范数 $o(1)$。真空链乘 $|f(s_0)|^2$ 并在横截面上均匀取根。因每个固定 $t$ 有
$$
           \mathbb E|f(s_t)-f(s_0)|^2\le 2|t|\mathcal D(f)=o(1),
$$
可把乘权移到任意固定层，局部极限平移不变，且有限区的更新可在把权移到区外后检验。由[平移不变态分类](../../input/README.md#哪些温度必须分清)及定向态的水平混合，固定 $k$ 方窗的均值 $M_k$ 在先取局部极限再取 $k\to\infty$ 时长度均方趋于 $m$。

余下比较 $M_k$ 与 $M$。用[两种横向平均的指数估计 (6)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/neutral.md#二横向的两种平均)，大窗取全层，小窗边长 $k$，$Y$ 为单坐标两种平均之差的平方对所有水平平移求和。置 $b=c_\beta/B$，则
$$
       \|P^{1/2}e^{bY}P^{1/2}\|
             =\|e^{bY/2}Pe^{bY/2}\|\le \exp(C b B/k).
$$
以 $P^{-1/2}f$ 试验，其范数平方至多 $(1-\epsilon_L)^{-1}$。取对数并用 Jensen，再对各坐标相加，所得均匀取根后 $\mathbb E_f|M_k-M|^2\le C(1/k+\epsilon_L)$。得 (7)。各步只要求平移不变态的分类，不对任意 Gibbs 态作假设。

## 一个低能向量产生一族试验

若 (1) 的下界失效，就有固定 $a<2\pi$ 和沿子列的实单位向量 $f$ 满足
$$
                   Q f=0,\qquad L\mathcal D(f)\le a .
$$
可取实向量，因为 $P,Q$ 均保实。取 $0\le\chi\le1$ 为模长的 Lipschitz 函数，在 $[0,m/4]$ 为零，在 $[m/2,1]$ 为一。对旋转 $g\in O(N)$ 写 $f_g(s)=f(gs)$。固定整数 $r$，取 $0\le q\le\sqrt{L/r}$ 的全部球谐，合计 $J\asymp_N(L/r)^d$ 项。令
$$
          F_{g,q,b}(s)=\chi(|M|) f_g(s)Y_{q,b}(n),\qquad
          T=\int\sum_{q,b}|F_{g,q,b}\rangle\langle F_{g,q,b}|\,dg
$$
用 Haar 概率。以下三个估计均允许 $f$ 随宽度改变，
$$
      0\le T\le I,\qquad
      \operatorname{Tr} T=J(1-o(1)),\qquad
      \operatorname{Tr}(QT)=o(J).                                   \tag{8}
$$

事实上对任意测试 $w$，按 $n$ 条件化后用 Bessel，
$$
 \begin{aligned}
       \sum_{q,b}|\langle w,F_{g,q,b}\rangle|^2
          &\le \pi\big|Q(\overline w\chi f_g)\big|^2\\
          &\le \pi\big[(Q|w|^2)(Q|\chi f_g|^2)\big].
 \end{aligned}
$$
对 $g$ 平均，第二因子的平均恒为 $\pi|\chi f|^2\le1$，因为 $n$ 的分布均匀。给定 $g$ 时若第一行的右侧不先知有限，可先截断 $w$，平均后再取极限。迹等式用 $\sum_{q,b}|Y_{q,b}(n)|^2=J$ 和 (7)。又 $Q f_g=0$，
$$
         \sum_{q,b}\|Q F_{g,q,b}\|_2^2
                =J\|Q((\chi-1) f_g)\|_2^2=o(J),
$$
故有 (8)。

还需保持 $a$ 前面的系数恰为一。由[层差共轭估计 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/neutral.md#一余轴的时间差)在整个层空间的版本，对任意 $u\in\mathbb R^N$，
$$
         \mathbb E|f_g(s_0)f_g(s_1)|e^{u\cdot(M_1-M_0)}
                       \le e^{|u|^2/(2\beta B)} .
$$
这是取 $|f_g|$ 作两端测试，完整转移无需限制 $u$ 所在方向。沿每根轴取 $\pm\sqrt B$，由 $\cosh t\ge t^2/2$ 得
$$
        \mathbb E|f_g(s_0)f_g(s_1)|\,|M_1-M_0|^2\le C/B .
$$
写 $v(M)=J^{-1/2}(\chi Y_{q,b}(n))_{q,b}$，则 $|v|=\chi$，Lipschitz 常数至多 $C_m(1+\sqrt{L/r})$。对 $s,s'$ 两层，$f_g$ 在其上取值记为 $x,y$。为避免乘截断时放大原有的能量，选 $\chi=\sin\theta$，$\theta\in[0,\pi/2]$ 为上述两段之间线性过渡的函数，补上坐标 $\cos\theta$ 得单位向量 $\widetilde v$，Lipschitz 界不变。于是
$$
        |xv(M)-yv(M')|^2
         \le (x-y)^2+|xy|\,|\widetilde v(M)-\widetilde v(M')|^2 .
$$
由两层差平方取半给 Dirichlet 型，故
$$
           J^{-1}\operatorname{Tr}(T(1-P))
                 \le \mathcal D(f)+ C_{\beta,m,N}(1+L/r)/B .
$$

对 $P$ 的谱测度以 $T/\operatorname{Tr}T$ 取均值，用 Jensen 得
$$
          \liminf_L J^{-1}\operatorname{Tr}(T P^{rL})
                                  \ge e^{-ra-C_{\beta,m,N}} .
$$
按 (8)，把 $T$ 换成 $(1-Q)T(1-Q)$ 只损失 $o(J)$，因为两项交叉迹分别至多为 $\sqrt{\operatorname{Tr}(QT)\operatorname{Tr}T}$。又 $(1-Q)T(1-Q)\le 1-Q$，故 (5)、(6) 迫使
$$
           c_N' e^{-ra-C_{\beta,m,N}}
                      \le C_\rho(e^{d B_r}-1).
$$
固定 $r$ 后的常数 $c_N'$ 与 $r$ 无关。送整数 $r\to\infty$ 得矛盾，证毕 (1) 的下界。

## 各阶的首副本与谱隙上界

[整层整数荷](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)给 $q$ 荷顶部单重，且 $z_x^q$ 乘真空与顶部有非零重叠，$z_x=s_{x,1}+\mathrm i s_{x,2}$。固定 $x$ 的所有 $q$ 次球谐乘真空构成一份不可约的 $O(N)$ 表示，投到 $K$ 的 $\lambda_q$ 特征空间仍非零，故得到 $\mathcal H_q$ 的一份副本。$N=2$ 用 $O(2)$，每个正次数合并两种荷。称这些副本为首副本。由[严格荷凸性](../../../ising-to-o-n/work/continuity/charge-face.md)或荷凸性与 $E_1>0$，$E_q$ 严格递增。

若某个阈值以下的谱子空间不含 $Q$ 的非零核向量，则 $Q$ 在其上为单射，且与 $O(N)$ 对易。由于 $n$ 的函数中每阶球谐恰出现一次，该子空间的每个表示只能是某一阶球谐，且至多出现一次。若有一份 $\mathcal H_q$，该副本含 $q$ 荷，其能量至少是 $E_q$，所以同一阈值以下已有首副本，只能是它。由 (1) 已证的下界，对阈值 $a/L$、$a<2\pi$ 固定，这个论证可用于 $-\log P$ 的低能子空间。

记首副本之和的正交补中最小的 $-\log P$ 特征值为 $\delta_L$。于是 $\liminf L\delta_L\ge2\pi$。另一方面[各荷首能量 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#定理)给 $E_q\sim c_q/(2\rho B)$，适用于任意 $1\le q=o(B)$。由[虚角下界](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)，还有 $E_q\ge c_\beta\min(q^2/B,q)$。故同 (6) 的积分给
$$
       \lim_L(r/L)^d R(rL)=C_\rho,\qquad
       \lim_L(r/L)^d[\operatorname{Tr} P^{rL}-R(rL)]
                          = C_\rho(e^{d B_r}-1).
$$
若沿子列 $L\delta_L\ge2\pi+\epsilon$，补空间热迹至多为 $e^{-(r-1)(2\pi+\epsilon)}\operatorname{Tr}P^L$，由 (5) 送 $r\to\infty$ 即矛盾。故 $L\delta_L\to2\pi$。若 (1) 的上界失效，沿相应子列对略大于 $2\pi/L$ 的阈值仍可应用上一段的单射论证，又与 $\delta_L$ 矛盾。得 (1) 两边。

## 能量读数

固定 $0<a<2\pi$。补空间的热迹至多为
$$
       e^{-(l-L)\delta_L}\operatorname{Tr}P^L
                                   =O_a(L^d e^{-a l/L}).
$$
在原层先验空间记 $T_0=K/\lambda$，其谱与 $P$ 相同。真实单步作用导数的绝对值逐点至多为 $3B$，故 $\|\partial_\beta T_0\|\le6B$。这里用正核 $K$ 对试验函数取绝对值后估计 $K'$ 的算子范数，且 $|\lambda'|\le3B\lambda$。据此在 $\partial_\beta\operatorname{Tr} T_0^l=l\operatorname{Tr}(T_0^{l-1}\partial_\beta T_0)$ 中，补空间的贡献至多为
$$
                 6lB e^{-(l-1-L)\delta_L}\operatorname{Tr}P^L.
$$
首副本上的贡献是 $-l\sum_q h_q e^{-l E_q}\partial_\beta E_q$。确实 $\lambda_q$ 在固定荷上单重可微，压缩到该球谐副本的导数因旋转不变是标量，取最高荷向量即得。即使另有同一特征值的不同类型，此计算也成立。最后除以迹，其与 $R(l)$ 均至少为一，用 $\|T_0'\|\le6B$ 及 $\sum_q h_q e^{-(l-1)E_q}/R(l)\le C_\beta$，即得 (2)。最后的比值估计可把和分在 $E_q\le1$ 及其外，前者至多 $e$ 倍，后者由 $l\ge2L$ 和 $\operatorname{Tr}P^L=O(L^d)$ 指数小。

当 $L\log L\ll l\ll B$，由相同的首能量渐近式与高荷下界，
$$
                  R(l)\sim C_\rho(B/l)^d .
$$
同一 Riemann 和给 (4)，时间与 $B$ 同阶时用逐项支配即可。对 $\log\operatorname{Tr} P^l$ 取端点差得 (3)。实际剩余问题是控制首副本的变温。由[净通量下的边副本](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)，$\beta\,\partial_\beta E_q=K_0-K_q$，$K_q$ 为定荷时每时间层的平均总边副本数。上面的结果使非首副本在 (2) 的相应尺度上没有体积损失，未控制 $K_0-K_q$ 除以 $E_q$ 的正部。
