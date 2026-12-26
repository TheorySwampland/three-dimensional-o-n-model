# 冻结符号簇与振幅重权各自至少有根号边长的热响应

研究推导，待复核。沿用[奇绕数开路事件的补集](reflection.md) $\mathcal C$、其概率 $R_L$ 及固定振幅时的概率 $p_\beta(a)$。本页在每个固定有序点取 $L$ 为二次幂，$V=L^3$，$N\ge2$。令 $\mu$ 为真实普通零场周期律，$Y$ 为所取轴，$a_i=|Y_i|$，$\xi_\beta$ 为 $a$ 表的律。引入两种自旋律
$$
            \widehat\mu=\frac{p_\beta(a)}{R_L}\mu,
                  \qquad \mu_g=\text{只在 }Y\text{ 轴反号的时间接缝律}.
$$
$\widehat\mu$ 在更换记录后按普通周期重新抽取符号，不是保留原 FK 图中已经给定的开边。由[符号边展开](reflection.md#一个确定符号和一个未知项)，除 $Y$ 的符号外，$\widehat\mu$ 与 $\mu_g$ 的联合律完全相同。$U$ 为普通近邻点积和，$U_g$ 为带接缝的点积和，$B_\beta=\mu(U\mid a)$。

## 结论

在所有固定 $N\ge2$ 的每个有序点，
$$
 \boxed{\begin{aligned}
       c\sqrt L
            &\le \frac{\xi_\beta(-\beta\partial_\beta p_\beta)}{R_L}
               =\beta[\widehat\mu U-\mu_g U_g]
             \le C L^{3/2}\log(2L),\\
       \widehat\mu\,|\bar Y|^{2j}&\le C_j L^{-j}
                                         \qquad(j=1,2,\dots).
 \end{aligned}}                                                       \tag{1}
$$
$\partial_\beta p_\beta$ 只改变固定表上的符号 Ising 耦合，横线为全盒均值。特别 $N\ge3$ 时由[真实热响应 (2)](reflection.md#一个确定符号和一个未知项)，
$$
 \boxed{\quad
     \frac{\beta\,\operatorname{Cov}_{\xi_\beta}(p_\beta,B_\beta)}{R_L}
                  =\frac{\xi_\beta(-\beta\partial_\beta p_\beta)}{R_L}
                            -\frac{\beta\rho'}{2\rho}+o(1).
       \quad}                                                        \tag{2}
$$
所以仅在有序集内部，振幅重权的正超额也已经至少为 $c'\sqrt L$。若要从这两个量的差排除有序分支有限右端，不能先把有利的一项丢掉。证明只用真实立方体的层集中和整体内部转动。

## 不动方向的整盒模长

记 $F=Y^\perp$，$B=|\bar s|^2$，$B_F=|\Pi_F\bar s|^2$，$m=m_*(\beta)$。先说明对所有固定阶 $p\ge1$，
$$
        \|B_F-m^2\|_{p,\mu_g}
             =\|B_F-m^2\|_{p,\widehat\mu}\le C_p/L .                 \tag{3}
$$
为避免次数损失，使用比[正场撤场段 (5)](defect.md#沿不动方向撤场)更直接的零场论证。

对任一支在半周期时间区间内、保持内部共同正交变换的测试 $D$，按区间不跨缝的坐标读取，有
$$
                         \mu_g |D|\le C\|D\|_{4,\mu}.                \tag{4}
$$
确实取[亲和度](affinity.md#结论)中的 $r=1$，两端层为 $s,v$，首层方向为 $e$。在未跨缝的半柱中，给定端层后的条件律是普通的桥。令 $D_*(s,v)$ 为此桥下 $|D|$ 的均值，写 $U_1=U_1(s,v),\,U_1'=U_1(s,gv)$ 为该文的两层核。由 Hölder，
$$
     \int U_1 U_1' D_*\,d\xi_e
          \le I_{1,L}(e,g)^{1/2}
                  \left(\int U_1^2 D_*^4\,d\xi_e\right)^{1/4}
                  \left(\int (U_1')^2\,d\xi_e\right)^{1/4}.
$$
最后一项为一。中项不依赖 $e$，由 Jensen 至多为 $\|D\|_{4,\mu}$。第一项由[方向尾 (2)](affinity.md#结论)在均匀 $e$ 上的积分至多为 $C L^{-1/2}$，因为 $|g e-e|=2|e\cdot Y|$。而左侧的方向积分正是 $R_L\,\mu_g |D|$，由[接缝压强 (3)](permutation.md#一般固定接缝)有 $R_L\asymp L^{-1/2}$，证明 (4)。该证明允许 $N=2$。

在普通零场取时间厚 $L/4$ 的薄层 $S$，均值为 $M_S$。有
$$
               \||M_S|^2-m^2\|_{p,\mu}\le C_p/L .
$$
说明[整盒模长矩 (1)](../thermal/round.md#结论)在此处的改动。把该文的 $VB$ 换成 $V|M_S|^2$，二次型的绝对行和仍有界。对铺砌块 $C$，边长为 $l$，完整转动源和改成
$$
                  \frac{2V}{|S|}\sum_{i\in C\cap S}
                        A(s_i-M_S)\cdot M_S
$$
其中 $A$ 为单位反对称生成元。它仍由零和位移的高斯支配在每个固定阶范数中付 $C_p l^{5/2}$。具体地把 $M_S$ 换到全盒平均时多一项 $C l^3 L^{-1/2}$，而 $C\cap S$ 内的表支在一个 $l$ 块。全图转动源为零，故带权分部和降回零场均同原证明，得到中心化后的界。均值与 $\mu B$ 相差 $\mu|M_S-\bar s|^2=O(L^{-1})$，且 $\mu B=m^2+O(L^{-1})$，见[普通周期模长](../thermal/casimir.md#结论)。

现在取四个相邻薄层，均值 $M_i$，$M_5=g M_1$。(4) 给每个平方模长的同阶界，并给相邻向量差的 $C_p L^{-1/2}$ 界。后者只用普通零和线性表，跨缝的两层同时在不跨缝的坐标内读取。四个差之和为 $(I-g)M_1$，故反号轴分量也是此阶。四个平方模长的平均与 $B_F$ 之差由这些差的平方和乘常数控制。得 (3)。

## 用普通周期补回符号

普通 $\mu$ 下有 $\|B-m^2\|_p\le C_p/L$，而给定 $B$ 后全盒方向均匀。不能只把此矩乘 $1/R_L$，这会丢失半次幂。对 $t\ge1$，若 $\bar Y^2>t/L$ 且 $|B_F-m^2|\le t/(2L)$，则必有
$$
                       B-m^2>t/(2L),\qquad
                       \bar Y^2\le 2(B-m^2).
$$
给定这样的 $B$，在普通周期下满足第二式的方向概率至多为 $C_m\sqrt{B-m^2}$。因此由 $p_\beta\le1$，
$$
 \begin{aligned}
    \widehat\mu(\bar Y^2>t/L)
       &\le \widehat\mu(|B_F-m^2|>t/(2L))\\
       &\quad+C_m R_L^{-1}\mu\!\left[
                       \mathbf1_{\{B-m^2>t/(2L)\}}\sqrt{(B-m^2)_+}\right]
          \le C_j t^{-j}
 \end{aligned}
$$
对每个固定 $j$ 成立，末步用 (3) 及普通周期的高阶矩。这就给出 (1) 次行。特别地，$X$ 为任一固定单位横轴、$X\perp Y$ 时，
$$
              \widehat\mu\,\bar X^2=m^2/(N-1)+O(L^{-1}) .             \tag{5}
$$

## 固定表的导数

对每点 $i$，设 $p_i=\partial_{a_i}p_\beta$。因边强随 $a_i$ 不减，$p_i\le0$。还有
$$
               \xi_\beta(-p_i)\le C\,\xi_\beta(-a_i p_i).
                                                                    \tag{6}
$$
固定其它振幅，写 $a_i=t$。在条件 Ising 中把普通和反号配分记为 $Z_+(t),Z_-(t)$，则
$$
          -p_i=\frac{Z_+' Z_- -Z_+ Z_-'}{Z_+^2}.
$$
分子是 $t$ 的非负系数幂级数。取两套独立先验符号 $\sigma,\sigma'$，置 $u=\sigma+\sigma',v=\sigma-\sigma'$。未求导的每条边取
$\sigma_j\sigma_k+(-1)^{\eta_{jk}}\sigma'_j\sigma'_k$，导数插入的边取两项之差，二者分别为 $(u_j u_k+v_j v_k)/2$ 与 $(u_j v_k+v_j u_k)/2$ 或互换。所有系数非负，且单点先验的 $u^a v^b$ 矩均非负，故成立。因只有六条入射边，$Z_+(t)/Z_+(0)$ 在两固定正数之间。$a_i$ 给定其它振幅的条件密度相对单点先验也有这类界，直接由给定所有其它自旋的单点条件律平均即得。于是用分子与 $t$ 在单点先验下的同向性得到 (6)。

绕 $X,Y$ 作整体无穷小转动，使 $Y_i'=X_i,\ X_i'=-Y_i$。普通零场律不变，对
$$
                    p_\beta(a)\,\bar X\,\tanh(\sqrt L\,\bar Y)
$$
求导后积分得
$$
 \begin{aligned}
      \widehat\mu\!\left[
          \sqrt L\,\bar X^2\operatorname{sech}^2(\sqrt L\,\bar Y)
                   -\bar Y\tanh(\sqrt L\,\bar Y)\right]
        &=-R_L^{-1}\mu\!\left[
            \bar X\tanh(\sqrt L\,\bar Y)
                  \sum_i p_i\operatorname{sgn}(Y_i)X_i\right]\\
        &\le C R_L^{-1}\sum_i \xi_\beta(-a_i p_i).
 \end{aligned}                                                       \tag{7}
$$
振幅零点为零测集，亦可直接用两种符号配分在每个振幅上都是偶函数。按 (1) 已证的次行和 (5)，选择固定充分大 $T$，则 $|\sqrt L\,\bar Y|\le T$ 时的 $\bar X^2$ 期望仍至少为 $m^2/(2N)$。故左侧至少为 $c\sqrt L$。右侧用 $\sum_i a_i p_i=2\beta\,\partial_\beta p_\beta$，证得首行下界。固定表的 $\partial_\beta\log p_\beta$ 是两种符号模型的能量之差，除去 $Y$ 符号后的联合律相同，故首行中间的等式也成立。

## 上界

普通 $\mu$ 下，记 $H=U-\mu U$，有 $\|H\|_2\le C\sqrt V\log(2L)$，由[能量矩](../thermal/round.md#结论)。在 $\widehat\mu$ 下，对每个 $t\ge1$，
$$
        \widehat\mu[H^2\mathbf1_{\{L\bar Y^2\le t\}}]
                       \le C \sqrt t\, V\log^2(2L).
$$
事实上在 $B\ge m^2/2$ 上，$H,B$ 都是不变量，给定二者后普通方向概率至多 $C_m\sqrt{t/L}$。剩下的由[整盒固定精度尾](../thermal/round.md#固定精度的零场集中)支付。按 $L\bar Y^2$ 以二次幂分组，Cauchy 及次行的高矩尾给 $\widehat\mu|H|\le C\sqrt V\log(2L)$。

在 $\mu_g$ 下，将 $U_g$ 按每条正向边的起点分到四个薄层，分别应用 (4)。普通周期中的每组边能量减均值的四阶范数仍至多 $C\sqrt V\log(2L)$。在同一[能量矩分部](../thermal/round.md#直接估不变量)中，删去任意固定的边只使确定的块边界计数不增，全图转动仍为零。于是 $\mu_g|U_g-\mu U|$ 有同一界。合并两者完成 (1)。
