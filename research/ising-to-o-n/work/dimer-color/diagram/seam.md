# 单向标记去掉整条切缝的对数损失

本页在[内区真空比较](../../large-charge/integrate.md)的三维自由侧壁柱上，把整条直缝的对数减弱窗口提升到 $1/R$，无需假设二维平方泡图或二维二次谐波可和。方法是将缝分格，每格的跨副本标记只许同一个方向。高阶矩中，若有一格承载过多贯穿迹访问，就在该格重新分割。这样只需支付与矩阶数同阶的闭圈代价。

以下给出推导，尚待复核。

## 柱体结论

沿用[大电荷问题](../../large-charge/proof.md)及[内区真空比较](../../large-charge/integrate.md)的记号。横截面 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，$R\ge1$，轴向为时间，侧壁自由。背景边耦合在时间上平移不变，严格正且不超过 $\beta_\chi$。记 $T=\mathcal T_R(\beta_\chi)$ 为未减弱模型两端相对角曲率，$E_p=\log(\lambda_0/\lambda_p)$ 为当前背景下的第 $p$ 荷相对能量。选一条横向直缝，把每层跨过该缝的横向边同时乘 $e^{-t}$，$t\ge0$。同一结论允许只取缝上一部分边。对任何正整数 $p$ 有
$$
 \boxed{\quad p+T+R E_p(t)
 \le e^{C R t}\,[p+T+R E_p(0)] .\quad}                                  \tag{1}
$$
$C$ 与 $p,R,T$ 及减弱背景一致。特别地，若 $P\ge1$，$T\le C_0P$ 且 $R E_P(0)\le C_0P$，则对于任意固定 $A<\infty$，
$$
 \sup_{0\le t\le A/R}\max_{1\le p\le P}\frac{R E_p(t)}p
 \le C(A,C_0).                                                         \tag{2}
$$
这里先在 $p=P$ 使用 (1)，再用[整数荷凸性](../../lee/spectrum.md)即可。由 $-\log(1-u)\le2u$ 对 $0\le u\le1/2$ 成立，整缝的相对减弱幅度也可取固定常数乘 $1/R$。此结论不覆盖完全切断。

## 正场下的非中心 Wick 上界

先给独立的有限图引理。取任意有限铁磁 XY 图和同向非负实外场 $h_i X_i$，记 $m_i=\mathbb E_h z_i$，$G_{ij}=\mathbb E_0 z_i\bar z_j$。令 $W$ 为圆对称中心复高斯向量，$\mathbb E W_i\bar W_j=G_{ij}$。对两列带标签的格点 $A,B$，允许重复，允许两列长度不同，有
$$
 \boxed{\displaystyle
 0\le\mathbb E_h z_A\bar z_B
 \le\mathbb E\prod_{i\in A}(m_i+W_i)\prod_{j\in B}(m_j+\bar W_j).}      \tag{3}
$$
$z_A$ 表示相应乘积。证明只需对任一正腿 $i$ 得到
$$
 \mathbb E_h z_i z_A\bar z_B
 \le m_i\mathbb E_h z_A\bar z_B
 +\sum_{b\in B}G_{ib}\mathbb E_h z_A\bar z_{B\setminus b},              \tag{4}
$$
以及共轭式。每个 $b$ 按标签求和，$B\setminus b$ 只去一个标签。右边高斯矩满足相应等式，故由归纳即得 (3)。

对 $p\in[0,1]^V$，耦合与场改为 $p_i p_j J_{ij}$、$p_i h_i$。用 $Z_p(h)$、$\mathbb E_{p,h}$ 表示此模型。记
$$
 F_p(A;B)=\mathbb E_{p,h}\left[\prod_{i\in A}p_i z_i\prod_{j\in B}p_j\bar z_j\right].
$$
则 $0\le F_p(A;B)\le F_{\mathbf1}(A;B)$。事实上把场换成各点与一个新点的边，使单项式在新点加上相反总荷，再用[整数荷 Ginibre 单调性](../../infrared/scale.md)。令 $p'$ 只把 $p_i$ 乘 $\sqrt u$，$0\le u\le1$，则
$$
 R_h=Z_{p'}(h)/Z_p(h)\le R_0\le1.
$$
这是因为把场从零放大至 $h$ 时，分子对数导数为 $\sum_j h_j p'_j\mathbb E_{p',sh}X_j$，不超过分母对数导数。

在点 $i$ 对余下被积函数 $L$ 用圆盘分部积分
$$
 \int z L(z,\bar z)\,d\sigma(z)
 =\int_0^1\int (\partial_{\bar z}L)(\sqrt u z,\sqrt u\bar z)\,d\sigma(z)\,du .
$$
这里 $\sigma$ 为单位圆 Haar 概率，等式也可对单项式直接核对。由此对 $U(p,i)=F_p(i+A;B)$ 有
$$
 U(p,i)=\frac{p_i^2}2\int_0^1 R_h\left[
 \sum_j J_{ij}U(p',j)+h_i F_{p'}(A;B)
       +2\sum_{b\in B:b=i} F_{p'}(A;B\setminus b)\right]du.               \tag{5}
$$
这与[横向核的逐步削弱](../../lee/transverse.md)使用同一圆盘积分。

将第一项记为 $(\mathcal L_h U)(p,i)$。取
$$
 V(p,i)=p_i\mathbb E_{p,h}z_i\,F_{\mathbf1}(A;B)
       +\sum_{b\in B}p_i p_b\mathbb E_{p,0}z_i\bar z_b\,
                              F_{\mathbf1}(A;B\setminus b).
$$
第一项所用的一点函数满足 (5) 中 $A=B=\varnothing$ 的式子。第二项所用的二点函数满足零场、单个负腿的式子。由 $R_h\le R_0$、$F_{p'}\le F_{\mathbf1}$ 和正性，$U-V\le\mathcal L_h(U-V)$。有界函数上的余项迭代趋零，具体说长 $n$ 的每条路径在顶点 $x$ 的 $k_x$ 次出发，乘积中每次带当前 $p_x^2$，将各步 $u$ 积分后至多给 $1/k_x!$。先以 $R_h\le1$ 去掉配分比，再对路径求和，即有
$$
 \|\mathcal L_h^n\|_\infty
 \le (\max_i\sum_j J_{ij}/2)^n\,|V_{\rm graph}|^n/n! .
$$
此处图固定有限。故 $U\le V$，在 $p=\mathbf1$ 处即 (4)。

## 固定端的复数插入

回到柱体。记 $L=2R+2$，$N=2L+R$。取 $[-L,R+L]\times B_R$ 上两端层内边各计半的自由柱律 $\nu$，内区 $I=[0,R]\times B_R$，用 $\nu^0$ 表示给定两端全部角为零的律。以下使用[内区比较 (3)](../../large-charge/integrate.md)，对非负且 Fourier 系数非负、绝对可和的内区观测 $P$，
$$
 \mathbb E_{\nu^0}P\le e^{C T}\mathbb E_\nu P.                           \tag{6}
$$
另有对复值内区观测 $F$ 的比较。只要其在两份副本上的 Fourier 系数均非负且绝对可和，就有
$$
 |\langle F\rangle_{p,0}|\le
       e^{N E_p}\mathbb E_{\nu^0\otimes\nu^0} F .                        \tag{7}
$$
这里左边是两端均用 $\psi_p\otimes\psi_0$ 夹住并按 $(\lambda_p\lambda_0)^N$ 归一化的矩阵元。事实上先固定两端，逐单项式用[任意角度与全对齐比较](../../ising-ii/annulus/twist.md)的 (3)，条件期望的模至多为全零端的条件期望。余下积分对端向量取模，核仍为 $K^N\otimes K^N$，单位端向量给出上界 $\lambda_0^{2N}$。即得 (7)。不能直接把复值 $F$ 用于 (6)。

以时间和沿缝方向的整数坐标给内区的缝边编号。取任一边长 $r\ge1$ 的整数正方形与这些缝边的交集 $D$，边长指每坐标含 $r$ 个整数。记其端点集为 $S$。设 $m_x=\mathbb E_{\nu^0} z_x$，$x\in S$。在固定端律中去掉固定层，保留其产生的非负外场，去掉外场后的自由二点矩阵限制到 $S$ 记为 $G$。该矩阵与 $\nu$ 本身的相应二点矩阵均逐项不超过全格临界点积，由[红外界](../../infrared/scale.md)
$$
 0\le G_{xy}\le\frac{C}{1+|x-y|_\infty},\qquad \|G\|_{\rm op}\le Cr.
$$
最后一步用缝的两侧只有两个相邻平面。将 (6) 用于 $P=\exp(s\sum_{x\in S}m_x X_x)$，$s\ge0$。Jensen 与[自由复 Wick 界](../../loop/overlap.md)给
$$
 s\|m\|_2^2\le CT+C s^2 r\|m\|_2^2,\qquad
 \boxed{\|m\|_2^2\le C T r},                                         \tag{8}
$$
其中取 $s=c/r$，$c>0$ 充分小。窗口远小于 $R$ 时也保留这里的 $r$。

## 分格与闭圈估计

给 $D$ 中每条边 $e=\{x,y\}$ 定义
$$
 F_e^+= (J_e/2)(z_x\bar z'_y+z_y\bar z'_x),\qquad F_e^-=\overline{F_e^+}.
$$
选正整数 $m_0\ge2$。若 $r>m_0$，以每边 $m_0$ 个、长度差至多一的相邻区间分割正方形。每个小格指定一个符号 $\epsilon_C\in\{+,-\}$，格中只许对应的 $F_e^{\epsilon_C}$。若 $r\le m_0$，每边两种插入都允许。用 $F(a)$ 表示所有允许项的和乘 $a$ 后取指数。则有一致于分格符号的估计
$$
 \boxed{\displaystyle
 0\le\langle F(a)\rangle_{p,0}
 \le \exp\{C[ R E_p+T+1+\log m_0]\},\qquad 0\le a\le c/r .}             \tag{9}
$$
非负性由 Fourier 展开或下面的有限流解释。

由 (7) 只须估计全零端。在每个单项式上对两份副本分别用 (3)，将自旋替换成独立的均值 $m$、协方差 $G$ 的圆复高斯平移。把两份合为列向量 $v$，均值 $u=(m,m)$，协方差 $\Sigma=\operatorname{diag}(G,G)$。指数写成 $a v^* M v$，
$$
 M=\begin{pmatrix}0&B\\A&0\end{pmatrix},
$$
其中 $A$ 在允许正号的边上取双向矩阵元 $J_e/2$，$B$ 同理取负号。设 $P_+,P_-$ 为相应边端点的坐标投影。因直缝边在每层互不共点，分格时两个投影不交；双向情形两者都取恒等。$A=P_+ A P_+$、$B=P_- B P_-$，两矩阵范数一致有界。

当 $a\le c/r$，有 $a\|\Sigma\|\|M\|\le1/2$。逐项比较和高斯积分给出上界
$$
 \det(I-a\Sigma M)^{-1}
 \exp\big(a u^*M(I-a\Sigma M)^{-1}u\big).                             \tag{10}
$$
对于非 Hermitian 的 $M$，这个式子可由 Hermitian 时配方后的解析延拓得到。具体说，在 $a\|\Sigma\|\|M\|<1$ 的矩阵球内由高斯绝对可积得到全纯性，Hermitian 矩阵构成一个实形式，故按各实坐标逐个解析延拓即可。取 $c$ 再小一点，展开时取每个标记项的绝对值也受 $\exp(C a\|v\|^2)$ 控制，因为边端点不重合。故上述逐项积分合法。由 (8)，(10) 的指数项对数至多 $CT$。

行列式项的对数为
$$
 \sum_{k\ge1}\frac{a^{2k}}{k}\operatorname{tr}[(G A G B)^k]
 \le C a^2\|P_+ G P_-\|_{\rm HS}^2 .
$$
每个闭乘积中相邻的 $A,B$ 之间只有两个方向的跨投影矩阵。对其中两个用 Hilbert–Schmidt 范数，余下用算子范数及几何级数。不需要假设 $G A G B$ 半正定。

最后
$$
 \|P_+ G P_-\|_{\rm HS}^2\le C r^2(1+\log m_0).                       \tag{11}
$$
双向情形直接按距离壳求和，因 $r\le m_0$ 而成立。分格情形只计不同格的有序点对。对于时间及沿缝坐标距离至多 $2s$ 的异格点对，第一点必在某条内部分割线的 $2s$ 邻域内，故第一点选择至多 $C\min(r^2,m_0 r s)$，第二点至多 $C s^2$。用 $1\le s\le2r$ 的二进壳，每壳的平方和至多 $C\min(r^2,m_0 r s)$。在 $s\le r/m_0$ 求几何和，余下只有 $O(1+\log m_0)$ 壳。由此得到 (11)，结合 (7)–(10) 完成 (9)。

## 开迹上的互异格标记

沿用[多荷穿越轨道](../../large-charge/trajectory.md)的有限延长柱。两端在 $(-n,o),(n,o)$ 各放 $p$ 个红色外腿，蓝色无源，$n$ 足够大。给合并的边副本编号，原方向记为 $A_0$，将蓝色反向后记为 $D_0$，在 $D_0$ 上逐点均匀配对入出半边。得到 $p$ 条贯穿开迹和一些闭迹。$L_D$ 计所有开迹访问 $D$ 的边副本数，按不同副本重复计。记此有限流期望为 $\mathbb E_n$。对固定几何、荷数、分格及参数，在有限双流中插入 $F(a)$ 的配分比记为 $\mathcal R_n(a)$。其极限恰为 (9) 左侧，因端态延长的首特征投影给出 $\psi_p\otimes\psi_0$，且固定内区上的插入有界。

若对每条开迹各选偶数个边副本，从前到后每两个为一组，在二者中点之间反转全部 $D_0$ 半边，保留 $A_0$ 和无向配对。于是恰好标记边变成跨副本边。它们在 $D_0$ 的两端号都相同，根据这个号需要 $F_e^+$ 或 $F_e^-$ 中的一项。指定 $A_0$ 后具体项唯一。只保留需要的项被允许的那些标记，仍是保权单射，每个标记多出因子 $a$。事实上跨副本边可见，无向配对使原开迹从过去指向未来的方向可恢复，闭迹不变。新旧编号分母和每点配对分母相同。这是[双向标记式 (7)](../../large-charge/trajectory.md)的受限版本。

取偶整数 $q\ge\max(8,p)$，置
$$
 m_0=2^{4q},\qquad \delta=2^{-p-1}q^{-2}.
$$
若 $r>m_0$，称一次样本分散，当每个小格 $C$ 有 $L_C\le\delta L_D$。$L_D>0$ 时，从 $L_D$ 个可标记副本独立有放回地均匀抽 $q$ 次。若每条开迹可选数占比分别为 $p_1,\ldots,p_p$，则每条开迹都抽到偶数次的概率为
$$
 2^{-p}\sum_{\varepsilon\in\{-1,1\}^p}
                 \left(\sum_{j=1}^p \varepsilon_j p_j\right)^q\ge 2^{-p}.
$$
这里外幂为偶数。分散样本上有两次抽到同格的概率至多 $\binom q2\delta\le2^{-p-1}$。所以至少有 $2^{-p-1} L_D^q/q!$ 个无序的合法标记子集，每个小格至多一个标记。独立公平选择各格的允许符号，每个这样的子集所需的符号全部满足的概率恰为 $2^{-q}$。符号只在求平均时使用。于是
$$
 \mathbb E_{\rm sign}\mathcal R_n(a)
 \ge \frac{2^{-p-1-q}a^q}{q!}\,
         \mathbb E_n[L_D^q\,1_{\rm 分散}].                            \tag{12}
$$
若 $L_D=0$，此下界的对应贡献为零。

## 递归控制集中样本

现令 $q\ge\max(8,p+T+R E_p)$ 为任一偶数，记
$M_q(D)=\limsup_{n\to\infty}\mathbb E_n L_D^q$。下证
$$
 \boxed{M_q(D)\le(C q r)^q.}                                          \tag{13}
$$
当 $r\le m_0$，用双向插入及任意合法偶次标记，得到
$$
 2^{-p}\mathbb E_n(1+a)^{L_D}\le \mathcal R_n(a)\qquad(0<a\le1).
$$
取 $a=c/r$ 并用 (9) 及 $\log(1+a)\ge a/2$，给出 $M_q(D)\le(C_1 q r)^q$。当 $r>m_0$，(9) 和 (12) 在同一 $a$ 给出分散部分的相同上界，因为 $\log m_0=O(q)$ 且 $q!\le q^q$。集中样本上 $L_D^q\le\delta^{-q}\sum_C L_C^q$，故
$$
 M_q(D)\le (C_1 q r)^q+\delta^{-q}\sum_C M_q(C).
$$
每个小格可放进边长至多 $2r/m_0$ 的整数正方形。若补方形增添缝边，只会增大被估计的访问数。按 $r$ 归纳时，子项相对于 $(C q r)^q$ 的系数至多
$$
 m_0^2(2/(m_0\delta))^q
 =2^{8q+q(p+2+2\log_2 q-4q)}\le1/2.
$$
末步用 $p\le q$ 和 $q\ge8$。取 $C\ge2 C_1$ 即证 (13)。整个过程固定 $R,p,q$ 后作有限分割再送延长长度趋于无穷，未假设开迹在时间上混合。

因此[平稳双流](../../large-charge/trajectory.md)中还得到局部指数矩
$$
 \log\mathbb E_{p,0}\exp(c L_D/r)\le C(p+T+R E_p).                     \tag{14}
$$
确实，有限柱到平稳流的开迹判别可先在窗口两端找到再生割，固定割搜索范围后取局部极限，再令范围趋于无穷。因而由截断传递 (13) 到平稳流。令 $q_0$ 为最小合格偶数，任一正整数 $k$ 可在 (13) 中用最小的、至少为 $\max(k,q_0)$ 的偶数，得 $\|L_D/r\|_k\le C\max(k,q_0)$。展开指数，$k\le q_0$ 部分至多 $e^{Cc q_0}$，其余用 $k!\ge(k/e)^k$ 和充分小的 $c$ 求几何和。此处 $\mathbb E_{p,0}$ 指平稳流的概率期望，不同于 (7) 的角变量矩阵元。

## 能量的微分

取覆盖内区整缝的正方形，$r=8R+1$ 即可。由[多荷穿越轨道的能量响应](../../large-charge/trajectory.md)，在任何已减弱的背景上都有
$$
 0\le R\partial_t E_p(t)\le\limsup_{n\to\infty}\mathbb E_n L_D .
$$
具体地，给定重数时 $A_0,D_0$ 是独立同律的均匀定向，标号副本红蓝计数差的条件期望是定向均值的平方，由圈反转不超过该副本在贯穿开迹中的条件概率。取总和及长柱极限，内区对每种缝边至少有 $R$ 个时间步，得到上式。用最小的合格偶数 $q$ 及 (13) 即得
$$
 0\le R\partial_t E_p(t)\le C R[p+T+R E_p(t)].
$$
沿减弱路径积分给出 (1)，完成证明。

本方法控制的是贯穿开迹上的访问与相对能量。它未证明单层真空能量协方差在二维平面可和，也未证明单点二荷关联相对于一荷关联平方有严格的幂次改进。
