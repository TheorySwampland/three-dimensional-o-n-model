# 真实外场占用的方向与剩余半径

取有限格点域 $D\subset\mathbb Z^3$，内部最近邻耦合 $\beta=Nb$，$0\le b\le G_0-\delta,\ \delta>0$，允许实场 $h_i$，$|h_i|\le C_0N$。设所有场落在同一 $k$ 维空间 $E$，$k\le N/2$，记投影为 $P$，$d=N-k$。$N$ 取充分大。常数仅依赖 $C_0$。域可以不规则，距外场不要求有缓冲层。

**定理。** 同时控制每点的剩余半径，有
$$
 \boxed{\quad
    \Pr\left\{1-|P s_i|^2 >
         \frac dN+C\left(\frac1{N\delta}
                +\frac{k}{N^2\delta^2}\right)+t\right\}
                  \le e^{-cNt^2}\qquad(0<t\le1).
       \quad}                                                       \tag{1}
$$
直接使用剩余半径至多一，在[整块比较](many-mix.md)中以 $k/N$ 计入方向数的损失。这里保留了 $d/N$，因而只要控制两项误差及小概率例外。以下为研究推导，待复核。

## 一　扣去均值后的剩余核

令 $B_i=h_i+\beta\sum_{j\sim i,\ j\in D}s_j$，
$$
      a_i=\mathbb E(s_i\cdot B_i)/N,\qquad m_i=\mathbb E s_i,\qquad
      S_{ij}=\mathbb E[(s_i-m_i)\cdot(s_j-m_j)] .
$$
以 $A_D$ 表示域内邻接阵。沿用[得分计算](score.md#一一个全图矩阵)，置
$$
 v_i=s_i-\frac{(I-s_i s_i^{\mathsf T})B_i}{N-1},\qquad
 M=\operatorname{diag}(1+a_i+\epsilon)-bA_D,\quad K=M^{-1},
 \quad \epsilon=C_1/N .
$$
选 $C_1$ 充分大。得分只在 $D$ 内对自旋变量微分，外场不变，故该文 (2)–(4) 原样成立，(3) 的对角为 $1+Na_i/(N-1)$。由于 $\mathbb E v_i=0$，在 Gram 公式里可把 $s_i$ 换成 $s_i-m_i$。特别
$$
                  M\succ0,\qquad W:=S-K\succeq0.                       \tag{2}
$$

关键是有界场虽进入对角式，但其贡献也在均值方程中。由 $\mathbb E v_i=0$ 得向量等式
$$
   (Mm)_i-\frac{h_i}{N}
       =(\epsilon+1/N)m_i
                  -\operatorname{Cov}(s_i,s_i\cdot B_i/N).
$$
协方差向量的模至多 $C/N$。事实上，[带场方差](many-variance.md)给出 $s_i\cdot B_i/N$ 的方差至多 $C/N$，因为场项是有界系数的线性函数，其余为有界多项最近邻点积。对任意单位向量 $w$，$w\cdot s_i$ 也有同阶方差上界。由 Cauchy 后取上确界即可。未中心化点积矩阵 $g$ 满足 $(Mg)_{ii}=1+\epsilon+h_i\cdot m_i/N$。于是对**每个点**，
$$
               (MW)_{ii}=\epsilon+
                          (h_i/N-(Mm)_i)\cdot m_i\le C/N.              \tag{3}
$$

记 $u_i=\sqrt{W_{ii}}$，则 $u_i(Mu)_i\le C/N$。又 $K_{ii}\le S_{ii}\le1$，故 $0\le K\le K_b$ 逐项成立，右侧为[单位对角格林核](many-component.md)，质量平方 $a_b\ge c\delta^2$。用[正的比较向量](../dimer-hit/score-cut.md#一个正的比较向量)，解 $Mz=1/z$ 得 $z_i\le C/\delta$。其证明只用正定、最近邻的非正非对角元、$K$ 的格林上界和截断恒等式，不要求 $M$ 行和非负。将 $u$ 与 $\sqrt{C/N}\,z$ 比较，得
$$
             0\le W_{ii}\le\frac C{N\delta^2},\qquad
                  K_{ii}\ge 1-|m_i|^2-\frac C{N\delta^2} .
 \tag{4}
$$

## 二　子空间的得分

再对得分作投影。写 $P_i=I-s_i s_i^{\mathsf T}$，$F^P_{ij}=\mathbb E[v_i\cdot P v_j]$。由[球面分部积分 (2)](score.md#一一个全图矩阵)，
$$
 \begin{aligned}
  \mathbb E[(s_i-m_i)\cdot P v_j]
           &=\mathbf1_{\{i=j\}}\frac{k-\mathbb E|P s_i|^2}{N-1},\\
  F^P_{ii}
           &=\mathbb E\frac{(N-1+s_i\cdot B_i)(k-|P s_i|^2)
                              +B_i^{\mathsf T}P_i P s_i}{(N-1)^2},\\
  F^P_{ij}&=-\frac{\beta (A_D)_{ij}}{(N-1)^2}
                              \mathbb E\operatorname{tr}(P_i P P_j)
                                             \quad(i\ne j).
 \end{aligned}
$$
由于 $|\operatorname{tr}(P_iP P_j)-k|\le3$，$|B_i|\le C N$，有
$$
            \|F^P-(k/N)M\|_{\rm op}\le C/N.
$$
这只是在每个非零位置逐项估计再取行和，包含 $k$ 与 $N$ 同阶的情形。展开非负量
$\mathbb E|P(s_i-m_i)-\sum_jK_{ij}P v_j|^2$，便得到
$$
    \mathbb E|P(s_i-m_i)|^2
        \ge \frac kN K_{ii}-\frac C N\left(1+\sum_j K_{ij}^2\right)
        \ge \frac kN K_{ii}-\frac C{N\delta}.
$$
最后用 $K_{ij}\le C e^{-c\delta |i-j|_\infty}/(1+|i-j|_\infty)$。这是[有限域格林比较](../dimer-hit/score-cut.md#核和环带)中 (4) 的直接结果。

因 $m_i\in E$，代入 (4) 有
$$
    \mathbb E |P s_i|^2
       \ge \frac kN+\frac dN |m_i|^2
                     -C\left(\frac1{N\delta}
                              +\frac{k}{N^2\delta^2}\right).
$$
再用[投影平方的单侧尾](many-variance.md#结论)得 (1)。

## 三　缩小任意外自旋的窗口

[任意外自旋指数混合](many-mix.md)的 (1) 可替换成
$$
     \boxed{\quad 0<\delta\le G_0,\quad
           \frac{\beta}{N}\le G_0-\delta,\quad
                N^2\delta^5\ge C\log^2(2N).\quad}                   \tag{5}
$$
结论 (2) 不变，仍取 $\ell=\lceil C_3\log(2N)/\delta\rceil$。因此可到
$\beta\le NG_0-CN^{3/5}\log^{2/5}(2N)$。

只改该文四角交替和所用的协方差估计。取固定块格边长参数 $a$，沿每一条插值路径，$D$ 的顶点数至多 $C_a\ell^3$，场模至多 $6\beta$，场及其待测试的方向都在至多 $C_a\ell^2$ 维的子空间 $E$ 内。在 (5) 下，先选好 $C_3$ 再取 (5) 常数充分大，便有
$$
    k\le N/2,\qquad
    C\left(\frac1{N\delta}+\frac{k}{N^2\delta^2}\right)\le c_1\delta,
                         \qquad N\delta^2\ge C_4\log(2N),
$$
其中 $c_1$ 可任意小、$C_4$ 可任意大。确实 $k\le C'_a\log^2(2N)/\delta^2$，且 (5) 给 $N\delta^2\ge\sqrt{C/\delta}\log(2N)$。

对整个 $D$ 条件于 $P s$。用 (1) 及并集界，除去概率至多 $N^{-20}$，所有剩余平方半径同时不超过
$$
                       \rho=d/N+2c_1\delta .
$$
给定好记录时，把剩余自旋除以 $\sqrt\rho$，它们是半径至多一的 $d$ 维自由模型，耦合 $\beta\rho$，且
$$
              \beta\rho/d\le G_0-\delta/2 .
$$
由[有质量上界 (2)](many-gap.md#二全格比较)，每个剩余方向的条件二点至多 $C e^{-c\delta |i-j|_\infty}/d$。给定坏记录时改用 $1/d$。所有条件下该方向的均值为零。**先对该轴二点平均，再用整图的实场支配**，即在 $u,v\in E$ 时得到
$$
  |\operatorname{Cov}(u\cdot s_i,v\cdot s_j)|
       \le C N^{-1}|u|\,|v|
                  \big(e^{-c\delta |i-j|_\infty}+N^{-20}\big).
$$
并未条件于 $P s$ 来比较 $E$ 内的协方差。将此式用于原四角交替和，额外误差至多 $C_a N\ell^4 N^{-20}$，由 $\ell^2\le C N$ 可吸收到原有的固定小量中。其余逐块耦合和收缩步骤完全不变。

这里缩小的是从高温侧开始无法由本判据控制的区间。投影半径的典型偏差和 (4) 的温度损失均仍存在。尚未到达磁化率端点或磁化起点。
