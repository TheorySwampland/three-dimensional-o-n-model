# 按纵场与磁化之比衰减的横向传输

取任意有限的单位球面铁磁图，$N\ge4$，耦合 $J_{ij}\ge0$，逐点非负纵场 $H_i X_i$。写 $m_i=\langle X_i\rangle$，$K_{ij}=\langle Y_iY_j\rangle$，$Y$ 是一个横向坐标。下面只用 $K\ge0$ 逐项、$m=KH$ 及[两个横向分量的流 (1)、(3)](../../ising-ii/prism/flow.md)。与[直接加权旋转](../../ising-ii/positive.md)相比，衰减距离中可以除以局部磁化。

## 一般图的距离

给定任意非负向量 $L$，记 $u=KL$。设对每条无向边指定长度 $0\le d_{ij}\le1$，满足
$$
 \sum_j J_{ij}m_j d_{ij}\le H_i\qquad(\text{每个 }i).                   \tag{1}
$$
令 $d(i,S)$ 为从 $i$ 到 $S=\operatorname{supp} L$ 的最短长度。不含 $S$ 的连通分量可删去。则有
$$
 \boxed{\quad
 \sum_i e^{d(i,S)/8} H_i u_i\le 2\sum_i L_i m_i .
 \quad}                                                               \tag{2}
$$
例如取 $a_i=H_i/(\sum_j J_{ij}m_j)$，分母为零时置 $a_i=+\infty$，即可取 $d_{ij}=\min(1,a_i,a_j)$。

事实上在横向流的两个槽取 $L,H$，允许重叠。存在反对称流 $I_{ij}$，满足
$$
 \sum_j I_{ij}=L_i m_i-H_i u_i,\qquad
 |I_{ij}|\le 2J_{ij}(u_i m_j+u_j m_i).                                \tag{3}
$$
取 $f_i=\exp(d(i,S)/8)$，则 $|f_i-f_j|\le d_{ij}\min(f_i,f_j)/4$。将 (3) 的散度乘 $f_i$ 求和，得
$$
 \left|\sum_i f_iH_i u_i-\sum_i L_i m_i\right|
 \le\tfrac12 \sum_i f_i u_i\sum_j J_{ij}m_j d_{ij}
 \le\tfrac12\sum_i f_i H_i u_i .
$$
这证明 (2)。不要求 $K^{-1}$ 是 $M$ 矩阵，距离可以随整张图和场而变。

## 柱上保留端部容量

取三维原格自由横截面的柱，横截面有 $A$ 个点，两端面 $S,V$ 位于坐标 $0,n$，外侧各可接自由延伸。令 $L,R$ 分别是两端的非负场，$W$ 支在中间整段
$$
 B=\{i:\lceil n/3\rceil\le z_i\le\lfloor 2n/3\rfloor\},\qquad
 H=L+R+W.
$$
这里和以下只需 $n$ 充分大。若 $0<\lambda\le1$，且
$$
 0\le W_i\le1,\qquad W_i\ge\lambda m_i\quad(i\in B),
$$
则有与端场高度、延伸长度无关的常数
$$
 \boxed{\quad L^{\mathsf T}KR
       \le C_{\beta,N}\frac A n\,e^{-c_{\beta,N}\lambda n}.\quad}      \tag{4}
$$

证明时保留 (3) 的同一条流。对 $0\le k<n$ 写
$$
 F_k=\sum_{i:z_i>k} H_i u_i .
$$
这是由左向右穿过第 $k$ 层和第 $k+1$ 层之间的净流，且逐层不增。按[分离面的容量 (1)](../../ising-ii/prism/obstacle.md)，
$$
 F_0=L^{\mathsf T}K(R+W)\le C_\beta A/n .
$$
确实只须角速度在两端源集分别为一和零，在第一段无场带中线性插值，所有 $W$ 都属于角速度为零的一侧。

对在 $B$ 内的相邻点，$m_i\le C_{\beta,N}m_j$，反向亦然。沿用[固定路径的比较](center.md#有限点间的比较)，只处理该相邻对，二者本地场均不超过一，给定其它自旋后仍有统一的密度界。因而第 $k,k+1$ 两层都在 $B$ 中时，按 (3)
$$
 F_k\le C_{\beta,N}\sum_{z_i=k,k+1} u_i m_i
 \le\frac{C_{\beta,N}}{\lambda}(F_{k-1}-F_{k+1}).
$$
由 $F_k\ge F_{k+1}$，每隔两层至少缩小一个因子 $(1+c\lambda)^{-1}$。迭代并用 $L^{\mathsf T}KR\le F_{n-1}$ 即得 (4)。

## 同一内场和精确中心

以下用[自由柱交比](../../ising-ii/center.md)的四张图，编号 $a=1,\ldots,4$。取 $L=t\mathbf1_S,R=s\mathbf1_V$，令 $0\le t,s\le M=(1+\beta)n^2$。以 $m_i^{a,t,s}(w)$ 表示第 $a$ 张图在这两个端场和中间场 $w$ 下的磁化。定义
$$
 U_i(w)=\max_{a,\,0\le t,s\le M}m_i^{a,t,s}(w).
$$
对每个 $0<\lambda\le1$，存在支在 $B$ 的同一个场 $W$，使
$$
 W_i=\lambda U_i(W)\qquad(i\in B).
$$
这是闭立方体 $[0,\lambda]^B$ 上的连续自映射，应用 Brouwer 定理即可。在每个端场的每张图上都可以用 (4)，不需假定单点磁化对其余场单调。

记原零场自由柱配分函数为 $Z_n$，可选的外部延伸长度为 $p$。写
$$
 \mathcal M(W)=\frac1{|B|}\sum_{i\in B}
                 U_i(W)\sum_{a=1}^4 m_i^{a,0,0}(W).
$$
则
$$
 \boxed{\quad
 0\le\log\frac{Z_n Z_{n+2p}}{Z_{n+p}^2}
 \le C_{\beta,N}\frac A n
 \left[1+\lambda n^2\mathcal M(W)
            +\log^2(2n)e^{-c_{\beta,N}\lambda n}\right].
 \quad}                                                               \tag{5}
$$
确实，四图分别在零端场下补 $W$ 的对数配分增量非负，且由凸性总和至多
$\lambda |B|\mathcal M(W)$。补场后固定 $W$，按[端场双积分](../../ising-ii/prism/obstacle.md#障碍场的存在和总压强代价)，含至少一端取 $M$ 的角点交比代价 $O(A/\sqrt M)$，有一端小于 $n^{-2}$ 的积分代价 $O(A n^{-2}\log(2n))$。在 $[n^{-2},M]^2$ 上，每张图的对数配分混合偏导由余维二比较和 (4) 控制为
$$
 \left|\partial_t\partial_s\log Z^{a,t,s}(W)\right|
     \le\frac{C_{\beta,N} A}{n t s}\,e^{-c_{\beta,N}\lambda n}.
$$
总和积分即得 (5)，左端非负由原图转移的正谱得到。

取 $\lambda=C_0\log\log n/n$，$c_{\beta,N}C_0>2$。若对各边同阶的柱，任意大的延伸长度 $p$ 都能在上述固定点中选到
$$
             \mathcal M(W)=o\!\left(\frac{\log n}{n\log\log n}\right)
                                                                    \tag{6}
$$
且小量对这些 $p$ 一致，则 $q_n=o((A/n)\log n)$，故[半步采样](../../ising-ii/prism/sampling.md#临界常数)给出精确中心在柱方向的平移不变性。尤其可以直接在半边长 $L$ 的方形横截面上用 $n=L$ 检验。三个方向都适用时，$m_*=0$ 下的中心极限由[平移不变分类](../../continuity/sphere.md)唯一确定。

将 (6) 左侧换成 $|B|^{-1}\sum_i U_i(W)^2$ 也够。与[二阶矩的统一上包络条件](../../ising-ii/prism/flow.md#同一个内场的二阶矩判据)相比，这里在用逐点上包络时容许较慢的下降，且只需处理 $O((\log\log n)/n)$ 及以下的内场。仍未在 $\beta_{\rm ord}$ 证明 (6)。特别地，仅知中段平均磁化趋零尚不足以验证这个条件。


## 按无限体积磁化确定自由盒的场

上述距离还有一个只需**参考态**磁化的用法。固定 $\beta$，假设 $m_*=0$。记同向齐次正场 $h$ 下的平移不变态为 $\pi_h$，$m(h)=\pi_h(X_0)$。存在 $C_\beta$ 使得，对任何 $h=h_L\downarrow0$，
$$
 \boxed{\quad
 \frac{h_L L}{m(h_L)}\ge C_\beta\log L
 \quad\Longrightarrow\quad
 \mu_{L,h_L}\xrightarrow{\rm loc}\pi ,
 \quad}                                                               \tag{7}
$$
其中 $\mu_{L,h}$ 是真正自由盒 $Q_L$ 的 $h$ 场律。这里 $L$ 是半边长。特别在[中心的积分判据](center.md#结论)中，可以将截点 $a_L$ 换成任何满足 (7) 前提的 $h_L$。定量式不需要预先估计自由盒上的最大磁化。

**证明。** 先在齐次 $h$ 的偶周期格上使用 (2)。由平移不变性，取恒定边长
$d=\min(1,h/(6\beta m_{\rm per}(h)))$ 即可。对固定 $h$、固定有限求和范围，令周期趋于无穷，再扩大求和范围，得
$$
 \sum_y e^{d_h|x-y|_1/8}\pi_h(Y_xY_y)
           \le 2m(h)/h,\qquad
 d_h=\min(1,h/(6\beta m(h))).                                         \tag{8}
$$
正场极限及唯一性见[支撑面定理](../../continuity/face.md)。正磁化由 $m_{\rm per}(h)\ge h\langle Y_x^2\rangle$ 及固定场的单点有限能量得到。

在原 $\pi_h$ 上取[中心判据的局部试验](center.md#局部试验和场的积分) $V+t\cdot X$，固定读数 $X_i$。试验支持与 $i$ 都在固定的原点邻域。设 $S$ 为 $Q_L$ 的一阶外邻点集，在 $S$ 上加 $M=L^{12}$ 场，在盒内每点减去 $\beta$ 乘其外邻数。各点改动量记为 $d'_j$，只在两层壳上非零。由[两个背景间的半圆比较 (4)](../../ising-ii/semicircle.md#两个不同背景的点态比较)，试验均值的变化至多
$$
 \sum_j|d'_j|\sqrt{K_{\rm old}(i,j)K_{\rm new}(i,j)}
 \le C(M+1)L\sqrt{m(h)/h}\,e^{-d_h(L-C)/16}.                          \tag{9}
$$
事实上新横核只用上界一；旧横核由[局部试验的有限改动比较](center.md#局部试验和场的积分)逐点至多是原齐次横核有限行之和乘常数。故用 (8) 和 Cauchy 即得 (9)。可先在大周期格上作所有比较，再过同一固定 $L,h,M$ 的局部极限。取 $C_\beta=4000(1+6\beta)$，条件 (7) 给 $m(h)/h\le L/(C_\beta\log L)$，且最终 $d_h L\ge 4000\log L$。因此 (9) 趋零。

给定外壳自旋后，跨界边的作用连同盒内的补偿只余 $\beta\sum_{x\in Q_L,y\in S,\ x\sim y}s_x\cdot(s_y-e_X)$。对各个 $y$，由带场的单点条件律，$\mathbb E|s_y-e_X|\le C/\sqrt M$。逐一插值去掉这些边，盒内有界读数的误差 $O(L^2/\sqrt M)$ 趋零，最后正是自由盒 $h$ 场下的同一试验。现在 $\pi_{h_L}$ 局部趋于 $\pi$，所有试验的纵向均值给出完整极限，如[纵向试验恢复](center.md#从纵向试验恢复局部律)，得 (7)。

因为 $m(h)\to0$，(7) 允许比固定常数倍 $\log L/L$ 小的截点。例如令 $M_L^*=\sup_{0<h\le L^{-1/2}}m(h)$，取 $h_L=C_\beta M_L^*\log L/L$，充分大时自动满足 (7)。此处 $h_L\downarrow0$ 只需趋零。

在 $m(h)/h$ 有界时，还可令 $h_L$ 任意快地趋零，特别取 $L^3 h_L\to0$ 就直接得到零场自由盒中心收敛。这个有界条件在临界点并不预期成立。


## 只用一个零场盒二点和

另一条充分条件不用有限盒弱场的积分。保持 (7) 的假设，令 $\chi_L=k_L(0)$ 为原点在零场自由盒的横向行和。若
$$
 h_Lm(h_L)\chi_L\longrightarrow0,                                      \tag{10}
$$
则 $\mu_{L,0}\to\pi$ 局部成立。

在 (9) 的改动外，把 $Q_L$ 中的纵场 $h$ 也同时完全减掉。记改动后的横核为 $K'_{\rm new}$。壳层项仍按 (9) 估计，剩余项至多
$$
 h\sum_{j\in Q_L}\sqrt{K_{\rm old}(i,j)K'_{\rm new}(i,j)}
 \le C\sqrt{h\,m(h)\sum_{j\in Q_L}K'_{\rm new}(i,j)} .
$$
由锁定和补偿，$K'_{\rm new}(i,j)$ 与零场自由盒施加相同固定试验后的横核之差为 $O(L^2/\sqrt M)$，常数对 $j$ 一致。求和后此误差仅为 $O(L^{-1})$。零场下的有限改动仍由原横核的有限行控制，且各固定点的行和至多 $C\chi_L$，这是将[路径比较 (3)](center.md#有限点间的比较)两侧除以场再令场趋零所得。故 (10) 充分。

例如，若 $m(h)\le C h^\alpha$，$0<\alpha<1$，并有 $\chi_L=O(L^b)$ 且 $b<(1+\alpha)/(1-\alpha)$，可取
$h_L=(C'\log L/L)^{1/(1-\alpha)}$，$C'$ 充分大时 (7)、(10) 同时成立。这里是条件之间的推论，没有在临界温度证明这些幂次。

## 任意零场可逼近态的交叉行和

取同一温度的任意[零场可逼近态](../../os/vector/fixed.md) $\eta$，不预先假设平移不变。令 $K_\eta(i,j)=\eta(Y_iY_j)$。对有限 $F$ 写
$$
 K_\eta(F,j)=\sum_{x\in F}K_\eta(x,j),
$$
$K_{\pi_h}$ 也作同样约定。对固定局部试验 $V+t\cdot X$、固定 $i$，取 $F$ 包含其支撑和 $i$。则
$$
 \boxed{\quad
 \big|\eta^{V,t}(X_i)-\pi_h^{V,t}(X_i)\big|
 \le C_{F,V,t}\, h\sum_{j\in\mathbb Z^3}
          \sqrt{K_\eta(F,j)K_{\pi_h}(F,j)} .
 \quad}                                                               \tag{11}
$$
上标表示归一化倾斜。特别地，在 $m_*=0$ 时，
$$
 \boxed{\quad \liminf_{h\downarrow0}\frac{m(h)^2}{h}=0
   \quad\Longrightarrow\quad
   \text{所有零场可逼近态都等于 }\pi .\quad}                             \tag{12}
$$
这里没有对以任意非铁磁外界选取的 Gibbs 态作同样断言。

证明时只在 $Q_R$ 内加固定的 $h>0$，盒外保留零场，所得态记作 $\eta_R^h$。先说明
$$
 \eta_R^h\to\pi_h,\qquad
 \sum_{j\in Q_R}e^{c_h|j-x|_1}K_{\eta_R^h}(x,j)\le C_h
                                                                    \tag{13}
$$
对固定 $x$、充分大 $R$ 成立。第二式中实际可先用最大范数，最后调整 $c_h$。在每个有限逼近图上用 (2)，从 $x$ 起到盒边界前取固定正边长 $\min(1,h/(12\beta+1))$，其余边长取零。由于各固定盒内耦合趋于原值，(1) 成立。外图若产生捷径也须先到盒边界，故在盒内仍给出所需距离下界，随后传有限支撑的局部极限。对第一式，先在半径 $\lfloor R/2\rfloor$ 处用 (9) 的锁定和补偿。所需旧核在该壳层的指数上界恰是刚得的第二式加有限改动比较，壳外其余位置的核没有用到。因此局部试验值与相应自由盒的固定正场读数之差趋零，后者趋于 $\pi_h$ 的试验值。[纵向试验的确定性](../../os/vector/branch.md#一轴向有限图极限的纯性)给第一式，因为此时各态保持固定纵轴的内部正交对称。

对 $\eta,\eta_R^h$ 施加相同的局部试验，再用半圆比较 (4)，改动支撑只在 $Q_R$ 内。两组横核各自用未施加试验前的有限行控制。应用 (13)、$K_\eta\le1$ 及格点球的多项式增长，固定 $h$ 后可以先截断远端再送 $R\to\infty$，最后去掉截断，得到 (11)。在此步骤中即使有限图的附加部分体积没有统一上界也不影响结果。

由 (8)、Cauchy 和 $\sum_j e^{-c d_h |j|_1}\le C d_h^{-3}$，有
$$
 h\sum_j\sqrt{K_\eta(F,j)K_{\pi_h}(F,j)}
 \le C_F h\sqrt{(m(h)/h)d_h^{-3}}
 \le C_{F,\beta,N}\,\frac{m(h)^2}{h}
$$
对 $0<h\le1$ 成立，末步用 $m(h)/h\ge c_{\beta,N}>0$。沿 (12) 的子列送极限，两侧局部试验读数相等，故 $\eta=\pi$。还可把 (12) 换成对正在研究的 $\eta$ 的较弱条件
$$
 \liminf_{h\downarrow0}
 h\,m(h)\sum_j e^{-c d_h |j|_1}K_\eta(F,j)=0
$$
对每个固定 $F$ 成立，取 $0<c\le1/8$ 即可。这来自 (11) 中保留 $K_\eta$ 的同一次 Cauchy 估计。这里没有得到临界磁化曲线或异常根的行和达到这些条件。


### 异常根的必要增长

若有 $\eta\ne\pi$，必有某个固定试验和格点 $i$ 在两态给出不同的纵向读数。取 (11) 的 $F$。由刚才的 Cauchy 估计，对每个充分小的 $h>0$，
$$
 \sum_j e^{-c d_h |j|_1}K_\eta(F,j)\ge \frac{c'}{h\,m(h)} .
$$
由 (12) 的逆否命题，$\ell(h)=m(h)/h\to\infty$。它在正半轴连续，因为固定正场的平移不变态唯一，局部弱聚点保持极限的局部条件核。故 $\ell(h)$ 经过每个充分大的 $R$，取 $\ell(h_R)=R$ 时 $h_R\to0$。于是
$$
 \boxed{\qquad
 \lim_{R\to\infty}\frac1R
 \sum_j e^{-c_0|j|_1/R}\eta(s_0\cdot s_j)=+\infty
 \qquad}                                                             \tag{14}
$$
对某个 $c_0=c_0(\beta)>0$ 成立。确实右侧下界除以 $R$ 为 $c'/m(h_R)^2$。要把 $F$ 换成原点，给定除 $Y$ 以外的坐标，对 $Y$ 符号的两个二点用 Griffiths，得
$\langle\sigma_0\sigma_j\rangle\ge
 \langle\sigma_0\sigma_x\rangle\langle\sigma_x\sigma_j\rangle$
于任意固定 $x\in F$。按[路径比较](center.md#有限点间的比较)使 $0$ 到 $x$ 路径上的 $|Y|$ 全部至少 $1/2$，乘回两点幅度并用单调性，得到 $K_\eta(x,j)\le C_x K_\eta(0,j)$，常数与 $j$ 无关。有限图先证再取极限，原格路径的耦合取共同的正下界即可。最后用内部正交不变性。特别地，若某一零场可逼近态自身满足 $\sum_{j\in Q_r}\eta(s_0\cdot s_j)=O(r)$，按二进环带求和即可由 (14) 得该态等于 $\pi$。
