# 无噪磁窗和容许同时改值的球

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设[单实数表](thin.md)的 W、H 和单盒 (P)。本页去掉最低噪声要求，还把三形式外微分的估计从实际读数扩到一个半径为正幂的整球。球中位移可在看过全部真实读数以后任意选择。这里的半径用所有保留信号的欧氏范数计算。

## 结论

取[扩大表](pack.md)，其半径可用 $M^{42}$，也允许直接用[局部表](thin.md)。固定
$$
       \sigma,\epsilon>0,\qquad \rho\ge0,\qquad
                       \sigma+\rho+\epsilon<\Delta/2 .
$$
给定设计 $\mathcal S$，在 $n$ 个保留坐标上使用同样的有界信号 $U$。令
$$
 Y=aU+W,\qquad M^{-\rho}\le a\le1,\qquad
        W\sim N(0,\Sigma),\quad 0\preceq \Sigma\preceq I,             \tag{1}
$$
高斯独立于磁场，允许 $\Sigma=0$ 或任意退化。记 $\mu$ 为 $Y$ 的真实律。对光滑三形式 $\eta$，以 $\mathcal B(\eta)$ 表把 $Y$ 中真场窗口同时平移、取拉回的体积系数再用 $\tau$ 和噪声平均的[平移试验](thin.md#保留随机标记后的三个微分)。按[三阶弱矩](../hodge/band.md#两端都用弱矩)，对每个 $p>1$，
$$
       \|\mathcal B(\eta)\|\le C_p M^{C_0}\|\eta\|_{p,\mu},
           \qquad  \mathcal B(d\zeta)=0 .                            \tag{2}
$$
后一式先对光滑紧支二形式使用。$C_0$ 可按表的半径幂固定，与 $p$ 无关。确实对 $\tau$ 用一个介于一和 $p$ 之间的指数，剩下的三枚速度各取相应的固定高阶矩。

若磁场不共形，则对任意 $A>0$ 和所有充分大的 $M$，以至少 $1-e^{-M}$ 的设计概率，同时对 (1) 中的**所有**读法，各有一枚光滑三形式 $\omega$ 满足
$$
  \boxed{\begin{aligned}
        \|\mathcal B(\omega)\|&\ge c,\\
         \sup_y (|\omega(y)|+|d\omega(y)|)&\le M^{31},\\
    E_\mu\left[\sup_{|h|\le M^\epsilon}
                         |d\omega(Y+h)|^2\right]&\le M^{-2A}.
  \end{aligned}}                                                    \tag{3}
$$
$c>0$ 与 $M,A$ 无关。形式可随读法改变，但只用同一座半径 $100M^4$ 的局部子表。若仅抽局部表，则设计概率下界改为 $M^{-109}$。

## 有界截断和所有阶的统一界

取
$$
 \sigma+\rho+\epsilon<\gamma<\Delta/2,\qquad
       \epsilon<b<\gamma-\sigma-\rho,\qquad
            a_0=\tfrac12 M^{-\rho}.
$$
按[弱信号还原](thin.md#一次函数还原全部有界读数)取基准通道，式 (4) 用这里的 $a_0$ 并把 $\log M$ 换为 $M^b$。每个字母密度仍在 $[1/2,3/2]$ 内，截断引起的误差及任一固定阶输入微分误差仍小于任意负幂。取局部表的冻结函数 $L_D$ 时再将其值截于 $[-M^{30},M^{30}]$，记为 $L_D^\flat$。

这一截断的误差在实际字母律下每个固定阶矩均小于任意负幂。事实上按[单侧伸缩量 (1)](../separated/sensor-face.md#有限表的原点)，点数至多 $C M^9$，每项至多是两枚条件得分的条件矩或其乘积。每枚仿射速度在固定阶矩只付 $C_p M^4$，字母的对数似然输入微分一致有界。由条件 Jensen 即得 $\|L_D\|_p\le C_p M^{26}$，取足够高矩即可。删根比较时先把这一小量分开再对未截断的量删根，无需求截断函数的导数。

用 $K_i$ 表基准字母密度，$f(y)$ 表按积核对 $L_D^\flat$ 取平均，$\omega_0=d_1d_2d_3 f$，根的三扇区划分同前。给定 $y$ 后，$K_i$ 的 $m$ 次导数除以 $K_i$ 为条件中心化函数，并且对每个固定 $m\ge1$，
$$
     \sup_{y_i,w_i}|\partial_{y_i}^m K_i(w_i,y_i)/K_i(w_i,y_i)|
             \le C_m M^{\sigma+\rho-\gamma-(m-1)b}\le C_m M^{-mb}.
$$
于是对普通导数张量的平方和范数有
$$
                \sup_y|\nabla^k f(y)|\le C_k M^{30-k b}
                               \qquad(k\ge0\ \text{固定}).           \tag{4}
$$
具体地，将有序偏导按互异坐标的集合和在其上递增排列的重数列分组。固定重数列时，来自不同集合的乘子在给定 $y$ 的积字母律下正交，各有上述乘积界。Bessel 不等式用 $|L_D^\flat|\le M^{30}$，再计入重数列和顺序，费用只依赖 $k$。故 (4) 不付坐标数，且适用于重复坐标。

给定任意 $J$，用上述截断及[局部表估计 (5)–(7)](thin.md#有固定大小配对的表)，有同一概率下界的表满足
$$
       \|\mathcal B_0(\omega_0)\|\ge c,\qquad
        \|d\omega_0\|_{2,\mu_0}\le M^{-J},\qquad
             \mu_0=\mathcal L(a_0U+Z),\quad Z\sim N(0,I).              \tag{5}
$$
这里 $\mathcal B_0$ 用基准读法。确实把切掉的 $L_D$ 尾项乘任一固定组字母的对数导数后先作条件 Jensen，去掉有界乘子，再按设计平均，正好回到实际字母律。每个导数总数只付固定多项式。所需二阶平均幂仍可取原来的 $27$ 和 $54$，所以局部设计概率仍至少为 $M^{-109}$。扩大表时在任一成功球上拉回即可。

## 一个高斯余量控制所有导数

令 $r=a_0/a\le1/2$，$P=I-r^2\Sigma\succeq3I/4$，$Z'$ 为独立标准高斯。把 $\omega_0$ 沿 $y\mapsto r y+P^{1/2}Z'$ 拉回并平均，即
$$
           \omega(y)=r^3 E_{Z'}\omega_0(r y+P^{1/2}Z') .
$$
外微分同式用 $r^4$。噪声合并及平移速度相乘给 $\mathcal B(\omega)=\mathcal B_0(\omega_0)$。由 (4) 得 (3) 的上确界且对每个固定 $k$，
$$
       \sup_y|\nabla^k d\omega(y)|\le C_k M^{30-(k+4)b}.
$$
另一方面，高斯分部积分给
$$
  \|\nabla^k d\omega\|_{2,\mu}
      \le r^{4+k}\sqrt{k!}\,\|P^{-1/2}\|_{\rm op}^k
                                \|d\omega_0\|_{2,\mu_0}.              \tag{6}
$$
在固定 $y$ 处，先在标准高斯变量 $Z'$ 的坐标系中分部积分。每个多重指标 $\alpha$ 给 Hermite 多项式 $H_\alpha$，平方范数为 $\alpha!$，对应 $k!/\alpha!$ 个有序偏导。由正交性及 Bessel 不等式，全部这些偏导的平方和至多为 $k!$ 乘被平均量的二阶矩。再每槽施以 $r P^{-1/2}$ 并积掉 $Y$ 即得 (6)。

对 $d\omega(Y+h)$ 在 $Y$ 处作 $k-1$ 阶 Taylor 展开。先选 $k$ 使 $30-k(b-\epsilon)<-A-2$，再取 $J>A+k\epsilon+2$。余项用上确界，前 $k$ 项用 (5)–(6) 和 $|h|\le M^\epsilon$，得 (3)。先选 $k,J$ 再取通道精度，故全部读法的成功只需同一个 (5)，不对协方差矩阵作覆盖。

## 对改动后的真实律

任取固定 $B>0$。令 $\widetilde\mu$ 为任一概率，满足
$$
 \mu\le M^B\widetilde\mu,\qquad
    (Y',\widetilde Y)\ \text{有共同实现},\qquad
    \mathcal L(Y')\le M^B\mu,\quad
    \mathcal L(\widetilde Y)=\widetilde\mu,\quad
                      |Y'-\widetilde Y|\le M^\epsilon .              \tag{7}
$$
由 (2)、(3)，$\omega$ 到 $L^2(\widetilde\mu)$ 中准确型的距离至少是 $c' M^{-C_0-B/2}$，其外微分范数至多为 $M^{B/2-A}$。$\omega$ 可用光滑截断逼近，两项都在相应二阶范数收敛。因此按[三形式的商](../hodge/cycle.md#磁报告和结论)的原定义，即使 $\widetilde\mu$ 退化，也有
$$
       \lambda_4(\widetilde\mu)\le C M^{2C_0+2B-2A}.
$$
例如可把实际读数的一半保留原状，另一半任意改动总长度至多 $M^\epsilon$。在无噪声且 $a=1$ 时，可任意重填至多 $M^{2\epsilon}/4$ 枚有界信号。结论对全部改动同时成立。这里仍缺能给出反向多项式谱隙的改法。


在原格使用 (7) 时固定 $\Sigma\succ0$。给定 $M$ 和设计，把 (1) 的真磁窗换成原格磁窗，记相应边缘为 $\mu^{(s)}$，每单位长度有 $s$ 格。对每个 $s$ 可任意选满足相应 (7) 的 $\widetilde\mu^{(s)}$。则
$$
      \limsup_{s\to\infty}\lambda_4(\widetilde\mu^{(s)})
                       \le C M^{2C_0+2B-2A}.                        \tag{8}
$$
事实上 (3) 最后一行的被积函数有界连续，按 W 收敛。距离先用 (7) 从 $\widetilde\mu^{(s)}$ 降到 $\mu^{(s)}$，再用[紧支对偶式 (4)](pack.md#原格的同一张表)取下极限。该式对非退化固定协方差仍成立，线性换元将闭与准确的关系化为标准高斯情形。这里的 $\omega$ 有界光滑且 $d\omega$ 有界，也可直接用于该对偶式。故 (8) 不要求改动规则随格距收敛。没有从弱收敛断言退化观测的距离下半连续。
