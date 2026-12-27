# 条件信息密度中两端所访点数的倒数

研究推导，待复核。任意有限图，采用[两份实场的标记路](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/walk.md#两份场共用同一条游走)的设定，球面先验，可有实矩阵普通作用 $L_{ij}$、实向量场 $H_i$ 和指数中的 $-s_i^{\mathsf T}B_i s_i$，$B_i\succeq0$。取 $J_{ij}\ge\|L_{ij}\|$。写
$$
 w(\omega)=\prod_{e\text{ 沿 }\omega} J_e
      \prod_x\prod_{l=0}^{n_x(\omega)-1}\frac1{N+2l}
                          \frac{Z^{[n(\omega)]}}Z,\qquad
 K^\circ_{ij}=\sum_{\omega:i\to j}w(\omega).
$$
$n_x$ 是路上位置的重数，包括两端，$Z^{[n]}$ 在 $x$ 处用 $N+2n_x$ 维球，只取前 $N$ 个坐标。各项非负。只在两组测试点 $A,B$ 要求 $\|B_i\|+|H_i|+\sum_j J_{ij}\le D$。令 $A,B,S$ 两两不交，$a,b,c$ 分别为其真实自旋，定义条件信息密度
$$
          I_*=\log\frac{p(a,b\mid c)}{p(a\mid c)p(b\mid c)} .
$$
令 $V_\omega$ 为路所遇的不同点的集合。则
$$
  \boxed{\quad
      E |I_*|\le C_{N,D}\sum_{i\in A,j\in B}
       \sum_{\substack{\omega:i\to j,\ V_\omega\cap S=\varnothing\\
                              n_i(\omega)=n_j(\omega)=1}}
        \frac{w(\omega)}{|V_\omega\cap A|\,|V_\omega\cap B|} .
          \quad}                                                    \tag{1}
$$
特别，条件互信息和平均条件全变差同时受右边控制，后者无需开平方。常数不随任何一侧的点数增加。可将 $S$ 取空，无须有共同的空轴。

## 从单个交比回到完整的路

先给定任意 $T$ 上的自旋，另取 $i,j\notin T$。对这两点条件密度用[逐点交比 (3)](../../../ising-to-o-n/work/continuity/noisy-path.md#两个点的条件密度)。它给相对于两边条件边缘乘积的绝对对数密度上界
$$
         4J_{ij}+C_D
           \sum_{k,l\notin T'} J_{ik}J_{lj} K^\circ_{kl}(s_{T'}),
                \qquad T'=T\cup\{i,j\} .                           \tag{2}
$$
对一般边矩阵，端点插值引起的内部场差上界仍为 $2J$，两端的场与二次作用在交比中相消。混合导数用[实矩阵的标记路 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。比较各中间场与真实样本只改动入射作用，升维后仍有同一界。因而 (2) 可直接取真实样本的 $s_{T'}$。

对 $s_{T'}$ 平均，条件路的分母约掉，每条路正好成为原图上避开 $T'$ 的同一路，见[两端删点 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/terminal.md#一端可以任意重设横向场)。实际矩阵和场仍照原图积分，所走边取 $J$。补上 $i\to k$ 和 $l\to j$ 两步后，升维配分只将两端各升二。固定其余自旋，所有接触两端的作用的模有统一上界，所以新配分至少为原升维配分的 $e^{-C D}$ 倍。每端另付 $1/N$。两端以外的路保持不变，补好的路可以唯一拆回。$4J_{ij}$ 也可用一步路支付。因此每一对点的平均绝对对数至多为
$$
       C_{N,D}\sum_{\omega:i\to j}
        w(\omega)\mathbf1_{\{V_\omega\cap T=\varnothing,\
                                      n_i=n_j=1\}} .                \tag{3}
$$

## 两侧最先读取的点

给 $A,B$ 各排一个次序。对两侧分别用密度的链式法则，$I_*$ 正好为逐对点条件信息密度的和，$i,j$ 的条件集为 $S\cup A_{<i}\cup B_{<j}$。这是把 $\log p(a\mid b,c)-\log p(a\mid c)$ 先按 $i$ 展开，再就 $b$ 逐个加入 $j$ 作差。对绝对值作三角并用 (3)。现在两个次序取独立均匀随机排列，路能保留当且仅当它避开 $S$、两端不重访，且两个端点在各自一侧所遇的所有点中分别最先。得 (1)。也允许保留任意确定次序的 (3) 之和。全变差的结论只需对给定 $c$ 用
$$
           \|P-Q\|_{\rm TV}
                  = E_P(1-e^{-I_*})_+\le E_P |I_*|
$$
其中 $P$ 为联合律，$Q$ 为边缘乘积。

## 平移的读数

在[两块作用](cut.md)的齐次偶周期上加活动正场 $tX$。此时有空轴 $Y$，$K^\circ_{ij}=E Y_iY_j$，行和 $M/t$，$M=E X_i$。任意支在 $A$ 的实函数 $|F|\le1$ 满足
$$
        \boxed{\qquad
             V^{-1}\operatorname{Var}\sum_x F\circ\tau_x
                            \le C |A|^2 M/t .
                     \qquad}                                        \tag{4}
$$
事实上对不交平移在 (1) 中丢掉分母和回避，得到协方差绝对值至多 $C\sum_{i\in A,j\in x+A}K^\circ_{ij}$。相交时用对角有正底，故对全部平移求和即得。这里也可保留 (1) 的倒数权。此结论对 $N=2$ 无被动块也成立。
