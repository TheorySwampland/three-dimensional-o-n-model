# 一对正负窗可以各自有很大的自配

**研究推导，待复核。** 任意有限零场铁磁单位球面图，固定有限 $N\ge2$。这是[小相关磁窗的经验矩](../slow/array.md)的两窗版本。用于单点二次谐波时，在一个平移块中只展开一个符号方向。不同块可以独立选符号，因而不用对单点的同块正负自配作估计。

## 不同的两组窗

记 $z=s^1+\mathrm i s^2$，$V(P,Q)=\langle z_P\bar z_Q\rangle$。给 $k$ 对非负窗 $P_i,Q_i$，允许窗相互重叠。假定
$$
          V(P_i,Q_i)\le C,\qquad
          V(P_i,Q_j)\le C k^{-40}\quad (i\ne j).
$$
置
$$
 \begin{aligned}
     Z(p,q)&=\left\langle
               e^{\sum_i(p_i z_{P_i}+q_i\bar z_{Q_i})}\right\rangle,\qquad
     Z_i(p_i,q_i)=\langle e^{p_i z_{P_i}+q_i\bar z_{Q_i}}\rangle .
 \end{aligned}
$$
存在 $a>0$ 仅依赖 $C$，使充分大的 $k$ 时，在复多盘
$\max_i(|p_i|,|q_i|)\le a$ 内
$$
 \boxed{\qquad
        Z\ne0,\qquad
        \left|\log Z-\sum_i\log Z_i\right|\lesssim_C k^{-6}.
       \qquad}                                                       \tag{1}
$$
对数在零处取零。这里没有要求 $V(P_i,P_i)$ 或 $V(Q_i,Q_i)$ 有界。

说明对[稀疏表在零源的矩阵](../slow/array.md#稀疏表在零源的矩阵)及其后复化的改动。缩小所有窗后可以假设 $C=1$。固定 $0\le q_i\le1$，记 $g_{ij}=V(P_i,Q_j)$，$\eta=k^{-40}$，$b_i=\sum_j g_{ij}q_j$。对于 $K_{ij}=-\partial_{p_i}\partial_{p_j}\log Z$，在 $p=0$ 有
$$
     K_{ij}=b_i b_j-\tfrac12
           \langle z_{P_i} z_{P_j}(\textstyle\sum_l q_l\bar z_{Q_l})^2\rangle.
$$
由[四个标签的三角式](../../large-charge/labelexchange.md#三角不等式)，
$$
     \sqrt{\langle z_{P_i}z_{P_j}\bar z_{Q_i}\bar z_{Q_j}\rangle}
              \ge \sqrt{g_{ii}g_{jj}}-\sqrt{g_{ij}g_{ji}} .
$$
确实在四个格点上将三角式乘相应的四窗权的平方根，再取二阶范数。故异位四点至少为 $g_{ii}g_{jj}-2\eta$。于是
$$
         0\le K_{ii}\le b_i^2,\qquad 0\le K_{ij}\lesssim k\eta
                                                         \quad(i\ne j).
$$
下界用固定反端时的同号 Rayleigh。由[行和微分比较 (4)–(5)](../slow/array.md#实稳定多项式的一项微分界)，在固定的小负立方体 $-a_0\le p_i\le0$ 上 $Z$ 无零，异位 $K$ 的行和至多 $C'k^3\eta$。混合偏导逐坐标积分得
$$
         |\log Z-\textstyle\sum_i\log Z(p_i e_i,q)|\lesssim k^4\eta .
$$
把各项中 $q$ 换成 $q_i e_i$ 时，$p_i^l$ 的配分系数至多改变
$(b_i^l-(g_{ii}q_i)^l)/l!$，由同号逐次上界即可。因此取对数后的总误差仍至多 $C'k^4\eta$。

对任意 $h,h'\in[0,1]^k$，一元式 $Z(w h,h')$ 是非负系数负根多项式的紧一致极限，故在 $|w|\le a_0/2$ 内对数的模至多 $C'k$。这里根倒数绝对值的和由一次系数控制，取极限时允许有非负线性指数。对 $Z_i$ 的和也一样。沿[实区间传到复盘的截断](../slow/array.md#从一条实线到复多盘)，在 $|w|\le a_0/256$ 上对数差至多 $C'k^{-8}$。其 $w^l$ 系数是 $(h,h')$ 的 $2l$ 次齐次多项式。由该处的一元 Chebyshev 比较，延拓到所有 $2k$ 个复单位盘至多付 $C_1^{2l}$。再用 Cauchy 并缩小半径求和即得 (1)。这里用到总荷平衡，使 $w$ 的每次幂对应两组源各自的一次幂。

## 每一块只取一次的高矩

令 $d$ 为固定正整数。现在每一块 $j$ 允许一组带索引 $u$ 的窗对 $(P_{ju},Q_{ju})$。假定同一对的交叉响应至多 $C$，不同块间**任取两枚窗**的 $V$ 至多 $C k^{-40}$。对实权 $\sum_u |a_{ju}|\le C$、$0<c\le1$ 置
$$
       D_j=\frac1c\sum_u a_{ju}\Re\big(z_{P_{ju}}^d\bar z_{Q_{ju}}^d\big),
                   \qquad Y_j=D_j-\langle D_j\rangle .
$$
对任意固定 $m\ge1$，$k$ 充分大时，
$$
  \boxed{\quad
       \left\langle\left|\frac1k\sum_jY_j\right|^{2m}\right\rangle
           \lesssim_{C,d,m} (kc)^{-2m}
                      + k^{-m}\max_j\langle |Y_j|^{2m}\rangle .
        \quad}                                                      \tag{2}
$$
最后一项允许先在一块内用其它方法估计。

为证，先看 $P(t)=\langle\prod_j(1+tY_j)\rangle$。每块独立选一对窗，概率与 $|a_{ju}|$ 成正比，再以相同概率决定是否互换这对窗。保留系数的符号和该块的绝对值和，成为某个实系数 $b_j$，$|b_j|\le C$。系数全零的块用 $b_j=0$。于是 $P(t)$ 是下列量对选择的平均，
$$
    \left\langle\prod_j
        \left(1+\frac{tb_j}{c}
                (z_{P_j}^d\bar z_{Q_j}^d-m_j)\right)\right\rangle,\qquad
         m_j=\langle z_{P_j}^d\bar z_{Q_j}^d\rangle .
$$
$m_j$ 为实数。给定选择，定义
$$
   \mathcal L_j F
       = F(0,0)+\frac{tb_j}{c}
            \left(\partial_{p_j}^d\partial_{q_j}^d F(0,0)-m_j F(0,0)\right).
$$
上式即用 $\prod_j\mathcal L_j$ 作用于 $Z$。泛函 $F\mapsto\mathcal L_j(Z_jF)$ 在常数一上的值是一，在 $p_j^l q_j^h$ 上，若 $l+h\ge1$，其值 $b_{lh}'$ 的模至多 $C_{d,C}|t|/c$，且 $l>d$ 或 $h>d$ 时为零。这用 $Z_j$ 的同号系数上界即可。固定 $a'=a/2$，对 $|t|\le a''c$ 取 $a''$ 足够小，上述泛函即在两个半径 $a'$ 的圆周上用概率积分，密度相对均匀角度为
$$
         1+2\Re\sum_{\substack{0\le l,h\le d\\l+h>0}}
             b_{lh}'(a')^{-l-h}e^{-\mathrm i(l\theta+h\psi)} .
$$
因此由 (1) 对 $Z/\prod_j Z_j$ 的模界，$|P(t)|\le2$。对 $t$ 取 Cauchy，得
$$
                    |\langle e_{2m}(Y)\rangle|
                               \le 2(a''c)^{-2m},
$$
其中 $e_l$ 为初等对称式。这一式尚未包含任何同块的重复。

最后对任意实数表 $y$，写 $S=\sum y_j$，$B^2=\sum y_j^2$。由 Newton 恒等式，
$$
          |S|^{2m}\le 2(2m)!\,e_{2m}(y)+C_m B^{2m}.
$$
事实上 $(2m)!\,e_{2m}$ 的首项为 $S^{2m}$，其余每项均含一个或多个阶数 $l\ge2$ 的幂和，每个幂和的模至多 $B^l$。逐项用 Young 吸收至多半份 $S^{2m}$ 即得。取期望，代入 $B^{2m}\le k^{m-1}\sum_j |Y_j|^{2m}$ 得到 (2)。
