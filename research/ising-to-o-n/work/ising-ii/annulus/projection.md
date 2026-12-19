# 球面投影的定位与树图单点比较

## 结论

取 $S^{N-1}$ 上的均匀概率，$N\ge3$。设有限树上各点有任意实外场，均在同一 $k$ 维空间内，$1\le k\le N-2$。边为任意非负铁磁点积耦合。记 $u_i\in\mathbb R^k$ 为自旋在外场空间的投影，$Z_i$ 为任一单位正交方向的分量。则
$$
\|\operatorname{Cov}(u_i)\|_{2\to2}\le\langle Z_i^2\rangle .
\tag{1}
$$
更一般地，若 $g$ 是单位球内的实 $1$-Lipschitz 函数，则
$$
\left|\operatorname{Cov}(g(u_i),u_i)\right|\le\langle Z_i^2\rangle .
\tag{2}
$$
特别在 $O(4)$ 的二维场下，这给出[力矩问题](../torque.md)式 (5) 的所有树图同点情形。任意正负场均可。以下没有证明不同端点的协方差上界。

## 球内的不等式

令 $n=N-k\ge1$，$u\in\mathbb R^k$，$|u|<1$。设 $f$ 为正的连续对数凹函数，在闭球上有界。用密度
$$
p(u)\propto f(u)(1-|u|^2)^{n/2-1}.
$$
这是按 $f$ 加权的球面投影。则
$$
\left|\operatorname{Cov}(g(u),u)\right|
\le\frac{\mathbb E(1-|u|^2)}n
\qquad(\operatorname{Lip}(g)\le1).
\tag{3}
$$

### 一维

在 $(-R,R)$ 中，取基准密度 $(R^2-t^2)^{n/2-1}$。对其乘可积的非负对数凹因子并归一化，允许支撑为子区间。记所得律为 $\nu$。则
$$
\operatorname{Var}_\nu(t)\le \mathbb E_\nu (R^2-t^2)/n.\tag{4}
$$
取基准密度的指数倾斜 $\nu_b\propto e^{bt}(R^2-t^2)^{n/2-1}$，令 $b$ 满足两律均值相同。这由严格正的均值导数及 $b\to\pm\infty$ 的端点极限保证。似然比 $d\nu/d\nu_b$ 对数凹，故其至少为一的区域为区间。若两律不等，设该区间端点为 $a,c$，则 $(t-a)(t-c)(d\nu-d\nu_b)\le0$，从而 $\nu$ 的二次矩不超过 $\nu_b$ 的二次矩。固定均值下只需证 $\nu_b$ 的 (4)。此律是半径 $R$、环境维数 $n+1$ 的球面上单点线性外场给出的投影。沿场方差不超过任何正交分量的二次矩，由[单点球面公式](transverse.md#单点公式)得到。后者正是 (4) 右侧。

### 定位到一条弦

若 (3) 失败，选择单位向量 $v$ 使 $v\cdot\operatorname{Cov}(g(u),u)$ 过大。减去 $g(0)$，有 $|g|\le1$。为处理 $n=1$ 的边界奇性，可以先用
$f_\delta(u)=f(u)\exp[-\delta/(1-|u|^2)]$，$\delta>0$，它仍为对数凹函数。取 $\delta$ 充分小，支配收敛使严格反例仍在。以下以修改后的密度 $p$ 计算，延拓至球外为零后连续。

令 $m=\mathbb E(v\cdot u)$，则以下两函数的积分都严格为正，
$$
p(u)\left[g(u)(v\cdot u-m)-(1-|u|^2)/n\ \pm (v\cdot u-m)\right].
$$
由 [Kannan、Lovász、Simonovits 定位引理](https://www.renyi.hu/~miki/KannanLovSimIso.pdf#page=3)，存在一条线段和一个非负仿射函数 $l$，使乘 $l^{k-1}$ 的两条线积分仍为正。$k=1$ 时直接用原区间。令 $\mu$ 表示该线段上密度正比于 $p l^{k-1}$ 的律。两式同时为正给出
$$
\mathbb E_\mu[g(u)(v\cdot u-m)]>
\mathbb E_\mu[(1-|u|^2)/n]+|\mathbb E_\mu(v\cdot u)-m|.
$$
因 $|\mathbb E_\mu g|\le1$，故减去均值后仍严格违反 (3)。

写直线为 $u=u_0+t w$，$|w|=1$，$u_0\perp w$。取 $R^2=1-|u_0|^2$。线段上的附加权 $f_\delta l^{k-1}$ 及区间限制一起给出对数凹因子。因此 (4) 适用。用两个独立副本之差表示协方差，得到
$$
|\operatorname{Cov}_\mu(g(u),v\cdot u)|\le \operatorname{Var}_\mu(t)
\le\mathbb E_\mu[(1-|u|^2)/n],
$$
矛盾。这证明 (3)。

## 球面传递保留对数凹性

现在再要求 $n\ge2$。在球面上写 $s=(u,Z,U,\ldots)$，对边强 $J\ge0$ 定义
$$
(\mathcal T_J f)(y)=
\int_{S^{N-1}}e^{J(y\cdot u+\sqrt{1-|y|^2}\,Z)}f(u)\,ds .
$$
则 $\mathcal T_J f$ 仍是单位球上的对数凹函数。

事实上，记 $r=\sqrt{1-|y|^2}>0$。以被积权重归一化，沿 $w\in\mathbb R^k$ 二次求导，
$$
\partial_w^2\log\mathcal T_J f=
J^2\operatorname{Var}\left(w\cdot u-\frac{w\cdot y}{r}Z\right)
-\frac{J\langle Z\rangle}{r}
\left(|w|^2+\frac{(w\cdot y)^2}{r^2}\right).
$$
在 $Z,U$ 平面整体旋转分部积分，得 $\langle Z\rangle=Jr\langle U^2\rangle$。把 $(u,Z)$ 一起看作 $k+1$ 个活动分量，投影律是相应球面投影乘对数凹权 $f(u)e^{J(y\cdot u+rZ)}$。由 (3) 取线性 $g$，其协方差矩阵不超过 $\langle U^2\rangle I$，故上式非正。边界由连续性处理。

在树上以待检验点为根，从叶子往上逐层积分。每一步先把子树传来的函数与该点的线性场指数相乘，再施以 $\mathcal T_J$。因剩余 $n$ 个坐标有共同旋转不变性，亲点在这些坐标上的方向可取为 $Z$，所以上式恰是这一步的积分。叶子的场指数对数凹，乘积和传递都保留此性。根处投影遂满足 (3)，得到 (1)、(2)。

在有环图上消去一个顶点通常产生依赖多个相邻自旋的权重，此时上述单输入的传递不足。即使在树上，若取两个不同点，条件均值作为投影坐标的梯度还含 $1/r$ 型项，不能直接把 (2) 的 Lipschitz 常数替换为两个端点之间的横向传递。
