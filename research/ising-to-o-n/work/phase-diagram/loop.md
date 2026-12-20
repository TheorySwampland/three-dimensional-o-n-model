# Q1　零场闭环的两种长度与空间分布

固定 $N\ge3$，取三维零场最近邻铁磁偶环面 $\Lambda_n$，体积 $V=n^3$。下文所有极限允许 $\beta_n\to\beta>0$。用[球面分类](../continuity/sphere.md)记沿第一轴的最大磁化纯态为 $\nu$，零磁化时取唯一平移不变态。写
$$
 m=m_*(\beta),\qquad
 a=\nu(X_0^2-Y_0^2),\qquad b=\nu(X_0X_{e_1}-Y_0Y_{e_1}),
$$
$X,Y$ 为自旋的第一、二分量。$b$ 与空间方向无关。下面把排除重入转为总边数倾斜下闭环长度的具体问题。无需选择有限图外场。

## 无色闭环

对每条边 $d$ 取 $k_d$ 个有标号副本，每点度数为偶数 $2n_x$，把该点半边两两配对。每条闭环 $L$ 长度 $\ell_L$ 按副本数计，经过 $x$ 的配对数为 $n_x(L)$。记
$$
 D_N(j)=\prod_{i=0}^{j-1}(N+2i),\qquad
 K=\sum_d k_d=\sum_L\ell_L=\sum_x n_x .
$$
取概率权正比于
$$
 \left(\prod_d\frac{\beta_n^{k_d}}{k_d!}\right)
 N^{\#\{L\}}\prod_x D_N(n_x)^{-1}.
$$
这是球面坐标幂展开，见[正配对](../os/vector/cluster.md)。定义第二种长度
$$
 t_L=\sum_x \frac{2n_x(L)}{N+2n_x}.
$$
记 $\mathbb E$ 为环律期望，则
$$
 \boxed{\quad
 \lim_{n\to\infty}\frac1{V^2}\mathbb E\sum_L
 \begin{pmatrix}\ell_L\\t_L\end{pmatrix}
 \begin{pmatrix}\ell_L&t_L\end{pmatrix}
 =\frac{2}{N+2}
 \begin{pmatrix}3\beta b\\a\end{pmatrix}
 \begin{pmatrix}3\beta b&a\end{pmatrix}.\quad}                      \tag{1}
$$
特别有
$$
 \boxed{\qquad (N+2)m^4\le (N+2)a\le 6\beta b\le6\beta m^2 .\qquad}    \tag{2}
$$
因此 $m>0$ 当且仅当左上元极限严格正。若 $m>0$，还有
$$
 V^{-2}\mathbb E\sum_L(\ell_L-3\beta b\,t_L/a)^2\longrightarrow0.    \tag{3}
$$
这要求每条宏观环的两个长度之比趋于同一常数。

## 局部与整盒的磁化方向

对立方体 $B\subset\Lambda_n$ 记 $\overline{s}_B$ 为平均自旋。只要边长趋于无穷，就有
$$
 \overline{s}_B-\overline{s}_{\Lambda_n}\to0\text{ 于 }L^2,\qquad
 \overline{s}_{\Lambda_n}\ \Rightarrow\ m e,\quad e\text{ 在单位球面均匀}. \tag{4}
$$
具体地，边长为 $R\le n$ 时第一项的均方至多 $C/R$。由[周期红外界](../continuity/endpoint.md)，在非零动量上每分量结构因子至多 $1/(\beta_n\lambda(p))$。在 $0<|p|\le1/R$ 用平均权 Fourier 变换模至多一，求和除以 $V$ 至多 $C/R$。其余用 $1/\lambda\le C R^2$ 和 Parseval 的 $1/|B|$。第二项先与固定大盒比较，令 $n\to\infty$ 用局部收敛，再令固定盒增大用遍历分解。

进一步，记
$$
 Q_B=\frac1{|B|}\sum_{x\in B}(X_x^2-Y_x^2),\qquad
 P_B=\frac1{|B|}\sum_{x\in B}\sum_{i=1}^3
 (X_xX_{x+e_i}-Y_xY_{x+e_i}).
$$
所有这样的增长盒，包括环面本身，联合极限为
$$
             (Q_B,P_B)\ \Rightarrow\ (a,3b)(e_1^2-e_2^2),            \tag{5}
$$
其中右边 $e_1,e_2$ 表示同一随机方向的分量。为证明这一点，对每个盒取自旋构形各平移像在盒内的经验概率，构形作周期延拓。任何联合子列极限中的经验概率几乎必然平移不变，并满足 $\beta$ 的 DLR 条件。后者可对任一固定窗口和可数稠密族局部函数，取函数减去窗口 Gibbs 更新后的差，在盒内取平移平均。两份差的支撑充分分离时由条件期望正交，故均方 $O(1/|B|)$。核的温度更换是一致小误差。由 (4)，这些经验概率的均值向量相同且长度达到 $m$，[最大面唯一性](../continuity/face.md)确定其为同一个纯态。最后用该态关于磁化轴的旋转对称性得 (5)。$m=0$ 时两系数都为零。由于读数有界，二阶矩一并收敛。

## 染色与单点后验

独立给每条闭环赋均匀颜色 $1,\ldots,N$，令 $\xi_L$ 为颜色一的指标减去颜色二的指标。条件于无色图，$\mathbb E\xi_L=0$，$\mathbb E\xi_L^2=2/N$。用 $n_x^i$ 表示颜色 $i$ 在 $x$ 的配对数。只保留各色边副本后再抽平方坐标，单点条件律为独立的
$$
 \operatorname{Dirichlet}(1/2+n_x^1,\ldots,1/2+n_x^N).
$$
确实，原球面平方坐标服从参数全为 $1/2$ 的 Dirichlet 律，展开并积分符号后各色度数为偶数，给出上述幂倾斜。对给定颜色边数求和同色配对，因子 $\prod_i(2n_x^i-1)!!/D_N(n_x)$ 正是所需偶矩。这里只有平方坐标的联合表示，无需构造带符号自旋与闭环的正耦合。

令
$$
 t_L(B)=\sum_{x\in B}\frac{2n_x(L)}{N+2n_x},\qquad
 \ell_L(B)=\#\{\text{环 }L\text{ 中正向起点在 }B\text{ 的边副本}\},
$$
其中正向起点按格边 $x,x+e_i$ 规定，与环的行进方向无关。于是 $Q_B$ 的后验均值为 $\sum_L\xi_L t_L(B)/|B|$，条件方差至多 $1/|B|$。

对 $\sum_L\xi_L\ell_L(B)$，将相应边的第一二色耦合分别换为 $\beta_n e^s,\beta_n e^{-s}$，所得配分比即其矩母函数。对两个盒 $B,D$ 使用独立参数，记 $Z_B=\sum_L\xi_L\ell_L(B)/|B|$，有
$$
 \mathbb E Z_B Z_D=\beta_n^2\langle P_B P_D\rangle+
 O\big(|B\cap D|/(|B||D|)\big).
$$
误差是同一边指数二阶导数中的接触项。另在原积分中插入 $Q_D$，只对边参数求一次导数即得
$$
 \mathbb E\left[Z_B\sum_L\xi_L t_L(D)/|D|\right]
   =\beta_n\langle P_B Q_D\rangle .
$$
利用 (5)、$\mathbb E(e_1^2-e_2^2)^2=4/[N(N+2)]$，再除以 $2/N$ 得 (1)。同一证明还给出空间分布结论，对任意增长盒，
$$
 \mathbb E\sum_L\left[
 \left(\frac{\ell_L(B)}{|B|}-\frac{\ell_L}V\right)^2+
 \left(\frac{t_L(B)}{|B|}-\frac{t_L}V\right)^2\right]\to0 .           \tag{6}
$$
因为展开平方后的交叉项和两个平方项有同一极限。这里是任意预先选定的盒序列，不是对看过环样本后选取的盒求上确界。

## 两个读数的大小

[单点球谐正性](../embedding/charge-axis.md)给出 $a\ge m^4$。有 $t_L\le 2\ell_L/(N+2)$，因为有访问时 $n_x\ge1$。在此式两侧乘 $t_L$ 再用 (1)，$a>0$ 时得到 $(N+2)a\le6\beta b$。另一方面，齐向态由正场逼近，[纵横支配](../ising-ii/lorentz.md)给出 $b=m^2+H(e_1)-K(e_1)\le m^2$，此处 $H,K$ 取齐向态。于是有 (2)，且 (3) 由 (1) 的秩一形式立即得出。

## 宏观环总长度的上界及最长环的下界

把 $\ell_L/V$ 降序排列，不足部分补零，取任一逐坐标依分布子列极限 $(p_i)_{i\ge1}$。令 $d=3\beta b$。则
$$
 \boxed{\quad \sum_i p_i\le d\ \text{几乎必然},\qquad
 \mathbb E\sum_i p_i^2=\frac{2d^2}{N+2},\qquad
 \frac{2d}{N+2}\le\mathbb E p_1\le d .\quad}                         \tag{7}
$$
上界只计在体积尺度上保留的质量，$K/V$ 的极限一般更大。

首先 $K/V$ 有一致指数矩，因为 $\mathbb E e^{t K/V}$ 是将 $\beta_n$ 换成 $\beta_n e^{t/V}$ 的配分比，$t>0$ 固定时该比至多 $\exp(3V\beta_n(e^{t/V}-1))$。因此有子列紧性，而且从第 $k+1$ 项开始的平方和至多 $(K/V)^2/(k+1)$。这给出 (7) 的第二式，也说明独立着色的 $Z_{\Lambda_n}$ 的极限律等于 $\sum_i p_i \xi_i$，其中颜色独立于 $(p_i)$。确实着色尾和均方至多为上述平方尾界的期望乘 $2/N$。

另一方面，取边参数 $s=t/V$，自旋积分的指数增量为 $t\beta_n P_{\Lambda_n}+O_t(1/V)$，故由 (5) 得
$$
 \sum_i p_i\xi_i\ \overset{\rm law}=\ d(e_1^2-e_2^2).
$$
右侧不超过 $d$。若 $\sum_i p_i>d$ 有正概率，则某个固定 $k$ 使前 $k$ 项和超过 $d$ 有正概率。让它们的颜色全为一，余下和由条件对称性至少有一半概率非负，即矛盾。最后用 $\sum p_i^2\le p_1\sum p_i$ 得最后一式。特别当 $d>0$，任何此类极限都满足
$$
 \Pr(p_1\ge d/(N+2))\ge 1/(N+1).
$$
此处不需要假设具体的随机分拆律或所有非宏观环长度有界。

## 剩余的温度比较

在同一有限环面上记 $A=V^{-2}\sum_L\ell_L^2$。对 $s=\log(\beta_2/\beta_1)>0$，有精确等式
$$
 \frac{\mathbb E_{\beta_2}A}{\mathbb E_{\beta_1}A}
  =\frac{\mathbb E_{\beta_1}[A e^{sK}]}
         {\mathbb E_{\beta_1}A\,\mathbb E_{\beta_1}e^{sK}}
  =\exp\left(\int_{\beta_1}^{\beta_2}
      [\mathbb E_\gamma^{A}K-\mathbb E_\gamma K]\frac{d\gamma}{\gamma}\right),
$$
$\mathbb E^A$ 以 $A$ 作密度再归一化。由 (1)–(2)，若热端有序，则 Q1 对这对温度等价于指数内的积分沿充分大偶环面有统一下界。重入要求该积分趋于负无穷。在 $A$ 倾斜下，给定无色图可理解为有放回均匀标记两条副本并要求同环，图本身还须先以 $K^2$ 倾斜。

仅用总边数的大数定律不足以给此下界。在有序点 $K/V\to3\beta u$ 于 $L^1$，其中 $u$ 是最近邻点积均值。确实对 $K$ 的矩母函数用上面的变温等式及[零场压强可微](../continuity/sphere.md)，在极限均值两侧以充分小的正负参数作 Chernoff 界，再用一致矩界。$A\le(K/V)^2$ 且有正极限均值，故倾斜后极限相同。这个抵消只控制体积阶。仍缺对标记同环后的总边数差的单侧积分控制。
