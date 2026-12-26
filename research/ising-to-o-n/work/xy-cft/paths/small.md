# 对任意薄子表可相加的单根估计

**原格定理，研究推导待复核。** 在[真号格差标记](mark.md)中假设三维自由 XY 在 $\beta_\chi$ 有 [W](../normalization.md)。取 $2\Delta<p<3/2$，$1\le h<\infty$。取任一根 $i$ 和任意子表 $S$，$i\notin S$，点距仍至少 $c l$。允许 $S$ 贴近根。写
$$
 \begin{aligned}
    w(j,k)&=1+|u_j-u_k|^{-p}\quad(j\ne k),&
    d(S)&=a^2 |S|,\\
    r_i(S)^2&=\sum_{j\in S}a^2 w(i,j)^2,&
    b(S)^2&=\sum_{\substack{j,k\in S\\ j\ne k}}a^4 w(j,k)^2 .
 \end{aligned}
$$
三个量均有一致上界，且
$$
       r_i(S)\le C d(S)^{1/2-p/3},\qquad
       b(S)\le C d(S)^{1-p/3}.                                    \tag{1}
$$
这是按距离由近及远排列求和，第 $m$ 枚至少距 $c m^{1/3} l$。若 $S$ 与根相隔至少 $c_0 R$，则 $r_i(S)\le C(c_0)d(S)^{1/2}$。

## 任意分组

用[不动根](root.md)的速度，坐标换成 $u_j-u_i$。仍用该处的 $H_R$，此处写成
$$
      H_{i,S}=a^{-1}\operatorname{Cov}\left(
                  Y_i,\sum_{j\in S}W_j\mid Y_S\right).
$$
记 $\mathcal D$ 为[逐系数格差](mark.md#从真号到单步鞅差)，$A_C=E\prod_{j\in C}Y_j$。置
$$
                 V_{i,S}=a^{-1}\sum_{j\in S}
                                    \mathcal D A_{\{i,j\}}Y_j .
$$
则有与各点及色轴无关的 $\epsilon_R\to0$ 使
$$
     \boxed{\qquad
       \|V_{i,S}\|_h\le \epsilon_R r_i(S),\qquad
       \|H_{i,S}-V_{i,S}\|_h\le C_h r_i(S)b(S).
           \qquad}                                                 \tag{2}
$$
特别地，在任何固定远盒上第二项为 $O(d(S)^{3/2-p/3})$，幂次严格大于一。对第一项保留其在真号上的线性形式即可，无需任何 $\epsilon_R$ 速率。

任取两两不交的子表 $S_\alpha$，$S=\bigcup S_\alpha$，$D_*=\max_\alpha d(S_\alpha)$，$|c_\alpha|\le1$ 为确定实数。各个 $H_{i,S_\alpha}$ 分别只条件于**本组**真号，所有 $H$ 在同一套原格样本上计算。则
$$
  \boxed{\quad
    \left\|\sum_\alpha c_\alpha H_{i,S_\alpha}\right\|_h
     \le r_i(S)\left(\epsilon_R+
                      C_h d(S)^{1/2}D_*^{1/2-p/3}\right).
           \quad}                                                  \tag{3}
$$
确实线性项之和仍只付一次 (2) 的第一项，余项用 Cauchy，
$$
             \sum_\alpha r_i(S_\alpha)^2=r_i(S)^2,\qquad
             \sum_\alpha b(S_\alpha)^2\le C d(S)D_*^{1-2p/3}.
$$
允许先抽与自旋独立的任意顺序、前缀和分组，给定它们后逐次用上式。无须各组形状规则或相互间有正距。

## 稀疏度保留任意固定次幂

沿用[标记界 (6)](mark.md#从真号到单步鞅差)的密度 $f_S$、带根分子 $b_S$。带括号的 $b(S)$ 仅是上述确定数。写
$$
         f_S=\sum_{m\ge0}F_m,\qquad
         a^{-1}b_S=\sum_{m\ge0}J_m ,
$$
其中 $F_m,J_m$ 在公平号空间 $\nu$ 上分别取 $2m,2m+1$ 次，$F_0=1$，$\mathcal D J_0=V_{i,S}$。以下系数上界对任何[速度范数](mark.md#局部标记)至多一的标记成立。任取固定正整数 $M$，有 $\kappa>0$ 使
$$
  \begin{aligned}
  \|F_m\|_h+\|\mathcal D F_m\|_h
         &\le \frac{C_{h,M}^{m+1}}{(m!)^\kappa}\, b(S)^{\min(m,M)},\\
  \|J_m\|_h+\|\mathcal D J_m\|_h
         &\le \frac{C_{h,M}^{m+1}}{(m!)^\kappa}\,
                          r_i(S)b(S)^{\min(m,M)} .
  \end{aligned}                                                     \tag{4}
$$
这里 $0^0=1$，允许用公平号律或真实律。对上节特殊共形速度，若固定阶的对应分离磁核满足 $\dot P_n=0$，则该阶两行中相应的**导数**还可乘 $\epsilon_{R,n}\to0$，这里 $n=2m$ 或 $2m+2$，计入根。二点总能如此。

证明分三步。先取 $2\Delta<p_0<p_1<p$，$w_s$ 表以 $s$ 代替 $p$。对任一含 $n$ 枚互异标签的偶数阶单项，$C$ 包括可能的根，定义
$$
              U_s(C)=\sum_{\pi}\prod_{\{j,k\}\in\pi}w_s(j,k)
$$
为该组本身全部完全配对之和。任意奇读数的[第一色比较](../entropy/sign.md)和 Wick 给 $|A_C|\le C_0^n a^n U_{p_0}(C)$。令 $N_R=\lceil\log R\rceil$。有
$$
     |\mathcal D A_C|
       \le C_0^n a^n U_{p_1}(C)
                 \begin{cases}1,&n\le N_R,\\ R n,&n>N_R.\end{cases}
                                                                    \tag{5}
$$
大阶只逐点移一步，点距仍可比。为说明小阶，记 $d$ 为最近距离截到 $R$，$j=\lfloor\log_2(R/d)\rfloor$。在[树边插值 (2)](../coboundary/branch.md#以树边为坐标)中先对真过去积分，得到 $a^{-n} A_C$ 的标量多项式。其在整个实箱上的上界可改为 $C_1^n U_{p_0}(C)$。确实，整数点沿树路径改变的相对距离至多为原距离的 $n/m^{24}$ 倍，这里 $m$ 暂为插值精度。故整数点的真值有此上界，插值误差 $e^{-c m}$ 可并入。逐坐标 Markov 不等式从整数点到实箱只乘二，见[实箱估计](../coboundary/branch.md#回到条件向量)。整个步骤只对已积掉真过去的数值使用。

沿速度直线在 $|t|\le m^{-30}$ 上取该多项式，$m$ 自 $\lceil C(n+j+2)^6\rceil$ 翻倍到首次达到 $(\log R)^2$，若已达到则不翻倍。将两相邻精度的多项式相减。此处可以直接在**树参数**上以各坐标保均值随机取整到整数。两个多项式都在这些整参数上以 $e^{-c m}$ 逼近同一值，二阶取整误差由两次 Markov 不等式至多
$$
                 C_1^n m^{C_2} U_{p_0}(C)/d^2 .
$$
限制到直线后再取一次导数，每档至多多付 $m$ 的固定幂。末档按原点位置逐个作单腿一格 Taylor 展开，线性项之和恰为该直线导数，余项至多再乘 $C R n$。因 $R/d^2\le C R^{-1+2p_0/3}$ 且所有精度为 $\log R$ 的固定幂，同[同步格差](mark.md#同步格差的费用)得到
$$
        |\mathcal D A_C|\le C_1^n a^n(n+j+2)^{C_3} U_{p_0}(C).
$$
将每个配对改成含指定最近对的配对。若最近两点 $x,y$ 分别接 $v,w$，将这两边换成 $(x,y),(v,w)$。因 $|v-w|\le3\max(|x-v|,|y-w|)$，旧权至多为新权的常数倍。映回的重数至多 $2n$。故用 $p_1$ 代替 $p_0$ 多得的 $2^{(p_1-p_0)j}$ 可吸收 $j$ 的任意固定幂，由此得到 (5)。同理再用一次 $p$ 可在 (5) 小阶中多留一个 $2^{-(p-p_1)j}$。

第二步，对每条完配先在**有序**自由标签上取二阶范数，每标签质量 $a^2$。每条自由边给 $b(S)$，唯一的根边给 $r_i(S)$。放开跨边的互异要求，边内仍不许自配。再对所有配对用三角不等式，最后除以自由腿阶乘的平方根。$n$ 条腿的配对数为 $(n-1)!!$，除以 $\sqrt{(n-1)!}$ 后至多为 $C^n$。由于每条腿本有一份 $a$，根又已预除一份 $a$，这就给出 (4) 右侧把 $b(S)$ 的幂换成 $m$、去掉阶乘分母、对 $n>N_R$ 再乘 $R n$ 的二阶上界。

第三步，另有[标记阶乘尾 (7)](mark.md#带一枚固定点的系数估计)。对 $m\ge M+2$，将第二步上界取 $(M+1)/m$ 次幂，阶乘尾取 $1-(M+1)/m$ 次幂。为补回带根情形中损失的 $r_i(S)$ 的幂，注意
$$
             r_i(S)\ge d(S)^{1/2},\qquad
             b(S)\le C d(S)^{1-p/3}\le C' r_i(S).
$$
故可用多出的一份 $b(S)$ 补回。$m\le M+1$ 只用第二步。插值后 $n>N_R$ 时 $(R n)^{(M+1)/m}$ 有界，且保留固定正幂的阶乘分母。逐位超收缩给公平号高矩，再由真实密度的一致二阶界换回真实矩。这样就证明了 (4)。

对固定阶的改进，用 (5) 的额外档尾处理 $j$ 大的部分。其余部分先固定 $j$ 的上限，由[分离时的真号格差收敛](root.md#由原格取极限)及 $\dot P_n=0$，有 $|\mathcal D A_C|=o(a^n)$，对任意轴也一致，因为一阶谐波系数有界，所余高谐波的绝对值估计与轴无关。此证明给出对应于 (5) 的 $o(a^n)U_p(C)$ 上界，取二阶和即可。

## 商的余项

由 (4) 得
$$
 \begin{aligned}
   \|f_S-1\|_h+\|\mathcal D f_S\|_h&\le C_h b(S),\\
   \|a^{-1}b_S\|_h+\|\mathcal D J_0\|_h&\le C_h r_i(S),\\
   \|a^{-1}\mathcal D b_S-\mathcal D J_0\|_h&\le C_h r_i(S)b(S).
 \end{aligned}
$$
代入[标记商式 (6)](mark.md#从真号到单步鞅差)，用[密度负矩](../coboundary/tape.md#结论)及 Hölder 即得 (2)。线性部分由 (5) 的二点改进给出，对确定有界乘子 $c_\alpha$ 的推广也直接由其逐系数上界成立。

更精确地，若从 (2) 减去第一项非线性修正，则
$$
   \left\| H_{i,S}-V_{i,S}
     -\left(\mathcal D J_1 - V_{i,S} F_1-J_0\mathcal D F_1\right)
   \right\|_h\le C_h r_i(S)b(S)^2 .                                 \tag{6}
$$
将 $1/f_S$ 写成 $1-(f_S-1)+(f_S-1)^2/f_S$，对 $f_S^{-2}$ 只分出常数，其余用 (4) 的 $M=2$ 即证。括号中最后两项的范数均为 $o_R(1)r_i(S)b(S)$。这同时指出把分组和 (3) 换成整表响应时首个尚须处理的量。即使每组只有一枚报告，$\mathcal D J_1$ 仍含有跨三组的四点格差。对这样的混合项，(3) 未给出小量。
