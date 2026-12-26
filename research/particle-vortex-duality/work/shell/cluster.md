# 贯穿簇的联合矩和两次换色

**有限图推导，待复核。** 用[共同换色](colour.md)和[第一矩](palm.md)的有限图。取任意非负表 $f_1,\ldots,f_k$，$F_{j,C}$ 表示簇 $C$ 上相应质量。令 $A$ 为按 $U_A V_A/T$ 抽取的真实横向 FK 簇，$T>0$。下文 $N$ 表初始实色配对上的贯穿条数。

## 奇次磁矩

写 $b(T)=\sqrt{1+2T}(1+1/(2T))^T$。对 $k\ge1$，
$$
 \boxed{\quad
   T\mathbb E_{uv}\prod_{j=1}^k F_{j,A}
       \le
      \begin{cases}
         b(T)\langle\prod_j X_{f_j}\rangle_h,& k\text{ 奇},\\
         (1+T)(1+1/T)^T\langle\prod_j X_{f_j}\rangle_h,& k\text{ 偶}.
      \end{cases}
       \quad}                                                       \tag{1}
$$
当 $k$ 为奇数时，右侧的磁矩还可上界为
$\sum_i m_{f_i}\langle\prod_{j\ne i} X_{f_j}\rangle_h$，只需指定一枚接到场端的腿并先抽取该路，再用 Ginibre 放回余图振幅。另有整函数式
$$
             T\mathbb E_{uv}\sinh(F_A)
                         \le b(T)\langle \sinh X_f\rangle_h
                        \qquad(f\ge0).                              \tag{2}
$$

在整路换色概率 $p$ 的表上，$Z_j$ 记有标簇的 $f_j$ 质量和。给定振幅和内部开边，展开 $\prod_j Z_j$，对某一簇分配至少一个因子时只付一次 $1-\operatorname{sech}(\sqrt p H_C)$。把它换成该簇给定这些资料后的符号矩，若该簇分得奇数个因子就付 $\tanh(\sqrt p H_C)$，偶数个则付一。因此
$$
            \mathbb E\prod_j Z_j
                       \le \mathbb E_p\prod_j Y_{f_j}.
$$
右端在实色路展开中，每枚插入接到场时给 $\sqrt p$，两枚插入直接相配给一。原场已整体旋转，所有场路两端内积仍为一，配分不变。$k$ 为奇数时至少一枚插入接到场。因此右端至多
$p^{(k\bmod 2)/2}\langle\prod_j X_{f_j}\rangle_h$。应用[无加项吸收](palm.md#吸收)，其中单路读数换成该路换色后的 $\prod_j F_{j,A}$，普通非负纵向磁矩仍可放大至初图。得到
$$
      T\mathbb E_{uv}\prod_j F_{j,A}
         \le p^{(k\bmod2)/2-1}(1-p)^{-T}\langle\prod_j X_{f_j}\rangle_h .
$$
优化给 (1)，按正级数求和给 (2)。

## 不同簇的阶乘矩

令 $S=\sum_C U_C V_C$。对所有整数 $k\ge1$，
$$
 \boxed{\quad
          \mathbb E\!\!\sum_{C_1,\ldots,C_k\ {\rm 互异}}
                               \prod_j U_{C_j}V_{C_j}
              \le\mathbb E (N)_k\le T^k .
        \quad}                                                      \tag{3}
$$
第一个不等号的左侧还等于原表有序选出 $k$ 条不同贯穿，只给它们换色，要求它们所处的 $k$ 枚横向 FK 簇也互异时的计数均值。尤其 $k=2$ 时，差值是两条不同贯穿共同换色后落入同一簇的计数均值。

为证，按概率 $p$ 给所有场路独立换色，$N_C$ 是当前内部开簇 $C$ 中已换色的贯穿数。该数的奇偶等于簇中 $u$ 型 $Y$ 场腿数的奇偶。由[有标条件律](colour.md#一张表上的连续换色)，给定内部开边和振幅，各簇奇偶独立，奇概率为
$$
       b_C(p)=\frac{\sinh(\sqrt p U_C)\sinh(\sqrt p V_C)}
                         {\cosh(\sqrt p H_C)} .
$$
确实同端场路给两枚同型腿，贯穿才给两种各一枚。于是若 $B$ 是 $N_C$ 为奇的簇数，
$$
        \mathbb E_p (B)_k =
         \mathbb E_p\!\!\sum_{C_1,\ldots,C_k\ {\rm 互异}}
                              \prod_j b_{C_j}(p).
$$
将两边除以 $p^k$ 再令 $p\downarrow0$。右侧趋于 (3) 左端。左侧只剩恰换 $k$ 条路、它们全是贯穿且分属互异簇的首项。有限图的场腿总数有全部指数矩，故换色条数超过 $k$ 的项除以 $p^k$ 后趋零。此即上述计数解释。最后的不等号来自相对角 Bernoulli 乘积。

## 整表权上尾的另一种读法

记 $S(p)$ 为共同换色图的 $S$，$\mathcal D$ 为其均值在 $p=0$ 的右导数。对原图上一条场路 $\gamma$，写 $S^\gamma$ 为只换这条以后的读数，则
$$
 \mathcal D=\mathbb E\sum_{\gamma\in\mathscr P}(S^\gamma-S(0))
                                 \ge0 .
$$
这里包括全部同端路。令 $J$ 为上述两条贯穿共同换色后属于同一簇的计数均值，则
$$
 \boxed{\quad
     \mathcal D+J=\tfrac13\,\mathbb E\sum_C
                          U_C V_C(H_C^2+U_C V_C),\qquad
        \mathbb E S^2\le \mathbb E(N)_2+\tfrac35\mathcal D .
       \quad}                                                       \tag{4}
$$
事实上 $\mathbb E_p\sum N_C=pT$，减去 $\mathbb E_p B$ 的差在二阶只有同簇的两条贯穿贡献，系数是 $J$，每个无序对贡献二。另有
$$
         b_C(p)=p U_C V_C
            -\tfrac13 p^2 U_CV_C(H_C^2+U_CV_C)+O(p^3).
$$
在当前图计算各读数，有限图上系数有共同上界，故求和后在 $p=0$ 展开得到首式。因 $H_C^2\ge4U_CV_C$，同簇平方和至多为 $3(\mathcal D+J)/5$，不同簇项为 $\mathbb E(N)_2-J$，得末式。式 (4) 仍含重着色对簇的影响。对单个体窗第一矩，[精确吸收](palm.md)已无需此项。
