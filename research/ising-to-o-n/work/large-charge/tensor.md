# 任意多点荷插入的低能带与首达散布

延续[整带估计](band.md)的记号，横截面 $B$ 有限连通，时间步为一层，侧壁自由。$P=K/\lambda_0$，$H=-\log P$，$\Pi_E=\mathbf1_{[0,E]}(H)$。令
$$
 G_t(x,y)=\langle z_y\psi_0,P^t z_x\psi_0\rangle,\qquad
 W_L=2\sum_{j\ge0}G_{(2j+1)L},
$$
其中 $L\ge2$ 为偶数。$G_t$ 是无限时间自由柱的真空点积矩阵。每个矩阵正半定且逐项非负，级数因 $m=E_1>0$ 收敛。对任意整数 $k\ge1$ 和 $B^k$ 上任意复张量 $c$，定义乘算子
$$
 A_c=\sum_{\mathbf x\in B^k}c_{\mathbf x}\prod_{\nu=1}^k z_{x_\nu}.
$$
允许重合点，无需对称性或乘积分解。则
$$
 \boxed{\qquad
 \|P^{L/2}A_cP^{L/2}\|^2
 \le k^k \langle |c|,W_L^{\otimes k}|c|\rangle .\qquad}                 \tag{1}
$$
右侧只含单荷真空核，左侧包含所有输入输出荷。$k=1$ 的上界与 [band.md](band.md) 相同。一般 $c$ 的生成多项式未必实稳定，改在交替矩的两端保留固定荷，再用张量收缩估计整个配对和。

在题设 $\beta=\beta_\chi$ 和自由 $B_R$，取 $\mathcal P_p=\Pi_{E_p}$。对任意正整数 $p$、$1\le k\le 2p$ 及任意 $k$ 个横向点，
$$
 \boxed{\quad
 \left\|\mathcal P_p\left(\prod_{\nu=1}^k z_{x_\nu}\right)
             \mathcal P_p\right\|^2
 \le \left[C E_p\big(1+\log_+(E_p/(k m))\big)\right]^k
 \le \left[C E_p\big(1+\log_+(p^2/k)\big)\right]^k .
 \quad}                                                               \tag{2}
$$
常数对 $R,p,k$ 一致。这是整带算子范数，亦控制每个单位输入对任意正交单位输出族的矩阵元平方和。选时间间隔时可付一次 $e^{2LE_p}$，因此即使 $k$ 与 $p$ 同阶，右端括号里也没有额外的 $k$ 倍。

## 从任意固定端荷取真空上界

先假定 $c\ge0$ 且非零，写 $D=P^{L/2}A_cP^{L/2}$。固定输入荷 $a\in\mathbb Z$，令 $e_a=z_o^a$，其中 $o\in B$。因 $D^*D$ 在这一扇区的 Fourier 矩阵严格正，
$$
 \|D|_{\mathcal H_a}\|^2
 =\lim_{n\to\infty}\langle e_a,(D^*D)^n e_a\rangle^{1/n}.
$$
括号是时间长 $2nL$ 的有限自由柱积分除以 $\lambda_0^{2nL}$。若先按无荷柱归一化，只差因子 $\langle 1,P^{2nL}1\rangle\le1$。端点各有 $|a|$ 条标号外腿，一端正、一端负。内部按间隔 $L$ 交替插入 $n$ 次 $A_c$ 和 $n$ 次 $\bar A_c$，距端点至少 $L/2$。每次插入有 $k$ 条同号标号腿。

固定各插入位置，按[复 Wick 界](../loop/overlap.md)以正负腿间全部双射的点积乘积和作上界。各点积先按 Ginibre 增边至无限时间柱。这里同一顶点即使有多条外腿也按标号计算。

## 每个双射的一次 Cauchy–Schwarz

正、负两侧各有 $N=nk+|a|$ 条腿。按各自顺序记腿时刻为 $s_i,t_j$。展开内部插入的横向位置求和后，正侧张量为 $U=c^{\otimes n}\otimes\mathbf1_o^{\otimes |a|}$，负侧为同样的 $V$，按各自腿的顺序排列。对双射 $\pi$，与第 $i$ 条正腿对应的矩阵为 $G_{|s_i-t_{\pi(i)}|}$。将每个矩阵的正平方根分到两侧，Cauchy–Schwarz 给该双射的贡献上界
$$
 \langle U,(\bigotimes_i G_{|s_i-t_{\pi(i)}|})U\rangle^{1/2}
 \langle V,(\bigotimes_j G_{|s_{\pi^{-1}(j)}-t_j|})V\rangle^{1/2}.
$$
再对 $\pi$ 求和用一次 Cauchy–Schwarz。正侧平方和中去掉 $\pi(i)$ 的互异约束，只会增加结果，因为各张量积的二次型非负。所得为
$$
 \left\langle U,\left(\bigotimes_i\sum_j G_{|s_i-t_j|}\right)U\right\rangle .
$$
负侧同理。各矩阵的平方根不需逐项非负。

每个内部正腿看到的内部负腿矩阵和至多为 $k W_L$。还须处理端点，不能给每个内部腿都加一个固定误差再取根。令 $b_i$ 为该腿到负端点的时间距离。因 $\|G_t\|\le\|G_0\|e^{-tm}$，该腿的总矩阵和按半正定序至多为
$$
 k W_L + |a|\|G_0\|e^{-m b_i}\mathbf1 ,
$$
其中 $\mathbf1$ 在此处为单位矩阵。$W_L$ 严格正定，因为 $P$ 单射、向量 $z_x\psi_0$ 线性无关。故上界还可写成
$k(1+C_{B,a,k,L}e^{-m b_i}) W_L$。所有额外标量的积对 $n$ 有界，因为从任一端点往内按 $L$ 等距排列且每层只有 $k$ 个该侧外腿。对正端点本身的 $|a|$ 条腿，每条的矩阵和范数也由几何级数一致控制。于是正侧平方和至多为
$$
 C_{B,a,k,L}'\left[k^k\langle c,W_L^{\otimes k}c\rangle\right]^n .
$$
负侧有同样估计。取 $n$ 次根后所有端点常数消失，再对输入荷取上确界。对复 $c$ 只需用 Fourier 矩阵元绝对值被 $|c|$ 所对应的矩阵元逐项控制，即得 (1)。

## 将时间间隔按插入次数放大

当 $E_p\ge1/4$ 时 (2) 由酉性成立。否则取不小于 $k/E_p$ 的最小正偶数 $L$。低能带两侧的 $P^{-L/2}$ 在算子范数平方上合计付出 $e^{2LE_p}\le C^k$。对指定单项式在 (1) 中取单点张量，由[单点谱求和](band.md)有
$$
 W_L(x,x)\le \frac{C}{L}[1+\log_+(1/(mL))].
$$
故每腿的 $k$ 倍被 $1/L$ 抵消到 $E_p$。再用[电荷平方上界 (11)](mass.md)便得 (2)。只有这一节使用临界全格红外界。

## 全部末段同时落在一个集合

取[落点双流](landing.md)的推广。固定两个整数 $a>b$，令 $k=a-b$，$p=\max(|a|,|b|)$。在长 $2n$ 的柱中两份流的端荷分别为 $a,b$，端点在同一个横向位置。差方向在两端各补 $k$ 条标号外腿。沿所有右腿逆溯至第一次抵达中层，所得无序重集记为 $\mathcal X$。对每个确定重集 $\mathbf x$，
$$
 \limsup_{n\to\infty}\Pr(\mathcal X=\mathbf x)
 \le \left|\left\langle\psi_a,\left(\prod_{\nu=1}^k z_{x_\nu}\right)
                         \psi_b\right\rangle\right|^2.                 \tag{3}
$$
事实上，记两端为 $u,v$，在所有指定落点处不配对。事件在其他位置的配对中即可判定，因为所有右末段在停止前都还没有访问中层。在差方向反转这些末段及全部右外腿，原方向不变，得到两色源
$$
 a u-b v-\sum_\nu x_\nu,\qquad
 b u-a v+\sum_\nu x_\nu
$$
（$x_\nu$ 指相应的时空点）。从标号右腿走到不配对处唯一恢复反转段，不另选它们与落点的对应。两侧已对各落点的配对求和，因此无新阶乘。两积分时间反射后相等，在固定截面、固定荷数取两端首投影便给 (3)。

于是任何非空 $S\subset B_R$ 都满足
$$
 \limsup_{n\to\infty}\Pr(\mathcal X\subset S)
 \le { |S|+k-1\choose k}
        \left[C E_p(1+\log_+(E_p/(k m)))\right]^k .                     \tag{4}
$$
特别地若 $R E_p\le C_0 p$，$k\ge c_0p$，右端至多
$$
 \left[C_{c_0,C_0}\,\frac{(|S|+p)\log(2p)}R\right]^k .
$$
这里可取 $a=p,b=0$，或取对称荷 $a=-b=p$。固定 $p$ 后，全部 $p$ 条末段落到同一预定小集合的概率有 $p$ 次幂衰减。该估计控制的是全体同时落入，仍容许大量落点在某些区域聚集。它没有给出扇区能量的超线性增长。

最后说明只反转部分末段的障碍。指定右侧 $k$ 条外腿中固定的 $l$ 条，只沿这些腿到第一次抵达中层，$1\le l\le k$。对指定的 $l$ 重集反转所选右段，得到的两色源为
$$
 a u-(a-l)v-\sum_{\nu=1}^l x_\nu,\qquad b u-(b+l)v+\sum_{\nu=1}^l x_\nu .
$$
此时右端的差方向尚有两种符号。按固定标号分配符号、再求和右端配对仍给相同净源的积分，因每个方向的入出匹配是归一化概率。所选外腿可由标号恢复，末段不在其它位置停止，故指定落点的概率至多为新旧源积分之比。右端两首值乘积相对原来的比为
$$
 \frac{\lambda_{a-l}\lambda_{b+l}}{\lambda_a\lambda_b}
 =\exp(E_a+E_b-E_{a-l}-E_{b+l}) .
$$
因此若 $l<k$，首投影后会出现该比的 $n$ 次幂。严格荷凸性使它指数增长，不能将 (4) 直接套到指定子集。
