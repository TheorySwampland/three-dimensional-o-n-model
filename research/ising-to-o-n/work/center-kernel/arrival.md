# 严格正核与正定性允许中心的首次到达

## 问题和反例

取随 $L$ 变化的有限状态空间、概率参考测度及实对称转移核 $T$。设 $b>0$，$u_j=T^j b$，$Z_n=\langle b,T^n b\rangle$，$\lambda=\|T\|$，$\Omega$ 为单位正首向量。沿用[自由柱](../ising-ii/center.md)的端部量
$$
                q_n=\log\frac{Z_n}{\lambda^n\langle b,\Omega\rangle^2}.
$$
距离 $2L$ 的柱按 $b(x_0)T(x_0,x_1)\cdots T(x_{2L-1},x_{2L})b(x_{2L})$ 乘积参考律归一。令 $p_-,p_+$ 分别为 $(x_{L-1},x_L)$ 和 $(x_L,x_{L+1})$ 的律。由反向对称，两者互为交换。

**命题。** 存在一列严格正核、正定算子，首特征值单纯，且有下列性质。

* $q_L=O(L\log L)$，甚至有统一的 $q_n\le C L^2\log^2(2n)/n$ 对一切整数 $n\ge2$ 成立。
* 对每个实或复测试 $|D(x,y)|\le1$，逐点插入 $T_D(x,y)=D(x,y)T(x,y)$ 满足
  $$
              \big\|T^{-1/2} T_D T^{-1/2}\big\|\le C .              \tag{1}
  $$
  常数不依赖 $L$ 和测试。$T$ 还可写成若干非负向量的秩一核之和。
* 参考律可取均匀，$T(x,y)=U(x)C(x,y)U(y)$，$b=U$，$C(x,x)=1$，$C$ 严格逐点正。存在只读一层的一个二值标志 $a$，使得
  $$
             \liminf_L \big(\mathbb E a(x_L)-\mathbb E a(x_{L-1})\big)>0 .
                                                                         \tag{2}
  $$
  因而 $p_-,p_+$ 的总变差不趋于零，即使只比较 $D(x,y)=(a(x)-a(y))/2$。

与[仅用谱范数的例子](../ising-ii/prism/toy.md)相比，这里保留了真实路径律、逐点核支配、来自同一端权的全部长度，以及每个中间位置的概率约束。该例**没有**实现单位球面模型的乘积层间核或层内最近邻权。标志 $a$ 是状态的一个二值读数，尚未要求它来自物理乘积层上的固定小窗。以下为研究推导。

## 一　一个线段上的传递

先用计数内积，在状态 $0,1,\ldots,L$ 上构造三对角矩阵 $J$。取充分大的固定正整数 $p$，令
$$
 \epsilon_i=i^{-p}\quad(1\le i\le L),\qquad
 d_0=6,\qquad d_i=3\epsilon_i\quad(i\ge1).
$$
对角为 $d_i$，相邻 $i-1,i$ 的两个方向均为 $\epsilon_i$。写 $D_0=\operatorname{diag}(d_i)$。每行非对角元之和至多为该行对角元的 $2/3$，故
$$
             \tfrac13D_0\preceq J\preceq\tfrac53D_0,\qquad
                        6\le\lambda_1(J)\le7,\quad\lambda_2(J)\le5 .
$$
最后一项用删去状态零的主子矩阵各行和至多五。先取端向量 $e_L$。恰好 $L$ 步到零只有一条路，因此
$$
          (J^L e_L)_0=b_L^*:=\prod_{i=1}^L\epsilon_i=(L!)^{-p},
                     \qquad (J^{L-1}e_L)_0=0 .                     \tag{3}
$$
关键是存在与 $L$ 无关的 $C_p$ 使
$$
                            \|J^L e_L\|^2\le C_p (b_L^*)^2 .        \tag{4}
$$

## 二　多走的步数

固定终点 $1\le k\le L$。设从 $L$ 出发共走 $L$ 步，终点为 $k$。每次向右使坐标增加一，向左使之减少一，另允许停留。记从 $i$ 向右的次数为 $R_i$，停留次数为 $S_i$。则
$$
              \sum_i (2R_i+S_i)=k .
$$
路径从未进入 $m=\lceil k/2\rceil$ 的左侧，因为先到 $j<k$ 再到 $k$ 至少需要 $L+k-2j$ 步。向左穿过 $i-1,i$ 的次数为 $\mathbf1_{\{i>k\}}+R_{i-1}$，所以该路权重恰为
$$
       \left(\prod_{i=k+1}^L\epsilon_i\right)
                  \prod_{i=m}^L d_i^{S_i}\prod_{i=m}^{L-1}
                                   \epsilon_{i+1}^{2R_i}.            \tag{5}
$$

给出各 $R_i,S_i$ 后，按每个位置的出发次序列出向左、向右、停留三类。所有列表和起点至多确定一条路径。对 $R_i+S_i=0$ 的位置列表唯一。其余位置的总出发数不超过
$$
          \sum_i(R_i+S_i)+\sum_i R_i+\#\{i:R_i+S_i>0\}\le 2k .
$$
故这些数据对应的路径数至多 $9^k$。对 (5) 求和，可放松为下列幂级数的 $z^k$ 系数乘 $9^k\prod_{i=k+1}^L\epsilon_i$，
$$
       \prod_{i=m}^L(1-zd_i)^{-1}
                \prod_{i=m}^{L-1}(1-z^2\epsilon_{i+1}^2)^{-1}.
$$
代入 $z=m^p/6$。所有被减项均在 $[0,1/2]$，$p\ge2$ 时由 $\sum_{i\ge m}(m/i)^2\le 1+m$，该乘积至多 $e^{Ck}$，常数与 $p$ 无关。非负系数给出
$$
 \frac{(J^L e_L)_k}{b_L^*}
           \le C_0^k\left(\frac{k!}{m^k}\right)^p
           \le C_p k^{p/2}\big[C_0(2/e)^p\big]^k .                 \tag{6}
$$
最后一步用 Stirling 上界，$C_0$ 为绝对常数。固定 $p$ 使方括号小于 $1/2$。对 $k$ 的平方和有限，证明 (4)。

由 (3)、(4)，中心到零的概率至少为 $1/C_p$，其左邻层到零的概率为零。这里所有行的静止权都不小于任何一条出边权。首次到达仍可集中在指定的中心时刻，因为沿着成功到达的方向，局部的权重尺度不断上升。

## 三　正端权与严格正核

下面同时实现 $b=U$ 和常对角的 $C$。令
$$
             m_L=(L+1)^{(4p+20)L},\qquad n_L=m_L+L.
$$
把状态 $L$ 换成 $m_L$ 个副本，各有对角权 $d_L$，各自与 $L-1$ 的连接为 $\epsilon_L/\sqrt{m_L}$，副本之间无连接。其它不变，得矩阵 $J'$。在副本上常值的子空间中，以归一分组向量为基，矩阵恰为 $J$。正交补上为 $d_L I$。特别用 $D_0'$ 表示复制后的对角阵，仍有
$$
             \tfrac13D_0'\preceq J'\preceq\tfrac53D_0'.
$$
$J'$ 是非负向量秩一矩阵之和。原 $J$ 可在每条边取 $\epsilon_i(e_{i-1}+e_i)(e_{i-1}+e_i)^{\mathsf T}$ 后加非负对角阵。复制时将最后一条边改成
$$
             \epsilon_L\sum_{a=1}^{m_L}
           (e_{L-1}/\sqrt{m_L}+e_{L,a})(e_{L-1}/\sqrt{m_L}+e_{L,a})^{\mathsf T},
$$
剩余对角阵仍非负。

取 $\delta=n_L^{-3}$，$A=J'+\delta\mathbf1\mathbf1^{\mathsf T}$，首特征值仍在 $[6,8]$，其余特征值至多 $5+n_L^{-2}$。矩阵严格逐点正。由于 $n_L^{-2}=o(L^{-p})$，有
$$
              \tfrac13D_0'\preceq A\preceq 2D_0' .
$$
于是对任意逐点测试 $|D|\le1$，
$$
   |\langle f,A_D g\rangle|
        \le\langle |f|, A |g|\rangle
        \le 2\|f\|_{D_0'}\|g\|_{D_0'}
        \le6\|f\|_A\|g\|_A ,
$$
$\|f\|_A^2=\langle f,A f\rangle$，从而得到 (1)。

以计数内积取端向量 $\widetilde b_i=\sqrt{A_{ii}}$。改成均匀概率参考时取 $U_i=\sqrt{n_L A_{ii}}$，$C(i,j)=A_{ij}/\sqrt{A_{ii}A_{jj}}$，便有 $b=U$，$T=U C U$ 对应计数内积的矩阵 $A$ 和端向量 $\widetilde b$。将端向量另除以 $\sqrt{m_L(d_L+\delta)}$ 不改变任何概率或 $q_n$。所得向量 $b'$ 与最后一组的归一常向量 $v_L$ 满足
$$
           \|b'-v_L\|\le C L^{(p+1)/2}m_L^{-1/2}.
$$
对 $j=L,L-1$，
$$
 \|A^j b'-(J')^j v_L\|
 \le 8^j\|b'-v_L\|+j8^{j-1}n_L^{-2}=o(b_L^*) .
$$
由 (3)、(4)，以 $a=\mathbf1_{\{0\}}$，中心概率仍有严格正下极限。邻层到零的概率也趋零，须注意此处另一端还有 $L+1$ 步。其值为
$$
 \frac{(A^{L-1}b')_0(A^{L+1}b')_0}{\|A^L b'\|^2}
 \le 8\,\frac{(A^{L-1}b')_0}{\|A^L b'\|}\longrightarrow0 .
$$
这证明 (2)。

## 四　端部量与桥的熵损失

首向量 $\Omega$ 取单位正向量。首坐标 $\Omega_0$ 有统一正下界，因在删去状态零的主子矩阵上范数至多 $5+n_L^{-2}$，连接向量的范数至多 $1+n_L^{-2}$，可对特征方程在其余坐标求逆。故
$$
       \lambda^L\langle b',\Omega\rangle
             =\langle A^L b',\Omega\rangle\ge c b_L^* .
$$
由 $\|b'\|\le2$ 和谱隙，存在固定 $\rho<1$ 使
$$
 0\le q_n\le \log\left(1+\rho^n e^{C_p L\log(2L)}\right).
$$
这给出 $q_L=O(L\log L)$。若 $n\le C_1 L\log(2L)$，用 $n/\log^2(2n)$ 在充分大的 $n$ 处递增，得到 $q_n n/\log^2(2n)\le C L^2$；若 $n$ 更大，取 $C_1$ 足够大使上界指数下降即可。此例甚至有 $q_{2L}=O(1)$，由 (4) 和上面首投影下界可知。

按[中心缺额](../ising-ii/prism/bridge.md#中心缺额)，相邻两层的交换 Hellinger 缺额不超过一步似然的条件熵损失。由 (2) 和总变差与 Hellinger 距离的比较，这两种量均有严格正下极限。于是单靠后向鞅结构、正算子和端部总量约束不能排除中心处的一次熵损失。反例中的 $C$ 仍缺少真实球面乘积核的若干性质，此处没有否定原自旋模型的中心平移结论。
