# 同一张合并图上两组流的平方必须分开

**研究推导，待复核。** [相对定向](relative.md)给出的两组流来自同一份边表、同一批激活半边及同一份相对定向记录。用一个小的秩一增边，可以让[一位判别](../reconnect/bit.md)同时适用于它们。判别甚至不读取相对定向。因此在将流平方对这些记录平均后，两个非负强度仍须分开。

## 同一个有限图试验

四分量零场单位球面铁磁图，非负磁窗 $f$，写
$$
     P=|X_f|^2,\qquad Q=|Y_f|^2,\qquad
     \langle P\rangle=\langle Q\rangle=1,\qquad
     d=1-\langle P Q\rangle .
$$
这里 $X,Y$ 各为两个实际分量。令 $D_i=2|X_i|^2-1,\ U=D+D'$。测量集 $I$ 与 $f$ 支撑不交，$w_i\ge0,\ Y_0\sum_I w_i^2\le1$，假设
$$
       \Big\|\sum_I w_i D_i\Big\|_4\le C,\qquad
        h_i=\langle P D_i\rangle=-\langle Q D_i\rangle .
$$
两组外腿均按 $f$ 混合。用[两标记 (7)](relative.md#两个标记)的共同测度 $\Omega$，$t_i=|D_i-D_i'|$，$b_i^\tau$ 为激活半边上的流绝对值，空时为零。$\mathcal H$ 仅给出 $\Gamma$ 和各点激活半边集 $L$，$\mathcal H_I$ 再缩小到各测量点的两块半边数和各自激活数。置
$$
    B_i^\tau=\mathbb E_\Omega[t_i(b_i^\tau)^2\mid\mathcal H_I],
        \qquad m_i=\mathbb E_\Omega[U_i\mid\mathcal H_I].
$$
条件期望按归一律，积分仍用 $\Omega$，其总质量 $2-d$。由该页 (8)，$\int(B_i^X+B_i^Y)\,d\Omega=2h_i$。

取 $0<T\le\min(1,Y_0)$，$p=T/Y_0$，固定充分小 $\delta>0$。在 $\mathcal H_I$ 给定后各点独立保留，概率 $p$，保留位独立且均值 $\delta m_i$。按任何预先给定的全序，有一组只读 $i$ 以前各位的判别。给定 $m$ 以后两种错选概率分别记为 $e_i^X(m),e_i^Y(m)$。则
$$
  \boxed{\quad
      \int\sum_i w_i\min(B_i^X,B_i^Y)\,d\Omega
         \le\int\sum_{i,\tau} w_i B_i^\tau e_i^\tau(m)\,d\Omega
                              \lesssim \sqrt{d/T+T} .
         \quad}                                                      \tag{1}
$$
特别无需分别耦合两份带标记的输入。第一式前的最小值也允许改成给定 $\mathcal H$、给定全部资料、或直接对 $t_i(b_i^\tau)^2$ 取最小值，均由条件 Jensen。式中误差仅指对这一预定次序的加权和。

## 增加一条可展开的磁边

令 $0<s<1/4$ 固定，按 $e^{s(P+Q)}$ 倾斜，配分比记为 $Z_s$。这是同时给两块加相同的非负边，可能的自环在两块求和后只是常数，故振幅格条件和角比较保持。新律中仍有
$$
      1\le Z_s\lesssim1,\quad
      \operatorname{Cov}_s(P,-Q)\lesssim d,\quad
      \langle P^2+Q^2+(\sum w_iD_i)^2\rangle_s\lesssim1 .             \tag{2}
$$
为核对常数，在任一轴取 $M=\sqrt2\,x_{1,f}$，其方差为一。令 $u_k=\langle M^{2k}\rangle/(2k-1)!!$。旋转不变性与四维高斯的方向积分给出
$$
               \langle P^m Q^n\rangle=m!n!u_{m+n}.
$$
按[实方向根式 (3)](../traceaxis/tilt.md#与普通源相同的交错)，
$\sum u_k z^k/k!=e^{a z}\prod_j(1+\lambda_j z)$，$a+\sum\lambda_j=1$，各参数非负。故 $u_k$ 是独立取 $k$ 次时质量为 $\lambda_j$ 的各个原子均未重复的概率，剩余质量 $a$ 用连续分布。于是 $0\le1-u_k\le\binom k2 d$，因为 $d=1-u_2$。展开 $Z_s$、两份一阶矩及乘积矩的分子，把 $u_k$ 换一的误差均为 $O_s(d)$，换完后 $P,Q$ 是相互独立的标准指数变量的矩。由此得协方差界。最后一项用 $Z_{2s}$ 的上界和原图四阶假设。

在新律用 $F=P,\ G=-Q$，振幅输入为 $D_i$，条件于振幅两块角独立，两个条件均值均递增。由[一位试验 (1)](../reconnect/bit.md#固定的删失试验)及 (2)，得到前述同一组判别，用真实 $U$ 作输入时
$$
        \sum_{i,\tau}w_i \nu_{i,s}^\tau(e_i^\tau(U))
                                                 \lesssim\sqrt{d/T+T}.
$$
这里输入与所引页的 $q^+$ 只差 $\sqrt2$，相应调整固定 $\delta$，$\nu_{i,s}^\tau$ 是在新律使用[正分部](incidence.md)的两标记。展开两份倾斜因子。对 $X$ 标记，只留恰一条新增 $Y$ 磁边，允许在任一份图。对 $Y$ 标记反之。每个被舍掉的合并表的贡献都非负，因为在原有边以外再加入任意固定非负键的合并次数仍适用[半边正性](incidence.md#半边选择与逐点独立积分)。自环亦然，角差为零，仍可按两枚半边展开。于是对所有非负 $\phi(U)$，
$$
               Z_s^2\nu_{i,s}^\tau(\phi)\ge s\,N_i^\tau(\phi),       \tag{3}
$$
右边恰是同一份 $\Omega$ 上的 (7)。$e_i^\tau$ 逐点一次且不读 $i$，所以依[逐点积分 (4)](relative.md#一个标记)，
$$
       N_i^\tau(e_i^\tau(U))
                  =\int B_i^\tau e_i^\tau(m)\,d\Omega .
$$
确实每一点无序对的条件分布只用本点的分块半边数及相应激活数，$t_i$ 不涉及其余位置。合并即得 (1)。

## 真边上的选择

若另假定原图度数及边强一致有界，令
$$
          C_i^\tau=\mathbb E_\Omega\left[
                  \sum_{e\ni i}(j^\tau_e)^2\ \middle|\ \mathcal H_I
                      \right],
$$
真边按副本数求和，两个分面都计入。取 $\epsilon=\sqrt{d/T+T}$。同一判别满足
$$
       \boxed{\quad
           \int\sum_{i,\tau}w_i C_i^\tau e_i^\tau(m)\,d\Omega
                      \lesssim \epsilon(1+\log_+(1/\epsilon))^2 .
            \quad}                                                  \tag{4}
$$
确实在 (3) 选择的新增边系数上使用[正分部 (2)](incidence.md#两种标记和两类边)，$M_i\le K$ 时从 $N$ 到相邻边和只付 $C(K+4)^2$。在高半度处把两个标记合起来后，[两组平方的共同边缘](relative.md#两个标记)给两条独立磁桥的过边和。按[同一点的尾界 (5)](incidence.md#忘掉分面后的共同边缘)，费用至多 $C e^{-K}\sum w_i h_i$。后一个和有界由原图矩假设及 Cauchy 即得。现在选 $K=1+\log_+(1/\epsilon)$。把 $U$ 换为 $m$ 的理由同前。

在三维最近邻的偶周期磁化率端点，取[可积二荷纪录](../reconnect/expansion.md)的空带位置，$w_i$ 为光滑非负测试除以 $R^3 b_R$，$Y_0\asymp R^3 b_R^2$ 取合适常数。原图四阶界由[张量盒和](../../large-charge/tensorhardy.md#结论)给出。在 W 的磁链上，$d\to0$，$\sum_i w_i h_i$ 若有正下界，取 $T\to0$ 而 $d/T\to0$，则 (1)、(4) 左边的两组强度各自原有正质量，但错选质量都趋零。两组原质量相等用两块对称。取极限时在每个固定尺度先将有限周期图取到原温度热力学极限所需的精度，只用原图有限矩。

以上迫使两组流在同一份离散资料上可分开。它尚未从两条独立真实桥的相遇推出两组流平方的最小值有固定正加权质量。尤其两条真桥边缘只在忘去分面、将两组平方相加以后给出，未由此推得两条流之间的独立性。
