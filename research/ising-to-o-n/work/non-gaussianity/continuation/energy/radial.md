# 把异点径向导数换成两颗星的平方协方差

**研究推导，待复核。** 有限零场铁磁球面图，固定整数 $N\ge3$，$\kappa=N/2$，$s_h=\sqrt{q_h}\sigma_h$，各 $\sigma_h$ 先验为单位球面均匀概率，$0<q_h\le1$。作用为 $\sum_{h<k}J_{hk}s_h\cdot s_k$，$J\ge0$，每点度至多 $\Delta$，边强至多 $B$，允许任意弱边。以下常数只依赖 $N,\Delta,B$ 及固定幂次。记 $Z$ 为方向配分，$z(C)=C^1+\mathrm i C^2$，$z_h=z(s_h)$。固定异点 $i,j$，用
$$
 x=q_i,\quad y=q_j,\quad
 V=\partial_x\partial_y\log Z,\quad
 U_d=\frac{\langle z_i^d\bar z_j^d\rangle}{(xy)^d}\quad(d=1,2).
$$
乘上各点径向幂不改变 $V$。以下证明
$$
                 \boxed{\quad |V|\le C U_1 .\quad}                     \tag{1}
$$
相比[原有近端控制 (2)](../modes/radial.md#无条件的近端控制)，在小余量处省去 $(xy)^{-1/2}$。没有对 $V$ 定号。还会给出 $|V|\lesssim U_2^\alpha$ 所需的等价有限图条件及保留正负号的积分。

## 不相邻时的双重积分

设 $J_{ij}=0$，置
$$
 A=\sum_{h\ne i,j}J_{ih}s_h,\qquad
 B'=\sum_{h\ne i,j}J_{jh}s_h,\qquad
 C=\operatorname{Cov}(|A|^2,|B'|^2),\qquad
 P_d=\langle z(A)^d\overline{z(B')}^d\rangle .
$$
以下所有配分、矩和协方差下标 $st$ 表把两处平方半径替换成 $sx,ty$，其它不变。为免与自旋混淆，$s,t$ 都只作积分参数。记 $d\lambda=(st)^{\kappa-1}\,ds\,dt$，积分域为单位正方形。则
$$
 \boxed{\begin{aligned}
 V&=\frac1{16}\int (Z_{st}/Z)^2\,C_{st}\,d\lambda ,\\
 U_d&=4^{-d}\int (Z_{st}/Z)
           [(1-s)(1-t)]^{d-1}\,(P_d)_{st}\,d\lambda \qquad(d=1,2).
 \end{aligned}}                                                       \tag{2}
$$

首式是[单星公式 (2)](../../../lee/phase/star.md#改动一颗星)的两次使用。具体写 $D_x=x\partial_x^2+\kappa\partial_x$。单点球面积分
$F(x)=\int\exp(\sqrt x\,\sigma\cdot A)\,d\omega(\sigma)$ 满足 $4D_x F=|A|^2 F$，由向量场的 Laplace 算子即得。因此
$$
 4D_x Z=Z\langle |A|^2\rangle,\qquad
 4(x\partial_x+\kappa+2x\partial_x\log Z)V
                         =\partial_y\langle|A|^2\rangle.
$$
因 $A$ 不含 $j$，对 $Z\langle |A|^2\rangle$ 与 $Z$ 分别施 $4D_y$ 后相减，得
$$
 4(y\partial_y+\kappa+2y\partial_y\log Z)
                    \partial_y\langle |A|^2\rangle=C .
$$
两个一阶算子的积分因子分别为 $x^\kappa Z^2,y^\kappa Z^2$，先解后一式再代回前一式。中间的配分平方消去，得到 (2)。配分与所用的无端点插入都在零点有关于平方半径的收敛幂级数，因此没有边界项。

次式在两点分别用
$$
 \int z(\sqrt x\,\sigma)^d e^{\sqrt x\,\sigma\cdot A}\,d\omega(\sigma)
  =\left(\frac{x z(A)}2\right)^d
           \int_0^1 s^{\kappa-1}(1-s)^{d-1} F(sx)\,ds .
$$
这里 $d=1,2$，一般正整数右侧还需除以 $(d-1)!$。确实在
$F(x)=\sum_{n\ge0}(x|A|^2/4)^n/[n!(\kappa)_n]$
上施 $(\partial_{A^1}+\mathrm i\partial_{A^2})^d$，两两自缩为零，余下的系数比即为 Beta 积分。不相邻使这两处积分能同时进行。

## 两个端点的幂权

有一致比较
$$
       U_d\asymp P_d,\qquad
       (P_d)_{st}\le C_0 P_d\quad (0\le s,t\le1).                    \tag{3}
$$
确实，$Z_{st}/Z$ 在正紧区间，且
$$
 P_1=2\langle A^1 (B')^1\rangle,\qquad
 P_2=8\langle A^1 A^2(B')^1(B')^2\rangle
$$
由正交不变性成立。因而 $ZP_d$ 在 $x,y$ 有非负幂系数，得上界。若分子为正，在它的实色边展开中，以项的质量为概率权归一。$x,y$ 的次数是两处关联边副本数分别除以二。条件于选定的外腿位置、各实分量绝对值和各边各色副本数奇偶，边数为参数有界的 Poisson 变量给定奇偶，见[实标签移动](../../twoplane/current.md#移动单个实标签)。两处总次数的均值有统一界。因此当 $1/4\le s,t\le1/2$ 时，用 Jensen 给 $Z_{st}(P_d)_{st}\gtrsim ZP_d$。在该方块使用 (2) 得 (3)。分子为零时由非负系数直接处理。

由[两轴与能量 (2)](../../../os/vector/energy.md#两轴与能量)及[三分量的相同结论](../../../os/vector/qubit.md#结论)，展开两颗星的平方后有 $|C|\lesssim P_1$。具体地，以 $a_h=J_{ih}\sqrt{q_h}, b_h=J_{jh}\sqrt{q_h}$ 写两星对单位方向的权。每个四重项的协方差由两组之间四个单色二点之和控制，取一个跨组二点求和恰给 $P_1/2$，另两根腿各付有界总权。重复位置时可用对角二点 $1/N$。在 (2) 中逐个 $s,t$ 使用即得 (1)。

## 可任意弱的直接边

记删去 $ij$ 这一条边后的量带上标 $0$。有
$$
 \boxed{\qquad
 |V-V^0|\lesssim J_{ij}U_1\lesssim U_2,\qquad
 U_d^0\lesssim U_d\quad(d=1,2).
 \qquad}                                                            \tag{4}
$$
最后一项是未归一实色分子逐项非负和单边配分比较。为证首项，在 $Z$ 的实色边展开中以 $n$ 记 $ij$ 的总副本数，以 $k,l$ 记 $x,y$ 的次数。对任何 $a,b\in\{0,1\}$，
$$
  \frac{(x\partial_x)^a(y\partial_y)^b(Z-Z^0)}Z
 \le\mathbb E[k^a l^b n]
 \lesssim \mathbb E n
   =J_{ij}\langle s_i\cdot s_j\rangle .
$$
因为 $n$ 加权等于抽出一枚带色边副本，剩余展开附加同色两端标签，用 (3) 证明中的条件 Poisson 界得 $k,l$ 的一致二阶矩。未标记时也有同样的矩界。把 $xyV$ 写成 $\operatorname{Cov}(k,l)$，代入上述矩差和 $Z/Z^0\lesssim1$ 得首项。

再在 $\langle s_i^1s_j^1\rangle$ 的未归一实色展开中补一枚 $ij$ 的第二色副本和两根外腿 $s_i^2,s_j^2$。若原先该边第二色重数为 $n_2$，两端总次数含原标签为 $d_i,d_j$，则新旧项之比至少为
$$
       \frac{J_{ij}xy}{(n_2+1)(N+d_i)(N+d_j)} .
$$
确实两端各补第二色的两次幂。加一副本的映射为单射，用一致矩界在三个数都不超过某固定常数的正比例原权上求和，得
$\langle s_i^1s_i^2s_j^1s_j^2\rangle\gtrsim J_{ij}xy\langle s_i^1s_j^1\rangle$。这就证明 (4)。因 $J_{ij}\le B$，(1) 随之推广到所有异点。

## 二荷幂比较需要什么

对固定 $0<\alpha\le1$，以下两个**全体有限图**命题等价。常数允许依赖于任意固定的度和边强上界，第二项还可依赖两窗支撑大小及总权上界。

* 对每个异点对，$|V|\lesssim U_2^\alpha$。
* 在任意零场铁磁球面图上，取两个非负实权向量磁窗 $A,B'$，允许重合。以 $P_2$ 读它们的二荷，有
  $$
     \left|\operatorname{Cov}(|A|^2,|B'|^2)\right|
                                         \lesssim P_2^\alpha .       \tag{5}
  $$

从 (5) 到第一项，先用 (2)、(3)，再用 (4)。这里 $U_2$ 有统一上界，例如在 $Z\langle z_i^2\bar z_j^2\rangle$ 展开实色形式后，非零项在两端各至少有两枚外腿和两枚边半腿，除去 $x^2y^2$ 再上调两端平方半径到一即可。反向只需给原图增加两颗新星，边强取为两窗权，星心间无直接边。在 (2) 同时送 $x,y\downarrow0$，右侧分别趋于原图的 $C/(16\kappa^2)$ 与 $P_2/[16\kappa^2(\kappa+1)^2]$，即得 (5)。同样的等价可分别用于正部、负部，因积分权非负且 (4) 是绝对值上界。

事实上，由球面对称性
$$
   C=N^2\operatorname{Cov}((A^1)^2,(e_2\cdot B')^2)+N P_2/4 .
$$
这里 $(e_2\cdot B')^2$ 指第二分量的平方。故只剩两个正交轴的窗平方协方差。回到点积表述时，两窗的每个单点平方项本身可以去掉，因为 $|s_h|^2$ 确定，(5) 左边只含两颗星各自不同邻点之间的点积协方差。对 $N=3,4$ 可用[振幅格条件下两种轴的符号](../../slow/variation.md#径向导数)得到 $\alpha=1$。对 $N\ge5$，本页没有证明 (5)。若能证明任意 $\alpha>3/4$ 的版本，则[首达的尾矩判据](../modes/radial.md#记号与结果)给普通磁化率盒和上增长指数严格大于一。仅有 (1) 不足以推出这一步。


## 只需两端各两个邻点

(5) 还可以只对 $A=a s_u+a' s_{u'}$、$B'=b s_v+b' s_{v'}$ 检验，$u\ne u',v\ne v'$，四个系数均在 $[0,1]$。若检验的是 $\alpha=1$，也可只取严格正系数并规定 $aa'=bb'=1$，这后一表述允许单个系数大于一，要求常数一致。确实 (5) 两边此时分别对两窗二次齐次。一般幂次先按总权界把原窗缩到单权不超过一。原窗的 $C$ 恰为所有无序邻点对的这类 $C$ 之和，因为
$$
 C = 4\sum_{u<u',\ v<v'} a_u a_{u'} b_v b_{v'}
                 \operatorname{Cov}(s_u\cdot s_{u'},s_v\cdot s_{v'}).
$$
而每一项的两点窗 $P_2$ 都至多为原窗 $P_2$，由实色非负展开可知。项数有界，正部或负部同样可逐项求和。特别在三维最近邻的原问题上，只需在原图及削弱了两颗星的图上检查各自相距至多两步的这两对邻点。邻点彼此无需有直接边。这里的距离指原格图的步数。
