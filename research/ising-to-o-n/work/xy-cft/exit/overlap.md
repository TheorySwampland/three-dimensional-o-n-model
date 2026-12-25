# 各用同一场的两份样本即可作切口比较

**研究推导，待复核。** 在[两份报告拼接](splice.md)中，跨场切口 $Q\otimes P$ 可换成 $P\otimes P$ 和 $Q\otimes Q$，代价是先在逐点增大的几何中作不要求速率的检验。这里两份样本的**输入**同律，仍需在该输入上比较两个模型的局部条件密度。没有把错配密度当成匹配概率。

## 一个重叠量

设 $P,Q$ 等价，$L=\log(dQ/dP)$，$D=L(Y)-L(Y')$，$\gamma=P\otimes P$，$\tau=Q\otimes Q$。记
$$
      o(P,Q)=\int \min(dP,dQ)=1-\|P-Q\|_{\rm TV},
       \qquad
      e=\mathbb E_\gamma(1\wedge D^2)+\mathbb E_\tau(1\wedge D^2).
$$
若 $o(P,Q)\ge a>0$，则
$$
 \begin{aligned}
      \int(1\wedge L^2)(dP+dQ)&\le C_a e,\\
                      o(P,Q)&\ge1-C_a\sqrt e .                     \tag{1}
 \end{aligned}
$$
此外对任意 $C=C(Y,Y')$ 和 $|F|\le1$，
$$
 \begin{aligned}
   \left|\mathbb E_Q F-\mathbb E_P F
           -\tfrac12\mathbb E_\gamma[(F(Y)-F(Y'))C]\right|
      \le C_a\big[e+\mathbb E_\gamma C^2+
                       \mathbb E_\gamma(1\wedge|D-C|)\big].          \tag{2}
 \end{aligned}
$$

只需证 $e$ 足够小时的情形。先将 $Y'$ 按共同部分 $\min(dP,dQ)$ 积分，知有 $b$ 使
$$
       \int (1\wedge |L-b|^2)(dP+dQ)\le 2 e/a .
$$
令 $G=\{|L-b|\le1\}$。两份律的补集质量都是 $O_a(e)$，且
$$
     Q(G)=e^b\left(P(G)+O_a(\sqrt e)\right)
$$
由 $|e^x-1|\le C|x|$ 于 $[-1,1]$ 得出。因此 $b=O_a(\sqrt e)$，得 (1) 首式。以 $\int(\sqrt{dP}-\sqrt{dQ})^2$ 作中间量或在 $G$ 直接积分即得次式。

另一方面，对 $F'=F(Y')$ 有
$$
    \mathbb E_Q F-\mathbb E_P F
                 =\tfrac12\mathbb E_\gamma[(F-F')(e^{L(Y)}-e^{L(Y')})].
$$
在 $G\times G$ 内，两个指数差与 $D$ 的差至多为 $C(L(Y)^2+L(Y')^2)$，积分为 $O_a(e)$。把 $D$ 换成 $C$，若 $|D-C|>1$，用 $|D|\le 2$ 及 $1+|C|^2$ 估计；否则直接付 $|D-C|$。在补集上，指数项的代价由两份补集质量控制，$C$ 项用 Cauchy。这给出 (2)。特别只在 $\gamma$ 上要求一次余量的精度，另一侧只须有较小的截断方差。

## 逐点传递重叠

现在 $P,Q$ 为两个加独立标准高斯噪声后的整表律，格点信号 $X_i$ 为双分量。假设在两份模型中均有 $\mathbb E |X_i|^2\le B$ 于每点，$B\ge1$ 固定。任选一种逐点增加至全表的顺序，对前 $j$ 点的两个边缘分别计算 $e_j$。若
$$
                          \max_{j\le n}e_j=o(1),                     \tag{3}
$$
则充分晚时 $o(P,Q)\ge1/2$，不要求 (3) 的小量乘 $n$ 仍趋零。

事实上若前一批的重叠至少为 $1/2$，以它们共同的最小测度积分。删掉任一份模型在这批数据下预测下一点信号平方大于 $8B$ 的事件，总共至多删 $1/4$。剩下至少 $1/4$ 的测度上，两份下一点报告密度都在单位圆盘内至少为
$$
       (2\pi)^{-1}\exp[-(1+8B)] .
$$
这是先条件于此前的全部读数，再对下一点的高斯混合用 Jensen 及 $|y-X|^2/2\le |y|^2+|X|^2$。于是增加一步后的重叠至少为只依赖 $B$ 的 $a_B>0$。立即用 (1) 和 (3)，就恢复至至少 $1/2$。从空表开始即可归纳。此处若不给任何起始重叠或传递条件，两份几乎互斥的分布也可各自有很小的 $e$。

## 所需的局部估计

沿用[拼接切口 (2)–(4)](splice.md)的 $C_i,D$ 以及[有噪格胞](noisy.md)的 $p,d,\epsilon,\eta,n$。对任一前缀表，$D,C_i$ 一律在该表重新计算，记
$$
       b_\mu^2=\mathbb E_{\mu\otimes\mu}\left(\sum_i C_i\right)^2,
       \qquad
       r_\mu=\sum_i\mathbb E_{\mu\otimes\mu}
                  [1\wedge|\partial_i L(V)-C_i|],\quad \mu=P,Q .
$$
则 $e\le C_0(b_P^2+b_Q^2+r_P+r_Q)$，由截断三角不等式即得。只需在前缀上有
$$
         \max_{j\le n} \left(b_P^2+b_Q^2+r_P+r_Q\right)_j=o(1),
$$
在整表上有
$$
    r_P+r_Q=o(d),\qquad
    \sup_i\big(\|C_i\|_{L^p(\gamma)}+\|C_i\|_{L^2(\tau)}\big)
                              \le C_* d\,\epsilon^{-\eta/4}.         \tag{4}
$$
因为整表上 $n^2 d^2\epsilon^{-\eta/2}=o(d)$，(2) 与[单点换值 (2)](splice.md)给同一协方差和，故有[格胞余量 (1)](noisy.md)。不同前缀允许不同的拼接顺序；前缀只用于传递重叠。若能以其它方法直接给整表重叠一个正下界，就可舍去前缀及信号二阶界。

给定正下界时，(4) 的 $r_Q$ 还可改成 $\mathbb E_\tau[1\wedge|D-\sum_i C_i|^2]=o(d)$。甚至对 $Q$ 只用 $e$ 中对应的一项 $o(d)$，不必和 $P$ 使用相同的局部近似。实际困难仍是混合了两份样本的输入上，比较固定点的长表和短表对数增量。
