# 非单调能量路径的对数集中量

沿用[半层对数的有序谱路径](descent.md)。此处允许总能量在升降之间任意切换，不限最终球谐次数。在水平展开中先对每个不连通的键多重集作完全消去，再在剩下的有序作用中选取下述路径。推导待复核。

## 一个充分的分散条件

对任意实能量路径 $\mathbf E=(E_0,\ldots,E_n)$，$n\ge1$，记
$$
 \begin{aligned}
     J_n(\mathbf E)&=\sup_{u\in\mathbb R}
                \frac1n\sum_{j=1}^n
                  \log_+\frac{n}{1+|E_j-u|},\\
     T_n(\mathbf E)&=\sum_{j=1}^n |E_j-E_{j-1}|.
 \end{aligned}
$$
$\log_+ x=\max(0,\log x)$。每个 $\epsilon>0$ 有仅依赖 $\epsilon$ 的有限常数 $C_\epsilon$，使[式 (6)](descent.md#一条谱路径的权)的系数满足
$$
  \boxed{\quad
  |c_n(\mathbf E)|\le
   \frac{E_n-E_0}{2\sinh((E_n-E_0)/2)}
        \frac{\exp(C_\epsilon n+n J_n(\mathbf E)+\epsilon T_n(\mathbf E))}{n!}.
  \quad}                                                            \tag{1}
$$
首因子在零处按连续值。因系数对逆序不变，可在两个方向选较小的 $J_n$。

**球面横层的结论。** 令 $G_z=C^{1/2}e^{zB}C^{1/2}$，$B=\sum_e J_e V_e$，$|J_e|\le b$。在 $-\log G_z$ 的 $z^n$ 次系数作用到常函数 $1$ 后，按上述规则只取 $J_n(\mathbf E)\le M$ 的有序路径。对于这一部分，在每个多重集 $F$ 的顶点支撑上得到向量 $\xi_{n,F}$，满足
$$
      \boxed{\quad
      \sup_{i\in\Lambda}
         \sum_{F:\,i\in V(F)}\|\xi_{n,F}\|_\infty
                   \le (C_{N,v,M} b)^n .
      \quad}                                                         \tag{2}
$$
常数与层大小、各点重数的最大值和最终球谐次数无关。在此路径子集中还可以任意再删减项，每条路径各计其对应向量的一致范数也成立。须先消去不连通的完整系数。

特别地，允许路径从零上升后再降回零，只要所处能级在对数尺度平均意义下不过度集中。例如若对每个 $u$ 及 $1\le r\le n$，
$$
        \frac1n\#\{1\le j\le n:\ |E_j-u|\le r\}
            \le \frac{C}{(1+\log(n/r))^{1+\alpha}},
                \qquad \alpha>0 ,                                   \tag{3}
$$
则已有 $J_n\le C/\alpha$。确实将每个对数写成区间长度，再交换求和与积分，得到
$$
   J_n=\sup_u\int_0^{\log n}
      \frac1n\#\{1\le j\le n:\ |E_j-u|\le n e^{-t}-1\}\,dt.
$$
在固定个单调段上若每段的能量变化速率有共同正下界，则 (3) 也成立。下文不会用到这类分段假设。

## 下降位置和各段长度

对固定 $u$，令 $r_j=|E_j-u|$，$b_j=\mathbf1_{\{E_j\le u\}}$，$1\le j<n$。在[有序系数](descent.md#一条谱路径的权)中，均匀变量的下降标志记为
$d_j=\mathbf1_{\{s_j>s_{j+1}\}}$。若 $d_j\ne b_j$，则
$$
  \left|\mathbf1_{\{s_j<s_{j+1}\}}-(1+e^{E_j-u})^{-1}\right|
                         \le e^{-r_j}.
$$
其余因子模至多一。按集合 $S=\{j:d_j\ne b_j\}$ 分组。给定 $S$ 后，全部 $d_j$ 的值确定。

在 $n$ 个位置中，将相邻位置 $j,j+1$ 之间切开，只要
$$
              j\in S\quad\text{或}\quad
              (j<n-1,\ b_j\ne b_{j+1}).
$$
得到若干连续段，长度记 $\ell_a$。每段内 $d_j$ 恒定，故必须全部递增或全部递减，这一组排列所占概率至多 $\prod_a 1/\ell_a!$。当没有切口时已经是 $1/n!$。

有切口时，给每段 $I_a$ 指定右端紧接的切口 $j_a$，末段改取左端紧接的切口。每一个切口最多用两次。记 $D_a$ 为该段及指定切口位置上的总变差，即对从段中任一点到 $j_a$ 所需的能量增量绝对值取并集求和。于是 $\sum_a D_a\le2T_n$，并且 $i\in I_a$ 时
$$
       1+|E_i-u|\le 1+r_{j_a}+D_a,\qquad
       \sum_a r_{j_a}\le2\sum_{j\in S}r_j+2T_n .
$$
第二式中未落入 $S$ 的切口必有符号改变，故 $r_j\le |E_{j+1}-E_j|$。

对任意充分小的 $\eta>0$，逐点有
$$
 \begin{aligned}
      \log(n/\ell_a)
       &\le\log_+\frac n{1+|E_i-u|}
                     +\log\frac{1+r_{j_a}+D_a}{\ell_a}\\
       &\le\log_+\frac n{1+|E_i-u|}+C_\eta+
                    \frac{\eta(r_{j_a}+D_a)}{\ell_a}.
 \end{aligned}
$$
第二步只用 $\log(1+x)\le C_\eta+\eta x$。由 $n!\le n^n$、$\ell!\ge(\ell/e)^\ell$，
$$
      \log\frac{n!}{\prod_a\ell_a!}
       \le n+\sum_a\ell_a\log(n/\ell_a)
       \le (1+C_\eta)n+nJ_n+2\eta\sum_{j\in S}r_j+4\eta T_n .
$$
取 $2\eta\le1$ 且 $4\eta\le\epsilon$。集合 $S$ 所得代价 $e^{-\sum_{j\in S}r_j}$ 足以抵消上式对应项。对至多 $2^{n-1}$ 个集合求和，将常数并入 $C_\epsilon$，再用两端双曲正割的积分，证明 (1)。

## 以重复边的阶乘支付总变差

设连通多重集 $F$ 中边 $e$ 的重数为 $m_e$，点 $i$ 的总度数为 $d_i=\sum_{e\ni i}m_e$。从常函数出发时该点的任意中间球谐次数不超过 $d_i$。由[单点本征值差](descent.md#逐键升阶与连通性)，每次作用于该点所改变的能量至多 $C_{N,v}\log(2+d_i)$。因此
$$
 \begin{aligned}
 T_n&\le C_{N,v}\sum_i d_i\log(2+d_i)\\
    &\le C'_{N,v}\left(n+\sum_{e:m_e>0}m_e\log m_e\right)
      \le C''_{N,v}\left(n+\sum_e\log(m_e!)\right).
 \end{aligned}                                                       \tag{4}
$$
第二步因为每点至多四种边，将 $m_e/d_i$ 看作概率，熵至多 $\log4$。末步用 Stirling 下界。

对固定 $F$，有序横键词恰有 $n!/\prod m_e!$ 种。每一步至多四种球谐升降选择，各个压缩乘子的范数至多一。每个最终输出只占至多 $n+1$ 个点，总球谐次数至多 $2n$，由[球谐一致范数估计](descent.md#从常函数出发的少量降阶)至多多付 $C_N^n$。在 (1) 中选 $\epsilon C''_{N,v}\le1$，于是全部重数的阶乘恰好可以控制总变差的额外费用。乘上各边耦合后，对这个 $F$ 所选路径的一致范数之和至多 $(C_{N,v,M} b)^n$。指定一点后，含该点的连通多重集至多 $4^{2n}$ 个，给出 (2)。

## 边界

当 $C_{N,v,M}b<1$ 时，(2) 所定义的选取部分沿总键数绝对可和，且逐点有指数尾。这里的分割是在每个 Taylor 系数中做的，没有假定整个级数收敛，也没有把绝对可和的子级数当作完整转移对数。若要从系数增长上突破这一步，还需处理 $J_n$ 任意大的路径。在一个长的有序段中保持各中间能量接近，正会使 (1) 的阶乘被抵消。该问题即使在最终球谐次数较低时也可能出现。
