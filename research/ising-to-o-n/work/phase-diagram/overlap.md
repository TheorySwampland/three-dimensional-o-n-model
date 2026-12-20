# Q1　不同温度的长游走权指数分离

用[有限游走](return.md)的 $w_\beta(\gamma)=\beta^{|\gamma|}d_\beta(\gamma)$，这里 $|\gamma|$ 始终是步数。取 $N\ge3$，任意 $0<\alpha<\beta<\infty$。存在 $c>0$ 使
$$
 \boxed{\qquad
 \sum_{\gamma:\,x_0=0}e^{c|\gamma|}
          \sqrt{w_\alpha(\gamma) w_\beta(\gamma)}<\infty .
 \qquad}                                                         \tag{1}
$$
终点任意。若 $\alpha,\beta$ 在正紧区间内且 $\beta-\alpha$ 有固定正下界，常数和级数上界可取一致。这里没有任一温度的有序假设。

因此即便两温度都在有序区，各自的有限返回权平均长度都发散，它们的几何平均却有严格的指数矩。在同一路径上比较两温度时，补偿会超过裸长度的增权，反方向也一样，具体见末节。

## 任意局部记录下的空度数概率

给定任意有限支撑非负整数记录 $v$，把零场配对图按
$$
 D_v(n)=\prod_z\prod_{j=0}^{v_z-1}(N+2n_z+2j)^{-1}
$$
乘权归一化，记所得概率为 $\mathbb P_{\theta,v}$，$\theta=\alpha$ 或 $\beta$。任意固定相邻点 $x,y$ 满足
$$
               \mathbb P_{\theta,v}(n_x=n_y=0)\ge e^{-12\beta}.      \tag{2}
$$
事实上在周期盒中这就是各点改用 $N+2v_z$ 分量的球面、边上只用前 $N$ 个分量作用后的配对图，因 $D_N(n+v)=D_N(v)D_{N+2v}(n)$。该空度数概率是删除接触两点的全部边后的配分比。删除的指数绝对值至多 $12\beta$，给出 (2)。对固定 $v$ 取极限即可，因密度有界且期望严格正。所得界与记录、支撑及其余点的访问次数无关。

## 可逐个读出的折返次数

从起点起把步子连续分成两步一组，可能最后剩一步，原样保留。每组从偶格点出发到偶格点结束。令 $E$ 为所有偶时刻出现过的点，包含起点和最后的偶时刻。对每个 $x\in E$，在首次到达 $x$ 时删去紧接着的最大连续串
$$
                  (x,x+e_1,x),\ \ldots,\ (x,x+e_1,x)
$$
并记串长 $k_x$，允许为零。删去的每组都停留在同一个偶点，不改变偶点集与首次到达顺序。所得剩余游走 $\sigma$ 和 $(k_x)_{x\in E}$ 与原游走一一对应。给定可能的 $\sigma$，所有非负整数串长向量都合法，终点不变。每次插入一组恰给 $x$ 和 $x+e_1$ 各增加一次访问，不同 $x$ 的这些点对互不相交。

在固定 $\sigma$ 的类中，按 $w_\theta$ 归一化，得到串长向量概率 $P_\theta^\sigma$。总权记为 $Z_\theta^\sigma$，有限性由终点固定和[横向核恒等式](return.md)知道。固定其余所有串长，只改变 $k_x$。令 $A,B$ 是剩余游走对 $x,y=x+e_1$ 的访问数，$v$ 为令 $k_x=0$ 后的完整访问记录。则条件概率比为
$$
 \frac{\Pr_\theta(k_x=k\mid\text{其余})}
      {\Pr_\theta(k_x=0\mid\text{其余})}
 =\theta^{2k}\mathbb E_{\theta,v}
  \prod_{j=0}^{k-1}
  \frac1{(N+2A+2n_x+2j)(N+2B+2n_y+2j)}.
$$
定义
$$
 b_k(A,B)=\prod_{j=0}^{k-1}
           [(N+2A+2j)(N+2B+2j)]^{-1}.
$$
由 (2)，上式位于
$$
          [e^{-12\beta}\theta^{2k} b_k(A,B),\ \theta^{2k} b_k(A,B)] . \tag{3}
$$
这两个端点与其余串长无关，故把概率比不等式交叉相乘再平均，知只给定此前已读出的任意一部分串长时同样成立。并没有假设给定剩余游走后各串独立。

令 $L$ 为任意固定正整数，称 $A,B\le L$ 的点为可用点。取固定 $k_*$ 使 $e^{-12\beta}(\beta/\alpha)^{2k_*}\ge2$。两温度对 $k_*$ 与零的概率比被 (3) 中两个不交区间分开。零的概率都至少为
$$
                c_0=\left[\sum_{k\ge0}\beta^{2k} b_k(0,0)\right]^{-1}>0 .
$$
因 $A,B$ 只有有限种，两温度的条件分布总变差距离有统一正下界。例如记两概率为 $p,q$，有
$q_{k_*}p_0-p_{k_*}q_0\ge c_0^2\alpha^{2k_*}b_{k_*}(L,L)$。
故由 Cauchy–Schwarz，$\sum_k\sqrt{p_kq_k}\le1-\epsilon$，其中 $\epsilon>0$ 只依赖 $N,\alpha,\beta,L$。按固定次序逐个读出可用点的串长，对最后一个条件分布先求和，逐次倒退。再用边缘化只会增大亲和度，得到
$$
 \sum_{\boldsymbol k}\sqrt{P_\alpha^\sigma(\boldsymbol k)
                              P_\beta^\sigma(\boldsymbol k)}
   \le(1-\epsilon)^{\#\{\text{可用点}\}}.                            \tag{4}
$$

## 从可用点数到原路径长度

考虑步数恰为 $l$ 的原游走。先去掉 $|E|\le\rho l$ 的部分。此时偶点总访问次数 $s=\lfloor l/2\rfloor+1$，且
$$
 \prod_{x\in E}D_N(v_x)\ge \prod_{x\in E}v_x!
          \ge [s/(e|E|)]^s .
$$
后式用 $k!\ge(k/e)^k$ 和凸性。因此这些游走在两温度中任一个的总权都至多
$(6\beta)^l(2e\rho)^s$。取 $\rho$ 充分小即指数下降。

若 $|E|>\rho l$，剩余游走所有点的访问总数至多 $l+1$，且上面的点对不交。固定 $L\ge4/\rho$，则至少 $\rho l/2$ 个点可用。对这些剩余游走可在 (4) 中把原长度限制放开。求和时，剩余游走本身长度至多 $l$，故
$$
 \sum_{\sigma:\,|\sigma|\le l} Z_\theta^\sigma
   \le\sum_{|y|_1\le l}\sum_{\gamma:0\to y}w_\theta(\gamma)
   \le C(1+l)^3 .
$$
对 $\sqrt{Z_\alpha^\sigma Z_\beta^\sigma}$ 用 Cauchy–Schwarz，即得原长 $l$ 上几何平均的总权至多 $C(1+l)^3(1-\epsilon)^{\rho l/2}$ 加上述指数小量。由此得 (1)。

## 对变温补偿的限制

写 $s=\log(\beta/\alpha)$。取 (1) 中的 $c$。从同一个起点出发有
$$
 \begin{aligned}
 \sum_\gamma e^{c|\gamma|/2} w_\alpha(\gamma)
  \mathbf1_{\{d_\beta/d_\alpha\ge e^{-(s+c)|\gamma|}\}}&<\infty,\\
 \sum_\gamma e^{c|\gamma|/2} w_\beta(\gamma)
  \mathbf1_{\{d_\beta/d_\alpha\le e^{-(s-c)|\gamma|}\}}&<\infty .
 \end{aligned}                                                       \tag{5}
$$
第一式在事件上用 $w_\beta/w_\alpha\ge e^{-c|\gamma|}$，第二式交换两权。特别在有序点 $\alpha$ 的返回游走下，[平均长度发散](length.md)全部保留在 $d_\beta/d_\alpha<e^{-(s+c)|\gamma|}$ 部分。若 $\beta$ 也有序，则其长度发散全部保留在相反的、相隔指数因子的部分。这比仅从一方配分有限得到的补偿多出严格的指数余量。

还有一项对 Q1 的直接限制。对 $\theta>0$ 写
$$
 S_\theta(y)=\sum_{\gamma:0\to y}w_\theta(\gamma).
$$
若 $\alpha$ 有序，则对任意 $0<t<1$，以 $w_\alpha^{1-t}w_\beta^t$ 代替 $w_\theta$ 得到的核有指数衰减。事实上用 (1) 及 Hölder 在各长度上与较近的端点插值即可。故对任何位于有序区的中间温度，真实游走权不可能逐条被这种插值乘次指数因子支配，哪怕只对返回路要求该支配，因这会给出有限平均返回长度。尚待比较两温度重新分配路径后的总权，(5) 本身不能给出 [return.md 式 (3)](return.md) 的严格性。
