# 以随机探索控制后验协方差二次型

**条件定理，待复核。** 用[单时刻局部熵](entropy.md)的实验，要求一种逐样本的空间收缩。失效事件只按真实未条件概率计价。结论为[双向热同伦 (1)](hodge.md#数据和二次型)的**矩阵**版本，常数与盒数无关。因而不在同一时刻取整个区域的最坏对角块，也无需在不同精度上取联合指数矩。尚未证明所用的局部收缩。

## 空间假设

在自然盒上有最大度数 $d$ 的图，令 $\mathcal C$ 为给定全部报告后的信号协方差，信号已含精度的平方根。沿用 $V_i$，下标 $i,j$ 表空间盒。每份数据 $y$ 给出各点的开点概率 $p_i(y)\in[0,1]$。条件于 $y$ 后独立开点，强制 $i$ 开时，记含 $i$ 的开分支为 $S_i$，$\pi^y_i(j)=\Pr(j\in S_i\mid y)$。假设
$$
       \|\mathcal C_{ij}(y)\|_{\rm op}
                        \le C_0\sqrt{V_i(y)V_j(y)}\,\pi_i^y(j).
                                                                    \tag{1}
$$
取 $p_0>0$ 使 $d p_0\le1/4$。只须下列条件。

* 每点有 $p_i\le p_0+\mathbf1_{E_i}$，$E_i$ 只读固定邻域的报告，邻域重叠有界，$\mu(E_i)\le\eta$。
* $\sqrt{p_i}$、$\sqrt{1-p_i}$ 局部有弱一阶导数。令
$$
             G_i=|\nabla\sqrt{p_i}|^2+
                                |\nabla\sqrt{1-p_i}|^2 .
$$
  例如 $G_i\le C_1$。更一般只须任一确定点集 $T$ 上有
$$
      \int |u|^2\sum_{v\in T}G_v\,d\mu
             \le \tfrac14\int|\nabla u|^2\,d\mu+C_1 |T|\|u\|_2^2 .
                                                                    \tag{2}
$$
  梯度包含所有报告坐标。由[局部熵 (1)](entropy.md#一枚精度的结论)，$G_i$ 也可由固定邻域中的 $V_j$ 之和乘固定常数上盖。系数 $1/4$ 只是方便。

给定 $C_0,C_1,d$ 和几何，任一 $\sigma>0$，若 $\eta$ 足够小，则有常数 $A$ 使所有向量值光滑紧支函数 $u$ 满足
$$
       \boxed{\quad
        \int\langle u,\mathcal C u\rangle\,d\mu
                        \le \sigma\int|\nabla u|^2\,d\mu+
                                                A\int |u|^2\,d\mu .
       \quad}                                                      \tag{3}
$$
对 $k$ 形式的 $\mathcal C^{[k]}$，逐槽同式，右边乘 $k$。选择小于 $1/(4k)$ 的 $\sigma$ 即有热同伦所需界。

## 固定根的加权

因左边矩阵对称，先在 (1) 取两个方向的上盖中较小者，用
$$
       2\sqrt{V_i V_j}|u_i||u_j|
                              \le V_j|u_i|^2+V_i|u_j|^2 .
$$
于是只须对每个固定根 $i$ 及标量 $w$ 估
$$
            \int |w|^2 E_{\rm open}\left[\sum_{v\in S_i}V_v
                                                     \ \middle|\ y\right]d\mu .
                                                                    \tag{4}
$$
根 $i$ 的概率一，以广度优先顺序逐点看它的开分支及邻接闭边界，每点至多访问一次。用 $\tau$ 表一次完整记录，$S(\tau)$ 为开分支，$T(\tau)$ 为已访问的点集，含根。记 $q_\tau(y)$ 是该记录的概率，故
$$
             |T(\tau)|\le 1+d|S(\tau)|,\quad
         \sum_\tau q_\tau=1,\qquad
                      w_\tau=w\sqrt{q_\tau}.
$$
独立开点给一条导数恒等式，
$$
       \sum_\tau |\nabla\sqrt{q_\tau}|^2
              =\sum_\tau q_\tau\sum_{v\in T(\tau)\setminus\{i\}} G_v .
                                                                    \tag{5}
$$
确实对访问树每次分叉，若父节点的开方权为 $a$，两个子项微分平方和为 $|\nabla a|^2+a^2 G_v$，因为两开方系数的平方和为一。逐层相加即得 (5)，包括开点概率为零或一的区域，无需微分其对数。

写 $\mathcal D(w)=\int|\nabla w|^2 d\mu$，
$$
           L=\sum_\tau \mathcal D(w_\tau),\qquad
        M=\sum_\tau |S(\tau)|\|w_\tau\|_2^2 .
$$
先对 $w$ 用同一分叉恒等式，再将 (2) 用在每个已固定的 $T(\tau)$ 和 $w_\tau$，得
$$
       L\le\mathcal D(w)+\tfrac14 L+C_1(1+d)M.
$$
这里 $M\ge \|w\|_2^2$。直接移项可取 $L\le2\mathcal D(w)+2C_1(1+d)M$。所用函数虽可能仅有弱导数，在紧支上作普通磨光后用 Fatou 即可。

另一方面，除根外，在每个访问点真正抛掷开闭变量之前，是否访问该点已经确定。故
$$
     M\le\|w\|_2^2+d p_0 M
           +\sum_\tau\int |w_\tau|^2\sum_{v\in T(\tau)}
                                            \mathbf1_{E_v}\,d\mu .
$$
按[确定集合失效点数 (6)](entropy.md#固定邻域的失效)，末项至多 $\rho L+\rho(1+d) M$，其中 $\rho>0$ 任意，只须 $\eta$ 充分小。代回 $L$ 的界，故
$$
             M\le 2\|w\|_2^2+4\rho\mathcal D(w),\qquad
             L\le C_{d,C_1}(\|w\|_2^2+\mathcal D(w)).
$$

最后对每个 $S(\tau)$ 和 $w_\tau$ 使用 (1) 的[对角块二次型](entropy.md#一枚精度的结论)，(4) 便至多为 $\delta L+C_\delta M$。先选 $\delta$，再按 $C_\delta$ 选 $\rho$，可使梯度平方的系数小于 $\sigma/C_0$，从而证得 (3)。整个过程只对访问过的位置付费，若先在每个样本对所有根取最大值，就失去这个求和方式。

## 从局部直径过来

例如[共同赋值下的分支比较](cluster.md#逐步耦合)给
$$
        \|\mathcal C_{ij}\|_{\rm op}
                       \le C\sqrt{V_i V_j}\Pr_\theta(i\leftrightarrow j)^{1/2}
$$
其中失效点必开，其余点开率 $\theta$ 很小，端点可强制开启。取两份互相独立的开率 $\sqrt\theta$ 配置，交集有开率 $\theta$，交集中连通必在两份都连通。故只需开率 $\sqrt\theta$ 对应的一次幂，任意固定正幂也可通过取足够多份同理处理。去掉终点强制打开只损失 $\theta^{-1/2}$ 的常数。

假设失效由局部条件检测出，另有固定宽度的邻域事件仍具充分小的未条件概率。可把开率在两事件间按角度平滑，即 $p_i=\sin^2\theta_i$，$\theta_i$ 从 $\arcsin(\theta^{1/4})$ 增到 $\pi/2$。若过渡在报告的欧氏距离中有固定正宽，距离截断给 $\theta_i$ 一致 Lipschitz，从而有 (2)。此处的小概率门槛可依赖该宽度，不能把任意失效事件直接当作有这种邻域。
