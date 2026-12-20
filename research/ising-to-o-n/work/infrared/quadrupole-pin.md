# 任意图的二次荷对角项

取[二次四点判据](quadrupole.md)的有限图。这里
$$
       Z=c\sum_{\ell=1}^k(s^{2\ell-1}+\mathrm i s^{2\ell})^2,
       \qquad 1\le k\le\lfloor N/2\rfloor,\qquad \int |Z|^2=1.
$$
记 $\mu=\int |Z|^4$，$G_{ab}=\langle Z_a\bar Z_b\rangle$。任意点 $a,b,c$ 可以重合，有
$$
  \boxed{\quad 0\le\langle Z_a Z_c\bar Z_b^2\rangle
                     \le\mu G_{ab}G_{cb}. \quad}                      \tag{1}
$$
取 $k=\lfloor N/2\rfloor$ 时，$\mu<2$，见[单点分解](quadrupole-tree.md)。故这是对角项的严格余量。这里没有树形分离假设。

## 钉住一个方向

记 $z=s^1+\mathrm i s^2$，$\mathbb E_b$ 表示将 $s_b$ 固定为第一坐标单位向量的条件期望。任取整数组 $r_i\ge0$，有
$$
    0\le
    \mathbb E_b\!\left[\prod_i z_i^{r_i}\right]
                \le \prod_i\mathbb E_b z_i^{r_i}
                = \prod_i\tau_{r_i}(i,b),                            \tag{2}
$$
末项的 $\tau_j$ 是两端的第 $j$ 次球谐本征值。右边还可以对同一点的次数分组，或把多点当一组只在组间分开。标记为零时取空积一。

确实，钉住后剩余图只有非负同轴场。把它分成两个半强度的正负荷源。由[平面荷的稳定逼近](../continuity/cone-source.md#两个独立荷源及定向作用)，保留任意次的源微分后，同号两个标号的条件 Rayleigh 符号仍成立。具体地，将平衡多项式的负荷变量反演为倒数并乘相应幂，正荷变量不动，得实稳定非负多项式，见[两源比较](../center-plane/charge.md#全图的二阶符号)。在非负参数处求两个正荷的混合对数导数，非正。对相同变量，实根性给同样结论。按增加一次正荷微分可得
$$
 \frac{\mathbb E_b[z^{r+e_i}]}{\mathbb E_b[z^r]}
       \ \ge\
 \frac{\mathbb E_b[z^{r+e_i+e_j}]}{\mathbb E_b[z^{r+e_j}]} .
$$
先给全体内点任意小的严格正场，所有固定次数的矩由配对展开严格正。对次数逐个作望远镜后令所加场趋零，便得 (2)。最后一式也可直接用 $(s^1+\mathrm i s^2)^j$ 的调和性。特别 $\mathbb E_b z_a^2=G_{ab}$。

## 从单平面到多个平面

有条件恒等式
$$
    \mathbb E[Z_a Z_c\mid s_b=w]
                      = Z(w)^2\,\mathbb E_b[z_a^2 z_c^2].             \tag{3}
$$
事实上把每个 $Z$ 展开成两个线性读数，其向量都取自
$\xi_\ell=e_{2\ell-1}+\mathrm i e_{2\ell}$。这些向量两两双线性正交，包括自身。将所有相互作用展开，在 $b$ 以外各点使用球面矩的两两配对。四条外腿若有任意两条相接则给零，故每条必须接至 $b$，贡献一个 $\xi_\ell\cdot w$。其余配对只给 $N$ 和 $w\cdot w=1$，系数独立于四条腿的平面标号。把四条都选在第一平面且 $w=e_1$ 即确定该共同系数。有限边的绝对收敛允许逐项求和，因为各边的坐标展开只给一个有限的指数型上界。

在 (3) 乘 $\bar Z_b^2$ 积分，再用 (2) 即得 (1)。同理，次数任意，在每个点选取同一组 $\xi_\ell$ 生成的齐次多项式 $H_i$，有
$$
   \mathbb E\left[\prod_i H_i(s_i)\,\middle|\,s_b=w\right]
             = \mathbb E_b\!\left[\prod_i z_i^{\deg H_i}\right]
                              \prod_i H_i(w).
$$

## 四端的剩余项

令 $k=\lfloor N/2\rfloor$。由 (1) 和[二次谐波上界](../dimer-hit/cubic/angle.md)，只要有任意有限常数 $C_N$ 使
$$
 \langle Z_a\bar Z_b Z_c\bar Z_d\rangle-G_{ab}G_{cd}
        \le C_N \max_{x\in\{a,b\},y\in\{c,d\}} \langle s_x\cdot s_y\rangle^2,
$$
就满足前述判据的允许误差版。这里不取绝对值，读数因复共轭对称为实。以下给出这个量的分块，尚未证明所需比较。

把各边和外腿按球面配对展开，四个端点各有两条外腿。仍用外向量 $\xi_\ell$ 的双线性正交性，只有从 $a,c$ 到 $b,d$ 的配对能存活。令 $L_1,L_2,L_3$ 分别为单平面 $k=1$ 归一化下的三种非负贡献，第一种是两条 $a$ 到 $b$、两条 $c$ 到 $d$，第二种交换 $b,d$，第三种是四对各一条。则对任意 $k$ 有
$$
            \langle Z_a\bar Z_b Z_c\bar Z_d\rangle
                        = L_1+L_2+L_3/k .                            \tag{4}
$$
这是因为单点归一化常数缩小为 $k^{-1/2}$ 倍，前两种各有 $k^2$ 种独立平面标号选择，第三种四个点必须同号，只有 $k$ 种。该式把分量数的作用和四点线型分开。


## 不同侧的外腿相接

所有图上都有
$$
             0\le L_2+L_3\le
    \frac{4}{\omega_2}\min\{G_{ad},G_{cb}\},\qquad
                   \omega_2=\mathbb E_0 |z|^4=\frac{8}{N(N+2)} .      \tag{5}
$$
事实上在单平面的四端配对展开中，取属于第二或第三种的一项。必有一条从 $c$ 到 $b$ 的外腿线。把这条线两端的正负荷交换，余下配对不动。由于原先每条外腿线收缩出的都是二，交换不改权。对四端的两个腿各编上号。按所选 $b,c$ 腿号固定后，换号前的配对是换号后积分的部分非负项。故
$$
           L_2+L_3
      \le \frac4{\omega_2^2}\langle
                z_a^2 |z_b|^2|z_c|^2 \bar z_d^2\rangle .
$$
因子四来自两处各两种腿号，若有两条可选线可以固定取一条。给定平面外坐标后，两平面坐标是变半径的零场 XY 自旋，条件的 $z_a^2\bar z_d^2$ 期望由角 Fourier 展开非负。故右侧可舍去两个不超过一的长度平方，得 $4G_{ad}/\omega_2$。另换 $a,d$ 间的一条线即得另一半。

同一方法适用于单平面长度平方标记的乘积 $\prod_{i\in A\cup B}|z_i|^{2m_i}$，其中 $A,B$ 为两侧的标号集。保留至少一条跨侧外腿线的所有配对，总权至多为
$$
            \omega_2\sum_{i\in A,j\in B} m_i m_j G_{ij}.
$$
确实两侧自身荷平衡，一定有某条线从 $B$ 的正腿到 $A$ 的负腿。在选定的 $i,j$ 换号后，只有这两个标号还带荷，余下所有因子又都是长度平方。

## 两根不同平面的测试

若 $N\ge4$，另取 $w=s^3+\mathrm i s^4$。按平面标号计数，
$$
              L_1=\frac{\langle z_a^2\bar z_b^2 w_c^2\bar w_d^2\rangle}
                                  {\omega_2^2}.
$$
因而如下单侧估计足以推出[两窗口径向锐界](quadrupole.md#判据)：
$$
 \boxed{\quad
 \operatorname{Cov}(z_a^2\bar z_b^2,w_c^2\bar w_d^2)
 \le C_N \max_{x\in\{a,b\},y\in\{c,d\}}
                                   \langle s_x\cdot s_y\rangle^2. \quad} \tag{6}
$$
这里的协方差按双线性计。只需在该判据的指定重复图上检验。若 $N=4$，给定各点第一平面长度平方后，两平面条件独立，两端荷读数的条件均值随各自长度不减，由 XY 的 Ginibre 不等式即得。第一平面长度平方满足[振幅格条件](../embedding/biplane.md)，而第二平面的长度平方恰为前者的补，故 (6) 左侧非正。在 $N\ge5$，(5) 仍已得到，(6) 则尚未证明。
