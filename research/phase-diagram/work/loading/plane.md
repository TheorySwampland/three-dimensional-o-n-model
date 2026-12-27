# 三分量的真实平面上盖及两种分量数的冻结后果

研究推导，待复核。沿用[四分量上盖](slope.md)的 $\beta,q_*,M,\gamma,K$，现在 $N=3,4$，活动块一直是二维，另一块有 $N-2$ 个分量。记 $\lambda_q$ 为 $(\gamma,K,h)=(\beta,\beta-q,0)$ 的平面平方长度表在偶周期的任一局部聚点。给定此表后，$\mathfrak m(a;t,h)$ 是在全格上取自由穷竭，只给活动角加边强 $t r_i r_j$ 及场 $h r_i$ 时的 $r_0\cos\theta_0$ 均值。

## 结论

若 $M(\beta,\beta-q_*,0)=0$，$0<q_*<\beta$，则固定 $0\le q<q_*$、$1<p<3/2$，存在常数 $c,\rho>0$，使
$$
 \boxed{\begin{aligned}
    M(\beta+c[\log(1/h)]^{-1/p},\beta-q,h)
                                      &\le h^\rho,\\
   \max\!\left\{m_*(\beta+b),\
           \lim_{h\downarrow0}\lambda_q \mathfrak m(a;\beta+b,h)\right\}
       \ \le\ M(\beta+b,\beta-q,0)&\le \exp(-c b^{-p}).
 \end{aligned}}                                                      \tag{1}
$$
范围为充分小的正 $h,b$。不预设任何温度属于发散集。特别可取 $q=0$。对 $N=3$，这次削弱的是余下的**一根轴**；冻结后测的是圆周，不能把[冻结符号的幂次下界](../resample/order.md)当作这里的下界。后者选择的活动块只有一根轴。

## 单个被动符号时的逆矩

三分量上的格条件可用条件角、符号的 Ginibre 和 Griffiths，所有单点条件密度均相对 $\nu(du)=\tfrac12(1-u)^{-1/2}du$ 一致上下有界。令 $a$ 按实际 $(\gamma,\beta-q,h)$ 表律 $\lambda^h_q$ 抽取，$g(a)$ 为同一活动模型给定表后的任一点磁化，$0<h\le1$。对非负紧参数，要求所有普通键在正紧区间内。则
$$
        \lambda^h_{q_2}(g^{-d})\lambda^h_{q_1}(g^d)\le1,
              \qquad 0<d\le c(q_2-q_1),\quad q_2>q_1.              \tag{2}
$$
列出[正矩转负矩](../enhancement/negative.md#低端的幂测试)在此所需的变化。在活动条件图上仍有
$$
 0\le u\partial_u\log g\le C,\qquad
        \partial_u g(u,w)\le C\partial_v g(v,w)
             \quad(u\le1/3,\ 1/3\le v\le1/2)
$$
其中 $u$ 为一个 $a_i$，$w$ 为其余表。只用圆周图的[一条标记路](../disorder/band.md#读一条带标记的路)及[局部正系数 (4)](../disorder/sprinkle.md#辅助的径向权)。令 $\xi$ 为 $a_i$ 的边缘，$F=\operatorname{sgn}(z)g^z$，$0<|z|\le c_0$。用阈值分解 $\operatorname{Cov}(F,\log a_i)$，阈值核为 $k(u)=\operatorname{Cov}_\xi(\mathbf1_{\{a_i>u\}},\log a_i)$。在 $u\le1/4$ 仍有 $k(u)\lesssim u(1+|\log u|)$，且该段的 $d\xi/du\asymp1$。在 $u\ge1/4$，上下两部分的对数均值差有界，坐标均值差有正底，故 $k$ 至多为用 $a_i$ 代替其对数时的常数倍。

令 $f(u)=E[F\mid a_i=u]$。在小端，$f'$ 的显式导数部分至多为 $C u^{-3/2}[f(1/2)-f(1/3)]$，用上述两条局部界按 $g(1/2,w)-g(1/3,w)$ 是否小于 $g(1/2,w)$ 的一份固定比例分开，见所引[低端的幂测试](../enhancement/negative.md#低端的幂测试)。条件活动配分的导数项由[相对密度 (4) 后的比较](../disorder/sprinkle.md#辅助的径向权)至多付 $C[f(1/2)-f(u)]$。这些界乘 $k(u)$ 积分只付 $C\operatorname{Cov}(F,a_i)$。被动部分则恰为
$$
      \sum_{j\sim i}\frac{\beta-q}{2(1-u)}
          \operatorname{Cov}_{u}(F,-H_{ij}),\qquad
            H_{ij}=E[Z_i Z_j\mid a] .
$$
式中 $Z$ 是单根被动坐标。条件协方差非负，积分后由全协方差及格条件只付 $C\sum_{j\sim i}\operatorname{Cov}(F,-H_{ij})$。后者又能支付 $C\operatorname{Cov}(F,a_i)$，由[标量比较 (2)](../axis/comparison.md#标量比较)取 $-F$。因此仍有
$$
       \operatorname{Cov}(F,\log g)
                       \le C\sum_{ij}\operatorname{Cov}(F,-H_{ij}) .
$$
首步用 $C\sum\log a_i-\log g$ 递增。按[穿过零阶矩](../enhancement/negative.md#穿过零阶矩)在 $q,z$ 平面过零积分即得 (2)。

## 真实上盖及冻结

三分量用[被动符号的次数尾](sign.md#结论)代替活动边上界及被动下界。由此[真实升温的区间](slope.md#真实升温的区间)中第一份有限周期比较保持不变。(2) 给该证明在更大周期使用的负矩。其余涉及实际半径的步骤只用格条件、单坐标中段的正底及两块的单调方向。假设处的[无场空间平均](../enhancement/shelf.md#无场的空间平均)也保持，跨面用的是实际 $X,Y$ 的高斯差核，$Z$ 的同类核仍正定，零模用活动场压强。最后[沿路传递](../thermal/segment.md#两张有序圆周图)均在给定表后的圆周上。这给出 (1) 第一行及末个指数界。

对两种 $N$，真实平面半径表随增大 $\gamma$、增大 $h$、减小 $K$ 各自随机上升。给定表后的活动均值对表本身递增。于是有限周期上原表冻结后用 $\beta+b,h$ 的均值至多为真实的 $M_\Lambda(\beta+b,\beta-q,h)$。要得到无限自由角图的上界，只在任意固定盒读冻结均值，由增图它不超过周期读数。先送周期至给定聚点，再用体压强右割线上估，最后按单调性送固定盒至全格。现在撤场，凸性保证沿正侧的极限是零处右导数。原模型 $m_*$ 的比较由减小 $K$ 的单调性直接得到。这样只从真实上盖即可取得冻结结论。
