# 经典密度核的迹范数与平方根纯态熵

设 $p$ 是两组记录的联合概率，$q_1,q_2$ 是任意参考概率。以

$$
 k=\frac{dp}{d(q_1\otimes q_2)}
$$

为从 $L^2(q_2)$ 到 $L^2(q_1)$ 的积分核。记 $T=\|k\|_{S_1}$，$d=\min(1,2\|p-p_1\otimes p_2\|_{\rm TV})$。总变差取事件差上确界。假设 $T<\infty$，当然 $T\ge1$。$\lambda_j$ 为**逐点开方**的核 $\sqrt{k}$ 的奇异值平方，按降序排列，总和一。则

$$
 \boxed{\quad
 \sum_{j>n}\lambda_j\le\min\left(d,\frac{C T}{\log^2(2+n)}\right),
 \qquad -\sum_j\lambda_j\log\lambda_j\le C'\sqrt{T d}.
 \quad} \tag{1}
$$

这也是联合律平方根纯态的纠缠熵上界。两端任一参考概率的改变不影响非零 Schmidt 系数，只须仍支配相应边缘。可在共同支配概率下乘密度比平方根等距嵌入来验证。若先给定记录 $M=m$，各个 $m$ 可选不同参考。平均熵上界可取 $C'\sqrt{\mathbb E T\,\mathbb E d}$。

## 将迹类分解变成单位球上的核

取实奇异展开 $k=\sum_i s_i f_i\otimes g_i$。令

$$
 a(x)=\Big(\sum_i s_i f_i(x)^2\Big)^{1/2},\qquad
 b(y)=\Big(\sum_i s_i g_i(y)^2\Big)^{1/2}.
$$

两者的二阶矩都为 $T$。把两个向量 $(\sqrt{s_i}f_i(x))_i,(\sqrt{s_i}g_i(y))_i$ 归一为 $u(x),v(y)$，零处取零。几乎处处由 Cauchy–Schwarz 有绝对收敛的表示

$$
 k(x,y)=a(x)b(y)z(x,y),\qquad z(x,y)=\langle u(x),v(y)\rangle\in[0,1].
$$

其中下界来自原核非负，未要求奇异展开的部分和为正。对所有非负整数 $j$，核 $\sqrt{a(x)b(y)}z(x,y)^j$ 的迹范数至多为 $\sqrt T$。事实上它是两个 Hilbert–Schmidt 算子之积，特征向量是 $\sqrt{a(x)}u(x)^{\otimes j}$ 和 $\sqrt{b(y)}v(y)^{\otimes j}$，各自的平方积分至多为 $\sqrt T$。零次幂用一维常向量。

## 开方的多项式

有次数 $m$ 的实多项式 $P_m$ 使

$$
 \sup_{0\le z\le1}|P_m(z)-\sqrt z|\le C/m,
 \qquad \sum_{j=0}^m |[z^j]P_m|\le C_0^m\quad(m\ge1).
$$

令 $2z-1=\cos\theta$，在 $0\le\theta\le\pi$ 展开 $\cos(\theta/2)$ 的余弦级数。两次积分分部给第 $j\ge1$ 项系数 $O(j^{-2})$，故绝对一致收敛且截尾误差如上。$\cos(j\theta)$ 关于 $z$ 的多项式由 $T_{j+1}=2(2z-1)T_j-T_{j-1}$ 给出，系数绝对和至多指数级。

令 $K_m=\sqrt{a b}\,P_m(z)$。上节给出

$$
 \|K_m\|_{S_1}\le C_0^m\sqrt{T},\qquad
 \|\sqrt k-K_m\|_{\rm HS}^2\le C T/m^2 ,
$$

后一项用 $(\int a)(\int b)\le T$。将 $K_m$ 截在秩 $n$，余下的 Hilbert–Schmidt 范数平方至多为 $C_0^{2m}T/n$。由最佳秩逼近，取 $m=\lfloor c\log n\rfloor$，$c$ 足够小，即得 (1) 中的对数尾，有限小 $n$ 由总和一补入。首项外质量由[乘积向量比较](collar.md)至多为 $d$。

最后分出首项，对其余项用正比于 $j^{-2}$ 的参考分布。由[秩尾积分](report.md)，

$$
 -\sum_j\lambda_j\log\lambda_j
 \le d\log(e/d)+2\int_0^\infty
       \min\big(d,C T/(1+t)^2\big)\,dt\le C'\sqrt{T d}.
$$

以 $d=0$ 时结论按零解释。

## 一道经典分隔壳

若 $L,H,R$ 依次成 Markov 链，且 $p_{LH}\le K_1 q_L\otimes q_H$、$p_{HR}\le K_2 q'_H\otimes q_R$，由[真实分隔壳的迹类界](../../ising-ii/compact.md)有 $T\le\sqrt{K_1 K_2}$。故在标准柱曲率一致有界的 XY 临界自由态，对有固定相对间隙的两片**经典**记录，联合律的平方根纯态有尺度一致的熵上界。若一端为半长 $L$ 的轴向细管，另一端在含整管的半径 $100L$ 方盒外，由[细管 (2)](../../ising-ii/tube.md)及其总变差版本，细管相对宽度 $h\to0$ 时该熵至多为 $C(\log(1/h))^{-1/4}$。这里不把多条细管的信息直接相加。

上述平方根纯态与完整平面纯态在两片上的混合边缘不同。在[开缝的两道测量](collar.md)中恰好需要前者，但要在已读 $M$ 后使用。此时若能给同一列上的平均 $T$ 与 $d$ 且 $(\mathbb E T)(\mathbb E d)\to0$，则两份条件纯态熵的要求即获满足。尚未从未条件化的壳比较推出此项。
