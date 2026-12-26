# 共用闭圈时两份真实场路的接触

研究推导，待复核。取[插入和移走](matching.md)的实配对及记号。把全部普通闭圈记为 $\mathcal C$，剩下的有向通场路合集记为 $\Xi$。两者都允许重数。分别写 $\ell_i$ 和 $u_i$ 为在点 $i$ 的访问次数，所以 $n_i=\ell_i+u_i$。在相同 $\mathcal C$ 下**独立**取第二份真实通场路合集 $\Xi'$。记
$$
   p_\gamma=\mathbb E[\#\{\Xi\text{ 中步列为 }\gamma\text{ 的路}\}
                                \mid\mathcal C],\qquad
   P_i=\mathbb E[u_i\mid\mathcal C]=\sum_\gamma v_i(\gamma)p_\gamma .
$$
和共同背景下的两次候选插入不同，这里两边都是归一化的真实条件律。实际只需共用整张 $\ell$ 表。

## 结论

仍令 $\Delta=Vh(M-hM')/4$。对任意 $L>0$，
$$
    \boxed{\qquad
      \Delta
      \le C e^L V M^4+
           \frac{C}{L}\sum_i\mathbb E P_i^2 .
         \qquad}                                                    \tag{1}
$$
还可以只用点集而非次数。写 $I_i=\Pr(u_i>0\mid\mathcal C)$，则
$$
             \Delta\le C\sum_i\mathbb E P_i I_i
                       \le C\sum_i\mathbb E P_i^2 .                 \tag{2}
$$
两式在全部固定 $N\ge2$ 下成立。由[真图上的标记 (6)](matching.md#真图上的两个标记)，$\mathbb E P_i\le C M^2$。若能做到 $\mathbb E P_i^2\le C M^4$，则 (2) 给 $M_\infty(h)\gtrsim h^{1/3}$，所用传极限见[周期磁化率的二分](../disorder/charge.md#从周期磁化率到下界)。这个二阶界还没有证明。

特别在[原幂同阶序列](bridge.md#按实际导数选择访问)上，$M=u^5,\ h\asymp u^{11}$，$M-hM'\gtrsim M$，平移及 (1) 给
$$
                \mathbb E P_i^2\gtrsim u^{16}\log(1/u).             \tag{3}
$$
因为可以取 $L=\lambda\log(1/u)$，任意固定 $0<\lambda<4$。因此只须在这样的序列上把 $\mathbb E P_i^2$ 控到 $O(u^{16})$ 就能排除同阶。

## 相同闭圈下的插入率

对任一候选路 $\gamma$ 置
$$
  \zeta_\gamma=b_\gamma(\ell),\qquad
  R_\gamma(\Xi)=b_\gamma(\ell+u)/\zeta_\gamma,\qquad
  T_\gamma(\Xi)=-\log R_\gamma(\Xi).
$$
按[单路插入 (3)](matching.md#配对路径与插入)，
$$
          p_\gamma=\zeta_\gamma\mathbb E[R_\gamma(\Xi)\mid\mathcal C].
                                                                    \tag{4}
$$
因为插入一条通场路不动任何旧闭圈，(3) 的测试可任意依赖 $\mathcal C$。条件通场路的律也能直接写出。若各步列的重数为 $m_\gamma$，其权正比于
$$
        \prod_\gamma \frac{1}{m_\gamma!}
                  \left(\frac{h^2}2\prod_{e\in\gamma}J_e\right)^{m_\gamma}
          \prod_i\frac{1}{2^{u_i}(N/2+\ell_i)_{u_i}} .
$$
这是在空通场路表上逐条使用 (3)，重复步列除去排列数。它只依赖 $\ell$。

将 $T_\gamma>0$ 的事件写为 $B_\gamma$，即 $\gamma$ 碰到至少一条真实通场路。由上升阶乘，
$$
    0\le T_\gamma(\Xi)
       =\sum_i\sum_{k=0}^{v_i(\gamma)-1}
             \log\left(1+\frac{u_i}{N/2+\ell_i+k}\right)
       \le \frac2N\sum_i v_i(\gamma)u_i .                           \tag{5}
$$
在 $\Xi$ 中选一条路，要求它碰到同一份图中的另一条真实路，所选路的总期望数至多 $C V M^4$，因为每对这样的路可在一个共同点各作一次标记。换成 (3) 的插入式，得到
$$
       \mathbb E\sum_\gamma\zeta_\gamma
                              R_\gamma(\Xi)\mathbf1_{B_\gamma}
                     \le C V M^4 .                                 \tag{6}
$$

## 有界选择与分档

在[差的平方 (5)](matching.md#插入和移走的差)中，选择 $\phi_\gamma$ 只依赖于 $\mathcal C$ 和步列。此时所有 $\nabla_\eta\phi_\gamma$ 为零，因而
$$
   \Delta\le
       \mathbb E\sum_\gamma p_\gamma(1-\phi_\gamma)^2
       +\mathbb E\sum_{\gamma,\eta} b_\gamma(n)b_\eta(n)
                      (1-R_{\gamma,\eta}(n))\phi_\gamma\phi_\eta .
                                                                    \tag{7}
$$
给定 $\mathcal C$，记 $a_\gamma=\Pr(B_\gamma\mid\mathcal C)$。在同一份真实图内，除去已经碰到别路的那些路，剩余的路在每个点至多有一条。以 $p_\eta^0$ 记未碰到别路的条件强度。取
$$
        \phi_\gamma=p_\gamma^0/\zeta_\gamma
                    =\Pr(B_\gamma^c\mid\mathcal C) .
$$
在第二项中两份 $\zeta\phi$ 都等于 $p^0$，且
$\sum_{\eta\ni i} p_\eta^0\le I_i$。故这一项至多为 $\sum_i\mathbb E I_i^2$。第一项由 $a_\gamma\le\sum_i v_i(\gamma) I_i$ 至多为 $\sum_i\mathbb E P_i I_i$，证明 (2)。

为得 (1)，保留同一选择，第一项至多
$$
        \mathbb E\sum_\gamma p_\gamma\Pr(0<T_\gamma\le L\mid\mathcal C)
        +\mathbb E\sum_\gamma p_\gamma\Pr(T_\gamma>L\mid\mathcal C).
$$
前者由 $p_\gamma\le\zeta_\gamma$ 和 (6) 至多 $Ce^L VM^4$，后者由 (5) 和 Markov 至多 $2\sum_i\mathbb E P_i^2/(NL)$。在 (7) 第二项，$0<-\log R_{\gamma,\eta}(n)\le L$ 的部分直接用真双路标记，至多 $Ce^L VM^4$。在其余有贡献的部分，用
$$
       \mathbf1_{\{-\log R_{\gamma,\eta}(n)>L\}}
                 \le\frac{2}{N L}\sum_i v_i(\gamma)v_i(\eta)
$$
和 $b_\gamma(n)\phi_\gamma\le p_\gamma$，上界为 $2\sum_i\mathbb E P_i^2/(NL)$。这就证明了 (1)。

## 还能保留的资料

在[记录匹配 (7)](matching.md#两个边缘都由真路径控制)中也能给每条路的记录添加整份 $\mathcal C$，插入不改变它，故筛选的开销完全不变。还可以要求所记录的邻域中，扣除所选路后的访问次数全来自闭圈。确实在真实图中，有另一条通场路进入该邻域的总标记质量至多 $CV |D| M^4$，由真双路标记逐位移求和即可。对 $|D|=o(u^{-4})$ 的同阶序列这只去掉消失比例的质量。这里没有把共用闭圈的两份条件独立样本，和在共同背景上受容量限制的匹配当成相同的对象。
