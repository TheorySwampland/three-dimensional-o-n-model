# 一张冻结圆周上只试齐次小场

**研究推导，待复核。** [单层双副本](single.md)已把三平面判据换成同一半径表上的最优实场。这里把最优场换成一批确定的齐次场，只数每个场下磁化超过指定高度的点数。不要求在原来的 $O(N)$ 图上增加易轴，也不要求知道辅助高斯记录。

## 一张给定的表

用[单层场和横核](single.md#用最优场切断大特征值)的有限图、模长 $r$、真实坐标 $X,Y$ 及 $F_r(s)$，记
$$
        M_i(v)=\mu_r^{v\mathbf 1}X_i,\qquad
        a_i(s)=\max\{0\le y\le1:M_i(s y)\ge y\}.
$$
$M_i$ 是齐次场磁化，场乘在未除模长的 $X_i$ 上。$M_i(v)$ 随 $v$ 非降，由圆周 Ginibre。$M_i(v)/v$ 随 $v>0$ 非增，因为它等于横核行和，横核随各点同向场不增。因此 $a_i(s)\ge y$ 恰好等价于 $M_i(s y)\ge y$，$a_i$ 随 $s$ 非降。

对任意有限图和 $s>0$，
$$
    \boxed{\qquad F_r(s)\le24s\sum_i a_i(4s)^2 .\qquad}             \tag{1}
$$
具体地，取非负最优场 $h=s m$，$m_i=\mu_r^h X_i$。由凸性及零场对数比为零，
$$
        F_r(s)\le \tfrac{s}{2}\sum_i m_i^2 .
$$
令 $K_{ij}=\mu_r^h(Y_iY_j)$。整体转动给 $m=s K m$。在点 $i$ 测量时，把 $h$ 与 $s m_i\mathbf1$ 逐点取较小者。相对于齐次场 $s m_i$，磁化只会下降；相对于原表 $h$，横核只会上升。故
$$
            M_i(s m_i)\ge s\sum_j K_{ij}\min(m_i,m_j).               \tag{2}
$$
这些结论允许场为零或模长为零，亦可用连续性。

取 $D=\{i:M_i(s m_i)<m_i/4\}$。对 $i\in D$，由 (2) 有
$$
     s\sum_{j:m_j\le m_i} K_{ij}m_i m_j\le \tfrac14 m_i^2 .
$$
这说明这些点的绝大部分权只能给到磁化更高的点。边权 $sK_{ij}m_i m_j$ 对称、非负，行和 $m_i^2$。因此在 $D$ 内的有向边总权至多为 $\frac12\sum_{i\in D}m_i^2$，包括对角项。流出 $D$ 的总权至少为同一数量，而按列求和至多为 $\sum_{j\notin D}m_j^2$。于是 $\sum_i m_i^2\le3\sum_{i\notin D}m_i^2$，且对 $i\notin D$ 有 $a_i(4s)\ge m_i/4$，得到 (1)。

## 只读确定高度以上的点数

取[原格真实模长的体极限](single.md#真实圆周半径的体增压)，记模长边缘为 $\lambda$，仍先在整个偶周期图上计算圆周磁化。若固定某个 $33/68<b<1/2$，有
$$
    \boxed{\qquad
       \limsup V^{-1}\log\lambda\exp\left(s\sum_i a_i(s)^2\right)
                    \le C s^{1+b}\qquad(0<s\ll1),
          \qquad}                                                  \tag{3}
$$
则 $N=6,7$ 在零磁化点的普通自由盒固定中心结论成立。确实在 (1) 右侧用 $a_i(24s)$ 放大，然后即是[单层体增压条件 (8)](single.md#真实圆周半径的体增压)。

这里只需试如下单一确定场的估计。令
$$
                  N_r(s,y)=\#\{i:M_i(s y)\ge y\}.
$$
若对同样的 $b$、所有充分小的 $s$ 及 $s^{b/2}\le y\le1$，有
$$
    \boxed{\qquad
       \limsup V^{-1}\log\lambda\exp(s y^2 N_r(s,y))
                                  \le C s^{1+b},
             \qquad}                                                \tag{4}
$$
则 (3) 对每个 $0<b'<b$ 成立。反向从 (3) 得 (4) 不损失任何幂。

证明充分性，取 $b'<b''<b$，用 $y_j=2^{-j}$ 到首次不超过 $s^{b''/2}$ 为止，共 $k=O_b(\log(2/s))$ 个。于是
$$
        s\sum_i a_i(s)^2
             \le V s^{1+b''}+4s\sum_j y_j^2 N_r(s,y_j).
$$
对第二项用 $k$ 次 Hölder，并把每个计数的场提高至 $4ks y_j$。所有 $y_j$ 均不小于 $(4ks)^{b/2}$，因 $b''<b$，故可在参数 $4ks$ 使用 (4)，所得每点上界是 $s^{1+b''}+C(4ks)^{1+b}$，证得所述结果。这里不要求比较不同体积上的同一张冻结表。

## 尺度选择的限制

若能取任意大的高度矩上界，则可在 (4) 的高处去掉许多 $y$。给出已有幂能处理的一个区间。对任意 $0<b<1/2$、$0<\delta<(1/2-b)/34$，(4) 在 $y\ge s^\delta$ 上**已经成立**。事实上在这一计数的实际倾斜下取模长表，
$$
     d\lambda'=\frac{\exp(s y^2 N_r(s,y))}{\lambda\exp(s y^2 N_r(s,y))}
                         d\lambda ,
                    \qquad D(\lambda'\Vert\lambda)\le V s y^2 .
$$
给定表后将普通条件圆周改成齐次场 $s y$，条件相对熵至多 $V s y$，其它角按普通条件律补齐。于是该完整律相对于原格普通律的熵至多为 $2 V s y$。在圆周图上有
$$
       M_i(s y)^{36}\le
              \mu_r^{s y\mathbf1}\Re(X_i+\mathrm iY_i)^6
$$
由[六次谐波的角度比较](six.md#单层观测的余量)得出。将右侧按 $\lambda'$ 平均，使用[六次谐波的二次体增压](six.md#体增压)作熵变分，得到
$$
    \limsup V^{-1}\lambda'\sum_i M_i(s y)^{36}
                                \le C\sqrt{s y}.
$$
所以 (4) 左侧至多为
$C s y^{-34}\sqrt{s y}\le C s^{3/2-34\delta}$，这已够用。余下的高度从 $s^{b/2}$ 到 $s^\delta$，所需的计数上界尚缺。这里的计数是冻结后不再改普通键，在原温度下沿全部格点用同一场。

## 判据只在最优表的中间高度上使用

若只要求推出固定中心结论，可进一步缩小真正需要补的高度范围。仍取 $33/68<b<1/2$，只假定有某个
$$
           0<\delta<\frac{1-b}{68}
$$
使 (4) 在 $s^{b/2}\le y\le s^\delta$ 上成立即可。这个上端比上一节小得多。这里直接证 $F_r$ 的幂，不先证 (3)。

按最优场的真实倾斜取
$$
          d\lambda_*=\frac{e^{F_r(s)}}{\lambda e^{F_r(s)}}\,d\lambda ,
                \quad A_V=V^{-1}\lambda_*\sum_i m_i^2,\qquad
                   A=\limsup A_V .
$$
其中 $m$ 是给定表的最优场磁化，可作可测选取。$D(\lambda_*\Vert\lambda)\le V s A_V/2$，给定表后改用最优场本身的条件熵平均至多为 $V s A_V/2$，因为
$D(\mu_r^h\Vert\mu_r)=s\|m\|^2/2-F_r(s)$。
把其它分量按普通条件律补齐，完整律的每点熵上极限至多为 $s A$。故同一六次谐波估计给
$$
                \limsup V^{-1}\lambda_*\sum_i m_i^{36}
                                     \le C\sqrt{s A}.              \tag{5}
$$

固定 $33/68<b'<b$ 和 $\delta<\delta'<(1-b)/68$。按 (1) 的证明只需估计 $D$ 外的点。$m_i<s^{b'/2}$ 的贡献每点至多为 $s^{b'}$，$m_i>s^{\delta'}$ 的贡献上极限由 (5) 至多为 $C s^{-34\delta'}\sqrt{s A}$。在余下的区间用 $O(\log(2/s))$ 个二进档 $4y<m_i\le8y$，端点按任一相邻档计。此时
$$
             M_i(8s y)\ \ge\ M_i(s m_i)\ \ge\ m_i/4\ \ge\ y .
$$
取 $s'=C_0 s\log(2/s)$，$C_0$ 待定且固定。各档 $y$ 的范围在 $[(s')^{b/2},(s')^\delta]$ 内，对充分小 $s$ 成立。故由 (4) 和熵变分，
$$
       \limsup V^{-1} y^2\lambda_* N_r(8s,y)
               \le\frac{s A}{2s'}+C(s')^b .
$$
乘上档内固定倍数并求和，取 $C_0$ 充分大，结合 $D$ 内的质量至多为 $D$ 外两倍，得到
$$
                A\le A/2+C s^{b'}+C s^{-34\delta'}\sqrt{s A}.
$$
由于 $1-68\delta'>b'$，得 $A\le C s^{b'}$。由 $\log\lambda e^{F_r(s)}\le V s A_V/2$ 及[单层幂传递 (8)](single.md#真实圆周半径的体增压)，这已足够。该缩减不需要在最优律下再假设任何矩条件。
