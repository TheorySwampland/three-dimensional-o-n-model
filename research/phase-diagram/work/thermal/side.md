# 看清一个子格的全部度数后仍有同一宏观闭环分拆

三维零场最近邻单位球面，$N\ge3$，在体积 $V=L^3$ 的偶环面取 $\beta_L\to\beta>0$。闭环、点配对数 $n_i$、闭环 $\gamma$ 的格步长 $\ell_\gamma$ 及各点访问数 $n_i(\gamma)$ 用[原单元的宏观分拆](../../../ising-to-o-n/work/phase-diagram/partition.md)记号。令
$$
  \alpha=N/2,\qquad
  a=\nu(X_0^2-Y_0^2),\qquad
  d=3\beta\nu(X_0X_{e_1}-Y_0Y_{e_1}),\qquad
  c=3\beta\nu(Y_0Y_{e_1}).
$$
有序时 $\nu$ 是沿 $X$ 的纯态，$Y$ 横向。无序时取唯一平移不变态，$a=d=0$。以下为研究推导，待复核。

## 结论

每条格边只看偶端，将整张偶点度数表记为
$$
     \mathcal D=\sigma(k_i:i\text{ 偶}),\qquad
     k_i=2n_i,\quad K=\sum_{i\text{ 偶}}k_i=\sum_\gamma\ell_\gamma .
$$
给每条闭环再记一个大小
$$
        p_\gamma=\frac1V\sum_i\frac{n_i(\gamma)}{\alpha+n_i}.
$$
按 $\ell_\gamma$ 降序，等长时任意排列。令 $(P_j)_{j\ge1}$ 服从 $\mathrm{PD}(0,\alpha)$，即按[分拆 (1)](../../../ising-to-o-n/work/phase-diagram/partition.md#一定理)定义的降序随机份额。则**给定 $\mathcal D$ 的条件律**依概率弱收敛，
$$
     \boxed{\qquad
       \mathcal L\left(\left(\frac{\ell_{(j)}}V,p_{(j)}\right)_{j\ge1}
                                  \middle|\,\mathcal D\right)
         \longrightarrow
             \mathcal L\big((d P_j,a P_j)_{j\ge1}\big).
               \qquad}                                                \tag{1}
$$
使用逐坐标拓扑。不足项补零。对每个有界连续测试，条件均值在所有固定有限阶范数收敛。因而可同时乘任意绝对值至多一的度数表测试，允许测试随体积和温度变化。这给出[总次数的奇偶投影](../../../ising-to-o-n/work/phase-diagram/split.md#四给定总次数的奇偶投影)在普通闭环上更细的版本。

## 逐个偶点的投影

先设 $m=m_*(\beta)>0$，$\lambda=d/m^2$。作[删环分解 (3)–(5)](../../../ising-to-o-n/work/phase-diagram/partition.md#二删环与另一轴的全部观测)。以 $j$ 表示按 $\ell/V$ 加权依次选择不同闭环的次数，$\mu_j$ 为记录这批闭环的有限测度，不在每步归一化。访问表 $v_i$ 为已经删除的配对访问数，删后各点用 $N+2v_i$ 维球面，仍只保留前 $N$ 个分量 $s_i$ 相互作用。记
$$
  x_b=\ell_b/V,\qquad r_j=d-\sum_{b\le j}x_b,\qquad
  k_i'=k_i-2v_i\quad (i\text{ 偶}).
$$
条件于已删闭环，$k'$ 正是残配对图的度数表。$\mu_j$ 并入剩余配对图后，对任一非负整阶 $l$，$\int (1+K/V)^l\,d\mu_j$ 一致有界，由至多 $(K/V)^j$ 的标记总权即可。以下仍用 $\int d\mu_j$ 表包含 $k'$ 的积分。

设 $\omega_v$ 是升维后的乘积先验，记
$$
   U_i=s_i\cdot\sum_{u\sim i}s_u,\qquad
   U_{i,X}=X_i\sum_{u\sim i}X_u .
$$
给定 $v,k'$ 后用如下辅助自旋期望 $[\ ]$，
$$
        d\pi_{v,k'}\ \propto\ \prod_{i\text{ 偶}} U_i^{k_i'} d\omega_v ,
      \qquad
        B_X=\frac1V\sum_{i\text{ 偶}} k_i'\frac{U_{i,X}}{U_i}.
                                                                    \tag{2}
$$
全部 $k_i'$ 为偶数，故为正测度。$k_i'=0$ 的项定义为零，其余分母几乎处处非零。令
$$
           R=\frac{2}{V}\sum_{u\text{ 奇}}s_u .
$$
只在奇点求平均以免后续逐点反射改变它。对任意只读历史和原度数表的有界 $f$，有
$$
   \boxed{\quad
      \int f [R_Y^{2p}]\,d\mu_{j+1}
            =N\int f[B_X R_Y^{2p}]\,d\mu_j
       \qquad (p=0,1,\ldots).
       \quad}                                                        \tag{3}
$$
左端 $f$ 不读最新选出的闭环，但允许它通过原总表 $k$ 进入。事实上在残图每个偶点上单独固定次数，分母相应的幂展开正是 (2)。在一条候选闭环上切一枚边副本，指定为 $X$ 色。对偶端 $i$ 的全部可能选择插入的正是 $k_i' U_{i,X}U_i^{k_i'-1}$。$Y$ 标签不能接到这条被切的路上。删掉闭环后恢复 $R_Y^{2p}$ 的同样辅助测度，同时补回被切环的 $N$ 种颜色。原总表在此逐项不动，故得 (3)。

## 辅助自旋上的能量

还需要
$$
 \begin{aligned}
     \int [|B_X-c-\lambda R_X^2|] \,d\mu_j&\longrightarrow0,\\
     \int [|\lambda |R|^2-r_j|]\,d\mu_j&\longrightarrow0 .
 \end{aligned}                                                       \tag{4}
$$
先忽略 $k'$，在通常残自旋律上取 $A_X=\beta_L V^{-1}\sum_{i\text{ 偶}}U_{i,X}$。有
$$
    A_X-c-\lambda R_X^2\to0,\qquad \lambda|R|^2-r_j\to0
           \quad\text{于相应有限测度的均方}.
$$
这是[实际长度与残磁化 (6)–(8)](../../../ising-to-o-n/work/phase-diagram/partition.md#三磁化平方记录已删长度)，其中全盒平均改奇点平均只差交错平均。原图交错平均的均方趋零由周期红外界。删去固定个数的闭环后，对固定一个分量的交错平均平方，在删环公式中用另一分量切环，每次右端绝对值至多多出 $3N\beta_L$。于是交错误差仍趋零，各分量分别使用即可。

现在在历史下同时抽 $k'$ 及 (2) 的辅助自旋。对 $k'$ 求和后，自旋律为 $\prod_{i\text{ 偶}}\cosh(\beta_L U_i)$ 乘先验再归一。给定自旋，各 $k_i'$ 条件独立，服从参数 $\beta_L|U_i|$ 的偶条件 Poisson。故
$$
         \mathbb E[B_X\mid s]
             =\frac{\beta_L}{V}\sum_{i\text{ 偶}}
                                  U_{i,X}\tanh(\beta_L U_i),
       \qquad
         \operatorname{Var}(B_X\mid s)\le C/V .
$$
方差上界用偶条件 Poisson 在有界参数 $t$ 下的二阶矩至多 $C t^2$，故即使 $U_i$ 小也没有损失。把各偶点独立按权 $e^{\pm\beta_L U_i}$ 选取正负朝向，即恢复通常的残自旋律。此时 $R$ 不变，恢复后的 $A_X$ 条件均值正是上式，条件方差也至多 $C/V$。两者可在辅助自旋下独立抽取。结合上一段即证 (4)。

## 给定表的极限

把 (3) 中的 $B_X$ 用 (4) 替换，因为 $|R|\le1$，误差对 $|f|\le1$ 一致。对每份 (2) 的辅助自旋，$R$ 的律在前 $N$ 轴正交不变。故 $[R_Y^{2p}]=b_p[|R|^{2p}]$，$[R_X^2R_Y^{2p}]=b_p[|R|^{2p+2}]/(N+2p)$，$b_p$ 为单位球面单坐标的 $2p$ 阶矩。再用 (4) 及 $K/V$ 的高矩，得
$$
   \int f r_{j+1}^{p}\,d\mu_{j+1}
       =\int f\left[Nc\,r_j^p+
                       \frac{\alpha}{\alpha+p}r_j^{p+1}\right]d\mu_j+o(1).
                                                                    \tag{5}
$$
误差仍对 $|f|\le1$ 一致。因而 $f$ 可含任意有界 $g(k)$。从 (5) 对 $j$ 归纳，得到所选长度的每个固定联合矩在乘 $g$ 后等于其无条件极限乘 $\mathbb E g+o(1)$，这里的 $o(1)$ 是总误差。具体地，将 $x_{j+1}=r_j-r_{j+1}$ 展开，旧变量的幂先按 $K/V$ 截断以符合有界要求，再用一致高矩去截断。极限核就是[删环递推 (10)](../../../ising-to-o-n/work/phase-diagram/partition.md#四带长度权的递推)。

说明这已确定 (1) 的长度部分。定义 $S_p=\sum_\gamma (\ell_\gamma/V)^p$，$p\ge2$ 为整数。任意这些量的联合矩按同环标签分组，都是有限个已处理的联合矩之和。$K/V\to Nc+d$ 依概率成立。故可把降序列限制在总长至多固定 $C>Nc+d$ 的紧集中，对固定多项式损失趋零。在此紧集每个 $S_p$ 连续，因为第 $j$ 项至多 $C/j$。它们分离不同的列，由确定 $\sum_j x_j^2\delta_{x_j}$ 的矩即可。Stone–Weierstrass 给每个连续测试的结论，再用与全部 $|g(k)|\le1$ 的配对取上确界，得到条件均值的 $L^1$ 收敛。用可数收敛决定族便有条件律的依概率收敛。

## 从长度到球面份额

给每个闭环独立均匀实色，$n_{i,Y}$ 是 $Y$ 色在点 $i$ 的访问数，$K_Y$ 是该色格边副本总数。则
$$
    \frac1V\sum_i\frac{1+2n_{i,Y}}{N+2n_i}
             -\frac{1-a}N-\frac{a}{d}\left(\frac{K_Y}{V}-c\right)
                       \longrightarrow0\quad\text{于均方}.
$$
事实上按[单色的逐环份额证明](../../../ising-to-o-n/work/uniform-phase-diagram/residual/share.md#一只用原图一个横色)，该式方差及均值的结论等同于用 $V^{-1}\sum Y_i^2$ 和 $A_Y$ 的自旋版本，误差在二阶矩为 $O(1/V)$。单点用给定颜色后的独立平方振幅，边上用格边强度导数并扣同边接触项即可。自旋版本由原单元的全盒方向极限，两者分别趋于 $(1-a)/N+a e_Y^2$ 和 $c+d e_Y^2$。给定无色图再取独立颜色的条件方差，得到
$$
       \boxed{\quad
        \mathbb E\sum_\gamma
            \left(p_\gamma-\frac{a}{d}\frac{\ell_\gamma}V\right)^2
                                \longrightarrow0 .\quad}            \tag{6}
$$
这将 (1) 传给第二坐标。若 $m=0$，由原分拆 $\max_\gamma \ell_\gamma/V\to0$，且 $p_\gamma\le\ell_\gamma/(\alpha V)$，故条件结论直接成立。
