# 正转移核的一次对数导数判据

沿用[短端](short.md)中的 $A,H,v_j,Z_q$，上确界只用在有限横截面。下文的核序都是逐点实数比较。设两层的一步插入为 $S$，$|S(x,y)|\le C_D A(x,y)$。这里给出一个只用**一次**时间导数的充分条件。它允许块长随 $L$ 增长，也允许其中一个方向上的任意大负值或正值。

取[短线段的有限阶版本](../ising-ii/prism/comb.md#有限阶的版本)中的常数
$$
 M=C\log^2(2L),\qquad
 p=\left\lceil20 M^2/\log L\right\rceil,\qquad b_L=L\log L/(20M).
$$
增大 $C$ 以保证该页 (1)。记横截面点数为 $V$。取整数 $2\le r\le L/(2p)$，定义
$$
 D_r(x,y)=\frac{(H A^r)(x,y)}{A^r(x,y)}
 =-\left.\partial_u \log A^{r+u}(x,y)\right|_{u=0}.
                                                               \tag{1}
$$
在最后一个导数中只需在给定点对的实邻域内定义对数。对 $r\ge 2$，分子有连续核，可在两端各留出半步，正中用有界算子 $H A^{r-1}$。半步作用于点质量所得连续向量的存在性由 $A$ 的连续正核分解得到。实整数幂 $A^r(x,y)$ 严格为正。

## 一侧足够

若有上述一个 $r=r_L$，以及 $0\le c_L\le e^{b_L}/100$，使
$$
 D_r(x,y)\le c_L\quad\hbox{对所有 }x,y,
 \qquad\text{或}\qquad
 D_r(x,y)\ge-c_L\quad\hbox{对所有 }x,y ,
                                                               \tag{2}
$$
则该柱方向上每个精确中心局部聚点平移不变。只需每个 $L$ 满足其中一个方向，符号可随 $L$ 改变。

更一般地，取与 $A$ 对易的非负核 $J\ge0$，要求 $J$ 作算子等于某个实谱函数 $A^r g(H)$，$g$ 可无界。在 $H$ 的有限谱值上假设
$$
 |g(E)|\le c_L e^{s E},\qquad 0\le s\le r.
$$
若
$$
 H A^r\le J\quad\text{或}\quad H A^r\ge-J ,
 \qquad 2s M+\log(1+c_L)\le b_L-\log 100 ,
                                                               \tag{3}
$$
则有同一结论。$J=c_L A^r$ 给 (2)，若在数值等号端略用较大的常数，直接使用下面的估计。也可用许多正整数步的加权和，允许向前移位任意多步。向后移位最多 $s$ 步时支付 $2s M$。例如 $s\le L/(C' \log^3(2L))$，取 $C'$ 充分大即可。

**证明。** 按 (3) 的两种符号分别置
$$
 B=2J-H A^r,\qquad B=2J+H A^r .
$$
则 $B$ 为非负核，且 $|H A^r|\le B$。这一操作保留了与原转移的精确对易性。$H$ 的任意 $l<p$ 次幂可在缓冲后作为 $l$ 个 $H A^r$ 的积。取正半整数 $a=k-1/2\le L/4$，置 $j=L-k,\ m=L+k-1$。在
$$
 f(a+z)=Z_{2L}^{-1}\langle A^{m+\bar z}b,S A^{j-z} b\rangle
$$
处求 $l$ 次导数，每一项在两边分别需要 $u,l-u$ 份 $H$。负半整数只需反向读出。两边各有长度至少 $3L/4-1$，可留出所有需要的整块。用 $C_D A$ 代替 $|S|$，每一份 $H A^r$ 用 $B$ 控制，于是**全部余核对易**。每项除去二项系数后的模至多
$$
 C_D\frac{\langle b,A^{2L-rl} B^l b\rangle}{Z_{2L}}
 \le C_D\frac{\langle b,A^{2L}
          (2c_L e^{s H}+H)^l b\rangle}{Z_{2L}}.
$$
用 $E\le e^E$，
$$
 \left|f^{(l)}(a)/l!\right|
 \le C_D\,\frac{2^l}{l!}(2c_L+1)^l
           \frac{Z_{2L-l(s+1)}}{Z_{2L}}
 \le C_D\,\frac{2^l}{l!}(2c_L+1)^l e^{Ml(s+1)} .
                                                               \tag{4}
$$
因 $M=o(b_L)$，要在 (2) 所写的 $c_L$ 边界上适用，须去掉最后多出的 $M$。这可通过对标量先用
$$
 E\le M e^{E/M}
$$
实现。式 (4) 改为
$$
 C_D\,\frac{2^l}{l!}(2c_L+M)^l e^{l(Ms+1)} .
$$
在 (2) 或 (3) 的范围内均至多 $C_D e^{l b_L}$。故满足前引有限阶条件，证明完毕。

## 可检测的点对

定义
$$
 \Lambda_r(x,y)=\frac{\sqrt{A^r(x,x)A^r(y,y)}}{A^r(x,y)}\ge1 .
$$
全部球面模型、所有 $r\ge4$ 上都有
$$
 |D_r(x,y)|\le C_\beta\frac Vr\,\Lambda_r(x,y).
                                                               \tag{5}
$$
确实，$t\mapsto\log A^t(x,x)$ 在 $t\ge1$ 为非增凸函数。单步满足 $e^{-C_\beta V}\le A(x,y)\le e^{C_\beta V}$。顶向量 $\Omega(x)=\int A(x,y)\Omega(y)dy$ 及其二阶归一给 $\Omega(x)\ge e^{-C'_\beta V}$，故 $\Omega(x)^2\le A^t(x,x)\le A(x,x)$。从 $1$ 到 $r$ 取割线得
$$
 (H A^r)(x,x)\le C_\beta(V/r) A^r(x,x).
$$
用 $H A^r$ 的算子正性即得 (5)。对偶数 $r$，$\Lambda_r^{-1}$ 是从 $x$ 和 $y$ 各出发 $r/2$ 步、在中点所得的两向量的归一化内积。

由 (2)，若某列精确中心有非平移不变的局部极限，则在该列所有充分大 $L$，每个 $4\le r\le L/(2p)$ 均分别存在两种符号的点对，使
$$
 \pm D_r(x_\pm,y_\pm)> e^{b_L}/100,\qquad
 \log\Lambda_r(x_\pm,y_\pm)\ge b_L-O_\beta(\log L).
$$
不能只靠两种端点分布的低重叠推出这种符号和对数导数。

## 正常化热矩与局限

取无端点的双倍周期板，切口两层的联合分布为
$$
 dP_r(x,y)=\frac{A^r(x,y)^2}{\operatorname{Tr} A^{2r}}\,dx\,dy .
$$
则
$$
 \mathbb E_{P_r}|D_r|^2
 =\frac{\operatorname{Tr} H^2 A^{2r}}{\operatorname{Tr} A^{2r}}
 \le C_\beta(1+V/r)^2 .
$$
等式是 Hilbert–Schmidt 范数。给能量以 $e^{-2rE}$ 的归一化权，超过 $t$ 的尾至多 $e^{-rt}\operatorname{Tr} A^r\le e^{C_\beta V-rt}$，分界积分即得上界。所以前述两组大偏差点对在这个周期参考律下的质量至多 $C_\beta(1+V/r)^2 e^{-2 b_L}$。自由柱的实际联合律只含一份 $A^r$ 并有两个不等的外端向量。不能把双倍板中的稀少性直接作为该自由柱中的逐点符号条件。

在横边全断开的情形，$A$ 是正单点转移的张量积，$D_r$ 是各单点同名读数的和。固定 $r\ge2$ 的每个单点读数在紧空间上有界，故 (2) 成立。对一般有相互作用的二维横层，(5) 允许的 $\Lambda_r$ 仍过大，尚未得到 (2) 或 (3)。
