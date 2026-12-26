# 一条真实场路上未削弱读数和两端削弱读数的分离

研究推导，待复核。沿用[二值半径记录](binary.md)。给定 $R$ 后，只在活动圆周的配对图中看真实场到场路径，把全部活动闭圈积分掉。两条指定场路若不相交，出现次数的条件协方差非负。由此在一条路径上同时比较原表和正反两种前缀，不要求两条独立样本余下的活动闭圈相同。

## 给定记录的场路

对每条真实场路独立公平定向，记 $p_\sigma$ 为给定 $R$ 的步列强度，$p_{\sigma,\tau}$ 为有序的不同路对强度。下标相等时也要求标记两个不同副本。分别以 $v_i,u_i$ 表示两条步列在 $i$ 的访问数，计入首尾。记 $w^v$ 为在各点施加 $T^{v_i}$ 后的表。则
$$
     p_\sigma=\frac{h^2}2\prod_{e\in\sigma}J_e\,
                      \frac{Z(w^v)}{Z(w)},\qquad
     \frac{p_{\sigma,\tau}}{p_\sigma p_\tau}
           =\frac{Z(w^{v+u})Z(w)}{Z(w^v)Z(w^u)} .
$$
和[按整张配对图插入场路](matching.md#配对路径与插入)一样，但其余配对全部求和，每个访问用[单点恒等式](binary.md#真实的软前缀损失)的 $t_n(Tw)=t_{n+1}(w)$。在所有 $p_\sigma p_\tau>0$ 的步列对上，
$$
     \boxed{\qquad
       \log\frac{p_\sigma p_\tau}{p_{\sigma,\tau}}
                    \le C\sum_i\frac{v_i u_i}{1+k_i}.
                  \qquad}                                         \tag{1}
$$
确实在一处略去常数，反复积分给
$$
        T^n w(a)=\frac{(1-a)^{k+n-1}}{2^n(k)_n}
                        \left(1+\lambda\frac{n+k a}{n+k}\right).
$$
其关于整数 $n$ 的对数二阶前差至少为 $-C/(1+k)$，上升阶乘的贡献为 $-\log(1+1/(k+n))$，括号中因子的对数用二阶导数即可。求和后 $T^{v+u}w/w$ 逐点至少为 $e^{-Cvu/(1+k)}(T^v w/w)(T^u w/w)$。两份乘子都是平方半径的不增函数，应用 FKG 得 (1)。

若 $\sigma=(x_0,\ldots,x_n)$，在访问 $p$ 处用 $\gamma_{p,-}$ 表示从 $x_0$ 到 $x_p$ 的前缀，$\gamma_{p,+}$ 从 $x_n$ 反向到 $x_p$，都只在抵达所选访问之前付 $T$。置
$$
   A_p^\pm=A_{x_p}^{\gamma_{p,\pm}},\qquad
   H(\sigma)=h\big(\langle S\rangle_w-\langle S\rangle_{w^v}\big)
             =\sum_p\kappa_{x_p}^{\gamma_{p,-}}
             =\sum_p\kappa_{x_p}^{\gamma_{p,+}} .
$$
记 $\mathbb E_{\rm path}$ 为以 $\mathbb E_R\sum_\sigma p_\sigma$ 除以 $VhM/2$ 的平均。用 (4) 的[前缀式](binary.md#真实的软前缀损失)在各次访问切开，有
$$
    P_i:=\sum_\sigma p_\sigma v_i
            =\tfrac12 P_i^R(m_i^\gamma)\asymp(1+k_i)A_i .
                                                                    \tag{2}
$$
同样在该式两侧乘入当前前缀的二次谐波，按[原幂同阶时的上界](binary.md#原幂同阶时的必要分离)计算，在同阶序列上有
$$
       \mathbb E_{\rm path}\sum_p(A_p^-+A_p^+)\le C,\qquad
       \mathbb E_{\rm path} H\ge c>0,\qquad
       \mathbb E_{\rm path} H^2\le C .                              \tag{3}
$$
说明末式。按一步递推在给定起点和当前表时取后续条件概率。此时剩余 $\kappa$ 之和的条件均值为 $1-h\partial_h\log m_i\le1$，因为磁化随场不减，后者由给定半径的 Ginibre 及半径 FKG 得到。每步 $\kappa\le C$。和式平方中对混合项先给定较早一步，用[余路条件均值](bridge.md#两个方向上的总量)相同的计算即得。

## 同一路上的三种读数

取同阶序列 $h\asymp u^{11}$，$M=u^5\to0$，$M-hM'\gtrsim M$。记 $L=\log(1/u)$，$b=(\log L)^{1/4}$，并在原始表上取集合
$$
          I=\{i:\sqrt L\,u^6\le A_i\le u^2,\quad
                                  b\kappa_i\le A_i\}.
$$
则存在固定 $c>0$，使
$$
 \boxed{\quad
   \Pr_{\rm path}\left\{
       H\ge c,\qquad
       \sum_p(A_p^-+A_p^+)\le 1/c,\qquad
       \sum_{p:x_p\in I} A_{x_p}\ge c L
                          \right\}\ge c .
        \quad}                                                       \tag{4}
$$
末项还可只求和满足 $A_p^-+A_p^+\le A_{x_p}/\sqrt L$ 的访问，常数略减。由 (2) 和[度数矩](binary.md#真实的软前缀损失)，在这个事件中还可要求 $\max_i v_i=o(L)$，见[真实路径上的局部度数](matching.md#两个边缘都由真路径控制)。实际上积分掉 $R$ 就回到原配对图的场路边缘，球面实配对中场路全在活动块，闭圈才可选其它颜色。

先固定 $R,\sigma$。给定一条真实场路后，余图的场路总均值由 $w$ 换到 $w^v$。于是
$$
       \tfrac12 p_\sigma H(\sigma)
                 = \sum_\tau (p_\sigma p_\tau-p_{\sigma,\tau}).
                                                                    \tag{5}
$$
右侧单项可负。令 $0<\alpha<4$ 固定。两路不交时不正。相交时若 (1) 左侧至多 $\alpha L$，用 $e^{\alpha L}p_{\sigma,\tau}$ 上估。令 $D_\sigma$ 为这批上界之和除以 $p_\sigma$。按[真实相交路对的四条场腿](matching.md#真图上的两个标记)，
$$
           \mathbb E_{\rm path} D_\sigma
                      \le C e^{\alpha L} M^4/(hM)=o(1).
$$
其余路对以 (1) 右侧除以 $\alpha L$ 作为指示函数上界。用 (2) 后，逐条路径有
$$
          \tfrac12 H(\sigma)
                  \le D_\sigma+\frac C L\sum_p A_{x_p}.              \tag{6}
$$

现在删去 $I$ 以外的位置。若 $A_i<\sqrt L\,u^6$，总费用的路径均值至多是 $C\sqrt L$，由 (2) 给出的平均访问数 $O(M/h)$。若 $A_i>u^2$，则按 (2) 和 $A_i^4\le E_i$，
$$
       \mathbb E_{\rm path}\sum_{p:A_{x_p}>u^2}A_{x_p}
            \le\frac C{hM}u^{-4}\mathbb E_0[(1+k_i)E_i]\le C .
$$
四次比较是给定半径后对二荷再用[角荷二次幂](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，乘回半径及 Jensen。取 $B=C_0 L/\log L$，$C_0$ 足够大。可先删去全部 $k_i>B$ 的位置，所耗均值趋零。确实[带荷度数](binary.md#真实的软前缀损失)中放大正交补边的论证给
$$
           \mathbb E_0[e^{t k_i} A_i]
                         \le M^2 \exp(C e^t+C t),\qquad t\ge1.
$$
每条正交补边额外乘 $e^{t/2}$ 即够，这里取宽松上界。取 $t=(\log L)/2$ 配合 (2)，吸收 $1+k_i$ 后得到所述删项。至 $k_i\le B$，由[未削弱表的平方和](binary.md#未削弱表的平方和)有
$$
       \mathbb E_{\rm path}\sum_{p:A_{x_p}< b\kappa_{x_p},\ k_{x_p}\le B}
                             A_{x_p}
              \le\frac{C B b^2}{hM}\mathbb E_0\kappa_i^2=o(L).
$$
代回 (6)，用 (3) 的一二阶矩和 Markov 即得 (4)。最后删去 $A_p^-+A_p^+>A_{x_p}/\sqrt L$ 的访问，在 (4) 的事件上总共少至多 $\sqrt L/c$。

(4) 限制的是**相同路径**。其两端累计的实际损失为常数级，未削弱的二次谐波却须累积至少对数级，而且这一大数可全部放在两种削弱都显著降低二次谐波的位置。尚未控制这一类位置沿路径的总量。
