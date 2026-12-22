# 真空圈中承担磁 Wick 平方的部分

**研究推导，待复核。** 使用[局部二次估计](weight.md)的 W、可积纪录、牛顿核和 $N\ge3$，仍不假设 $K_0=0$。以下所有选择只看未染色的圈占用表。给各圈独立均匀颜色 $\xi_\gamma$。对实列 $a$ 记 $\bar a=N^{-1}\sum_i a_i$。只用 $\bar a=0$，写
$$
     D_a[w]\,(v)=\sum_\gamma a_{\xi_\gamma}L_\gamma(w_\gamma v),
                \qquad Q_a=\frac\alpha2\sum_i a_i{:X_i^2:} .
$$
$w$ 可依赖无色表、编号和位置，只要在各个 $\lambda_*$ 下平方可积。各和在二阶均方定义。把原磁场 $X$ 与圈表耦合，使 $D_a[1]$ 为对应的无迹对角张量。由[独立染色](../coloring/limit.md)及[独立余项](../frequency/residual.md#等式)，这可以做到，且下文对任一保持原来 $(X,D[1])$ 联合律的这种实现成立。

## 结论

令 $\mathcal F$ 为[局部密度](weight.md#选取共同极限) $F_{\gamma,r}=k_r*L_\gamma$ 的全部弱聚点，允许每份聚点选一枚不同的固定母窗 $\eta$。弱收敛在各个 $L^2(\lambda_*)$ 同时理解。定义 $A$ 为使每个 $F\in\mathcal F$ 都几乎处处等于一的最大可测集，按各 $\lambda_*$ 忽略零集。它是无色表、编号和位置的集合。令 $L_\gamma^A=\mathbf1_A L_\gamma$。则
$$
 \boxed{\quad
   \big(D_a[\mathbf1_A]-Q_a,\ D_a[\mathbf1_{A^c}]\big)_{\bar a=0}
                        \quad\text{和全部磁场 }X\text{ 独立} .
    \quad}                                                         \tag{1}
$$
特别地，对任意实光滑紧支 $v$，
$$
        \mathbb E\sum_\gamma L_\gamma^A(v)^2
                 \ge \frac{N\alpha^2}2\iint v(x)G(x-y)^2 v(y)\,dx\,dy .
                                                                    \tag{2}
$$
右侧为二次型下界。$v\ge0$ 时由[无色二次测度](../coloring/limit.md#无色表与独立染色)及 $K\le4\alpha^2 G^2$，它至少是 $\mathbb E\sum_\gamma L_\gamma(v)^2$ 的一半。因而用二次量取点，至少固定一部分确切地处于所有这些弱极限的取值一处。这里没有断言每个圈必整圈在 $A$ 或整圈在 $A^c$，也没有得到 $F_{\gamma,r}$ 在 $A$ 上的逐点收敛。

## 一次局部乘法

设 $\bar a=\bar b=\overline{ab}=0$，逐坐标相乘。取任意 $F\in\mathcal F$，用得到它的同一批凸组合 $\mathcal B_j$。则对每个在 $\lambda_*$ 各有限阶可积的实权 $w$，
$$
             \mathcal B_j(D_a[w],D_b[1])
                     \longrightarrow D_{ab}[wF]\,(v)
                                \quad\text{于二阶均方}.              \tag{3}
$$
确实按圈编号展开，异圈项给定无色表后为两个不同编号的中心乘积，不同无序对正交。由[带权交叉项 (4)](weight.md#随点的权)，总和消失。同圈系数 $a_{\xi_\gamma}b_{\xi_\gamma}$ 仍是中心化的独立变量，所以[同圈估计 (7)](weight.md#选取共同极限)给出 (3)。固定 $r$ 时可以先取有限和：单输入平滑级数在各紧区的二阶积分下收敛，两个输入的乘积据此在一次范数收敛；按编号展开的二阶收敛由同一批对角和非对角估计给出。

在高斯场一侧有
$$
              B_r(Q_a,Q_b)\longrightarrow Q_{ab}(v)
                             \quad\text{于二阶均方}                 \tag{4}
$$
由[高斯局部平方](../coloring/square.md#高斯局部平方的误差)，均值因 $\overline{ab}=0$ 消失。还需处理单边为独立余项的乘积。

## 两种场的交叉项

设 $R=D_a[w]-c Q_a$ 和 $X$ 独立，$c$ 为固定实数。则
$$
                  B_r(R,Q_b)\longrightarrow0
                                     \quad\text{于二阶均方}.         \tag{5}
$$
事实上 $R$ 的协方差是 $D_a[w]$ 的协方差减去 $c^2$ 倍 $Q_a$ 的协方差。前者为
$$
          \overline{a^2}\,\mathbb E
           \sum_\gamma w_\gamma(x)w_\gamma(y)L_\gamma(dx)L_\gamma(dy).
$$
在固定盒内，相对 $G(x-y)^2\,dx\,dy$，其密度属于任意固定有限阶 $L^p$。不带 $w$ 的正测度密度有界，对带权部分用条件 Jensen 与
$$
        \mathbb E\sum_\gamma
              \int_{K_*^2}|w_\gamma(x)w_\gamma(y)|^p
                        L_\gamma(dx)L_\gamma(dy)
                     \le \int |w|^{2p}\,d\lambda_*
$$
即得。用 $J$ 表 $R$ 协方差的相对密度。平方 (5) 左侧，按独立性分成两份协方差。对 $Q_b$ 用 $G^2$，四份平滑以后，其在 $R$ 的两点间给出的核至多为 $C(r+|x-y|)^{-2}$。故按 $1/p+1/q=1,\ p>1$，平方范数至多为
$$
        C r^2\iint_{K_*^2}
              \frac{|J(x,y)|G(x-y)^2}{(r+|x-y|)^2}\,dx\,dy
          \le C_p r^2\left(\int_0^{C_*}
                             (r+t)^{-2q}dt\right)^{1/q}
          \lesssim r^{1/q}.
$$
这也允许将 (5) 用于 $\mathcal B_j$。

## 任意有限次的乘法

给有限份密度 $F^1,\ldots,F^k\in\mathcal F$，写 $F^\bullet$ 为该向量。对任意实多项式 $P$，有
$$
      D_a[P(F^\bullet)]=P(1,\ldots,1)Q_a+R_{a,P},
                  \qquad (R_{a,P})_{a,P}\ \text{与 }X\text{ 独立}.    \tag{6}
$$
先证单项式，常数一是原来的独立余项。若对 $w$ 有该分解，欲再乘一份 $F^i$，只需在 (3) 选 $ab=e_l-e_s$。可取 $a=e_l-e_s$，
$b=e_l+e_s-2e_t$，$t\notin\{l,s\}$。这正是使用三种颜色的地方。把前一步分解和原场分解代入，两个交叉项由 (5) 消失，纯磁项由 (4) 得到 $Q_{ab}$。余下是两份旧余场的局部乘积的凸组合，故新的余项也是只读旧余场的二阶极限。所有单项式在各个 $\lambda_*$ 下有所有固定高矩，因而可重复使用 (3)、(5)。$e_l-e_s$ 的张成性及线性组合给 (6)。以上可先对可数稠密的空间测试取限；平滑及局部乘积读数均是这一资料的可测函数，二阶界给出随机分布版本。

## 取值一的部分

在固定 $\lambda_*$ 下，令 $\nu$ 为 $F^\bullet$ 的像测度**再加**一份 $(1,\ldots,1)$ 的单位原子。多项式在 $L^2(\nu)$ 稠密。确实由[平方根的指数矩](weight.md#选取共同极限)，取各坐标平方根并独立加公平符号后，所得有限测度在零附近有指数矩。若一份二阶可积函数正交于全部多项式，把它用各坐标平方拉到这份测度上，奇次幂因对称性自动消失，偶次幂由正交性消失。带权测度的 Laplace 变换在零附近解析，遂恒零，由 Fourier 唯一性函数为零。

因此 (6) 允许用 $P=\mathbf1_{\{(1,\ldots,1)\}}$，因为
$$
          \mathbb E|D_a[w]\,(v)|^2
                 \le \overline{a^2}\,\|v\|_\infty^2
                                             \int |w|^2\,d\lambda_*
$$
对包含 $v$ 支撑的盒成立，而添入的单位原子保证多项式在该点也收敛。依次增大盒和所用的测试表即可。

最后，各 $L^2(\lambda_*)$ 可分，无色资料可在可数编号的局部测度空间取样。因此在各紧盒同时的强 $L^2$ 拓扑中，$\mathcal F$ 有一份可数稠密子集。取该子集前 $k$ 个函数都等于一的区域，交到极限即为 $A$，因为强极限仍在该交集上等于一。指标在每个有限测度上二阶收敛，故 (6) 对该选择仍成立。减去这份指标即得补集的结论，一起给出 (1)。由独立性，
$$
    \overline{a^2}\ \mathbb E\sum_\gamma L_\gamma^A(v)^2
                         =\mathbb E D_a[\mathbf1_A]\,(v)^2
                         \ge\mathbb E Q_a(v)^2
$$
即为 (2)。若选择 $\mathcal F$ 内任意有限或可数批函数的其它联合值集，只需以其 Borel 指标替代上面的单点指标，同样有 (6) 的分解。只要这个值集不含全一向量，相应的**中心染色场**就与原磁场独立。这里证明独立的是这些场，未将未染色的整张圈表断言为独立。
