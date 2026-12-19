# 三、四分量的高温端点与非零重构

## 定理

取三维最近邻、零场、单位球面自旋，每条无向边的指数为 $\beta s_x\cdot s_y$。本节适用于 $N=3,4$，也适用于 $N=2$。记偶边长 $L\ge4$ 的立方周期格上

$$
 g_{L,\beta}(x)=\mathbb E_{L,\beta}(s_0\cdot s_x),\qquad
 \chi_L(\beta)=\sum_x g_{L,\beta}(x),\qquad
 \beta_*=\inf\{\beta\ge0:\sup_L\chi_L(\beta)=\infty\}.
$$

令 $\beta_m$ 为齐向正边界自发磁化开始为正的逆温度下确界。则有以下结果。

* $0<N/6\le\beta_*<\infty$，$\beta_*\le\beta_m$。$\beta<\beta_*$ 时，普通零场自由穷竭与周期格有同一热力学极限 $\mu_\beta$，二点指数衰减，$\chi_L(\beta)\to\chi(\beta)=\sum_x g_\beta(x)$。其中
  $$
  \chi(\beta)\ge [6(\beta_*-\beta)]^{-1}.
  $$
  这里没有声称任意预设外边界的 Gibbs 极限都唯一。
* 在 $\beta_*$，所有周期格局部极限的磁化率均发散。为得到下述临界场，选任意 $\beta_j\uparrow\beta_*$ 的 $\mu_{\beta_j}$ 的任一局部弱子列极限 $\mu_*$，先取各温度的热力学极限。这是零场、平移不变、内部 $O(N)$ 不变且对坐标与面对角镜面反射正的临界 Gibbs 态。其二点函数 $g$ 不可和。记 $X_n=\sum_{|x|_\infty\le n}g(x)$，则
  $$
  X_n\ge c n,\qquad
  \frac{X_n}{n^2}\le C\frac{X_r}{r^2}\quad(1\le r\le n),
  \qquad
  g(x)\le C\frac{X_n}{n^3}\quad(|x|_\infty=n).
  \tag{1}
  $$
* 该态下的向量场
  $$
  \Phi_a(f)=(n^3 X_n)^{-1/2}\sum_x f(ax)s_x,\qquad n=\lfloor 1/a\rfloor
  $$
  在强 Schwartz 对偶中紧。所有子列极限的各阶混合矩收敛，极限非零并满足欧氏不变性、反射正性、全 Schwartz 聚簇与 OS II 增长界，因而有 Wightman 重构。至少有一条共同子列的反射二点矩严格为正，重构非零。若一个固定投影高斯则整个向量场高斯。以上结果不决定实际是否非高斯。[红外二分](infrared.md)进一步说明，若 $X_n/n^2$ 有正的上极限，则该比值有正极限且盒归一场沿全格距收敛为高斯自由场。若此比值趋零，则 $m^+(\beta_*)=0$，并可固定端点温度后再取自由边界极限。
* 本选态不预设 $\beta_*=\beta_m$，也不把 $\mu_*$ 识别为固定 $\beta_*$ 的唯一自由边界极限。对 $N=2$，由 Ginibre 的体积与逆温度单调性，$\mu_*$ 确为 $\beta_*$ 的自由态，$\beta_*$ 等于[自由磁化率阈值](../../infrared/scale.md)。对 $N=3,4$，若 $m^+(\beta_*)=0$，下文的夹逼还给出该端点所有零场自由及周期近似的共同极限。

## 第一步，切面与逆磁化率

用 [配对展开](cluster.md) 的记号 $G(x,y)=g(x,y)/N$。任意有限铁磁图及 $x\in D, y\notin D$，有

$$
 g(x,y)\le \sum_{u\in D,\ v\notin D}\frac{J_{uv}}N\,g(x,u)g(v,y).
 \tag{2}
$$

这是 [Aizenman–Simon 的弱式切面估计](https://doi.org/10.1007/BF01982713) 所用的形式，两因子都在**原图**取值。为说明所需输入，直接给出开链推导。

在 $G(x,y)$ 的正配对展开里，唯一开链从 $x$ 的外腿走到 $y$ 的外腿。选首次离开 $D$ 的边拷贝 $u\to v$，删去它，并把两半边改成 $u,v$ 的两个新外腿，局部配对不动。顶点的度、球面矩分母及全部闭链保持。新开链的端点配对是 $xu\mid vy$。若原边重数为 $m$，拷贝按号区别，保留所删拷贝的序号即可恢复原配置。重数权重由 $J^m/m!$ 改到 $J^{m-1}/(m-1)!$，故至多 $m$ 种序号合计只付 $J$。放宽新配置的首次离开限制，得

$$
 G(x,y)\le \sum_{u\in D,\ v\notin D}J_{uv}\,w_{xu\mid vy}.
$$

这里 $w_{xu\mid vy}=\mathbb E[X_x X_u Y_v Y_y]$，$X,Y$ 取正交分量。重复顶点按标签计。由 [Qiu §7.1 式 (30)](https://arxiv.org/pdf/2612.26587v1#page=26) 的异轴负相关，$w_{xu\mid vy}\le G(x,u)G(v,y)$，即得 (2)。删边这一步对所有 $N\ge2$ 有效，末步是分量维数限制所在。此证明不需假设点积相关对所有键单调。

取 $D=\{0\}$ 求和得 $\chi_L\le1+6\beta\chi_L/N$。另一方面，对有限周期格的每个 $\beta$，由[两色四点估计](cluster.md) (1)，

$$
 \begin{aligned}
 |\partial_\beta g_{L,\beta}(x)|
 &\le \sum_{uv}\sum_{i,j=1}^N
 \left|\operatorname{Cov}(s_0^i s_x^i,s_u^j s_v^j)\right|\\
 &\le \sum_{uv}\big[g_{L,\beta}(u)g_{L,\beta}(x-v)
                      +g_{L,\beta}(v)g_{L,\beta}(x-u)\big].
 \end{aligned}
$$

每条无向边计一次，故 $|\chi_L'|\le6\chi_L^2$，即

$$
 |\chi_L(\beta)^{-1}-\chi_L(\beta')^{-1}|\le 6|\beta-\beta'|.
 \tag{3}
$$

这里用的是绝对值，未要求导数非负。因 $\inf_L\chi_L^{-1}$ 仍为 Lipschitz 函数，若定义 $\beta_*$ 的集合非空，其下确界也在集合内。

## 第二步，零磁化与同一自由极限

记 $e$ 为固定方向，$L_x=e\cdot s_x$，$U_x$ 为任一正交方向分量。齐向正边界指把外部自旋固定为 $e$ 并保留跨边界键。有限域内相当于施加 $H_x=\beta\#\{y\notin D:y\sim x\}$ 的纵场。正边界无限态 $\nu^+$ 的存在、穷竭无关性及平移不变性见 [Qiu, §7.2](https://arxiv.org/pdf/2612.26587v1#page=27)。同文 §7.1–2 还证明，在任意非负齐向场中，$\mathbb E L_i L_j$ 随每个纵场增加，$\mathbb E U_i U_j$ 随每个纵场减少，局部增添任意非负点积耦合后依然成立。记 $m^+=\nu^+(L_0)$。

### 周期磁化率有界的后果

只要某一列 $L\to\infty$ 上 $\chi_L(\beta)\le C$，便有 $m^+=0$。由零场单轴 Wick 与平移不变性，对任意 $h>0$，

$$
 \frac1{L^3}\log\mathbb E_{L,\beta}
 \exp\left(h\sum_xL_x\right)\le \frac{C h^2}{2N}.
$$

把周期边改成正边界只改动 $O(L^2)$ 条能量有界的键，故左侧与正边界的同一量之差为 $O_\beta(L^{-1})$。由 Jensen，正边界量至少为 $h$ 乘平均磁化。有限域每点的正边界磁化至少是 $m^+$，因为扩大区域使原区域的正边界磁化不增，可把新增顶点的纵场送至无穷恢复原边界。令 $L\to\infty$ 再令 $h\downarrow0$ 即得。

### $m^+=0$ 迫使整个正边界态恢复内部旋转

有限域对全体自旋作 $L,U$ 平面旋转，取 $L'= -U$、$U'=L$，记对应生成元为 $\mathcal R$。对任意固定的局部坐标单项式 $P$，

$$
 \mathbb E^+_D[\mathcal R P]=\sum_y H_y\mathbb E^+_D[U_yP],\qquad
 m_i(D):=\mathbb E_D^+L_i=\sum_y H_y\mathbb E^+_D[U_iU_y].
 \tag{4}
$$

展开全部非负纵场与边指数，使用[正链展开](cluster.md) (6)。$U_y$ 的外腿必须与 $P$ 中某个同方向外腿 $U_i$ 通过开链配对，因为纵场产生的各腿只有 $L$ 方向。固定该搭档，将其余 $P$ 标签全换为 $L$，每个原先非零项都保留，可能新增非负项。因此

$$
 0\le\mathbb E_D^+[U_yP]
 \le \sum_{i\text{ 为 }P\text{ 的 }U\text{ 标签}}
   \mathbb E_D^+\!\left[U_y U_i\prod_{j\ne i}L_{x_j}\right]
 \le \sum_{i\text{ 为 }P\text{ 的 }U\text{ 标签}}\mathbb E_D^+[U_yU_i].
$$

下标 $i$ 在右式表示对应标签的顶点，末步用 Qiu 式 (30) 的异轴比较和 $|L|\le1$。故 (4) 左边的绝对值至多 $\sum_i m_i(D)$，沿穷竭趋零。对任意多项式由线性成立。旋转后的多项式仍为多项式，所以积分沿旋转参数恒定。任取横向轴并结合已有的 $e$ 稳定子不变性，得 $\nu^+$ 对整个 $O(N)$ 不变。局部连续函数由多项式逼近。这个论证直接控制所有局部矩，避免仅由零一阶矩断言旋转恢复。

### 夹逼零场极限

设 $\mu$ 为普通零场自由穷竭或周期格的任一局部极限，允许有限图的统一逆温度沿序列趋于 $\beta$。对固定局部窗施加倾斜

$$
 V=\sum_{i<j} b_{ij}s_i\cdot s_j,\qquad b_{ij}\ge0.
$$

取包含窗的固定大区域 $D$。在每个足够大的近似图里，把 $D$ 外各点的纵场增至 $+\infty$，使它们集中在 $e$。先取此极限，再取近似图极限，有限域的耦合连续性和上述单调性给

$$
 \mathbb E_{\mu,V}L_i L_j\le \mathbb E_{D,V}^+ L_i L_j,
 \qquad
 \mathbb E_{\mu,V}U_i U_j\ge \mathbb E_{D,V}^+ U_i U_j .
$$

再令 $D$ 穷竭，得到与 $\nu^+$ 倾斜态的两条比较。两端在倾斜下仍为 $O(N)$ 不变态，故所有不等式只能是等式。沿 $tV$ 对 $t\in[0,1]$ 积分对数矩母函数导数，得 $\mu(e^V)=\nu^+(e^V)$。这些指数函数生成的实线性空间在 Gram 矩阵的紧值域上由 Stone–Weierstrass 稠密。Gram 矩阵确定有序构形的正交群轨道，故两个内部不变态的局部律相同。

以上说明，若 $m^+=0$，则所有零场自由与周期近似有唯一共同极限，甚至允许逆温度趋于该温度。对 $\beta<\beta_*$，周期磁化率一致有界，所以满足此前提。

## 第三步，收缩及温度端点

固定 $\beta<\beta_*$，由 Fatou，$\chi(\beta)\le\sup_L\chi_L(\beta)<\infty$。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，对任意平移不变的零场态设

$$
 \Lambda_R=\frac\beta N\sum_{u\in Q_R,\ v\notin Q_R,\ u\sim v}g(u).
$$

若 $\Lambda_R<1$，对 $x$ 平移此切面，由 (2) 迭代，每一步总代价至多 $\Lambda_R$，位移至多 $R+1$，且 $g\le1$。故 $g$ 指数衰减。周期格也适用，只要 $L>2R+2$，距离取周期距离。若 $g$ 可和，则 $\Lambda_R\to0$，因每点最多贡献六条边。因而在固定 $\beta<\beta_*$，可选 $R$ 使 $\Lambda_R<1/2$，大周期格上相同量小于 $3/4$。得到尾部一致可和，故 $\chi_L(\beta)\to\chi(\beta)$。

为免借用有序相，下面也给出 $\beta_*<\infty$ 的直接论证。记 $X_{r,\beta}=\sum_{Q_r}g_\beta$。对 $\beta<\beta_*$，同一无限态可沿关于每个格点镜面对称的自由区域得到，故具有坐标点面、坐标键面和面对角点面的反射正性。点面条件于镜面上的自旋后两侧独立，键面由 $e^{\beta s\cdot t}$ 的坐标单项式正系数展开成立。结合立方对称、$g_\beta\ge0$ 和可和性，[傅里叶比较与 Fejér 核推导](../../infrared/scale.md) 给出

$$
 X_{n,\beta}/n^2\le C X_{r,\beta}/r^2\quad(1\le r\le n),
$$

其中 $C$ 不依赖 $\beta$。该推导里的 $X_{2r}\le C X_r$ 在此无需同侧镜像比较。具体地，半径 $4r$ 块的单分量和方差由位移计数至少为 $c_N r^3 X_{2r}$，另一方面可将大块分成有界个边长至多 $r$ 的小块，各自方差至多 $r^3 X_r/N$，用 Cauchy–Schwarz 即可。频率比较用 $\sqrt N\,s^1$ 使二点核为 $g_\beta$。

若 $\beta_*=\infty$，则所有 $\beta$ 上 $X_{n,\beta}\le C' n^2$。在有限周期格令 $P_L(\beta)=L^{-3}\log Z_L(\beta)$，则 $P_L(0)=0$，$P_L'(\beta)=3g_{L,\beta}(e_1)$。限制所有自旋在同一小球冠内使任意点积至少为 $1-\epsilon$，球冠单点质量为 $p_\epsilon>0$，故

$$
 3g_{L,\beta}(e_1)\ge P_L(\beta)/\beta
 \ge 3(1-\epsilon)+\beta^{-1}\log p_\epsilon .
$$

先取热力学极限，再令 $\beta\to\infty$ 与 $\epsilon\downarrow0$，得 $g_\beta(e_1)\to1$。沿每条固定位移的最近邻路径用 $L^2$ 三角不等式和 $\mathbb E|s_x-s_y|^2=2(1-g_\beta(y-x))$，得每个固定 $x$ 均有 $g_\beta(x)\to1$，与上述 $X_{n,\beta}$ 上界在大固定 $n$ 矛盾。

因此 $\beta_*<\infty$。由 (3) 后的闭性，可取 $L_j\to\infty$ 使 $\chi_{L_j}(\beta_*)\to\infty$。对每个 $\beta<\beta_*$，(3) 和已证周期磁化率收敛给出

$$
 1/\chi(\beta)\le 6(\beta_*-\beta).
$$

实际上 $\chi_L(\beta_*)\to\infty$ 沿全部偶边长成立。否则存在有界子列，由第二步 $m^+(\beta_*)=0$ 且周期格有唯一极限，由 Fatou 该极限可和。上面的收缩论证则使全部大周期格磁化率有界，矛盾。若某个固定 $\beta_*$ 的周期局部极限可和，同样可在对应子列上收缩，亦矛盾。

## 第四步，取高温侧极限

先在每个 $\beta_j\uparrow\beta_*$ 取共同热力学极限 $\mu_{\beta_j}$，再取任意局部弱子列极限 $\mu_*$。紧自旋和连续有限程条件核确保它是 $\beta_*$ 的 Gibbs 态。上述反射正性、分量矩界、(2)、两尺度上界及立方与内部对称性均逐项保留。若 $g$ 可和，在 $\mu_*$ 有一个 $\Lambda_R<1/2$，从而对所有足够大的 $j$，在相应 $\mu_{\beta_j}$ 有 $\Lambda_R<3/4$，与 $\chi(\beta_j)\to\infty$ 矛盾。因此所有 $\Lambda_R\ge1$，每壳之和至少 $N/(6\beta_*)$。求和得 $X_n\ge cn$。

(1) 的点态上界可直接用 [Qiu, Proposition 5.1 与 §6 式 (28)](https://arxiv.org/pdf/2612.26587v1#page=19) 的零阶差分估计。假设 (24) 由单轴 Wick、$2|c_xc_y|\le |c_x|^2+|c_y|^2$ 与 $X_{\lceil 2An\rceil}\le C_A X_n$ 得到，所有所需反射正性已验证。取两个点、分离位移的紧环带 $|x|_\infty/n=1$，即得 $g(x)\le C X_n/n^3$。这只对选定的固定 $\mu_*$ 使用。于是 (1) 全部成立，尤其 $g(x)\le C/(1+|x|_\infty)$。

对 $N=2$，固定位置自由态二点函数是有限自由图连续递增函数的上确界，且按逆温度从左连续。故高温侧极限为 $\beta_*$ 的自由态，以上磁化率发散和 $\beta<\beta_*$ 时可和给 $\beta_*=\beta_\chi$。对 $N=3,4$，即使不作此识别，$\beta_*$ 仍是首次有周期局部极限磁化率发散的温度，也恰是全部周期局部极限磁化率均发散的首个温度。不存在关于更大 $\beta$ 的单调性推论。

## 第五步，场极限与正反射二点矩

在 $\mu_*$ 上使用[欧氏场与重构](../field.md)的证明，以下逐项说明变动。

* 把单轴二点 $g/2$ 改为 $g/N$。Hermite 紧性和联合矩增长界只需要单轴 Wick 及混合矩受全单色矩控制，后者由[配对展开](cluster.md) (6) 给出。对任意实非零 Schwartz 测试的下界按原证明先在 $\beta_j$ 用傅里叶比较，固定格距时令 $j\to\infty$，只需有限和与绝对收敛格点和的收敛，不用温度单调性。内部标签有 $N$ 个，对第 $k$ 阶矩至多多出 $N^k$，可以吸收到 OS II 增长界。由 [Qiu, Theorem 1.1](https://arxiv.org/pdf/2612.26587v1#page=3) 得全欧氏不变性。
* 对两个联合 Schwartz 测试用[全分量聚簇界](cluster.md) (2)。权重 $\langle x\rangle^{-6}$ 的同组方差上界由块计数得到，下界也可直接取权重大于固定常数的半径 $2n$ 格点块，计数 $Q_n$ 内位移。平移过的另一组同理。相距 $D\ge8$ 时，不在各自中心 $D/4$ 内的端点多付 $O(D^{-2})$，其余端点的格点距离至少 $D/(2a)$，由 (1) 得跨组权重协方差 $O(D^{-1})$。故全 Schwartz 聚簇成立，这一步允许任意多色。其余反射正性、正时间序和 [OS II 正向重构](https://doi.org/10.1007/BF01608978) 的有限分量处理不变。
* 三阶及以上连通矩无接触由[二次观测方差法](cluster.md)得出。两轴比较再加分块夹逼证明单方向高斯蕴含全向量高斯，不需多分量 Lee–Yang。
* 由 $X_n\ge cn$，在二进尺度上取 $X_n/\sqrt n$ 的历史纪录，得到无穷多 $n$，且 $X_s/X_n\le C\sqrt{s/n}$ 对 $1\le s\le n$ 成立。取 $a=1/n$ 再抽场收敛子列，此比界使二点位移极限 $\rho$ 在原点无原子。每个单轴二点测度写为 $dx\,\rho(d(y-x))$，由[盒归一化](../field.md)同样的论证，$\rho([-1,1]^3)=1/N$，边界无质量由 Qiu 的分离解析性给出。于是 $\rho$ 含有非零支撑位移。旋转该位移到时间轴，以其一半处的小正时间球为支撑取非负凸起，反射配对为正。故重构的二点分布不为零。方差单位和其他确定性正标量的同列转换保留，盒质量常数相应改为 $1/N$。

本端点证明的维数限制分别出现在异轴负相关、单轴 Wick 与全分量聚簇，而非傅里叶比较或重构。没有使用已撤回的 [Lees, arXiv:2205.12928v3](https://arxiv.org/abs/2205.12928v3) 所声称的一般 $O(N)$ Griffiths 不等式。
