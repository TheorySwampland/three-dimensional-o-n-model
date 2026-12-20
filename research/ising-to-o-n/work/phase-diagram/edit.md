# Q1　跨温度重采样须改动线性多个位置

对[游走权](return.md)记
$$
 R_\theta(v)=d_\theta(v)\prod_i D_N(v_i),\qquad
 \mathfrak d(v,v')=\sum_i
     \left|\frac1{N+2v_i}-\frac1{N+2v'_i}\right|.
$$
$R_\theta$ 是有限位置改维后的配分比极限。对固定 $0<\alpha<\beta$，定义
$$
 s=\log(\beta/\alpha),\qquad
 \Lambda(\gamma)=\log\frac{w_\beta(\gamma)}{w_\alpha(\gamma)}
 =s|\gamma|+\log R_\beta(v)-\log R_\alpha(v).
$$

**命题。** 存在 $c,C>0$，使任意满足 $\Lambda(\gamma)\le-c l$、$\Lambda(\gamma')\ge c l'$ 的两路（长度 $l,l'$，访问记录 $v,v'$）对任意格点平移与立方对称的组合 $T$ 都满足
$$
 \boxed{\quad s(l'-l)+C\mathfrak d(v,Tv')\ge c(l+l').\quad}          \tag{1}
$$
若两温度均有序，取任意耦合的[无限访问前缀](prefix.md)，分别长 $l,l'$。以上两个前提同时成立的概率至少为 $1-C'(e^{-cl/2}+e^{-cl'/2})$，常数可依赖两温度。特别当 $l=l'$，即使对齐方式按看过两路之后再选，访问次数不同的位置也至少有 $2Nc l/C$ 个，因每个位置对距离贡献至多 $1/N$。这对任意次序重排和无界的单点重复访问都适用。

**证明。** 在有限周期图改维后，写 $q_i=N+2v_i$，点 $i$ 的总度数为 $2n_i$，直接用球面幂矩分母得
$$
 \frac{R_{\theta,n}(v+\delta_i)}{R_{\theta,n}(v)}
  =\mathbb E_{\theta,n}^{[v]}\frac{q_i}{q_i+2n_i}.
$$
其上界为一。对接触 $i$ 的全部耦合同时取对数导数，再条件于其它自旋，得
$$
 \mathbb E_{\theta,n}^{[v]}2n_i
 =\mathbb E_{\rm spin}^{[v]}\left[
    \theta s_i\cdot\sum_{j\sim i}s_j\right]\le (6\theta)^2/q_i ,
$$
其中点积只用前 $N$ 个坐标。末步是单自旋公式 $f_q(t)\le t/q$，见[删点递推](walk.md)。由 Jensen 及 $\log(1+x)\le x$，
$$
 -(6\theta)^2/q_i^2\le
 \log R_\theta(v+\delta_i)-\log R_\theta(v)\le0 .
$$
这里已令周期边长趋于无穷。利用
$$
 q^{-2}\le\frac{1+2/N}2\left(\frac1q-\frac1{q+2}\right)
$$
沿每一坐标依次改变记录，得到 $\log R_\theta$ 关于 $\mathfrak d$ 的 Lipschitz 常数至多 $18(1+2/N)\theta^2$。由平移与格对称不变性，$\Lambda(\gamma')-\Lambda(\gamma)$ 的上界正是 (1) 左边，可取 $C=18(1+2/N)(\beta^2+\alpha^2)$ 作距离系数。前提的概率由[指数分离](overlap.md)及[前缀估计](prefix.md)式 (5) 的证明给出，减小 $c$ 即可。对所有 $T$ 不需要并集估计。

## 无序边界也能用的形式

若 $\beta$ 是有序集的边界点，则[边界定理](../continuity/boundary.md)和[游走恒等式](return.md)给
$$
 \sum_{l\ge0} M_\beta(l)=\infty,\qquad
 M_\beta(l)=\sum_{|\gamma|=l,\,x_0=0} w_\beta(\gamma).
$$
所以有任意大 $l$ 满足 $M_\beta(l)\ge l^{-2}$。在这些长度取 $\beta$ 的全部终点游走按 $w_\beta/M_\beta(l)$ 抽取，仍有 $\Lambda(\gamma')\ge c l$，例外概率至多 $C' l^2 e^{-c l/2}$。这是[变温补偿式 (5)](overlap.md#对变温补偿的限制)的应用。与任一有序 $\alpha<\beta$ 的等长前缀任意耦合，得到相同的线性改动要求。故排除重入若采用重采样方案，即使只想在潜在右端点的这条长路子列上保住质量，也须容许空间访问记录的广泛变化。这个障碍不排除改动线性多个位置的耦合。
