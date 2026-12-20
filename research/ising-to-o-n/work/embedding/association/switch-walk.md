# 给定差方向后的可逆移根与常返性

在[两条双向线的交换](line-symmetry.md)的假设下，取三维最近邻铁磁 XY 两份独立的单源有向流，公共根为 $i$。用 $\alpha$ 表示箭头的和方向，$\delta$ 表示差方向。采用同一处的记号 $\mathbb P_i,n,m_x,\ell_x^\delta,h_x^\delta$。在差方向逐点独立均匀配对，$D$ 为唯一双向无穷轨道的点集，故
$$
             h_j^\delta=\frac{\ell_j^\delta}{1+m_j}>0
                       \quad\Longleftrightarrow\quad j\in D .
$$
只保留合计的编号底图 $n$、差方向及其配对作为固定资料 $\zeta$。不读取和方向配对。

## 根的运动

给定当前根 $x$ 和全部和方向，在 $\alpha$ 的 $1+m_x$ 枚出箭头中均匀选择一枚，沿它走到 $y$，并把这枚箭头在 $\alpha$ 层反向。$\delta$ 的资料完全不变。在物理流中，这等于反转所走的箭头并将其改到另一份流。两份的散度都从 $\delta_x$ 变成 $\delta_y$。

**结论。** 从 $\mathbb P_i$ 几乎每份起始资料出发，该过程几乎必无限多次回到位置 $i$。这里每次的箭头都重新均匀选择，先前走过的箭头也可选用。还可在每步均匀选择以前，按给定 $\zeta$ 和当前位置的条件律重新抽取所有和方向。这就给出固定资料上的通常可逆随机游走，对几乎每份资料，它在包含该点的分量上也常返。

## 一个带重数的上界

有
$$
       \mathbb E_i\big[(1+m_i)h_j^\delta\big]\le C_\beta G(i-j) .     \tag{1}
$$
事实上 $h_j^\delta\le\mathbf1_{\{j\in D\}}$。取两份有限端点 $i-u,i-v$ 的归一流，差方向 $v$ 至 $u$ 的开迹访问 $j$ 的指示乘 $1+m_i$，在 $j$ 取消配对并反向首段。保权换源不改变 $m_i$。转回两份物理流，质量由[差方向四腿式](difference-line.md#差方向有限圈的-gram-表示)给出，而改源后 $m_i$ 的归一化均值由[局部度数上界](../../switch/visit/mark.md#余荷固定时的边占用矩)一致控制。先穷竭，再依次令 $v,u$ 趋于无穷，开迹标志如[交换公式 (4)](line-symmetry.md#差方向标记的无损传递)所证恰传到 $D$。最后用 $\Pr_i(j\in D)\le2G(i-j)$ 得到 (1)。

## 可逆测度

记 $\rho_i$ 为 $\mathbb P_i$ 在 $\zeta$ 上的边缘，取正数 $w_i$ 总和一，设 $\rho=\sum_i w_i\rho_i$，$q_i=d\rho_i/d\rho$。对 $\rho$ 几乎每份固定资料，在根和方向的联合空间上取测度
$$
        \Lambda_\zeta(\{x\},d\alpha)
                     =(1+m_x)q_x(\zeta)\,
                             \mathbb P_x(d\alpha\mid\zeta).
$$
它在任意有限位置集上有限，不要求总质量有限。根的运动在此测度下可逆。确实指定某条从 $x$ 到 $y$ 的出箭头，将它反向并移根，是两份单源权之间的保权双射，因为合计重数不变，且在固定编号下单枚箭头无论位于哪一份流、朝向何方，都给相同的 $\beta/2$。可以先在共同有限远端作双射，按全部固定模式传递。两边再分别乘 $1+m_x,1+m_y$，恰好消去指定箭头被取用的条件概率分母。由于 $\zeta$ 不变，按 $\rho$ 分解即可。

记 $n_{xy}^\alpha$ 为从 $x$ 指向 $y$ 的重数。忘记方向变化而在每一步重新抽样时，空间电导为
$$
                   c_{xy}=q_x\,\mathbb E_x[n_{xy}^\alpha\mid\zeta]
                         =q_y\,\mathbb E_y[n_{yx}^\alpha\mid\zeta].
$$
其行和为 $(1+m_x)q_x$。这里若 $q_x=0$，相应项约定为零。对任意仅依赖位置的有限支撑实函数 $f$，两个过程在此函数上的 Dirichlet 型相同，都是
$$
            \mathcal E_\zeta(f)
                     =\frac12\sum_{x,y} c_{xy}(f(x)-f(y))^2 .        \tag{2}
$$

## 零容量与两种常返

固定 $i$，取 $f_R(i)=1$，其余点取
$$
            f_R(x)=\left(1-\frac{\log(1+|x-i|_\infty)}{\log R}\right)_+ .
$$
由 (1) 和 (2)，对每个固定 $j$，
$$
 \begin{aligned}
     \int h_j^\delta\mathcal E_\zeta(f_R)\,d\rho(\zeta)
       &\le\frac{C}{(\log R)^2}
            \sum_{|x-i|_\infty\le R+1}\frac{G(x-j)}{(1+|x-i|_\infty)^2}
        \le\frac{C_{i,j}}{\log R}.
 \end{aligned}
$$
用到 $G(z)\le C/(1+|z|_\infty)$。取 $\log R_l\ge l^2$ 的序列，对可数个 $i,j$ 同时取满测集。因为 $D$ 非空，总能找到一个 $h_j^\delta>0$。故几乎每份 $\zeta$ 在每个固定 $i$ 都有 $\mathcal E_\zeta(f_{R_l})\to0$。

为同时处理不重抽方向的过程，在可逆空间上记转移为 $K$、测度为 $\Lambda$。置 $A$ 为根位置是 $i$ 的全部状态。对 $0\le f\le1$、$f|_A=1$ 且 $f$ 在有限位置集外为零，有
$$
         \int_A\Pr_\xi\{X_n\notin A\text{ 对全部 } n\ge1\}
                     \,d\Lambda(\xi)
                          \le \langle f,(1-K)f\rangle_\Lambda .        \tag{3}
$$
这里 $X_n$ 表示整个状态。取 $h(\xi)$ 为从时刻零起曾击中 $A$ 的概率，$h=1$ 在 $A$ 上成立，$Kh=h$ 在其外成立。将 $h$ 替换为 $h+\epsilon$ 并记作 $g$，由两项平方差展开，
$$
   \langle f,(1-K)f\rangle_\Lambda
       -\int \frac{f^2}{g}(1-K)g\,d\Lambda
       =\frac12\int g(\xi)g(\eta)
         \left(\frac{f(\xi)}{g(\xi)}-\frac{f(\eta)}{g(\eta)}\right)^2
                             d\Lambda(\xi)K(\xi,d\eta)\ge0 .
$$
所需积分有限，因为 $f$ 的支撑及其一步邻域具有有限测度，$g$ 有界且离零。送 $\epsilon$ 至零即得 (3)。用 $f_{R_l}$ 后，$A$ 上几乎处处第一次返回的概率为一。可逆性保证从对 $\Lambda$ 绝对连续的初态出发，每个固定时刻仍避开所有零测例外集，因此可重复使用强 Markov 性，得无穷次返回。固定 $\zeta$ 后，初始 $\mathbb P_i(d\alpha\mid\zeta)$ 在 $q_i>0$ 时即为 $A$ 上的归一化律。再按 $\rho_i$ 积分完成第一项结论。

对每次重新抽样的空间过程，取 $\Lambda(\{x\})=(1+m_x)q_x$ 即可重复同一证明。在正电导连通分量上这还给通常意义的不可约常返。这里不从位置的返回推断整个箭头环境在某个时刻逐边恢复，也不把重新抽样的游走当成两条实际配对射线。
