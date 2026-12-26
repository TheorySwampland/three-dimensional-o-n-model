# 远端的完整后验与平均条件总变差

沿用[正幂剂量](power.md)的全格距假设。给定壳 $H$ 上的报告后，考虑远处两个完整原格记录 $A,B$ 的平均条件总变差。以下通过**后验密度的平方误差**及[掩膜方差](variance.md)，把不取绝对值的双抽样比较传给这个量。需要一个额外的端点分离输入。以下为研究推导，待复核。

## 结论

$G_t$ 为 $H$ 上高斯报告，$P_t$ 为[独立保留交错真号](mask.md#结论)，$M$ 为后者的随机位置表。设 $E=(A,B)$，两种报告的私有噪声与 $E,H$ 独立。令
$$
           K=\frac{d\mu_{E,H}}{d(\mu_E\otimes\mu_H)},\qquad
           T(N)=\int_{K>N} K\,d\mu_E\,d\mu_H .
$$
只需每个原格上有此密度。记 $d(A,B\mid G_t)$ 为[平均条件总变差](pair.md#两张表)，$d_M(A,B\mid P_t)$ 先固定 $M$，再对读到的真号平均。则存在 $\xi,c>0$ 使
$$
 \boxed{\quad
    \sup_{1\le t\le L^\xi}
      \mathbb E_M\left|d_M(A,B\mid P_t)-d(A,B\mid G_t)\right|
               \le C L^{-c}+C T(L^c) .
       \quad}                                                       \tag{1}
$$
因而只要 $K$ 一致可积即可得到收敛。$I(E:H)=o(\log L)$ 也够，由 $x\log x\ge-1/e$ 控制负部即可。若有任一一致的 $1+\delta$ 阶矩界，(1) 右侧节省正幂。特别是在两端与 $H$ 各有正比例间隙时，[标准柱曲率有界](../../ising-ii/compact.md#格点和磁场芽)给 $3/2$ 阶界，取有界一侧为 $H$，另一侧为内外记录的并。没有在此假定 (S) 或端点可由磁窗恢复。

## 一次截断

取参考概率 $r=(\mu_E+\mu_A\otimes\mu_B)/2$，其两个边缘仍为 $\mu_A,\mu_B$，令 $w=d(\mu_A\otimes\mu_B)/dr\le2$。将给定 $H=h$ 时 $E$ 的密度相对 $r$ 记为 $f_h$。固定 $N\ge1$，取
$$
          F(h)=(f_h\wedge 2N)+
                         \left(1-\int (f_h\wedge 2N)\,dr\right).
$$
这是概率密度，逐点至多 $3N$，且 $\mathbb E\|F(H)-f_H\|_{L^1(r)}\le2T(N)$。将 $E$ 改由 $F$ 产生后，给定任意报告 $Z$ 的端点密度为 $F_Z=\mathbb E[F(H)\mid Z]$。所需的平均总变差改为 $\mathbb E D(F_Z)$，其中
$$
          D(f)=\tfrac12\int|f-w f_A f_B|\,dr ,
$$
$f_A,f_B$ 为 $r$ 下的两边缘投影。$D$ 在概率密度上相对一范数是 $3/2$-Lipschitz 的，因为两边缘乘积之差可逐因子估计。故上述替换代价至多 $3T(N)$，包括先固定任一掩膜的情形。

## 报告压缩与完整后验

用[块压缩路径](power.md#一后验副本的低阶密度矩)，$\kappa=1/20$。对 $Z=G_t,P_t$，记 $\bar Z$ 为相应压缩。两者可以耦合成从 $Z$ 到 $\bar Z$ 的降级。符号情形先按条件次数补上同位重复，在同一块与同一奇偶组中隐去精确位置，保留正负回答的总数。因原始位置按独立 Poisson 次数分配，隐去位置后给定真配置的每枚回答的均值恰是该组的符号均值。

把 $F$ 视为 $L^2(r)$ 值读数。由条件投影及[双抽样幂次界](power.md#结论)，有
$$
   \mathbb E\|F_Z-F_{\bar Z}\|_2^2
         =(Q_Z-Q_{\bar Z})\big(\langle F(h),F(h')\rangle\big)
                            \le C N^2 L^{-c_1}.                      \tag{2}
$$
因此压缩前后的**完整端点后验**在平均总变差中相差至多 $C T(N)+C N L^{-c_1/2}$。这给所需平均条件总变差相同的误差。再由[两种压缩实验的块匹配](power.md#四积分与块匹配)，可将二者置于共同记录空间，使连同 $H$ 的联合概率相差 $O(L^{-c_2})$。抖动与补纯噪声均可逆向独立降级，故不改变预测。按[条件核比较](../exit/buffer.md#先重抽两端)可将估计传入平均条件总变差。合并后已得
$$
    |\mathbb E_M d_M(A,B\mid P_t)-d(A,B\mid G_t)|
                 \le C T(N)+ C N L^{-c_3}.                          \tag{3}
$$

## 将掩膜平均移出绝对值

用 $\phi_\epsilon(x)=\sqrt{x^2+\epsilon^2}$ 替代 $D$ 中的绝对值，记新泛函为 $D_\epsilon$。误差至多 $\epsilon/2$。在所有 $0\le f\le3N$ 的概率密度间沿任意线段，方向 $g$ 的二阶导数满足
$$
                |D_\epsilon''(f)[g,g]|
                         \le C N^2\epsilon^{-1}\|g\|_2^2,
                                   \qquad 0<\epsilon<1 .             \tag{4}
$$
事实上 $f-w f_A f_B$ 的一阶导数为 $g-w(g_A f_B+f_Ag_B)$，二范数至多 $C N\|g\|_2$。二阶导数 $-2w g_A g_B$ 的一范数至多 $2\|g\|_2^2$。再用 $|\phi_\epsilon'|\le1$ 及 $\phi_\epsilon''\le1/\epsilon$。

记 $U_M$ 为读到的号表，令
$$
        Z(M)=\mathbb E[D_\epsilon(F_{U_M})\mid M],\qquad
        J(M)=\mathbb E[\|F_{U_M}\|_2^2\mid M].
$$
强制增加一枚真号时，给定此前表，后验均值增量的条件均值为零。故 (4) 和条件方差等式给
$$
      |Z(M\cup i)-Z(M)|\le
         C N^2\epsilon^{-1}(J(M\cup i)-J(M)).
$$
右侧括号非负。$J(M)$ 是对同一报告下的两份后验样本取检验 $\langle F(h),F(h')\rangle$。按[掩膜方差的逐点证明](variance.md#证明)，若 $p$ 为保留概率，
$$
       p\sum_i\mathbb E|J(M\cup i)-J(M)|^2
                     \le C N^4 p L^{3/2}(1+t)^{2\rho}.
$$
再用一次独立变量的方差张量化，得
$$
            \operatorname{Var} Z(M)
                     \le C N^8\epsilon^{-2} p L^{3/2}(1+t)^{2\rho}.
$$
由 $\Delta<3/4$，可缩小 $\xi$ 使最后的 $p L^{3/2}(1+t)^{2\rho}$ 节省正幂。取 $N=\epsilon^{-1}=L^\delta$，$\delta>0$ 足够小，合并 (3) 以及两次截断误差就得 (1)。这一证明也保留了由任一侧记录独立随机化所得的任意局部读数。

若标准柱曲率或更弱的端点尾条件尚未建立，(1) 保留显式尾项。这里的内外端点是远离观测壳的记录。端点与报告同时相接时，不能直接用上面的分离矩界。
