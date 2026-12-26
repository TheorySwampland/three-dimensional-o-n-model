# 两对直接连接和第三条臂的时间

**研究推导，待复核。** 沿用[倒场平方一次项](join.md)的全部条件和记号。若 $N\ge4$，指定两条互不共端的直接连接，可以在余图上同时恢复若干条各有一次时间的新增桥。再由四次角项的其余系数，可将[全表与二元表的比较 (1)](join.md#全表和二元表)传给任意子表。三分量先给一个保留混合项的版本。

## 记号与结论

给 $S\subset A$，积分都在同一张当前表上，按 $W_S$ 除。为简洁写 $s=b^2$，
$$
 \begin{aligned}
     D_{ij,kl}(s)&=\frac1{W_S}\int e^{-Cs}P_p(b)\,
                                          d\Lambda_{ij,kl;S},\\
     T_{ij;k}(s)&=\frac1{W_S}\int e^{-Cs}P_p(b)L_k(v)\,
                                          d\Lambda_{ij,S},\\
     J_{ij}(s)&=\frac1{W_S}\int e^{-Cs}P_p(b)L_{ij}(v)\,
                                          d\Lambda_{ij,S},\\
     U_{ij}(s)&=\mathbb E_S\!\left[e^{-Cs}P_p(b)L_i(v)L_j(v)\right].
 \end{aligned}
$$
每行中的不同字母对应互异编号，$\Lambda_{ij,kl;S}$ 表在 $S$ 中指定 $i,j$ 互接且 $k,l$ 互接，其余全接向 $F$。这些函数在 $s$ 上整，由[系数紧性](direction.md#所有系数都紧)在紧集上一致紧，因绝对值可用更大的正实参数控制。沿用 $\simeq$ 表依报告概率之差趋零，对每个复紧集一致。

对 $N\ge4$，任意 $S\subset A$，
$$
    \boxed{\begin{aligned}
           D_{ij,kl}(s)&\simeq D_{ij,kl}(0),\\
           T_{ij;k}(s)&\simeq h_{ij}l_k,\\
           J_{ij}(s)+2s U_{ij}(s)&\simeq j_{ij}+2s l_i l_j .
    \end{aligned}}                                                   \tag{1}
$$
这里
$$
        h_{ij}=\|\Lambda_{ij,A}\|/W_A,\qquad
        j_{ij}=\frac1{W_{\{i,j\}}}\int L_{ij}(v)\,d\Lambda_{ij,\{i,j\}},
        \qquad l_i=\mathbb E_A L_i(v).
$$
特别地 $J_{ij}(0)\simeq j_{ij}$。对 $N=3$，$|S|\le3$ 时仍有对应的结论，全表 $S=A$ 也有。其它子表上有对各四元组的
$$
    D_{ij,kl}(s)+D_{ik,jl}(s)+D_{il,jk}(s)
                \simeq D_{ij,kl}(0)+D_{ik,jl}(0)+D_{il,jk}(0) .     \tag{2}
$$
下文给出 (1) 后两式的精确余项。在任何维数，(1) 最后一式只把两臂各一访与直接桥一访后的新桥一访联系起来。不能直接由此断言 $U_{ij}(0)\simeq l_i l_j$。

## 只出现一次的角

按[各自的零方向 (2)–(3)](direction.md#各自的零方向)取所有相应量的子列极限，沿用原字母，不再写取极限符号。把每个角换为 $\theta_i e_i$，$e_i$ 为实空间 $\mathbb R^{N-2}$ 的单位向量，用
$$
      n_i=z+\theta_i^2\bar z+
              \mathrm i\sqrt2\theta_i\ e_i\cdot (X^3,\ldots,X^N).
$$
各实色 $X^a$ 仍指实际半径下 $\sqrt2$ 单位。唯一的修改是
$$
        (\theta_i-\theta_j)^2\quad\rightsquigarrow\quad
       \theta_i^2+\theta_j^2-2\theta_i\theta_j(e_i\cdot e_j).
$$
所需[接合积分的紧性](direction.md#所有系数都紧)已由原先标量角给出。每份 $Q_S$ 的[多项式形状](direction.md#交错和选择活动腿)只用各方向在同一闭锥以及原点阶数，仍然成立。[倒场平方 (3)](join.md#关于倒场平方的一次系数)只用全表在 $u=0$ 时的值及每对在一次项的值，所以也保留，$u=1/s$。

凡一个角只出现一次，必有另一枚只出现一次的角与它直接相接，且该条直接桥上没有这批二荷给的标记。选取四个角各一次，其余全零，得到 $Q_S$ 的这份系数
$$
             4u^2 \sum_{\pi\in\mathcal P}
                  D_\pi(s)\prod_{\{a,b\}\in\pi}(e_a\cdot e_b),
            \qquad
       \mathcal P=\{\{ij,kl\},\{ik,jl\},\{il,jk\}\}.
$$
这是 $u$ 的多项式。由于 $D_\pi$ 在 $s=0$ 解析，次数至多二。由倒场平方的首两项，该多项式常数和一次项均为零。因此把 $D_\pi(s)$ 换成 $D_\pi(0)$ 后不变。所有单位向量相同即得 (2)。若 $N\ge4$，可取 $e_i=e_j$ 与 $e_k=e_l$ 正交，单独得到 (1) 第一行。全表的每个 $D_\pi(s)$ 在三分量时也为常数，直接用[从两头重读后的换末图](argument.md#全部反号以后)即可。

## 分配其余角次

以下单位向量均取相同。设
$$
              d_{ij,kl}(s)=\frac{D_{ij,kl}(s)-D_{ij,kl}(0)}s
$$
在零处延拓。先取 $\theta_i\theta_j\theta_k^2$ 系数，得
$$
         -4u\,T_{ij;k}(s)-2u^2\sum_{l\notin\{i,j,k\}}D_{ij,kl}(s).
$$
所有求和均在 $S$ 内。因为 $i,j$ 必直接接合，$k$ 或自己接 $F$ 而读一次标记，或不带标记直接接向另一枚编号。该系数仍是至多二次多项式，常数为零，一次为 $-4h_{ij}l_k$，二次由 $D(0)$ 决定。因此
$$
       T_{ij;k}(s)=h_{ij}l_k-\tfrac12\sum_{l\notin\{i,j,k\}}
                                              d_{ij,kl}(s).         \tag{3}
$$

取 $\theta_i^2\theta_j^2$ 系数，得
$$
 \begin{aligned}
      4U_{ij}(s)+2u J_{ij}(s)
       &+2u\sum_{k\notin\{i,j\}}
                  \big(T_{ik;j}(s)+T_{jk;i}(s)\big)\\
       &+u^2\sum_{\substack{k,l\notin\{i,j\}\\k\ne l}}D_{ik,jl}(s).
 \end{aligned}
$$
最后一和用有序对。仍只到二次。常数和一次分别为
$$
             4l_i l_j,\qquad
           2j_{ij}+2\sum_{k\notin\{i,j\}}(h_{ik}l_j+h_{jk}l_i).
$$
二次仍由 $D(0)$ 决定。代入 (3) 得到
$$
 \begin{aligned}
     J_{ij}(s)+2sU_{ij}(s)
         &=j_{ij}+2s l_i l_j
              +\tfrac12\sum_{\substack{k,l\notin\{i,j\}\\k\ne l}}
                                                     d_{ik,jl}(s)\\
         &= j_{ij}+2s l_i l_j
              -\tfrac12\sum_{\{k,l\}\subset S\setminus\{i,j\}}
                                                     d_{ij,kl}(s).
 \end{aligned}                                                       \tag{4}
$$
第二式用 (2)。这些在极限上的恒等式给出以 $\simeq$ 表示的原图比较，特别当各 $d$ 皆为零或和为空便得 (1)。
