# 用有界总场从零场角图读出冻结符号的局部磁化

研究推导，待复核。取[邻域平均](box.md)的假设。给定 $a$ 后按零场圆周
$$
       \beta\sum_{ij}\sqrt{a_i a_j}\cos(\theta_i-\theta_j)
             +u\sum_i X_i^2+v\sum_i c_i^2,\qquad
           X_i=\sqrt{a_i}\cos\theta_i,\quad c_i=|\cos\theta_i|
$$
抽取 $c$，条件律记为 $\nu_{a,v}$。然后按 $r_i=\sqrt{a_i}c_i$ 做冻结符号，普通键 $\beta r_i r_j$，各点施加单位号场 $h$，记单位符号均值为 $m_i(r,h)$。取 $u>0$ 固定，$0\le v\le1$。

## 结论

设 $\lambda=\lambda_{0,q}^\Lambda$ 为无易轴且第二块减键 $0<q<\beta$ 的周期抽表律。对每个固定 $z>0$，可取边长充分大的固定立方体 $B$，使
$$
    \boxed{\quad
       \lambda\left[
       \left(\nu_{a,v}\frac1{|B|}\sum_{i\in B} r_i m_i(r,h)\right)^{-z}
                  \right]\le h^{-o(1)} .
          \quad}                                                     \tag{1}
$$
周期在固定 $h$ 后取充分大，结论对 $v$ 一致。内层已经按无场律抽取 $c$，有场只用于**之后**的冻结读数。因而不能把 $h^{-o(1)}$ 的结论解释成已控制两次抽表后的任意负矩。

## 测试场及角均值

取 $l=\lfloor h^{-1/3}\rfloor$，$B$ 定中心的半径 $l$ 盒记为 $U$，取
$$
            H_i=h\exp(-d(i,U))
$$
其中 $d$ 是周期格距。于是 $\sum_i H_i\le C$，邻点场比在固定正紧区间中，且 $B\subset U$。给定 $a$，在 $v=0$ 的角图施加场 $\sum_i H_i X_i$，用 $g_x(a;H)$ 记 $X_x$ 均值。令 $G_a(x,y)$ 为对应的零场纵向两点。有限图上有
$$
       c\sum_j H_j G_a(x,j)\le g_x(a;H)
                               \le\sum_j H_j G_a(x,j).
                                                                    \tag{2}
$$
下界用纵场指数展开留一次项，分母至多 $e^C$，零场纵向各单项式均值非负。上界用第一次通到场腿的分段，如[冻结小场](frozen.md#结论)。由[远距两点 (1)](pair.md#结论)，在 $q/2$ 的周期抽表律下，$G_a(x,j)$ 对 $j\in U$ 的负矩以某个小阶计至多为 $h^{-o(1)}$。这里先用有限自由小盒上的负矩，再按 Ginibre 增图。$x=j$ 可用 $G_a(x,x)\ge a_x/2$ 与单点密度界。故 (2) 及 Jensen 说明，在 $q/2$ 至 $q$ 整段上，每个 $x\in B$ 的 $g_x(a;H)$ 都以趋一概率大于任意固定正幂 $h^\epsilon$。

对 $M_B(a)=|B|^{-1}\sum_{x\in B}g_x(a;H)$ 原样用[邻域负矩 (1)](box.md#结论)。具体在[改变内盒的费用](box.md#改变内盒的费用)中，将留在 $D$ 内的末端场腿上界由 $h$ 改为 $\max_{i\in D} H_i$，它不超过壳上任意一个 $H_j$ 乘 $C_R$。壳上仍有 $m_j\ge c H_j\sqrt{a_j}$。在 $M_B$ 的初始可积界中 $B$ 上的场仍为 $h$。最后[反向水平带](band.md#从很低到不很高)对场的正下界无要求。因而在目标 $q$ 处有 $\lambda M_B^{-z}\le h^{-o(1)}$。

## 撤去抽表时的场

固定 $a,c$，在符号图只施加 $H_i r_i$，对符号场展开留一次项，与 (2) 同样有
$$
     r_x m_x(r,h)
            \ge c\sum_j H_j r_x r_j
                    \langle\sigma_x\sigma_j\rangle_{\beta r,0}.
$$
这里 $\beta r$ 指边强 $\beta r_i r_j$，首步用单位场 $h\ge H_i r_i$。对 $\nu_{a,v}$ 平均后，右边的带振幅二点恰为相应角图的零场二点，随 $v$ 不减，由 (2) 至少得 $c g_x(a;H)$。对 $B$ 平均即证 (1)。
