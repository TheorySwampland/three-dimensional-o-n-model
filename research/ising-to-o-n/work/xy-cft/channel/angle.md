# 独立稀疏真角表在 Haar 参考下的全部正负矩

**研究推导，待复核。** 三维 $\beta_\chi$ 自由 XY，假设[非零全格距极限](../normalization.md)，从而 $1/2<\Delta<3/4$。令 $G(i,j)=\langle s_i^1s_j^1\rangle$，$a_R^2=G(0,Re_1)$，$X_R\asymp R^3 a_R^2$。取固定倍数的格点盒 $D_R$，点数 $N\asymp R^3$。各格点以概率 $p_i\le T/X_R$ 独立选入 $M$，报告 $M$ 和全部 $\theta_i$，$i\in M$。记 $f_M$ 为所报真角相对独立归一 Haar 的密度。则对所有固定 $T,q>0$，
$$
           \boxed{\qquad
               \mathbb E_M \int(f_M^q+f_M^{-q})\,d\theta_M
                                \le C_{T,q}.
           \qquad}                                                  \tag{1}
$$
对掩膜取平均是结论的一部分。这里不要求均匀点距。引入真实角度后，每一格都涉及所有整数荷，先对它们的总和证明与[磁张量](../arm/moment.md#全阶与报告)同型的阶乘增益。

## 全部非零角荷

对 $B\subset D_R$ 记
$$
    Z(m)=\left\langle\exp\left(\mathrm i\sum_{x\in B}
                                           m_x\theta_x\right)\right\rangle,
        \qquad S_B=\sum_{m\in(\mathbb Z\setminus\{0\})^B} Z(m),
        \qquad S_\varnothing=1 .
$$
各项非负，$S_B\le C^{|B|}$。确实把零荷也计入，所得全和即 $B$ 上的联合密度在全零角处的值，按单点有限能量逐点上界即可。更一般地，
$$
      \sum_{m\in\mathbb Z^B}2^{\sum |m_x|} Z(m)\le C^{|B|}.         \tag{2}
$$
按[奇偶求和](parity.md#有限图上的奇偶求和)所用的有向重数，$\sum |m_x|$ 至多是接触 $B$ 的边重数和的两倍。故将这些边强乘四即可，配分比和新图全零角密度仍分别至多 $C^{|B|}$。各式在有限自由图上成立，再传到全格。固定 $B$ 时用更大的常数底数代替二亦然，故传递绝对和无尾部问题。

令 $x_1,\ldots,x_n$ 在 $D_R$ 上独立均匀，用 $\|\cdot\|_r$ 表这些位置的范数。置
$$
      U_n=\mathbf1_{\{x_1,\ldots,x_n\ \text{互异}\}}
                   a_R^{-n} S_{\{x_1,\ldots,x_n\}} .
$$
下证存在 $\epsilon>0$ 使
$$
                         \|U_n\|_2\le C^n (n!)^{1/2-\epsilon}.       \tag{3}
$$

## 用正钉扎估一阶矩

记 $\delta_0$ 为相对于归一角测度的零角点质量。$0\le\lambda\le1$ 时，
$$
 \begin{aligned}
     \sum_{B\subset D_R}\lambda^{|B|} S_B
        &=\left\langle\prod_{i\in D_R}
                            (1-\lambda+\lambda\delta_0(\theta_i))\right\rangle\\
        &\le\left\langle\exp\left(C\lambda\sum_{i\in D_R}X_i\right)
                                                        \right\rangle,
              \qquad X_i=\cos\theta_i .
 \end{aligned}                                                       \tag{4}
$$
左式按多线性和有限维密度取值解释，每个 $\delta_0-1$ 恰保留非零荷。证明右式时逐点把括号换为正场指数。固定替换次序，尚未处理的其它因子逐项选普通积分或正钉扎，系数非负。对当前点 $i$，其余作用只有普通边、别处的非负纵场及正钉扎。此点磁化 $m_i$ 在 $[0,1-c]$ 内，因当前点尚未加场，邻强有界。由[同号矩比较](../../large-charge/ghost.md)，$\langle e^{\mathrm ik\theta_i}\rangle\le m_i^k$ 对 $k\ge1$ 成立，允许全部标签位置相同。别处正钉扎可取场的极限。故
$$
        \langle\delta_0(\theta_i)-1\rangle
                      \le 2m_i/(1-m_i)\le C m_i .
$$
而 $\langle e^{C\lambda X_i}\rangle\ge1+C\lambda m_i$。这给出每次替换，先在大自由图上做，再送全格。

令 $t=\lambda N a_R$。由[体窗的严格次二次增压 (2)](../arm/power.md#结果)，(4) 最右项至多 $\exp(Ct^{2-\omega})$，可把 $\omega>0$ 取充分小，使 $3/(2-\omega)<3-\Delta$。对 $1\le n\le N$ 取 $t=c n^{1/(2-\omega)}$，$c$ 为足够小的常数，由正则变化可使 $\lambda\le1$。只取 (4) 的第 $n$ 阶，
$$
         \|U_n\|_1\le n!\,t^{-n}e^{Ct^{2-\omega}}
                         \le C^n (n!)^{1-1/(2-\omega)} .            \tag{5}
$$
$n>N$ 时左边为零。

## 用极小边覆盖估高阶矩

取固定 $r>2$ 使 $2\Delta r<3$。将证明
$$
                          \|U_n\|_r\le C_r^n\sqrt{n!}.               \tag{6}
$$
固定互异的位置及一组非零荷，把每一处的 $|m_x|$ 枚同号标签按[实际复荷路径](../../dimer-hit/chain.md#xy-的单层界)连接。每一对接通相反荷，所以两端不同，且每个点至少接一条边。由此在 $B$ 上得到一个无孤立点的多重图。选一份按包含关系极小的边覆盖，每一条保留边至少有一端是叶，否则可删去。故它由若干不相交的星构成，一条孤边也算一颗星，可任选一端为中心。

对一份这样的星形森林 $F$，各点度数记 $d_x\ge1$。固定每条星边所用的两枚标签。依次抽去这些指定配对，付至多 $\prod_{xy\in F}2G(x,y)$，余荷 $m'$ 的权至多为 $Z(m')$，由逐路抽取及 Ginibre。每点允许的原荷选择至多两种，把本点 $d_x$ 条带标记的边分给标签，其选择数为
$$
         \frac{(|m'_x|+d_x)!}{|m'_x|!}
                        \le d_x!\,2^{|m'_x|+d_x}.
$$
放开余荷条件后用 (2)，并对所有森林求和，得到
$$
           S_B\le C^n\sum_F\prod_{x\in B}d_x!
                                    \prod_{xy\in F}G(x,y).          \tag{7}
$$
每个实际配对图至少被覆盖一次。这里只在抽完指定边后将其余标签合成一个真实磁矩，避免按全部原荷的完美配对数估计。

有 $k$ 个中心时，$1\le k\le n/2$，共 $n-k$ 条边。先选中心，再按编号指定正度数 $d_1+\cdots+d_k=n-k$。分配叶的选法为 $(n-k)!/\prod_j d_j!$，分母恰好消去 (7) 的阶乘。中心和度数组合总数至多 $4^n$。对任意固定森林，放开位置互异条件，按叶逐个积分，用
$$
     \sup_x\left(N^{-1}\sum_{y\in D_R}G(x,y)^r\right)^{1/r}
                         \le C_r a_R^2 ,
$$
它由 $2\Delta r<3$ 及格点二点幂界得到。因此当 $n a_R^2\le1$，
$$
         \|U_n\|_r\le C_r^n a_R^{-n}
                  \sum_{1\le k\le n/2} (n a_R^2)^{n-k}
                            \le (C_r')^n\sqrt{n!}.
$$
当 $n a_R^2>1$，直接用 $S_B\le C^n$ 及 $a_R^{-1}<\sqrt n$。$n=1$ 时 $S_B=0$。这给出 (6)。将 (5)、(6) 在二阶插值即得 (3)。

## 从平方积分到正负矩

由 Parseval 和非负性，
$$
 \begin{aligned}
    \mathbb E_M\int f_M^2\,d\theta_M
       &=\sum_{B\subset D_R}\Big(\prod_{x\in B}p_x\Big)
                     \sum_{\operatorname{supp} m=B} Z(m)^2\\
       &\le\sum_{n\ge0}
              \frac{(T N a_R^2/X_R)^n}{n!}\|U_n\|_2^2
                   \le\sum_{n\ge0}\frac{(C T)^n}{(n!)^{2\epsilon}} .
 \end{aligned}                                                       \tag{8}
$$
零阶约定 $U_0=1$。

在每点取参考律为以概率 $1-p_i$ 擦除、概率 $p_i$ 取独立 Haar。固定其余答案时，密度在保留该点后为擦除值乘 $u(\theta_i)$，其中 $\int u=1$，$0<c\le u\le C$，由邻强有界的单点 Gibbs 核得到。故[擦除幂均值比较](erasure.md#逐点比较)完全适用。具体地以 $\int u^b$ 代替二值式的 $B_b$，对 $b=q,-q$，$q>2$，有 $\int u^b-1\le C_q\int(u-1)^2$，又 $1-\int\sqrt u\ge c\int(u-1)^2$。因此正负矩都由固定倍增剂下的平方积分控制。用 (8) 即得 (1)，有限个小 $R$ 可直接用有限能量。

若在真角以后另施不依赖其余自旋的随机核，用独立 Haar 输入经同一核所得的报告作参考，则 (1) 仍成立，因为新密度是旧密度的条件平均。以上结论未主张在任意确定的高密度点集上有统一常数。
