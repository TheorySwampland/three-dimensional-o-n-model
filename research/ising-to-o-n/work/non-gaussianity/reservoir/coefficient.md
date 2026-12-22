# 两个枢轴上逐项比较的一个障碍

**有限图计算，待复核。** 取[四分量主子式试验](../insert/minor.md)中的角图，平方半径一。$S=\{1,2,3\}$，另有两个点 $p,q$。每个 $i\in S$ 各接两点 $p,q$，并加一条 $e=pq$。把 $J_{ij}/2$ 记作形式变量 $x_{ij}$。$M$ 表这七条边，每条只取一份，写 $[M]$ 表乘积单项式系数。令 $H$ 为真空角配分，$A_S=D_S/H$ 是三点的通过概率。考虑排除归一化分母的导数
$$
          \mathcal D_e(F)=H^2 x_e\partial_{x_e}F .
$$
则
$$
 \boxed{\qquad
     [M]\mathcal D_e(A_S)=9/4,\qquad
     [M]\mathcal D_e\big(\langle\cos(P\cdot\theta)\rangle\big)=0
                  \quad(\operatorname{supp} P\subseteq S).
      \qquad}                                                       \tag{1}
$$
$P$ 是任意整数荷。特别，逐总图要求通过概率不增，或要求导数绝对值能由同组标记的两两同圈概率导数上控，均不可行。

## 两种取向计数

任意子边集 $L\subset M$，$\eta(L)=[L]H$ 是使每点入、出相同的取向数。若有奇度点则为零。令 $\rho(L)=[L]D_S$。由[主子式 (2)](../insert/minor.md#主子式的正系数)，记 $C=\operatorname{diag}s-J/2$，有
$$
           \widehat D_S=\det(C)^{-2}(s_p s_q-x_e^2).
$$
因此对这样的各边至多一次的 $L$，只需 $s_p s_q$ 项。对所有偶度 $L$，写 $d_i(L)=\deg_i(L)/2$。由两份 $\det(C)^{-1}$ 的乘积得
$$
       \rho(L)=\frac{\sum_{A\sqcup B=L}
           \eta(A)\eta(B)\prod_i d_i(A)!\,d_i(B)!}
                     {\prod_i d_i(L)!\ \prod_{i\in S}(1+d_i(L))}.
                                                                    \tag{2}
$$
只取两份都偶度的有序分拆。不全偶的 $\rho(L)$ 为零。事实上 $\det(C)^{-1}$ 的单项式系数是
$\eta(A)\prod_i d_i(A)!/s_i^{1+d_i(A)}$，从角图先在半径上作 Laplace 变换即知。故两份系数相乘、在两枢轴处各消去一份 $s_i$ 再取逆变换，就给 (2)。

在 $M$ 中含 $e$ 的偶度子图 $L$ 要么只再包含一条 $p$ 经 $i$ 到 $q$ 的两步路，要么等于 $M$。前者有三种，每种均有
$$
          (\eta(L),\rho(L))=(2,2),\qquad
        (\eta(M\setminus L),\rho(M\setminus L))=(2,1).
$$
后者有 $\eta(M)=6$，$\rho(M)=9/4$。具体 (2) 分母为 $32$，分子中一份为空给 $2\cdot6\cdot4=48$，另外六份分拆各给四。故
$$
 [M]\mathcal D_e(A_S)
      =\sum_{L\ni e}\big[\rho(L)\eta(M\setminus L)
                         -\eta(L)\rho(M\setminus L)\big]
      =3\cdot2+9/4-6=9/4 .
$$

## 角读数的系数

用两份角 $\theta,\theta'$ 展开协方差。令 $\theta=u+v,\ \theta'=u-v$，乘积 Haar 测度不变。角词之差给 $-2\sin(P\cdot u)\sin(P\cdot v)$，$e$ 边导数的差给 $-4x_e\sin(u_p-u_q)\sin(v_p-v_q)$，其余六条边的一次因子为 $4x_{ij}\cos(u_i-u_j)\cos(v_i-v_j)$。于是目标系数为正常数乘
$$
       \left(\int\sin(P\cdot u)\sin(u_p-u_q)
                    \prod_{i\in S}\cos(u_i-u_p)\cos(u_i-u_q)\,du
        \right)^2=0
$$
因为交换两枢轴使积分变号。

## 只改一个平方半径

把 $e$ 细分成 $p$ 经新点 $r$ 到 $q$ 的两步路，就得到二部图 $K_{2,4}$。此时 $S$ 不变，$\mathcal D_e$ 改成 $H^2 a_r\partial_{a_r}$，$[M]$ 改成八条边各一次、最后半径取一。角词的零结论也可直接按有向流求和，因为在每一份配分中 $r$ 的两边必须同取或同不取，取用时入、出各一，正好是被收缩的 $e$，且带因子 $a_r$。对 $\rho(L)$ 亦然。可以先把 $\widehat D_S$ 中第 $r$ 行列消去，得到 $1/s_r$ 及两枢轴间的有效边 $x_{pr}x_{rq}/s_r$，枢轴对角的改动都含边变量平方，无贡献。故 $s_r^{-2}$ 反变换后正好付 $a_r$，(1) 两个系数保持。

这没有否定真实耦合下的总和比较。恰在所有标记点到两枢轴的耦合成比例时，增加第四个点的平方半径满足[入选集的单调比较](leaf.md#有序比较)，且 [四分量试验](../insert/minor.md)在三点时可直接取分组置换的符号平均。为说明后一句，在给定 $k_i$ 的抽样中，入选零点或一点时符号为一，入选至少两点时均匀置换的符号均值为零。一般地，给定圈以后每枚被标记的圈有 $n$ 枚点时其循环符号为 $(-1)^{n-1}$。按[圈乘积 (3)](../insert/compensation.md#仅在条件-xy-图中读一个正概率)把 $R_u$ 乘 $e^{u v a}$，逐圈得到因子 $2-e^{-u l_\ell}$，其全部指定不同点各一次的系数正是这个符号平均乘 $\prod_{i\in S}a_i$。因此在上述成比例的例子中，$A_S$ 本身也不增，且减量至多为两两同圈增量和的两倍。
