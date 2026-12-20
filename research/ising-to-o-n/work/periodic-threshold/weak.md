# 淬火梯度场与均匀场一起撤去时的两个幂次

## 结果

取[三维淬火模型](quenched.md)，固定 $N\ge2$，将每点平均对数配分写成 $p_{\beta,\sigma}(h)$，$m_{\beta,\sigma}(h)=\partial_h^+p_{\beta,\sigma}(h)$。$\sigma$ 是独立标准高斯**边**向量乘进 Gibbs 指数的系数，$h>0$ 是均匀场强。$\sigma=0$ 对应普通纯模型，$m_*(\beta)=m_{\beta,0}(0)$。若 $\beta_n\to\beta\in(0,\infty)$，$\sigma_n,h_n>0$ 均趋于零，则
$$
 \boxed{\begin{aligned}
     h_n=o(\sigma_n^{12})
        &\quad\Longrightarrow\quad m_{\beta_n,\sigma_n}(h_n)\to0,\\
     \sigma_n^4=o(h_n)
        &\quad\Longrightarrow\quad m_{\beta_n,\sigma_n}(h_n)\to m_*(\beta).
 \end{aligned}}                                                     \tag{1}
$$
第一项允许 $m_*(\beta)>0$。更具体地，有仅依赖 $N,\beta$ 的常数使
$$
    \limsup_n m_{\beta_n,\sigma_n}(h_n)
        \le C_{N,\beta}\limsup_n h_n^{1/4}/\sigma_n^3 .               \tag{2}
$$
这是先对固定温度和固定两种场取体极限后的结论。两个幂次间谁控制真正的交叉尺度，尚未确定。第一项对每个固定的非零噪声强度另有[直接的小场上界](pin.md)。

## 一　第三阶的局部观测

在偶周期图取最近邻强度 $b>0$，噪声强度 $\sigma$，均匀场 $h e_1$，固定噪声下的热平均记为 $\langle\ \rangle_h$。对真实梯度 $G=\nabla s$，在固定小窗内取三个实坐标 $G_i,G_j,G_k$，可重复。若 $0<\sigma\le1$，$b$ 在固定正紧区间内，则对充分小的 $h$ 及 $L\ge C h^{-1/2}$，
$$
    \left|\mathbb E\,\kappa_h(G_i,G_j,G_k)\right|
                        \le C_{i,j,k}\, h^{1/4}/\sigma^3 .           \tag{3}
$$
这里 $\kappa_h$ 在给定环境的热律中计算。对
$F=\log Z_L(h,\eta)-\log Z_L(-h,\eta)$
使用[固定窗投影 (3)](quenched.md#一旋转时保留每条边两端的角差)，取外半径 $\lceil h^{-1/2}\rceil$。固定窗条件期望的二阶范数至多 $C h^{1/4}$。在高斯分部积分中取
$$
                H_{ijk}=\eta_i\eta_j\eta_k
                   -\delta_{ij}\eta_k-\delta_{ik}\eta_j-\delta_{jk}\eta_i .
$$
有
$$
       \mathbb E[F H_{ijk}]=\mathbb E\partial_i\partial_j\partial_k F
                       =2\sigma^3\,\mathbb E\,\kappa_h(G_i,G_j,G_k).
$$
第二步用环境反号和自旋反号使两支的平均第三阶量互为相反数。$H_{ijk}$ 的二阶矩一致有界，故得 (3)。这次只用固定窗的三次项，无需全环面电流。

要把 (3) 换成未截断的第三矩，必须先控制条件梯度均值。下面给出在两种场均小时的一致估计，
$$
       V^{-1}\mathbb E|\langle G\rangle_h|^2\le 4N\cdot 3\,\sigma^2/b^2 .
                                                                         \tag{4}
$$
引入无噪声、仍保留均匀场的律 $\mu_{b,h}$。周期高斯支配给
$$
          \log\mu_{b,h} e^{y\cdot G}\le |y|^2/(2b)
                           \qquad (y\ \text{任意实边表}).            \tag{5}
$$
下一节给出保留均匀场的证明。令 $\nu$ 为以 $e^{y\cdot G}$ 倾斜的真实后验，$w=\nu G$。对 $z=b w$ 用相对熵试验及 (5)，得
$$
       b|w|^2/2\le D(\nu\Vert\mu_{b,h})
                     =y\cdot w-\log\mu_{b,h}e^{y\cdot G}
                     \le y\cdot w .
$$
最后用 $\mu_{b,h}G=0$ 和 Jensen。代 $y=\sigma\eta$ 即为 (4)。环境平均下的平移对称性使每个固定梯度坐标的热均值的二阶范数至多 $C\sigma$。梯度坐标有界，故 (3) 给出
$$
    \left|\mathbb E\langle G_iG_jG_k\rangle_h\right|
                    \le C_{i,j,k}\left(\sigma+h^{1/4}/\sigma^3\right).
                                                                         \tag{6}
$$

## 二　含均匀场的周期高斯支配

把 $e^{hX}$ 乘入各点完全相同的单点先验。对任意格点向量 $v$，置
$$
          Z(v)=\int \exp\{-\tfrac b2
                 \sum_{ij}|(s_i-v_i)-(s_j-v_j)|^2\}\prod_i d\omega_h(s_i).
$$
和遍历无向边。证明 $Z(v)\le Z(0)$。模共同平移可取 $\sum v_i=0$，其上 $Z(v)$ 在无穷远趋零，故存在最大点。在所有最大点中选相邻 $v$ 不同的边数最少的一个。对任一垂直于坐标轴的周期键中面，反射同时固定对面的键中面。穿面边的高斯核 $e^{-b|u-w|^2/2}$ 为正核，见其实高斯 Fourier 表示。两半侧积分作 Cauchy 得
$$
                      Z(v)^2\le Z(v^+) Z(v^-),
$$
$v^\pm$ 由保留某一半上的 $v$ 并镜像复制得到。此处反射只作用在空间位置，不改变自旋内坐标。两边先验相同，均匀场不影响此步。若所选面上存在 $v$ 不同的邻边，则两个复制体都是最大点，两者不同邻边数的平均严格小于原图，因为两组穿面边在复制后全相同。矛盾。因此最大点为常数构形。展开平方得 (5) 在 $y=b\nabla v$ 时成立。任意 $y$ 投影至梯度子空间，保留与 $G$ 的内积且不增加范数，即给一般式。

## 三　从第三矩提取零噪声态的磁化

在第 $n$ 组参数中先取均匀场 $2h_n$ 的有限周期图，$L_n$ 充分大且趋于无穷，满足 (3) 的空间要求以及
$$
      \mathbb E\langle X_0\rangle_{2h_n}
       \ge \frac{p_{\beta_n,\sigma_n}(2h_n)
                         -p_{\beta_n,\sigma_n}(h_n)}{h_n}-1/n
       \ge m_{\beta_n,\sigma_n}(h_n)-1/n .
$$
只需在固定的第 $n$ 组参数逼近两个压强值，用凸性及平移对称即可。对这些有限图的热律先作环境平均，沿任意子列取局部极限 $\pi$。它是零场、无噪声、参数 $\beta$ 的平移不变 Gibbs 态。事实上在每个固定窗内，扰动指数的上确界由 $C_D(h_n+\sigma_n\sum_{e\text{ 接窗}}|\eta_e|)$ 控制，趋零依概率，条件核作用于有界局部测试的误差按平均也趋零。无噪声的有限程条件核连续，故可传递 DLR 恒等式。

记 $m=\pi(s_0)$。由[球面分类](../continuity/sphere.md#定理)，若 $m_*(\beta)=0$ 则 $m=0$。否则 $\pi$ 为磁化长度相同的各遍历纯态 $\nu_e$ 的混合，$e$ 为单位方向，$\nu_e(s_0)=m_* e$。现取
$$
 T_{j,k}=(s_k-s_0)|s_j-s_0|^2,\qquad
 T^{(l)}=|Q_l|^{-2}\sum_{j,k\in Q_l}T_{j,k}.
$$
每个固定 $T^{(l)}$ 都是固定窗内梯度的三次多项式，只须沿路径用望远镜表示两条差。在每个遍历分量中写 $v=\nu_e(s_0)$。由均值遍历定理，
$$
                \lim_{l\to\infty}\nu_e(T^{(l)})
                          =2[\nu_e(s_0s_0^{\mathsf T})-vv^{\mathsf T}]v .
$$
确实 $\bar s_l=|Q_l|^{-1}\sum_{Q_l}s_j$ 在二阶均值下趋于 $v$，而双和等于 $2(\bar s_l-s_0)(1-s_0\cdot\bar s_l)$。由固定 $e$ 的内部正交对称性和不同方向之间的旋转，右边为 $2a_\beta v$，其中 $a_\beta=\operatorname{Var}_{\nu_e}(e\cdot s_0)>0$ 与 $e$ 无关，严格正性由单点条件密度下界保证。并且对**每个固定** $l$ 也有 $\nu_e(T^{(l)})=c_l v$，$c_l$ 与 $e$ 无关。故可先选一个只依赖 $N,\beta$ 的有限 $l$ 使 $c_l\ge a_\beta$，此时
$$
                           \pi(T^{(l)})=c_l m .
$$
这里不要求将误差与 $m$ 作无条件比较，比例关系在混合之前已经成立。

对任意达到左端上极限的参数子列再取上述局部极限。由 (6) 和固定 $l$ 的多项式展开，
$$
        \limsup_n m_{\beta_n,\sigma_n}(h_n)
         \le |m|\le C_{N,\beta}\limsup_n h_n^{1/4}/\sigma_n^3 .
$$
若右侧无穷结论自动成立。这样得到 (2) 和 (1) 第一行。

## 四　带逆温平移的四阶压强误差

另有对全部均匀场一致的比较。取 $\alpha>0$，以 $r$ 为边场方差，置
$$
               q_L(r,h)=p_{L,\alpha+r,\sqrt r}(h).
$$
对 $r>0$ 微分，用高斯分部积分，记 $\mathcal E=\sum_{ij}C_{ij}$，得
$$
 \begin{aligned}
 \partial_r q_L(r,h)
   &=V^{-1}\mathbb E\langle\mathcal E\rangle
                 +(2V)^{-1}\mathbb E\operatorname{Tr}\operatorname{Cov}(G)\\
   &=3-(2V)^{-1}\mathbb E|\langle G\rangle|^2 .
 \end{aligned}
$$
这里 $\mathcal E=3V-|G|^2/2$ 逐构形成立。用 (4) 并从 $r=0$ 积分，传体极限，
$$
 0\le p_{\alpha,0}(h)+3\sigma^2-p_{\alpha+\sigma^2,\sigma}(h)
                                         \le C_N\sigma^4/\alpha^2 .
                                                                         \tag{7}
$$
设 $P_{\beta,\sigma}(h)=p_{\beta,\sigma}(h)-p_{\beta,\sigma}(0)$。当 $\beta_n\to\beta>0$，取 $\alpha_n=\beta_n-\sigma_n^2$。由 (7)，
$$
 m_{\beta_n,\sigma_n}(h_n)\ge P_{\beta_n,\sigma_n}(h_n)/h_n
                         \ge m_*(\alpha_n)-C_{N,\beta}\sigma_n^4/h_n .
$$
对 $h_n\downarrow0$ 的反向上极限，用固定正场割线、(7) 及 $\alpha_n\to\beta$ 得至多 $m_*(\beta)$，因为纯模型压强对逆温一致 Lipschitz。由[磁化长度连续性](../continuity/sphere.md#定理)即得 (1) 第二行。特别当 $m_*(\beta)>0$，两种场一起撤去的结果确实可随相对速度而改变。这个比较没有把 $\sigma=0$ 时的磁化率发散等同于自发磁化。
