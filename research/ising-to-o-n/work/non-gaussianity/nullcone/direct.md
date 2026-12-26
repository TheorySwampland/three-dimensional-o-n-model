# 固定两端的臂数再添任意多条直连桥

**研究推导，待复核。** 在[三组零方向](triangle.md)的有限零场铁磁单位球面图上取 $N\ge3$。改进[两点间的直达线比较](../replica/through.md#另一组指定桥全部连同一对点)，外臂各在何处结束的**数目**可以保留，常数与所加直连条数无关。允许任意多非负端窗。以下普通桥用复磁腿的单位 $G(i,j)=\langle z_i\bar z_j\rangle$，$z_i=s_i^1+\mathrm i s_i^2$。每条桥比单实轴单位多因子二。

## 带编号的外臂

固定两个点 $i,j$，$a,b\ge0$，$l=a+b$，给定 $l$ 个非负端窗 $f_1,\ldots,f_l$。对 $S\subseteq\{1,\ldots,l\}$，$|S|=a$，从 $f_d$ 各开一条指定普通桥，$d\in S$ 时到 $i$，否则到 $j$。全部桥使用相同的时间预算，记未归一测度 $\Lambda_S$，余表记为 $q$。记含实际半径的荷关联和初图的值为
$$
      K_{c,q}=\langle z_i^c\bar z_j^c\rangle_q,\qquad
      K_c=K_{c,\mathbf1},\qquad c=0,1,2,\ldots .
$$
有
$$
 \boxed{\qquad
       \sum_{|S|=a}\int K_{c,q}\,d\Lambda_S
                      \le C_{ab} K_c\sum_{|S|=a}|\Lambda_S|,
 \qquad C_{ab}=\frac{l^l}{a^a b^b\binom la}.
       \qquad}                                                       \tag{1}
$$
零次幂取一。常数至多为 $C\sqrt{1+\min(a,b)}$，用 Stirling 界即得。一侧没有外臂时常数为一。右端的质量可以按平面荷计算，
$$
       \sum_{|S|=a}|\Lambda_S|=\frac1{a!b!}
                \left\langle z_i^a z_j^b\prod_{d=1}^l\bar z_{f_d}
                \right\rangle .                                    \tag{2}
$$
若全部窗相同，可以在 (1) 两边同时只取同一份 $S$。窗不同时，未主张对指定 $S$ 仍有相同常数。

尤其当 $a=b=1$、$f_1=w,f_2=f$ 时，
$$
    \boxed{\qquad
       \int K_{c,q}\,d(\Lambda_{ij}+\Lambda_{ji})
                 \le 2 K_c\, \langle z_i z_j\bar z_w\bar z_f\rangle .
            \qquad}                                                 \tag{3}
$$
对照[四分量的两个正交平面](../replica/pairmass.md#有限图)，该处常数为一。(3) 对三分量不再需要两点向同窗响应可比，高分量也无需振幅格条件。

## 提取臂数

取 $B=z_i,\ C=\bar z_j,\ A_d=(e_1+\mathrm i e_3)\cdot s_{f_d}$。令
$$
       F_h(t)=\left\langle \prod_{d=1}^h A_d
                    (1+t(yB+zC)/L)^L\right\rangle ,
$$
这里 $y,z>0$，$L\ge l+2c$ 为正整数。按[逐个加同方向的腿](triangle.md#逐个加同方向的腿)，相邻两项仍满足原来的交错，因为 $F_{h-1}+v F_h$ 只添第 $h$ 根可选腿，$h$ 根同向腿之间内积为零。于是[抽取中间系数](triangle.md#抽取中间系数)中的首次比较对各 $A_d$ 不同的窗也成立。具体地，记
$$
          D_c=\left\langle B^{a+c}C^{b+c}\prod_{d=1}^l A_d\right\rangle .
$$
[三角界 (4)](triangle.md#逐个加同方向的腿) 右侧的最低次齐次多项式改用 $\prod A_d$ 代替 $A^l$，仍然稳定，且 $[t^{2c}]\langle e^{t(yB+zC)}\rangle=(yz)^c K_c/(c!)^2$。所以
$$
          \frac{D_c}{(a+c)!(b+c)!}
          \le C_{ab}\frac{D_0}{a!b!}\frac{K_c}{(c!)^2}.             \tag{4}
$$
这里只用了三角界中保留 $M_{ab0}$ 的部分。

逐一指定每枚 $A_d$ 所接的 $B$ 或 $C$ 腿。对给定 $S$ 有 $(a+c)!(b+c)!/(c!)^2$ 种指派。外臂的颜色内积为一，每条只给普通桥质量的一半。未用的 $B,C$ 腿各 $c$ 根，必须两地互连。它们的全部配法合在余表里恰为 $K_{c,q}$。故
$$
       D_c=2^{-l}\frac{(a+c)!(b+c)!}{(c!)^2}
                         \sum_{|S|=a}\int K_{c,q}\,d\Lambda_S .
$$
代入 (4) 即得 (1)。$c=0$ 时将每枚 $A_d$ 改成 $\bar z_{f_d}/2$ 不改变内积贡献，这也证明 (2)。

## 剩余半径的逆幂

固定 $a,b,c$，设 $i\ne j$，顶点度和边强分别有固定上界。对 $0\le s,t<c+N/2$，
$$
        \sum_{|S|=a}\int q_i^{-s}q_j^{-t}K_{c,q}\,d\Lambda_S
                   \le C_{a,b,c,s,t}\,K_c\sum_{|S|=a}|\Lambda_S| .    \tag{5}
$$
这里允许常数另依赖图的两个统一界和 $N$。在完整配对上保留 $c$ 条 $i,j$ 之间的桥，[剩余份额](../replica/through.md#两处剩余半径也可除去)在两点的参数均至少为 $c+N/2$。因此两处逆幂联合条件期望至多为两个总重数加一的固定次幂。由[指定配对的局部重数](../reconnect/edgecount.md#有限颗星)，逐一对未筛步列的指定配对吸收这笔费用，再用 (1)。这一步不需把 $K_c$ 换成普通二点的幂。

若 $0\le s,t\le c+1$，(5) 的常数至多为 $C^{a+b+c+1}$，$C$ 不随臂数和荷数改变。确实令 $h=c+1$，$d_i$ 为完整配对在 $i$ 的接合总数，$\kappa=N/2$。在已知完整配对后，$q_i$ 的 $-h$ 阶矩至多为
$$
      \frac{(\kappa+d_i)^h}{\prod_{j=1}^h(\kappa+c-j)}
                 \le C_N^h\frac{(\kappa+d_i)^h}{h!}
                 \le C_N^h e^{\kappa+d_i} .
$$
这里 $\kappa-1\ge1/2$。两点给定完整配对以后份额独立。由 $d_i\le a+b+c+\frac12\sum_{e\ni i}n_e$ 及[单边重数 (2)](../reconnect/edgecount.md#结论)，两颗星上 $e^{d_i+d_j}$ 的平均至多为 $C^{a+b+c+1}$，可逐配对使用。

例如在[两臂以后的二荷矩](../continuation/response/all.md#两臂以后的二荷矩)中令 $H_{ij}=\langle z_i z_j\bar z_w\bar z_f\rangle$，$r=q_iq_j$，$k=K_{2,q}$，$g=K_{1,q}$。有
$$
  \begin{aligned}
    \int \frac{k}{r^2}\,d\Lambda_{ij}&\lesssim H_{ij} K_2,\\
    \int \left(\frac{k}{r^2}\right)^{5/2}d\Lambda_{ij}
                                  &\lesssim H_{ij}K_3,\\
    \int \frac{g k}{r^2}\,d\Lambda_{ij}
                                  &\lesssim H_{ij}K_2^{5/6}K_3^{1/6}.
  \end{aligned}                                                     \tag{6}
$$
第一式直接用 (5)，第二式用 $k^{5/2}\lesssim r K_{3,q}$ 后需除 $r^4$，由 $3+N/2>4$ 可付。第三式用 $g^4\le r k$，有 $g k/r^2\le (k/r^2)^{5/6}(k^{5/2}/r^{1/2})^{1/6}$，再用 (5) 和 Hölder。三式均可只取左边的一种外臂分配，因被积量非负。
