# 任意有孔图上按总强度删边

**原格估计，研究推导待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$ 的全格零场自由态。记
$$
 G(x)=\langle z_0\bar z_x\rangle,\quad
 b_l=\sqrt{\langle z_0^2\bar z_{le_1}^2\rangle},\quad
 X_R=\sum_{x\in Q_R}G(x),\quad a_R=X_R/R^3,\quad
 B_\rho(R)=\max_{1\le l\le R}(l/R)^\rho b_l,\quad 3/2<\rho<3 .
$$
在任意两张图 $0\le J'\le J\le\beta_\chi$ 上比较，允许先打任意孔，允许用有限图的自由极限。取 $0\le f_i\le C_0/(R^3\sqrt{a_R})$ 支于 $Q_R$，$F=\sum f_i\Re z_i$。写 $\Delta=J-J'$，$L=\sum_{i<j}\Delta_{ij}$，不要求改动的边与磁窗有间隔。

## 结论

对 $t\in\mathbb R$ 有
$$
 \boxed{\quad
   0\le\log\langle e^{tF}\rangle_J-\log\langle e^{tF}\rangle_{J'}
                              \le C t^2 B_\rho(R)L .
 \quad}                                                             \tag{1}
$$
同时，固定 $m\ge1$，对每一条腿取 $z_i$ 或 $\bar z_i$，在全部位置上求和，则
$$
 \sum_{i_1,\ldots,i_m}\prod_{k=1}^m f_{i_k}\,
    \left|\left(\langle\cdot\rangle_J-\langle\cdot\rangle_{J'}\right)
                            \prod_{k=1}^m z_{i_k}^{\sigma_k}\right|
                   \le C_m B_\rho(R)L,\qquad \sigma_k\in\{1,-1\}.
                                                                         \tag{2}
$$
不需原图已满足 Wick 性。由[两种窗口的有限零点估计](cost.md#一个实场读数)式 (2) 还可写成
$$
             (\lambda')^{-2}+V-V'\le\sqrt{d/3}+C B_\rho(R)L ,          \tag{3}
$$
其中 $V,V'$ 为两图的 $F$ 方差，$d=-\kappa_4^J(F)$，$\lambda'$ 是弱图同窗首根。这只需将 $t^{-2}$ 加到该式右端再优化。

* 存在固定 $\delta>0$ 和 $\rho<3$ 使 $B_\rho(R)\lesssim R^{-\delta}a_R$，见[二荷包络幂降 (1)](../drift/record.md)。滑动红外给 $a_R\lesssim R^{-1}$，故任取 $\eta<\delta$，完整删去 $O(R^{1+\eta})$ 条边的磁矩损失都为 $O_m(R^{\eta-\delta})$。这是所有半径的结论。
* 若二进 $R$ 上对所有 $l\le R$ 有 $X_l/X_R\lesssim(l/R)^{1+\epsilon}$，某个固定 $\epsilon>0$，则取 $\max(3/2,3-\epsilon)<\rho<3$，由[纪录传递 (1)](../winding/record.md#两方向的纪录传递)，可将 (1)–(3) 中的 $B_\rho(R)$ 换成真实轴值 $b_R$。
* 当所用总量乘上述系数趋零时，所有被同一窗控制的磁窗保持联合弱极限。全部有限维矩有高斯型上界。对固定非负窗，若两图的磁窗极限相同，首根逆平方也有相同极限，由矩母函数的复紧收敛和实根性得到。原图为 Wick 列时首根一同逃向无穷。

与[全磁窗的降温稳定区间](../amplitude/stability.md)相比，这里按实际总量而非单边最大改动计费，且允许在已有任意删边的图上开始。上述界不保证可完整删除一张面积 $R^2$ 的面。

## 实场的单边上界

在任意有限零场铁磁 XY 图上写 $Z_f=\sum f_i z_i$，定义
$$
  H_{ij}=\langle z_i z_j\bar Z_f^2\rangle,\quad
  T_{ij}=\Re(z_i\bar z_j),\quad A_{ij}=\Re(z_i z_j).
$$
有
$$
 0\le\partial_{J_{ij}}\log\langle e^{tF}\rangle
                 \le t^2 H_{ij}/8 .                                 \tag{4}
$$
更精确地，对 $p\ge1$，
$$
  0\le\partial_{J_{ij}}\langle F^{2p}\rangle
       \le \langle A_{ij}F^{2p}\rangle
       \le \frac{(2p)(2p-1)}8 H_{ij}\langle F^{2p-2}\rangle .          \tag{5}
$$
左侧由整数荷余弦的 Ginibre 比较。中间由[两份的差 (2)](../../lee/energy.md#两份的差)，在独立副本上将 $F^{2p}-(F')^{2p}$ 写成 $F+F',F-F'$ 的非负系数多项式，且 $\langle A_{ij}\rangle=0$。

最后一项，整体转角给
$$
 \langle A_{ij}F^{2p}\rangle
       =2^{-2p}\binom{2p}{p+1}
           \langle z_i z_j Z_f^{p-1}\bar Z_f^{p+1}\rangle .
$$
在[有标签的荷配对 (5)](../../ising-iii/tilt.md)中，先从两个指定正标签出发完成两条路径。它们必接到两枚不同的负标签，固定这两枚组成的无序对。余图的半径及边只会缩小，余下的磁矩至多是 $\langle |Z_f|^{2p-2}\rangle$，由原图非负荷矩和 Ginibre 逐项放大。两条已读路径保留两种终点分配，去掉其余外腿在路径中引入的半径因子后，路径权之和恰是 $H_{ij}$。公共格点处按标签区分，零步配对也保留。因此上式右端至多
$$
 2^{-2p}\binom{2p}{p+1}\binom{p+1}2
                   H_{ij}\langle |Z_f|^{2p-2}\rangle .
$$
转回实磁矩即得 (5)。乘 $t^{2p}/(2p)!$ 求和即得 (4)。

## 单边费用只读临界图的一点

在削弱线上把 $H_{ij}$ 逐项增到全格临界图。此时若 $i,j$ 是最近邻，Ginibre 给
$$
     G(i-j)H_{ij}\le (H_{ii}+H_{jj})/2 ,
$$
只须在原荷余弦旁插入 $\cos(\theta_i-\theta_j)$。$G(i-j)$ 有固定正下界，这一步不在可能已经删去该边的图上做。

在临界图写 $A(v)$ 为[无限臂的一访](../drift/cone.md#小锥和两端)。由该文 (2) 的上界，
$$
     H_{ii}\le2\left(\sum_u f_u A(i-u)\right)
                   \left(\sum_v f_v G(i-v)\right).
$$
零距离处取 $A(0)=1$，由单点约去仍成立。第二括号至多 $C\sqrt{a_R}$，用位置比较和固定倍缩放。对第一括号，在 $1\le l\le R$ 用[多标记一访界 (1)](../../embedding/association/residence-power.md#结论)，取该文的参数 $\rho-3/2$，得
$$
              \sup_{|v|_\infty\ge l} A(v)
                   \le C_\rho (R/l)^\rho B_\rho(R).
$$
按二进距离求和，因 $\rho<3$，对任意中心 $i$ 都有
$\sum_{u\in Q_R} A(i-u)\le C_\rho R^3 B_\rho(R)$。这也包括同点项，因为 $B_\rho(R)\ge R^{-\rho} b_1$。合并得 $H_{ij}\lesssim B_\rho(R)$。

代入 (4) 并沿所有边积分得 (1)。在 (5) 的最左式展开全部符号时，每项均非负，因此固定其中任一组符号的加权绝对差，至多是全部实磁矩差的 $2^{2p}$ 倍。低阶磁矩由零场 Wick 比较和临界盒和一致有界，奇阶恒零。这就得到 (2)。两图先在相同有限自由盒中截断，再送穷竭极限即可。
