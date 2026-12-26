# 只删除坏点对后的多点横向矩

**研究推导，待复核。** 取[双访和其余单访](star.md#结论)的三维最近邻零场球面，固定有限 $N\ge4$，在偶周期磁化率端点 $\beta_*$ 先取偶周期热力学极限，假设 W，沿可积二荷纪录及主磁窗 $f$ 取共同子列，在大周期逼近上给第四轴加 $tX_f^4$，$t^2\tau$ 留在固定正紧区间。以下结论对这样的剂量一致。用 $g=g_R,b=b_R,z=s^1+\mathrm i s^2$。

## 删除只涉及一两个点

取内支格盒 $I\Subset D$，用 $\omega_i=R^{-3}$ 做积分，格点表作分片常值化。任意固定的正整数 $r$ 和 $\epsilon>0$，存在对称的坏点对表 $E=E_{R,t}\subset (RI)^2$，包括全部对角，满足
$$
             \limsup_R\sup_t\sum_{(i,j)\in E}\omega_i\omega_j
                              \le\epsilon .                          \tag{1}
$$
若 $r$ 个以内的格点全无坏点对，在每个位置 $i$ 取
$$
      q_i=z_i+c_i^2\bar z_i+2\mathrm i c_i s_i^3,\qquad |c_i|\le C ,
$$
$c_i$ 为实数，并取 $n_i=1,2$ 之一。允许附加 $h$ 根 $\bar z_f$ 腿，$0\le h\le 2r$。则
$$
      0\le\left\langle\bar z_f^h\prod_i q_i^{n_i}\right\rangle_t
              \le C_{r,C,\epsilon}
                          (\sqrt g)^{\#\{i:n_i=1\}} b^{\#\{i:n_i=2\}} .
                                                                     \tag{2}
$$
特别是从这些点取相同个数的正、负二荷，矩除以每点各一个 $b$ 后一致有界。这个特例也可给正点取 $c=0$，负点取 $c=1$，因平面转动对称，后者只留下 $\bar z^2$。

写 $a_i=V_{if}(t)=\langle z_i\bar z_f\rangle_t$。对不同编号 $i\in J$，令
$$
        A_J=\langle\bar z_f^{|J|}\prod_{i\in J}z_i\rangle_t/|J|! .
$$
有 $0\le A_J\le\prod_{i\in J}a_i$。更精确地，给定 $r$，存在 $\delta_r>0$ 使当 $|J|\le r$、各 $a_i>0$ 时
$$
   \left[\forall i\ne j\in J,\quad A_{\{i,j\}}\ge(1-\delta_r)a_i a_j\right]
    \quad\Longrightarrow\quad
                         A_J\ge\tfrac12\prod_{i\in J}a_i.             \tag{3}
$$
为证，以同号腿作各自一次截取，负源固定为 $\bar z_f$，如[各自一访的比较](../harmonic/sharp.md#任意固定数目的指定桥各一访)，得实稳定多项式
$$
    \left\langle e^{\bar z_f}\prod_{i\in J}(1+u_i z_i/a_i)\right\rangle_t
              =\sum_{H\subset J} A_H\prod_{i\in H}(u_i/a_i).
$$
具体可把负源换为 $\mathrm i\bar z_f$，每个正源变量乘 $-\mathrm i$，按[虚边界的正系数](star.md#虚边界上的正系数区间)取右半平面的边界。因各阶所选正负腿数相等，系数不变。Rayleigh 在原点给系数上界一。若 (3) 不成立，取极限多项式，全部一次及二次系数为一。任一最小的系数不等于一的子表，设大小 $d\ge3$，其余变量置零，则多项式为
$$
                  \prod_{i=1}^d(1+u_i)+c\prod_{i=1}^d u_i,\quad c\ne0 .
$$
对前两变量的 Rayleigh 差为 $-c\prod_{i=3}^d u_i(1+u_i)$，随其余实变量改变符号，矛盾。由有限维紧性得 (3)。

## 构造点对表

由[横向磁核 (7)](../harmonic/strong.md#两次正分解)，$a_i/\sqrt g\to p=GF$ 于二次均值，$p$ 在 $\bar I$ 上严格正而有界。又有
$$
     \sum_{ij} f_i f_j (a_i a_j-A_{\{i,j\}})
                     =\langle |z_f|^2\rangle_t^2-\tfrac12\langle|z_f|^4\rangle_t
                        \longrightarrow0 .
$$
求和的对角按重复标签理解。两项分别为 $(P'/P)^2,P''/P$，其中 $P(x)=\langle e^{\sqrt{2x}X_f^4}\rangle_0$，$x=t^2/2$，由转动展开即可。由[磁根平方和](remainder.md#图与记号)，$0\le-(\log P)''(x)\le\tau^2$。因此可删除 $a_i/\sqrt g$ 不在固定正紧区间内的点涉及的点对，以及违反 (3) 前提的点对，质量均趋零。这里用了 $f_i\gtrsim \omega_i/\sqrt g$。

再删除含有下列任何一个数大于固定门槛的点对，包括换位后的判据，
$$
      \frac{V_{ij}(t)}g,\qquad
      \frac{b_i(t)}b,\qquad
      \frac{B_{i|j}(t)}{\sqrt g\, b},\qquad
      \frac{l_{ij}(t)}{b^2}.
$$
第一项仍用磁核的平方收敛。中间两项及末项用[三腿核 (2)](../duplicate/spectral.md#归一化的三个核)和[一访双访 (1)](../harmonic/sharp.md#结论)。其中 $B_{i|j}=\frac12\langle z_i z_f\bar z_j^2\rangle_t$，$b_j(t)=B_{f|j}(t)$。故取门槛充分大有 (1)。可对每个 $t$ 使用同一组判据和常数。

## 只用主窗作辅助腿

现在在没有坏点对的表上证明 (2)。使用[偶数表的两枚标号交换 (3)](../radiallaw/charge.md#任意标号同时换表)。它适用于本页 $q_i$ 和 $\bar z_f$ 的任意标号表，因为如[虚边界的正系数](star.md#虚边界上的正系数区间)，右半平面稳定、标号数为奇数时矩为零、全部系数非负均保持。原文的平方根交换式可按有限项数平方，付只依赖总腿数的常数。

标为二荷的位置集记作 $H$，$d=|H|$。对 $d$ 归纳，原表总腿数固定有上界，小一层的界允许多添有限根主窗腿。若 $d=0$，逐次和空表交换，按普通二点乘积即可，因 $\bar z_f$ 不能自配。

取辅助表
$$
                    \prod_{i\in H}q_i\ \bar z_f^d .
$$
其中每根 $q_i$ 必接主窗，质量恰为 $d! A_H\gtrsim_r g^{d/2}$，用 (3)。在两表冻结每处二荷的一根共同腿，指定原表位置 $i\in H$ 的余腿移入辅助表。原表移出该腿后二荷数必下降，辅助表至多有两处二荷。

* 若 $d=1$，另一根交换标号为原表普通腿 $q_j$ 时，新辅助表 $q_i^2 q_j\bar z_f$ 的矩为 $2(c_i-c_j)^2 B_{j|i}$，至多 $C b\sqrt g$。另一根为原表主窗腿时，新辅助表的矩为 $2 b_i(t)$。辅助表主窗腿移回原表时，只剩 $q_i^2$，为零。
* 若 $d=2$，新辅助表也有两处二荷的唯一情形是另一二荷的余腿同时移入。此时新辅助表 $q_i^2 q_j^2\bar z_f^2$ 的矩为 $4(c_i-c_j)^2 l_{ij}(t)$，至多 $Cb^2$，见[一次项 (5)](star.md#每个割的线性项)。其它情形两张表至多各有一处二荷。
* 若 $d\ge3$，两张新表的二荷数都严格减少。

每一处原二荷在两张输出表中合计仍是一根普通腿加一枚二荷，其余单腿保持普通。两表的上界相乘，再除去辅助表的下界，恰好得 (2)。腿数有限，归纳中若主窗腿数超过正腿数，矩直接为零。

## 小窗上的首项

固定互异的 $k$ 个点 $p_j$ 在 $I$ 内，取 $w_j(x)=u^{-3}\phi((x-p_j)/u)$，$\phi\ge0$ 为单位球内非零光滑内支函数，$u>0$ 充分小。沿用[二荷 (4)](decorate.md#多个小窗的乘积下界)的 $\mathcal C_j=\mathcal C(w_j)$，取 $r=2k$ 的坏点对表。以 $\mathbf i,\mathbf l$ 对 $2k$ 枚格点求和，$v_{j,i}=\omega_i w_j(i/R)/b$，撇号表示所有位置之间都没有坏点对。则
$$
 \boxed{\quad
 \limsup_R\sup_t
      \sum_{\mathbf i,\mathbf l}'\ \prod_{j=1}^k v_{j,i_j}v_{j,l_j}
        \left\langle\prod_{j=1}^k z_{i_j}^2\bar z_{l_j}^2\right\rangle_t
           \le (1+o_{u\downarrow0}(1))\prod_{j=1}^k 2\mathcal C_j .
                  \quad}                                           \tag{4}
$$
不等式右边与 $\epsilon$ 无关。也允许在每个窗内独立对换正负号，或对每窗的这对荷取实部。

任意子列及剂量上，再取[逐表上界 (6)](star.md#直接的逐表后果)右边同时对所有实角收敛的子列。用那里的 $B_x=\alpha p(x)^2$、$D_{xy}=2\alpha^2p(x)G(x-y)p(y)$。对 $x_j,y_j$ 在相应小球内的几乎处处位置，给正点和负点分别取
$$
           c_{x_j}=0,\qquad
           c_{y_j}^2=B_{x_j}B_{y_j}/D_{x_jy_j}.
$$
因平面转动，$\langle\prod q^2\rangle_t$ 恰好是待估矩乘 $\prod_j c_{y_j}^4$，与角大小无关。在 (6) 的和中，同窗每项恰好为一。跨窗项一致趋零，因为 $p$ 在格盒内有正上下界，磁核在固定分离处有上界，同窗则 $G(x_j-y_j)\gtrsim1/u$，见[分离小窗的首项](../continuation/link/boxes.md#初图分离小窗的首项)。故待估矩除以 $b^{2k}$ 的逐点上极限至多
$$
       (1+o_{u\downarrow0}(1))\prod_j
             \frac{D_{x_jy_j}^2}{B_{x_j}B_{y_j}}
          =(1+o_{u\downarrow0}(1))\prod_j 4\alpha^2G(x_j-y_j)^2 .
$$
在保留的元组上用 (2) 给固定常数界，其他元组置零，故可对每个固定的 $u,\epsilon$ 积分得到 (4)。这里没有要求全部多点矩的一致可积性。
