# 一枚原角真号与已读表上的格差

**原格定理，研究推导待复核。** 三维零场最近邻自由 XY 取 $\beta_\chi$。写 $G(x)=E(s_0\cdot s_x)$，$X_R=\sum_{Q_R}G$，$a=(X_R/R^3)^{1/2}$，$l=X_R^{1/3}$。用[稀疏真号整表的两项输入](../coboundary/tape.md#结论)，特别
$$
 G(x)\le C a^2 (R/(1+|x|))^p\quad (|x|\le C_1R),
                      \qquad 1<p<3/2 .
$$
这允许正下密度的[纪录半径](../winding/prefix.md)，也允许在有[非零全格距弱极限 W](../normalization.md)时取所有充分大的半径。下文无需标准柱曲率，亦无需给定整盒后恢复磁记录。使用的报告全为**一份样本的实际真号**。

## 局部标记

在固定倍数的 $R$ 盒中选两两距离至少 $c l$ 的点 $x_j$，记 $u_j=x_j/R$。在每点预先指定单位色轴 $b_j$，写
$$
    \eta_j(x)=\operatorname{sgn}(b_j\cdot s_x),\quad
    Y_j=\eta_j(x_j),\quad
    m_j=E[Y_j\mid s_{x_j+e},\ |e|=1].
$$
$m_j$ 是用六邻点计算的单点 Gibbs 均值，$|m_j|\le1-\delta$，$\delta>0$ 只依赖温度。向量 $\nabla_+\eta_j$ 的第 $k$ 项为 $\eta_j(x_j+e_k)-m_j$。给各点一组确定的空间速度 $v_j$ 和实数 $c_j$，令
$$
 B=\max_j(|v_j|+|c_j|)+\max_{j\ne k}
                 |v_j-v_k|/|u_j-u_k|,\qquad
 W_j(v,c)=\frac{Y_j}{1+Y_jm_j}
             \left(R v_j\cdot\nabla_+\eta_j+c_j m_j\right).
$$
没有要求 $c$ 的差商界。$W_j$ 是预测目标，揭露 $Y_j$ 时不另给六邻点。任取一枚根 $i$ 及与之不交的任意确定子表 $S$，置
$$
 \begin{aligned}
    L_S&=E[\textstyle\sum_{j\in S} W_j\mid Y_S],\\
    T_{i,S}&=E[R v_i\cdot\nabla_+\eta_i+c_i m_i\mid Y_S]
          +\operatorname{Cov}\left(Y_i,\sum_{j\in S} W_j\mid Y_S\right).
 \end{aligned}
$$
所有条件量均用上述真实联合律。对任意固定 $1\le h<\infty$ 有
$$
 \boxed{\qquad
     \|L_S\|_h\le C_h B,\qquad
     \|E[Y_i\mid Y_S]\|_h\le C_h a,\qquad
     \|T_{i,S}\|_h\le C_h B a .
       \qquad}                                                     \tag{1}
$$
特别地，当根的两项系数都为零时，第三式是对条件协方差本身的界。$S$ 可为任意与自旋独立的随机顺序中根之前的表，乃至固定整个顺序后使用。对 $j\in S$ 将确定的速度整体乘以一个掩膜，须在乘完后计算 $B$。

还有两种**局部的幂次改进**。取任意 $0<\theta<3/2-p$ 和 $U\subset S$，令 $\delta_U=\min(1,a^2|U|)$，零点取零。则
$$
 \boxed{\begin{aligned}
     \|L_S-L_{S\setminus U}\|_h&\le C_{h,\theta} B\delta_U^{\theta/3},\\
     \|T_{i,S}-T_{i,S\setminus U}\|_h
                 &\le C_{h,\theta} B a\delta_U^{\theta/3}.
 \end{aligned}}                                                    \tag{2}
$$
两份条件量均在同一套 $Y$ 上计算，删表后相应的标记也删掉。若 $v,c$ 仅在 $U$ 上非零，(2) 的第二项里 $T_{i,S\setminus U}=0$。例如以 $i$ 为心，取单位空间方向 $e$，
$$
           v_j=2(e\cdot z_j)z_j-|z_j|^2e,\qquad
           c_j=2\Delta(e\cdot z_j),\qquad z_j=u_j-u_i .
$$
只把标记乘以光滑截断 $\chi(z_j/s)$，$\chi$ 支在单位球。此时 $B\le C s$，$0<s\le1$。球内有其它点时 $s\gtrsim l/R$，打包给 $a^2|U|\lesssim s^3$。故即使仍给整张 $Y_S$，
$$
   \left\|\operatorname{Cov}\left(Y_i,\sum_{j\in S}
                    \chi(z_j/s) W_j(v,c)\mid Y_S\right)\right\|_h
                                 \le C_{h,\theta,\chi} a s^{1+\theta}.
                                                                    \tag{3}
$$
未加截断的标记中单项可达 $O(R)$。这里未先对每项取绝对值。

## 从真号到单步鞅差

暂给定所有测点以外的全部自旋。各测点彼此不邻接，$Y_j$ 条件独立，取值 $y$ 的概率为 $(1+y m_j)/2$。因此 $W_j$ 条件均值为零，与 $Y_j$ 的条件乘积均值正是括号中的目标。特别地，在 $S$ 之后新增根 $i$ 时，令 $m=E[Y_i\mid Y_S]$，则
$$
             L_{S\cup i}-L_S=\frac{Y_i-m}{1-m^2}T_{i,S}.           \tag{4}
$$
这是二值条件空间中中心化函数的投影公式，且 $|m|\le1-\delta$。若从任一顺序依次揭开全表 $D$，则
$$
                     E L_D^2=\sum_{i\in D}
                             E\frac{T_{i,S_i}^2}{1-m_{i,S_i}^2},
                                                                    \tag{5}
$$
其中 $S_i$ 为该次序的历史。特别是在估计一份与所有根无关的误差标记时，可直接支付整表的一次二阶范数。此式还允许按先前的答案选择下一点。此时在给定历史上用相应的已知子集，选择本身不增加剩余自旋的信息。

记 $f_S$ 为 $Y_S$ 对独立公平号的密度，$b_S=f_S E[Y_i\mid Y_S]$，$A_C=E\prod_{j\in C}Y_j$。在每个 $A_C$ 上定义线性算子
$$
  D A_C=\sum_{j\in C}\left[
     R\sum_k v_{j,k}\big(A_C(x_j+e_k)-A_C\big)+ c_j A_C\right] .
$$
只移动标出的一个点，读数轴不变。按 $y_C=\prod_{j\in C}y_j$ 展开，
$$
 f_S=\sum_{C\subset S}A_C y_C,\qquad
 b_S=\sum_{C\subset S} A_{C\cup i}y_C .
$$
以 $D$ 逐系数作用即有
$$
          L_S=\frac{D f_S}{f_S},\qquad
          T_{i,S}=\frac{D b_S}{f_S}-\frac{b_S D f_S}{f_S^2}.         \tag{6}
$$
确实对 $W_j$ 先作上节条件平均，有 $Y_j$ 因子时给实际相邻真号与原真号之差及原真号的均值，缺 $Y_j$ 时为零。$D b_S$ 包含对根作用的一项。因而这两个等式是原格恒等式，$D$ 无需来自格距微分。

## 带一枚固定点的系数估计

写 $\nu$ 为独立公平号。对 $F=f_S$ 取 $d_*=0$，对 $F=b_S$ 取 $d_*=1$。记 $F_n$ 为总腿数 $n$ 的齐次项，即自由号次数 $n-d_*$。以下对 $F_n$ 与 $B^{-1}D F_n$ 同时证明
$$
  \|F_n\|_{L^h(\nu)}\le
           a^{d_*}\frac{C_h^{n+1}}{(n!)^\epsilon}.                 \tag{7}
$$
$B=0$ 时省去导数。若只取自由标签中有一枚属于 $U$ 的项，右侧还可乘 $C_{h,\theta}\delta_U^{\theta/3}$，并允许缩小 $\epsilon>0$。各界一致于 $S$ 和根。

先不取 $D$。无根时由[整表阶乘尾 (2)](../coboundary/tape.md#结论)对真过去再积分。任意平移使整表离一张坐标镜的距离为 $R$ 的固定正倍即可。有根时用[任意奇函数 (1)](../entropy/sign.md)换成全第一色 $X$。由[旋转等式及两色比较](../../os/cluster.md#分量不等式)，
$$
  |A_{C\cup i}|\le C_0^{n}
      \sum_{j\in C} G(x_j-x_i)\, E\prod_{k\in C\setminus j} X_{x_k}.
$$
先用 Cauchy，再按 $j$ 及剩余子表求和。因 $\sum_{j\ne i}G(x_j-x_i)^2\le C a^2$，对剩余表用同一阶乘尾，得到 (7) 的二阶版。高阶用公平号的逐位超收缩。整表的小幅形变只要保留点距和固定倍盒也有同一界。

为处理靠得近的标签，按配置中最小点距 $d$ 截到 $R$，记 $j=\lfloor\log_2(R/d)\rfloor$。用[树坐标上盖 (1)](../coboundary/branch.md#以树边为坐标) $W_C$，下标包含可能的固定根。取 $b>1$ 使 $2bp<3$。对每个自由标签按每点质量 $a^2$ 求和，$W_C^2$ 的 $b$ 阶范数至多 $C_b^n n!$。确实在每个匹配中，合并原标签与镜像标签后每个顶点至多有两条非平凡边，自环的因子有界。逐个对自由标签用 Cauchy 及打包行和，即使最后留下固定顶点也适用。系数只在互异指标上取值。出现距离至多 $2^{-j}R$ 的一对时位置质量至多 $C^n n^2 2^{-3j}$，有一枚自由标签属于 $U$ 时改为 $C^n n\delta_U$。故按 Hölder 并除去 $(n-d_*)!$，
$$
    \left(\sum_{C\text{ 在该档}} a^{2n}W_C^2\right)^{1/2}
      \le C_b^n a^{d_*}
                   \min(2^{-3j},\delta_U)^{(1-1/b)/2}.             \tag{8}
$$
无 $U$ 限制时取 $\delta_U=1$。当 $b$ 充分接近 $3/(2p)$ 时，$3(1-1/b)/2>\theta$。把一小部分幂留作 $j$ 的几何尾，另一小部分用于和 (7) 的阶乘尾插值，就能保留所称的 $\theta$。

## 同步格差的费用

以下令 $B=1$。只须证二阶，再用逐位超收缩。取 $n\le (\log R)^2$，固定上节的档 $j$，以 $A_C(t)$ 表把点同时移至 $x_k+t Rv_k$ 后按均值独立取整的系数。暂不乘 $c_k$ 的权。对每个 $C$ 用[树边插值 (2)、(5)](../coboundary/branch.md#以树边为坐标)，真过去按原律积掉，沿该直线取次数至多 $C n^2 m$ 的多项式 $P_{C,m}(t)$，其中 $m\ge m_0=\lceil C(n+j+2)^6\rceil$。因为每条实际树边的速度差至多为边长，虚边速度至多为 $R$，对 $|t|\le m^{-30}$ 有
$$
    |A_C(t)-P_{C,m}(t)|
         \le a^n(e^{-c m}+C m^{C_0}W_C/d^2),\qquad
    |P_{C,m}(t)|\le C a^n W_C .
                                                                    \tag{9}
$$
这里 $m$ 从 $m_0$ 翻倍到第一次不小于 $\max(m_0,(\log R)^2)$ 的 $m_*$。$d\gtrsim l\gtrsim R^{1-p/3}$ 保证所需 $d\ge m_*^{40}$。对同一档同时使用 (9)。每个固定时刻的移动整表仍有共同的阶乘尾，无须在同一项内改变 $C$ 的分组。故作为以 $C$ 为坐标的向量，在上述区间有
$$
 \begin{aligned}
 \|P_{m}\|_2
    &\le a^{d_*}\left(L_{nj}+C^n(e^{-c m}+m^{C_0}/l^2)\right),\\
 \|P_{2m}-P_m\|_2
    &\le a^{d_*} C^n(e^{-c m}+m^{C_0}/l^2),
 \end{aligned}
$$
其中第二行在较短区间，$L_{nj}=C^n (n!)^{-\epsilon}2^{-\epsilon j}\delta_U^{\theta/3}$。第一行用 (7) 无导数版与 (8) 插值，移动后 $W_C$ 仍可用原值乘 $C^n$。两项的区间上界均可用 Markov 多项式不等式取一次导数，只多 $m$ 的固定幂。由此对 $P'_{m_*}(0)$ 只花 $m_0$ 的固定幂乘 $L_{nj}$，另付 $C^n$ 乘初档指数误差和末档 $m_*^{C_1}/l^2$。实际使用时对两行的误差也保留 (8) 中的 $2^{-\epsilon j}\delta_U^{\theta/3}$，因为 $W_C\ge1$。

对每个单点单位格差，在同一棵树中作 Taylor 展开。每个受影响的树边坐标改变至多一，二阶余项由树箱上界和两次 Markov 不等式估为 $a^n C m_*^{C_2}W_C/d^2$。一阶项按 $R v_{j,k}$ 求和正好是 $P_{C,m_*}'(0)$。因此实际格差多出的费用至多
$$
          C^n a^{d_*} R\big(e^{-c m_*}+m_*^{C_3}/l^2\big)
                        2^{-\epsilon j}\delta_U^{\theta/3}.
$$
这里仅有格差一步产生 $R$，且 $R/l^2\lesssim R^{-1+2p/3}$。为说明大阶时的阶乘尾，可将上述截断 $n\le(\log R)^2$ 缩为 $n\le N_R=\lceil C_*\log R/\log\log R\rceil$，$C_*$ 任意固定。于是最后的 $R^{-1+2p/3}$ 足以支付 $C^n(n!)^{\epsilon'}$，取 $\epsilon'>0$ 充分小。$c_k$ 项直接用无导数版。对 $n>N_R$ 逐标签用原阶乘尾，格差只付 $C R n$，可先取 $C_*$ 充分大再缩小 $\epsilon'$。具体地，单腿平移在所有子表上求平方和时，可先对每个点独立等概率选不动或同一单位平移，指定某一腿移、其余不动的费用至多 $2^n$。只对实际入选的 $n$ 个位置规定，因而没有整张表的体积因子。$U$ 限制和任意固定的点序编号仍可保留。将 $j$ 的几何尾相加即得带 $D$ 的 (7)。

最后由[真号密度的负矩 (3)](../coboundary/tape.md#结论)，对每张子表有 $\|f_S^{-1}\|_{L^h(\nu)}\le C_h$。由 (7) 对 $f_S,b_S$ 及其格差求和，把去掉 $U$ 的密度视为同一公平号空间中的函数。差恰好只保留至少一枚自由标签属于 $U$ 的项。将 (6) 分子分母分别相减，用负矩和 Hölder，再乘一次真实密度，即得 (1)、(2)。全程只在实际先验和未变形的真号上作条件平均。
