# 两张标量表的差换成辅助场

研究推导，待复核。有限图，度至多 $D_0$，$0\le r_i\le r_i'\le1$。先在第一张表上用边强 $\gamma r_i r_j$，再在第二张表上用 $\beta r_i'r_j'$，其中 $0<\beta\le\gamma$ 在固定正紧区间。第二张表的非负场是 $h r_i'$，$0<h\le1$，单位符号磁化为 $M_i'$。第一张表的零场单位符号二点记作 $S^\gamma_{ij}$。

## 路上的下界

存在仅依赖两表和 $\beta,h$ 的非负表 $H$，满足
$$
     \sum_i H_i\le h|V|+ C\sum_i\sqrt{r_i'-r_i}.
$$
在第一张表上加场 $H$ 后，以 $M_i^\gamma$ 记单位号均值，$\Delta_e^\gamma$ 记未截断单位号二点相对同键零场的增量。则
$$
   M_i^\gamma\ge M_i',\qquad
   \int_\beta^{\beta+b}\sum_{e=ij} r_i r_j\Delta_e^\gamma\,d\gamma
                                  \le \sum_i H_i                      \tag{1}
$$
对任意 $b>0$ 成立。对任意固定格路 $P:x\to y$，路上 $M_i'>0$ 时，
$$
   \boxed{\quad
        S^\gamma_{xy}
         \ge M_x'M_y'\left[1-\sum_{e=ij\in P}
                          \frac{\Delta_e^\gamma}{M_i'M_j'}\right]_+ .
                      \quad}                                         \tag{2}
$$

具体将两表在 $\beta$ 的差 $d_e=\beta(r_i'r_j'-r_i r_j)$ 表示为两条相同的边 $w_e=\operatorname{arctanh}\sqrt{\tanh d_e}$，中间放一枚该边独有的公平符号。对它求和得到 $d_e$ 的相互作用乘常数。令所有这些符号钉正，余下的均值只增，即可取
$$
                   H_i=h r_i'+\sum_{e\ni i}w_e .
$$
因为 $w_e\le C\sqrt{d_e}$，得场的总量界。再提高原边即有 (1) 的第一式。对第一张表上加 $H$ 的总对数增压微分 $\gamma$，由 Griffiths 及增压介于零与 $\sum H_i$ 得第二式。最后在第一张表用[标量增量三角不等式 (1)](../anisotropy/triangle.md#标量纵向增量的三角不等式)沿 $P$ 迭代，得
$$
         \frac{\Delta_{xy}^\gamma}{M_x^\gamma M_y^\gamma}
             \le\sum_{ij\in P}\frac{\Delta_{ij}^\gamma}{M_i^\gamma M_j^\gamma}.
$$
有场二点至少为 $M_x^\gamma M_y^\gamma$，即得 (2)。这里三角不等式的两边共用第一张表的全部普通键。第二张表只用作给定均值的下界。

## 子幂磁化转为零场二点

下面记录一个通用推论。设图为边长 $R$ 的三维立方体，或偶周期。两表可以随机，$R$ 可依赖 $h$。设有固定 $d,b,\tau>0$，$h\downarrow0$ 时
$$
   \frac1{|V|}\mathbb E\sum_i(r_i'-r_i)^2\le C h,\quad
       \mathbb E(r_i^{-\tau})\le C,\quad
                    \mathbb E[(M_i')^{-d}]\le h^{-o(1)}             \tag{3}
$$
其中后两项只须在中心半盒内对每点一致，周期取全部点。将 $\gamma$ 在 $[\beta,\beta+b]$ 均匀抽取，独立于两表。则存在 $\kappa>0$，对任何位移 $z$ 满足 $1\le|z|_1\le h^{-\kappa}$ 和 $|z|_1\le R/10$，有
$$
       \boxed{\qquad
        \frac1{|I|}\sum_{x\in I}\mathbb E[r_xr_{x+z}S^\gamma_{x,x+z}]
                          \ge h^{o(1)} .
              \qquad}                                               \tag{4}
$$
其中 $I$ 为中心四分之一盒，周期可用全图。$\ge h^{o(1)}$ 表示对任意固定 $\eta>0$ 都最终至少为 $h^\eta$。各个常数允许读取 (3) 中的固定输入。

取 $x$ 在 $I$ 均匀，路径为一条坐标最短路的平移。令 $e_0=1/64$，$\kappa<\min(1,d,\tau)/200$。沿路各处 $r_i$ 或 $M_i'$ 小于 $h^{e_0}$ 的总概率由并界为 $o(1)$。由 (1)、(3) 及路上每一步的起点随 $x$ 平移，
$$
    \mathbb E\sum_{ij\in P}r_i r_j\Delta_{ij}^\gamma
                          \le C_b |z|_1 h^{1/4} .
$$
故 (2) 中和超过 $1/2$ 的概率至多 $o(1)+C_b h^{1/4-\kappa-4e_0}=o(1)$。最后只对两个端点，在 (3) 使用任意小的固定正幂 $h^\epsilon$ 作 $r_i,M_i'$ 的阈值，仍然只有 $o(1)$ 的失败概率。于是 (4) 左边至少为 $(1-o(1))h^{4\epsilon}/2$。中间点和末端的阈值分别选择，因而 $\kappa$ 不需要随 $\epsilon$ 缩小。
