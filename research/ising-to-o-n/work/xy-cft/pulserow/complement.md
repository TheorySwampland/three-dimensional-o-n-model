# 一张有限读数的两端对偶

**研究推导，待复核。** 延用[信息增量](strict.md)的记号。先给出有限全矩阵因子的互补熵恒等式，再用一张纯辅助表使结论适用于保幺完全正读数。这里不要求原真空在各代数上忠实，也不假定测试代数自身由逐级嵌套的全矩阵因子生成。

## 两行的正交分解

令 $F=M_n$ 作用于 $\mathbb C^n$，$A$ 为 $\mathcal H$ 上的冯诺依曼代数，$\xi=\sum_i e_i\otimes\psi_i$ 为 $\mathbb C^n\otimes\mathcal H$ 中单位向量。两端的真空均用这一向量。则
$$
                 I(F:A)+I(F:A')=2S(\xi_F).                         \tag{1}
$$
$A'$ 取在 $\mathcal H$ 上。证明只需[相对熵二次式](../action/information.md#相对熵二次式)。取联合态 $f$ 和参考 $\mu=\operatorname{tr}_n\otimes\omega_A$，其中矩阵迹归一，记二次式为 $q_A(u)$。按每个列标 $j$ 将联合测试 $Z$ 分开，令 $a_i=Z_{ij}^*$。则 $q_A(u)$ 为以下上确界对 $j$ 之和，
$$
 \sup_{a_i\in A}\left[
    2\operatorname{Re}\Big\langle\sum_i a_i\psi_i,\psi_j\Big\rangle
    -\Big\|\sum_i a_i\psi_i\Big\|^2
    -t\sum_{i,k}\|a_i^*\psi_k\|^2\right],
                   \qquad t=u/n .
$$
换言之，它是 $(\psi_j,0)$ 投到下列实线性闭空间的投影范数平方之和，
$$
      \overline{\left\{
          \left(\sum_i a_i\psi_i,(\sqrt t\,a_i^*\psi_k)_{i,k}\right)
                                    :a_i\in A\right\}} .
$$
将 $A$ 换为 $A'$，交换第二项数组的行列并添一负号，换 $t$ 为 $1/t$，这两张图正交，且其和包含每个 $(\psi_j,0)$。

下面证明最后的满性。置 $\mathcal L=\mathbb C^n\otimes\mathcal H\otimes\mathbb C^n$，
$$
    M=M_n\bar\otimes A\otimes1,\qquad
    \alpha=\sum_i e_i\otimes\psi_i\otimes e_1,\quad
    \beta=\sum_k e_1\otimes\psi_k\otimes e_k .
$$
在 $\mathcal L\oplus\mathcal L$ 中取实闭包
$$
    G=\overline{\{(a\alpha,\sqrt t\,a^*\beta):a\in M\}},\qquad
    J=\overline{\{(b\beta,-t^{-1/2}b^*\alpha):b\in M'\}} .
$$
两者实正交，因为 $a,b$ 对易。对 $x_j=(e_1\otimes\psi_j\otimes e_1,0)$ 求投影时，$a$ 只须保留第一行，其余行只在第一槽增加正交分量。$b$ 在末矩阵上的第一行也同理。于是两个投影恰给上述两行的极值。

若 $(v,w)\perp_{\mathbb R} G$，同时对 $a$、$ia$ 计算得
$$
                \langle v,a\alpha\rangle
                   =-\sqrt t\,\langle a^*\beta,w\rangle .
$$
令 $e,f_0$ 分别投到 $\overline{M\alpha},\overline{M\beta}$，它们在 $M'$ 中。在两空间间定义
$$
       T(a\alpha)=-\sqrt t\,a f_0 w .
$$
与 $c\beta$ 配对得到 $\langle c\beta,T(a\alpha)\rangle=\langle c e v,a\alpha\rangle$ 对全部 $c\in M$ 成立，故良定且可闭，闭包仍记 $T$，有 $T^*(c\beta)=c e v$。在输入的正交补上取零。此闭算子与 $M$ 的每个酉交换。因而 $T_m=T\,1_{[0,m]}(|T|)$ 属于 $M'$，$T_m\alpha\to-\sqrt t\,f_0w$，$T_m^*\beta\to ev$。取 $b=T_m^*$ 知 $(ev,f_0w)\in J$。若 $(v,w)$ 还与 $J$ 正交，就有 $ev=0$。每个 $x_j$ 的第一分量都在 $M\alpha$，故 $x_j\in G\oplus J$，满性得证。

由此
$$
                      q_A(u)+q_{A'}(n^2/u)=1.
$$
在第二个相对熵积分中换元，两个积分之和为
$$
    \int_0^\infty\left[1-(1+u)^{-1}-(1+n^2/u)^{-1}\right]\frac{du}{u}
                          =2\log n .
$$
分别用[归一化迹参考](../modular/matrix.md#单个乘积参考)换回互信息，得 (1)。

## 从辅助槽返回原测试代数

给定 $P\subset Q$、$X\subset Q'$，写 $d_X(P)=(P\vee X)'$。设有正规保幺完全正映射
$$
      k_i:\mathcal B(\mathcal H)\longrightarrow M_{n_i},\qquad
      J_i:M_{n_i}\longrightarrow X
$$
使 $J_i k_i$ 在一个有界强星生成表上及该表的伴随、两种平方上逐项强星趋于恒等。亦可对每个固定的有限测试表用网。准确说，只要有[共同有限输出 (4)](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)的以下两种逼近即可。

* $X$ 的一组生成元 $x$ 都有一致有界的矩阵 $x_i$，使 $J_i(x_i),J_i(x_i^*x_i),J_i(x_ix_i^*)$ 分别强星趋于 $x,x^*x,xx^*$。
* 每份保幺完全正测试 $\Phi:M_d\to X$ 能用同一族矩阵的保幺完全正后处理 $\phi_i:M_d\to M_{n_i}$ 逼近，即 $J_i\phi_i\to\Phi$ 逐矩阵单位强星。

则有 [Ising 的单向对偶](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordGain.lean#L43)
$$
           \boxed{\quad
                 c(d_X(Q),d_X(P);X)\le c(P,Q;X).
                 \quad}                                             \tag{2}
$$

先把 $J_i$ 作有限纯辅助槽上的扩张。具体地，取 Choi 矩阵正平方根的列，组成一列等距矩阵 $V=(V_1,\ldots,V_{n_i^2})^{\mathsf T}$，使 $V^*(a\otimes1_{n_i})V=J_i(a)$，各块属于 $X$。为使总槽数为 $n_i$ 的倍数，可另添 $n_i$ 个零块，将这列放在 $n_i(n_i+1)$ 个槽中，原输入槽取最后一块。于是 $V$ 的像同原输入槽正交，交换这两份子空间、在正交补上恒等给出矩阵酉 $W$，其块全在 $X$。记 $E_i$ 为原空间到最后输入槽的等距，$F_i$ 为用 $W$ 共轭 $M_{n_i}\otimes1_{n_i+1}$ 所得全矩阵因子，$\pi_i$ 为对应表示。则
$$
          E_i^*\pi_i(a)E_i=J_i(a),\qquad
             F_i\subset X\bar\otimes\mathcal B(\mathbb C^{n_i(n_i+1)})
$$
用自然槽次序读取。真空取 $E_i\Omega$。$P,Q$ 均张量恒等，不再写出。

令 $P_i'=(P\vee F_i)'$，$Q_i'=(Q\vee F_i)'$，这里撇号表示新空间上的整份对易子。把 $F_i$ 抽作第一张矩阵因子，在另一槽上对 $P,Q$ 分别用 (1)，得
$$
 I(F_i:P_i')-I(F_i:Q_i')
       =I(J_i:Q)-I(J_i:P)\le c(P,Q;X).                             \tag{3}
$$
对左边同作后处理 $\phi_i$，差不增，见[有限槽的后处理](../fixed/edge.md#从一份近最优输出控制全部输出)。

只须说明 $I(\pi_i\phi_i:P_i')\to I(\Phi:d_X(P))$，$Q$ 同理。下界取 $d_X(P)\otimes1\subset P_i'$，用固定对侧的有限输出连续性。对上界，$B_i\in P_i'$ 一致有界时 $E_i^*B_iE_i$ 的每个弱极限点都在 $d_X(P)$。对 $P$ 的对易直接成立，对 $X$ 用第一种逼近给
$$
              \pi_i(x_i)E_i-E_ix\longrightarrow0
                  \quad\text{逐向量，伴随生成元同理}.
$$
平方展开即可。故可把 $x$ 在压缩的矩阵元中从一侧移到另一侧。对相对熵二次式中各个有界矩阵测试取相同的压缩及弱极限，线性项中还须严格处理 $\pi_i\phi_i$ 未必保持原槽的问题。

为此，在左边的互信息中先将 $P_i'$ 内的近最优矩阵测试取极限。它的压缩 $b$ 及平方压缩 $b_2$ 都在 $d_X(P)$，且 $b_2\ge b^*b$，另一种平方同理。与 $\pi_i\phi_i(a)$ 相乘时，需有
$$
       E_i^*B_i\pi_i\phi_i(a) E_i
                  \ \rightharpoonup\ b\Phi(a) .                    \tag{4}
$$
这可要求后处理满足更强的逐项实现
$$
             \pi_i\phi_i(a)E_i-E_i\Phi(a)\to0
                               \quad\text{逐向量}.
$$
它正是[共同输出证明](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)中对 Choi 平方根用生成元多项式作逼近再正补足的结论，使用的等距就是 $E_i$ 和表示 $\pi_i$。为明确这一点，先对生成元及伴随用前一式，固定有界多项式保持该性质。目标 Choi 平方根先按 Kaplansky 取有界多项式的强星逼近，矩阵端对每份固定多项式按统一目标范数作连续函数截断。截断前的界可依赖这份多项式，仍可先过 $i$ 极限。以所得平方根形成正 Choi 矩阵，以 $T$ 表对角和，按 $\max(1,T)^{-1/2}$ 在左右归一化并把差额均分到对角。固定多项式时全用有界连续函数演算，保持逐向量实现；多项式趋于目标时 $T\to1$ 强。取有限向量表逐步精化便得所需后处理及 (4)。所以不需从单纯的输出强收敛推出乘积强收敛。

由 (4) 和平方压缩不等式，按[有限输出二次式的上界](../modular/matrix.md#单个乘积参考)得所需上界。具体地，每个 $u>0$ 上确界可取范数至多 $d/(2\sqrt u)$ 的联合矩阵测试，对沿上极限的一份表取压缩弱聚点；二次项的负号给上界，积分的两尾由 $d^2$ 倍支配统一控制。固定紧区间的二次式为一致有界凸函数，故也适用于网。代入 (3) 再遍历 $\Phi$ 得 (2)。

## 有限费用传递相对闭性

若 $P$ 满足 $d_X^2(P)=P$，$Q$ 与 $X$ 对易，$P\subset Q$，且 $\Omega$ 对 $P,X$ 循环，假设
$$
                         c(d_X(Q),d_X(P);X)<\infty .
$$
则
$$
                              \boxed{ d_X^2(Q)=Q .}                 \tag{5}
$$
确实 $Q\subset d_X^2(Q)$，故 (2) 用两次及[同一测试的链式公式 (1)](opening.md#一条收敛引理)给
$$
 \begin{aligned}
 c(P,Q;X)+c(Q,d_X^2(Q);X)
   &=c(P,d_X^2(Q);X)\\
   &\le c(d_X(Q),d_X(P);X)\le c(P,Q;X).
 \end{aligned}
$$
可从有限量中相减。于是[二元严格性](strict.md)给 (5)。这里用到的共同输出在上文构造中可对多张 Choi 矩阵同时取得。对照 [Ising 的相对闭性传递](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordTransport.lean#L75)。
