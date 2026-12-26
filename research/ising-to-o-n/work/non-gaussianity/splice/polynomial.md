# 三、四分量的首穿旋转消失到幂距离

**研究推导，待复核。** 将[角腿搬运的全阶矩](../schur/wall.md)用于[水平作用转移](carry.md)。费用只在局部求绝对值，没有先把不同首穿点相消。与[超过对数的距离](passage.md)相比，这里在每个矩上有固定幂的距离损失，故可取格距的一个固定小幂。

## 结论

取三维最近邻零场，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)取指定周期极限态。沿用[首穿旋转式 (1)](adjacent.md#结论)的窗和归一化，$t>0$ 固定，真首穿测试 $|\chi|\le1$。先按该文取热力学上极限，再沿宽二荷纪录送 $R\to\infty$。$I$ 为预定的至多 $C R^A$ 个首穿位置。

任取固定整数 $k>2A$，只要
$$
          0<\delta<\frac{k/2-A}{(k+1)(16k+3)},                     \tag{1}
$$
就存在 $\xi>0$，使
$$
 \boxed{\quad
 \int_0^{v_0}\!\!\int
    \sum_{\substack{p\in I\\ d(j,p)\le R^\delta}}
       |Y_{L,p}^\chi|\big(|G_j|+|E_j|+|L_{pj}|\big)\,d\lambda\,dv
                 \lesssim R^{-\xi}.
          \quad}                                                    \tag{2}
$$
$d$ 取同层格距。例如固定定标盒可用 $A=2$，取 $k=9$ 后任意 $\delta<1/588$ 成立。此处不用 W。在 W 下，整体旋转配对是[真实首达的普通桥测试](adjacent.md#结论)加 $o(1)$，可在 $v$ 平均后略去 (2) 的所有位置。

## 选取截断值

取 $K=\log(2+R)$，$D=\lfloor R^\delta\rfloor$。取
$$
               \frac{A+3\delta+16k(k+1)\delta}{k}
                          <\eta<\frac12-3\delta .
$$
由[原来的计数及可见截断](adjacent.md#截断)，可假定所有用到的 $n_{i+}+n_{i-}+|y_i|\le C K$。候选对和路上位置数都至多为 $R$ 的固定幂，截断外可损任意负幂。$G_j,E_j$ 按[原文 (2) 的扩大版本](adjacent.md#结论)只付 $C D K^C/\sqrt R$。

对 $L_{pj}$ 取同一位移用同一格步列的最短路 $j\to p$。写 $Q_i=n+\mathbf1_{i+}$，$H=H_R$。在此路每个位置 $i$ 要求
$$
                         H(Q_j)/H(Q_i)\le R^\eta.                   \tag{3}
$$
若有一处不合格，因 $|m(Q_j)-m(q_p^-)|\le 1/t$，见[任意预插磁腿的条带式](../schur/stripfield.md#有限图)，且两个系数之和的模至多 $C K^C H(Q_j)$，故只需估计正权
$$
                 H_L(n)\sqrt{1+n_{j+}}\,H_R(Q_j)\,d\lambda
$$
在这些例外上的质量。这里用了 $Y_{L,p}\le t^{-1} H_L(n)$。按[角腿搬运式 (3)](../schur/wall.md#结论)和 Markov 不等式，对路上位置及端点求和后，全部费用至多
$$
                    C K^C R^A D^{3+16k(k+1)} R^{-k\eta}.
$$
指数由 $\eta$ 下界严格为负。

在 (3) 成立处，逐路用[添对能量的末节](walk.md#逐段使用添对能量)。具体地一步 $i\to l$ 插入 $U=Q_i+\mathbf1_{i-}+\mathbf1_{l+}=Q_l+\mathbf1_{i-}+\mathbf1_{i+}$，两次差均用[转移能量 (4)](carry.md#同时读出两类能量)。由 $H(U)\gtrsim K^{-C}H(Q_l)$ 和 (3)，Cauchy 另一份只需付 $K^C R^{2\eta}$ 乘该文的中心平方权，最后从 $Q_p$ 到 $q_p^-$ 同理。每个固定位移和路段序号只付一次平方和，共至多 $C D^3$ 批。因此好处的费用至多
$$
                       C K^C D^3 R^{-1/2+\eta}.
$$
指数由 $\eta$ 上界严格为负，得到 (2)。
