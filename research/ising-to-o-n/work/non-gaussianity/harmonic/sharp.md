# 极点场的两次访问与横向二荷常数

**研究推导，待复核。** 在[强场余图](../largefield/row.md#结论)的三维最近邻零场单位球面、偶周期磁化率端点 $\beta_*$、W 和可积二荷纪录下，取固定有限 $N\ge4$。先取该端点的偶周期热力学极限，沿主磁窗的共同子列及相应的充分大有限偶周期逼近计算。设 $f=F_R$ 为格盒 $RD$ 的主窗，$F$ 为其连续极限，$G$ 为磁核，$p=GF$。写 $X_i^j=\sqrt2 s_i^j$，$M=X_f^4$ 表第四轴读数，$\langle M^2\rangle_0=1$，$\tau^2=1-\langle M^4\rangle_0/3$。用 $\langle\cdot\rangle_t$ 表沿 $tM$ 倾斜，$t>0$，$t^2\tau$ 在任意固定正紧区间，以下极限在此范围内一致。

## 结论

记 $g=g_R,b=b_R$，$z_i=s_i^1+\mathrm i s_i^2$，$V_{ij}(t)=\langle z_i\bar z_j\rangle_t$，$K_{ij}(t)=\langle z_i^2\bar z_j^2\rangle_t$。如[固定实背景的两处标记](../duplicate/field.md#两处位置)，用 $b_i(t)$ 表一条 $f\to f$ 普通桥在 $i$ 的一访，$l_{ij}(t)$ 表同一条桥的双访，$W_{ij}(t)$ 表两条指定桥各自的一访，全部用未归一质量及实际时间，余图保留实场。任取固定的内支格盒 $I\Subset D$。各表按格距 $1/R$ 作分片常值化。在 $I$ 或 $I^2$ 上，
$$
 \boxed{\begin{aligned}
       b_i(t)/b&\longrightarrow\alpha p(x)^2,\\
       l_{ij}(t)/b^2&\longrightarrow 2\alpha^2 p(x)G(x-y)p(y),\\
       W_{ij}(t)/b^2&\longrightarrow\alpha^2p(x)^2p(y)^2
            \qquad\text{均在 }L^1 .
 \end{aligned}}                                                     \tag{1}
$$
前两行也适用于 $t=0$。前置证明只用[局部能量](energy.md)及其上游，无须横向二荷的一致可积性。再用[三腿核的谱估计](../duplicate/spectral.md)所得的一致可积性，有
$$
   \boxed{\qquad
    \int_{I^2}\left(K_{ij}(t)/b^2-4\alpha^2 G(x-y)^2\right)_+
                                      dx\,dy\longrightarrow0 .
     \qquad}                                                        \tag{2}
$$
这给任意一枚内支非负有界窗 $w$ 的二荷二阶矩上界 $4\alpha^2\iint w(x)G(x-y)^2w(y)\,dx\,dy+o(1)$，窗取格盒平均或使用固定连续窗的格点采样。$N=3$ 的同一上界由[两块反序](../continuation/weight/pole.md#与纵向场正交的两根轴)和[零场二荷核 (3)](../tensor/apply.md#结论)直接得到。

## 一条桥的两个位置

先看零场。把 $F_R$ 在磁窗单位下的分片常值函数记作 $F_R^\natural$，即在格胞上取 $R^3\sqrt g\, f_i$。它有一致上界且在二次均值趋于 $F$，故可沿任意子列再取几乎处处收敛子列。按[交替实色](../tensor/palette.md#更多交替颜色)，一访及有序二访核在磁端 $u,v$ 和全部标记互异时的极限分别为
$$
       \alpha G(u-x)G(x-v),\qquad
       \alpha^2 G(u-x)G(x-y)G(y-v).
$$
这里真端各用 $1/\sqrt g$，标记各用 $1/b$。双访取顺序和，两个次序交换 $u,v$ 后读数相同。对一访只需两种实色，对双访用三种实色及两个反对角张量，因而每项都有非负的指定路表示。将端点乘 $F_R^\natural(u)F_R^\natural(v)$ 积分，Fatou 给 (1) 前两行右侧的逐点下极限。无需对未分离的磁端预设收敛。

另一方面，对任意 $w\ge0$ 光滑内支，沿 $v_i=w(i/R)/(R^3b)$ 加权，$\sum_i v_i b_i(0)$ 和 $\sum_{ij}v_i v_j l_{ij}(0)$ 的极限正是上述两行的积分，见[一访及双访的总量 (2)](../continuation/link/response.md#读一条新桥的平均值)与[全部分量的推导](../largefield/row.md#在主窗上先读一条新桥)。取 $w$ 在 $I$ 的邻域等于一。负偏差由可积极限函数支配而趋零，总量收敛即得加权的正偏差也趋零。严格地说，用随格距变化的非负权 $w(i/R)$ 或其两份乘积，先对加权核用 Fatou 及总量，再限于 $I$ 即可。这证明了零场两行。

沿用[主窗先读一条新桥 (2)](../largefield/row.md#在主窗上先读一条新桥)的 $R_t$。在 $\mu^0_{ff}$ 下 $S=\sum_i v_i T_i$ 满足
$$
                  \int(1+S^2)|R_t-1|\,d\mu^0_{ff}\to0.
$$
把绝对值移入一访或双访的积分，误差总量均由此式控制。这给带场的前两行。

## 两条桥各一访

固定同一 $w,v$，取含场轴的复自旋 $\xi_i=s_i^4+\mathrm i s_i^1$，写 $Q=\sum v_i\xi_i^2$。记号暂省略 $(t)$。按[场腿接法 (2)](../larger/pair.md#有限图上按磁端接法分开)，
$$
  \langle Q\rangle_t=\frac{t^2}2\sum_i v_i b_i,\quad
  \langle Q^2\rangle_t=\frac{t^4}4\sum_{ij}v_i v_j W_{ij},\quad
  2\langle(\Im Q)^2\rangle_t=\sum_{ij}v_i v_j(K_{ij}+t^2l_{ij}).
$$
又有 $0\le W_{ij}\le b_i b_j$，见[空三轴判别式 (3)](../duplicate/field.md#两处位置)。因此
$$
 0\le\sum_{ij}v_i v_j(b_i b_j-W_{ij})
   =\frac4{t^4}\left(\langle(\Im Q)^2\rangle_t-
                                 \operatorname{Var}_t(\Re Q)\right)
   \le\frac2{t^4}\sum_{ij}v_i v_j(K_{ij}+t^2 l_{ij})\longrightarrow0.
$$
末步由[二荷积分界 (3)](energy.md#结论)及 (1) 第二行，因为 $t\to\infty$。逐点的非负号使这也是一次范数结论。再用第一行及张量积的连续性，得到 (1) 第三行。

## 横向上界

[同一判别式 (3)](../duplicate/field.md#两处位置)还给 $K_{ij}W_{ij}\le l_{ij}^2$。任一子列上再取 (1) 同时几乎处处收敛的子列。离开对角且在此收敛集内，因 $p>0$，分母的极限严格正，故
$$
       \limsup_R K_{ij}(t)/b^2\le
      \frac{[2\alpha^2 p(x)G(x-y)p(y)]^2}{\alpha^2p(x)^2p(y)^2}
                       =4\alpha^2G(x-y)^2 .
$$
至此已得到 (2) 正部的依测度收敛。最后用[三腿核的谱估计](../duplicate/spectral.md)给出的 $K_{ij}(t)/b^2$ 关于 $R^{-3}\otimes R^{-3}$ 的一致可积性，即可通过积分。没有使用 $l_{ij}(t)/b^2$ 自身的平方尾。

## 任意固定数目的指定桥各一访

(1) 第三行可换成任意固定的 $k\ge1$。对 $k$ 条指定 $f\to f$ 桥按序号各读一枚实际时间，记积分为 $W_{i_1\dots i_k}(t)$。由切口计数和全部接场的项，
$$
 W_{i_1\dots i_k}(t)=\frac{\langle z_{i_1}^2\cdots z_{i_k}^2\bar z_f^{2k}\rangle_t}{(2k)!}
    =\left(\frac2{t^2}\right)^k
                     \langle \xi_{i_1}^2\cdots\xi_{i_k}^2\rangle_t .
$$
确实第一式中负腿到正腿的所有双射按端窗相同有同一值，切开每一对就是指定桥上的一枚标记。第二式中同号的各腿彼此不能相接，每根接场的腿给 $t/\sqrt2$。

有逐表上界 $0\le W_{i_1\dots i_k}(t)\le\prod_j b_{i_j}(t)$。在带正交实场的平面源中将负源固定为 $\bar z_f$，以正源微分读这些腿，所得部分导数序列满足同号 Rayleigh 比较，见[固定负源的实稳定性](../../continuity/cone-source.md#平面荷的逼近系数)及[正交场的使用](../largefield/subwindow.md#同窗余场下的子窗亏损)。具体在每处将同点腿也各自赋予独立变量。已微分的表记为 $A$，再添两腿 $a,c$，则原点的各系数满足 $m(A)m(Aac)\le m(Aa)m(Ac)$。故每添一根腿的比值随已有表增加而不增，按每组两根比较即得。可先用连通图、正权和正半径，再取极限。

另一方面，(1) 的证明已给 $2Q/t^2-\sum_i v_i b_i(t)\to0$ 于二次均值，也在所有固定阶成立。为说明后一加强，由[小剂量的双向指数矩](energy.md#用较小的实剂量补高矩)，$\Re Q$ 及 $\Im Q$ 减均值后除以 $t$ 有一致的各阶矩。该处取局部尺度 $R$，一般的非负有界 $w$ 可用同一证明。具体地，零场的小指数矩用光滑正包络及荷展开，(4) 只要求定阶上界，此时 $m_R\asymp1$。一访均值误差仍用同一正包络控制双访。两份固定角度作差即可处理虚部。于是 $\langle(2Q/t^2)^k\rangle_t$ 与 $[\sum_i v_i b_i(t)]^k$ 之差趋零。结合逐表方向并取 $w$ 覆盖 $I$，得到
$$
    \boxed{\qquad W_{i_1\dots i_k}(t)/b^k
             \longrightarrow\prod_{j=1}^k\alpha p(x_j)^2
                        \quad\text{于 }L^1(I^k).\qquad}             \tag{3}
$$
此处每条桥只用一处时间，尚未控制强场横向平面上任意多个纯二荷的乘积。
