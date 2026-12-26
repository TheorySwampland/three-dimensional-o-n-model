# 极点场中双访与其余单访同时出现

**研究推导，待复核。** 取[极点场的两次访问](../harmonic/sharp.md#结论)的全部设定，三维最近邻零场球面，固定有限 $N\ge4$，在偶周期磁化率端点 $\beta_*$ 先取偶周期热力学极限。假设 W，取可积二荷纪录上的主磁窗 $f$，在大周期逼近上加实场 $tX_f^4$，$X^j=\sqrt2s^j$，$\tau^2=1-\langle(X_f^4)^4\rangle_0/3$，$t^2\tau$ 留在固定正紧区间。以下结果在该区间一致，无须先对剂量积分。

## 结论

令 $A$ 是固定的 $r\ge2$ 个位置编号，$i_d$ 是编号 $d$ 对应的格点，可有重合。写 $b=b_R$。在带场未归一的指定桥测度上，各桥都用一对 $f,f$ 端点，实际时间记为 $T$，桥有编号。定义
$$
 W_A=\int\prod_{d\in A}T^{\gamma_d}_{i_d}\,d\Pi_{r}^t,\qquad
 L^A_{de}=\int T^{\gamma_*}_{i_d}T^{\gamma_*}_{i_e}
                \prod_{j\in A\setminus\{d,e\}}T^{\gamma_j}_{i_j}
                                       \,d\Pi_{r-1}^t\qquad(d\ne e).
$$
即 $L$ 中只有一对编号用同一条桥。取 $p=GF$，其中 $F$ 是主窗极限，$G$ 是磁核。写
$$
 B_d=\alpha p(x_d)^2,\qquad
 D_{de}=2\alpha^2p(x_d)G(x_d-x_e)p(x_e).
$$
各量按格距 $1/R$ 作分片常值化。任意格盒 $I\Subset D$ 上有
$$
 \boxed{\quad
       b^{-r}L^A_{de}\longrightarrow
              D_{de}\prod_{j\in A\setminus\{d,e\}}B_j
            \qquad\text{于 }L^1(I^r).
          \quad}                                                     \tag{1}
$$
证明用[所有桥各一访 (3)](../harmonic/sharp.md#任意固定数目的指定桥各一访)给出的 $b^{-r}W_A\to\prod B_j$。先控制 (1) 两端的总量，再用一次只改两根腿的 Rayleigh 比较排除位置间的搬运。

## 总量的上界

取固定非负光滑内支 $w$，在 $I$ 的邻域等于一。置 $v_i=w(i/R)/(R^3b)$，$S(\gamma)=\sum v_iT_i^\gamma$。按[场桥抽样](remainder.md#图与记号)在强度 $x=t^2/2$ 抽出所有旧桥，定义
$$
          Y=x^{-1}\sum_\gamma S(\gamma),\qquad
          H=x^{-1}\sum_\gamma S(\gamma)^2 .
$$
从有编号桥的展开中指定一条得
$$
   \mathbb E Y=\sum_i v_i b_i(t)\to\int wB,\qquad
   \mathbb E H=\sum_{ij} v_i v_j l_{ij}(t)\to\iint w D w                 \tag{2}
$$
由[带场单桥 (1)](../harmonic/sharp.md#结论)。指定 $r-1$ 条两两不同的桥，取消要求不同即得
$$
         \sum_{(i_j)} L^A_{de}\prod_{j\in A}v_{i_j}
                            \le \mathbb E H Y^{r-2}.
$$
具体说，指定 $k$ 条的有序和带因子 $x^{-k}$，正好消去总数 $m$ 的展开权 $x^m/m!$ 中的降阶乘和 $x^k$，余下的 $m-k$ 条给带场指定桥测度。

有 $H\le xY^2$，而对所有固定有限 $q$，
$$
                  \|Y-\mathbb E Y\|_q=O_q(1/t).
$$
为看后一式，在[同一组链的染色 (2)–(3)](../traceaxis/color.md#一份公共的底层测度)中令第四轴自成一块，全部旧桥归入这根轴。对桥数按场权求和，原振幅的边缘就是实场 $tX_f^4$ 下第四轴的平方。给定旧桥，各点振幅的条件均值为 $\sum_\gamma T_i^\gamma+(1-\sum_\gamma T_i^\gamma)/N$，因为余图仍有转动对称。于是 $xY$ 是
$$
       \sum_i v_i\frac{N(s_i^4)^2-1}{N-1}
             =\frac1{N-1}\sum_{j\ne4}\sum_i v_i[(s_i^4)^2-(s_i^j)^2]
$$
在该耦合中的条件均值。每项减去带场均值后有 $O_q(t)$ 的 $q$ 阶范数，见[小剂量的双向界](../harmonic/energy.md#用较小的实剂量补高矩)在尺度 $R$ 和角度零的应用，及[光滑窗的使用](../harmonic/sharp.md#任意固定数目的指定桥各一访)。由条件 Jensen 即得所需。

固定 $\eta>0$，$|Y-\mathbb E Y|>\eta$ 上 $\mathbb E[ xY^r\mathbf1_{\{|Y-\mathbb E Y|>\eta\}}]=o(1)$，用任一充分高的固定矩。余下部分用 $(\mathbb E Y+\eta)^{r-2}\mathbb E H$。送 $\eta\to0$，得
$$
       \limsup\sum L^A_{de}\prod_j v_{i_j}
             \le \left(\iint wD w\right)\left(\int wB\right)^{r-2}.
                                                                    \tag{3}
$$
故每个 $b^{-r}L^A_{de}$ 在任意内支格盒上依测度有界。

## 虚边界上的正系数区间

以下只用有限图。在三根空轴中，对实数 $c$ 定义
$$
      z=s^1+\mathrm i s^2,\qquad
      q(c)=z+c^2\bar z+2\mathrm i c s^3 .
$$
作为线性型，$q(c)$ 的第一坐标 $1+c^2$ 等于横向虚部的模，双线性收缩满足
$$
         q(c)\cdot q(c')=2(c-c')^2,\qquad q(c)\cdot\bar z=2 .
$$
位置 $d$ 上给两根有区别的腿，每根取 $q_d=q(c_d)_{i_d}$，$c_d$ 固定。对任意腿子表 $J$，令
$$
   P_J(h)=\left\langle \prod_{\ell\in J}q_{d(\ell)}
                                    \exp(h\bar z_f)\right\rangle_t.
$$
这是右半平面稳定的实多项式，次数 $|J|$，只有同奇偶次数，系数非负。确实，按[额外的零方向 (1)](../duplicate/field.md#额外的零方向)同一证明，每根腿仍在闭锥中，旧实场在第四轴。亦可同时保持其余可选腿 $1+u_\ell q_{d(\ell)}$，给各 $u_\ell$ 右半平面变量。收缩只在两枚腿之间或腿和 $\bar z_f$ 之间发生，后者不能自配，亦不能接到实场。指定配对权非负。连通正权图上每根都接 $f$ 给严格正的最高次系数。

每个 $P_J$ 的根全在虚轴，定义
$$
    R_J(u)=(-\mathrm i\sqrt u)^{|J|} P_J(\mathrm i/\sqrt u)
                =R_J(0)\prod_\ell(1-\lambda_\ell u),
           \qquad \lambda_\ell>0 .
$$
这里每对非零根 $\pm\mathrm i\sqrt{\lambda_\ell}$ 计一次，$R_J(0)$ 表 $P_J$ 最高次系数。固定实 $u>0$，各腿可选并置 $u_\ell=-\mathrm i\sqrt u\,y_\ell$，$h=\mathrm i/\sqrt u$ 从右侧逼近。由 Hurwitz，$\sum_J R_J(u)\prod_{\ell\in J}y_\ell$ 为上半平面实稳定多项式，常数项一。因而对任意不同新腿 $a,c$ 有
$$
             R_J R_{Jac}\le R_{Ja}R_{Jc}.                              \tag{4}
$$
这是先取 $J$ 混合微分，其余腿置零，再用二元多仿射判别式。

只须知道**全表**的第一处正根，就能在它之前对所有子表使用 (4) 的正比值。确实，可选一根新腿给 $\Re(P_{Ja}/P_J)\ge0$ 于右半平面。在上半平面，实有理函数 $\mathrm i P_{Ja}(-\mathrm i y)/P_J(-\mathrm i y)$ 有非负虚部，其最高一次系数正。任一未消掉的实极点必为单极点，留数为负，由在上方小半圆查看虚部即得。在最后一个极点右边，从负无穷到正无穷有实零点。因此 $P_J$ 的最大根模不超过 $P_{Ja}$ 的最大根模，已消掉的根本来就在后者中。逐腿添加即得断言。

## 每个割的线性项

当所有位置各取两腿时仍以 $A$ 表腿表。由同点实际时间切口，
$$
      R_A(u)=W_A-2u\sum_{d<e}(c_d-c_e)^2 L^A_{de}+O(u^2).             \tag{5}
$$
确实最高次项各处均接到场窗。次高项只有一对不同位置编号的腿互接。另两根接到 $f$，两种拜访次序并成同桥双访，与[两处位置 (4)](../duplicate/field.md#两处位置)的 $t=\sqrt2 h$ 完全相同，另外各处给不同桥的一访。此处收缩另乘 $(c_d-c_e)^2$。同点时仍按编号区别。写
$$
      M_A=\sum_{d<e}(c_d-c_e)^2\, b^{-r}L^A_{de},\qquad
      M_A^*=\sum_{d<e}(c_d-c_e)^2D_{de}\prod_{j\ne d,e}B_j .
$$
由 (5)，$\sum\lambda_\ell=2M_A/(b^{-r}W_A)$。结合 (3) 及 $b^{-r}W_A\to\prod B_j>0$，这个和依测度有界。故在除去任意小的固定测度以后，所有子表在共同的确定区间 $0\le u\le u_0$ 上严格正。且对各个整组取舍的子表，按自身位置数除以 $b^{|A'|}$ 后，(5) 中的余项绝对值至多 $C u^2$。这是由根界、固定次数和同时限制各子表的归一最高次系数而得，$C,u_0$ 仅依赖所删测度及固定参数。

以下对 $r$ 归纳。$r=2$ 即[单桥双访 (1)](../harmonic/sharp.md#结论)。取 $r\ge3$，假设各真子表的 (1) 成立，单点和空表的 $M$ 置零，$W_\varnothing=1$。令 $c_d\in\{0,1\}$ 任取，必有不同的 $j,k$ 满足 $c_j=c_k$。写 $J=A\setminus\{j,k\}$，以 $J+j$ 表把位置 $j$ 的两根腿同时加回。在上述正区间逐腿用 (4) 比较，得到
$$
               R_A R_J\le R_{J+j}R_{J+k} .
$$
确实每加一根 $j$ 腿的比值随已有 $k$ 腿增加而不增。按位置个数分别除以 $b$ 的对应次幂，展开至一次项。常数项之差依测度趋零。一次项中除 $M_A$ 外都可按归纳及 $W$ 的收敛换成对应极限。写 $B_H=\prod_{i\in H}B_i$，则
$$
   M_A^* B_J+B_A M_J^*
       =M_{J+j}^* B_{J+k}+B_{J+j} M_{J+k}^* ,
$$
因为只有 $j,k$ 互连的一项可能未消，而其角差为零。于是对每个固定的充分小 $u>0$，
$$
                (M_A^*-M_A)B_J\le C u+o_{\rm meas}(1)/u .
$$
这里可同时把 $M_A$ 限在固定上界以内，费用按 (3) 取任意小。先送格距，再取 $u\downarrow0$ 和删去的测度趋零，得 $(M_A^*-M_A)_+\to0$ 依测度。因 $M_A\ge0$ 且 $M_A^*$ 可积，收敛亦在一次范数成立。

把这个负偏差结论用在稍大格盒上，以其中内支的 $w$ 覆盖 $I$。按 (3) 各项求和，正偏差乘 $\prod_d w(i_d/R)$ 后积分也趋零，因为极限恰是 (3) 右边的相同和。于是每一割的 $M_A\to M_A^*$ 在 $I^r$ 上一次范数成立。最后，取仅 $d$ 处为一的割和仅 $e$ 处为一的割，两者相加再减仅 $d,e$ 为一的割，恰好得到 $2b^{-r} L^A_{de}$。这证明 (1)。

## 直接的逐表后果

现在允许任意固定实角 $c_d$。$R_A(u)$ 的最高阶可能项 $(-u)^r$ 的系数按 (5) 的同一收缩法正是 $\langle\prod_d q_d^2\rangle_t$，即全部腿内部相接。补零使根参数有 $r$ 个，由几何平均上界
$$
      \frac{\langle\prod_d q_d^2\rangle_t}{b^r}
              \le \frac{(2M_A/r)^r}{(W_A/b^r)^{r-1}}.                \tag{6}
$$
经 (1)，任意子列上可再取子列，使右侧对几乎处处的位置元组同时对所有实角趋于
$$
       \prod_d B_d
          \left(\frac2r\sum_{d<e}(c_d-c_e)^2\frac{D_{de}}{B_dB_e}\right)^r.
$$
故可在选取位置后设角。这是逐点型上界，尚未给出 (6) 左侧的一致可积性。一次项的收敛本身不允许直接在右侧取 $r$ 次幂的积分。
