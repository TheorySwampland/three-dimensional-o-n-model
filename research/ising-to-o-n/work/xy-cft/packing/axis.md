# 一条慢线与任意大的其余特征值

**实变量引理，研究推导待复核。** 取[受控速度方程 (1)](scale.md#按位移尺度展开受控方程)。这里只用
$$
            |v'+Sv|\le C(w^2+r^{-8}),\qquad
                   \|S'\|\le C(w+r^{-8}),\qquad S^{\mathsf T}=S .
$$
在任意子段 $J$ 上设有尺度 $\lambda\downarrow0$，满足
$$
 \begin{gathered}
    r\ge c/\lambda,\qquad \sup_J |v|/\lambda^2\to0,\\
    \text{$S/\lambda$ 有一条实单线，特征值一致趋零，其余特征值模至少 $c$。}
 \end{gathered}                                                       \tag{1}
$$
$c>0$ 固定，允许不存在其它特征值。假定单线的单位向量可以持续定向到一致趋于固定的 $e$。则在 $J$ 及其所有子段 $[a,b]$ 上有
$$
      \boxed{\quad
         \int_a^b w\,dt\le
             (1+o(1))|\langle x(b)-x(a),e\rangle|+o(\lambda).
            \quad}                                                    \tag{2}
$$
不限制快特征值的上界，也不假设快谱簇是同一组坐标。若所有特征值模至少 $c$，则整段 $\int_J w=o(\lambda)$。

## 两向估计的统一性

用 $\sigma=\lambda(t-\inf J)$，$W=v/\lambda^2$，$D=S/\lambda$，以点表示 $\sigma$ 导数，$T'$ 为新段长。置 $K=\min(\lambda^{-5/8},(\sup|W|)^{-1/8})$，$f=(K+\min(\sigma,T'-\sigma))^{-8}$。可假定 $W$ 不恒零。按[缩放两端](../occupation/restrict.md#在一段相对于根的大小固定的弧上)，
$$
             |\dot W+D W|\le C'(|W|^2+f),\qquad
                    \|\dot D\|\le C'(|W|+f).
$$
正快、负快、慢三个谱投影的导数模至多 $C_c\|\dot D\|$。确实对易式在瞬时特征基中微分，投影内外的矩阵元只需除以两个不同簇的特征值差，两对角块由投影恒等式为零。投影可先在每一时刻的邻域用围道局部取出，局部绝对连续足够。取每簇初始标架，以投影 $P$ 的交换子 $[\dot P,P]$ 作正交传输，得遍及全段的标架，标架导数有同一上盖。无需固定一枚逆矩阵覆盖所有快特征值。

在此标架中写 $W=Q u+F$，$u$ 是慢坐标，$\lambda_0$ 是相应特征值。无慢簇时取 $u=0$。因正负快簇分别向一侧衰减至少 $e^{-c\sigma}$ 所给的速率，按[两端卷积 (5)–(6)](../mobility/axis.md#谱隙外的两向控制)得
$$
     |F|\le C_c(|u|^2+f),\qquad
       |\dot u+\lambda_0 u|\le C_c(|u|^2+f),\qquad
              |\dot\lambda_0|\le C_c(|u|+f).
$$
首项的证明中只用慢特征值比指数权小，以及 $e^{-c s}\sup|W|\le C_c (K+s)^{-8}$，不出现快谱上界。末式直接用 $\dot\lambda_0=Q^{\mathsf T}\dot D Q$，未给标架导数乘快特征值。于是[标量两端 (3)](../comparison/stop.md#结论)给 $\int |u|\le|\int u|+O(K^{-6})$，积分取在任一子段。$\int|F|\le o(1)\int|u|+o(1)$，$Q=e+o(1)$，再乘 $\lambda$ 即得 (2)。无慢簇时同样直接得所述小量。
