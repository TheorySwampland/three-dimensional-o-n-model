# 从两端配对到定向判别

本页给出[四副本比较](../triality/identity.md)的一个充分条件。它只用非负计数，代价是需要控制同一定向上的两类有色流。沿用[平方三角](cone.md)的 $n_i,W_i$。以下固定 $M$，全部估计可取任意非负的图权求和。边集 $S$ 也表示翻转这些边的群元素。先区分两种卷积。

## 无向边分拆

定义
$$
(A\diamond B)(M)=\sum_{S\subset M}A(S)B(M\setminus S).
$$

$n_0$ 表示真空定向数。令 $N_{ab}$ 为散度 $a-b$ 的定向数，配对 $i=ab|cd$ 时记 $P_i=N_{ab}\diamond N_{cd}$，另两个配对同理。给两组带源定向做和差得到 $P_i=n_j n_k$，这里和以下没有卷积号的乘积均为逐图相乘。由[平方三角等式](cone.md)，

$$
A_i:= W_i\diamond n_0 = W_i\sum_\ell W_\ell-W_jW_k,
\qquad P_i=A_i+2W_jW_k.                                        \tag{1}
$$

所以各 $A_i$ 非负。有标签 $i$ 的单张图加入一张真空图后仍可依总图作如下判别。把总图 $M$ 归给 $W_i(M)$ 最大的标签，并依序打破同分，记为 $I(M)$。令 $D_0=\sum_{j<k}W_jW_k$，则

$$
\sum_{i\ne I(M)} A_i(M) \le 3D_0(M),\qquad
\sum_{i\ne I(M)} P_i(M) \le 5D_0(M).
\tag{2}
$$

第一式用 $A_i\le3W_i W_{I(M)}$。第二式再加 (1) 中的差额。定义 $D_0$ 时下标 $0$ 不代表真空，这里它是两配对分歧权重。以下 $\mathbb E$ 总是固定图上的均匀特征平均，$\mathcal D$ 的约定同[四副本页](../triality/identity.md)。

固定标签 $1$，把 $M$ 分成四个部分 $E_0,E_1,E_2,E_3$，选择 $E_0$ 上散度 $q_1$ 的定向及 $E_1,E_2,E_3$ 各自的真空定向。所有这样的选择权重为一。给 $E_0$ 赋予随机标签 $I_0\in\{2,3\}$，概率各为 $W_i(E_0)/n_1(E_0)$。对每个 $r=1,2,3$，用 $I(E_0\cup E_r)$ 预测 $I_0$。据 (2)，每次判错的总质量不超过

$$
3(D_0\diamond n_0\diamond n_0)(M)
=\frac34\mathbb E\mathcal D.
\tag{3}
$$

最后的恒等式由 $n_i^2=n_i\diamond n_0$ 与 Parseval 得到。具体地，$X_i=v_i^2$ 的逆变换为 $n_0(S)n_i(M\setminus S)$，故 $\mathbb E X_iX_j=(n_0^2\diamond(n_i n_j))(M)$，而 $2\sum_{i<j}n_i n_j-\sum_i n_i^2=4D_0$。这样即使端点或标号重合，三个预测仍在同一样本上以总错误质量至多 $9\mathbb E\mathcal D/4$ 保持一致。

## 固定定向的四种颜色

令 $f_i(\epsilon)=1_{B\epsilon=q_i}$，$v_i=\widehat f_i$，使用符号群 $\{\pm1\}^M$ 上不归一化的卷积 $*$。给定 $B\epsilon=q_1$，令

$$
R_j(\epsilon)=(f_1*f_j*f_j)(\epsilon),\qquad j=1,2,3.
$$

把 $f_1$ 对应的定向和 $\epsilon$ 比较，可得

$$
R_j(\epsilon)=\sum_{S\subset M:\ B\epsilon|_S=0} n_0(S)n_j(M\setminus S).
\tag{4}
$$

上式限制指只对 $S$ 中边求散度。具体地，第一份定向和 $\epsilon$ 反向的边集为 $S$，这一份由 $S$ 唯一确定。由四向逐边乘积为一，另两份定向在 $S$ 上相反，在其余边上相同。因此 $R_1\le R_2+R_3$。

这也有直接四色流解释。固定总方向 $\epsilon$，每边在该方向上取四种颜色之一。对 $R_1$，第一个颜色散度 $q_1$，其余颜色无源。对 $R_2,R_3$，把正端 $a,b$ 各与负端 $c,d$ 中一个配对，两种不同颜色分别承载两对端点所需的散度，其余颜色无源。选定其中一对散度 $u$ 时取 $2u-q_1=q_j$。四个方向行中第一行是 $\epsilon$，其余三行按四阶 Hadamard 矩阵取相应的颜色符号，即双射到上述群卷积。特别地，$R_1$ 的各配置正是 (3) 中四部分样本按总方向 $\epsilon$ 分类的结果。

对 $R_1$ 样本先给 $T=E_0\cup E_1$ 抽新标签 $I_T\in\{2,3\}$，概率各为 $W_i(T)/n_1(T)$，随后仅观察总方向 $\epsilon$。由 (4)，此时 $I_T=2,3$ 的两种质量为

$$
\frac{R_1+R_3-R_2}{2},\qquad
\frac{R_1+R_2-R_3}{2}.
$$

这是因为固定 $S=E_2\cup E_3$，对已定向且平衡的 $S$ 做两色分解有 $n_0(S)$ 种，对总方向已定且净源 $q_1$ 的余图做两色分解有 $n_1(T)$ 种。此处不把 $I_T$ 和 $I_0$ 等同。固定总方向后的条件质量一般不能用无向卷积 (1) 代替。

## 传回 Walsh 估计

置 $t=\mathbb E X_1(X_2+X_3)$，$\lambda=\mathbb E X_1^2$，$\mu=\mathbb E (X_2-X_3)^2$。由 (4) 得 $\lambda\le t$，且
$$
\mu=\sum_{S\subset M}n_0(S)^2(n_2(M\setminus S)-n_3(M\setminus S))^2\le\lambda,
$$
因为 $|n_2-n_3|\le n_1$。选 $g=f_1\operatorname{sgn}(R_2-R_3)$，令
$$
b'=\sum_{B\epsilon=q_1}|R_2(\epsilon)-R_3(\epsilon)|
=\mathbb E\,\widehat g\,v_1 (X_2-X_3).
$$

由 $|g|\le f_1$ 逐项展开四重卷积得到 $\mathbb E\widehat g^4\le\lambda$。两次 Cauchy–Schwarz 给出

$$
(b')^2\le\mathbb E[X_1|X_2-X_3|]\ \mathbb E[\widehat g^2|X_2-X_3|]
\le\mathbb E[X_1|X_2-X_3|]\sqrt{\lambda\mu}
\le t\,\mathbb E[X_1|X_2-X_3|].
$$

因此
$$
\boxed{
\mathbb E\min_{i<j} X_i X_j
\le \mathbb E X_1\min(X_2,X_3)
\le t-b'
=2\sum_{B\epsilon=q_1}\min(R_2(\epsilon),R_3(\epsilon)).
}
\tag{5}
$$

中间一步用 $0\le b'\le t$ 和 $(t-(b')^2/t)/2\le t-b'$。$t=0$ 时左端为零。

## 剩余问题

式 (3) 给的是看见两种颜色的并图时，标签很少相互冲突。式 (5) 需用总定向，且看不到颜色。可用的优化是把 (4) 中给 $T=M\setminus S$ 所抽的标签与在 $2,3$ 中选取 $W_i(T)$ 最大者的预测比较。无条件误差由 $\sum n_0(S)^2 n_1(T)\min(W_2(T),W_3(T))\le\mathbb E\mathcal D/2$ 控制。由上面的两种质量公式，在固定总方向 $\epsilon$ 后预测这个标签的最小错误总质量，恰是
$$
\sum_{B\epsilon=q_1}\min(R_2,R_3)-\frac12(t-\lambda).
$$

若能把它控制为 $O(\mathbb E\mathcal D)$，则足以得到四副本比较。仅仅从 (3) 不能推出这一步，因 (3) 中观察者仍知道哪些边属于 $T$。这是明确的未证条件。
