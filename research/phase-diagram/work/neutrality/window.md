# 四分量真实前缀后的两端旋转

**研究推导，待复核。** 在[整块反向前缀](../fieldpower/physical.md#整块的反向前缀)后，才将自旋分成两个圆周。两端一次旋转有两个方向，左边相同，右边使用不同的二点。下文将其中一侧的主要位置限制在原图横向二点很小的地方。这里没有给半径表施加额外倾斜。

## 记号

三维齐次偶周期图，$N=4$，$\beta$ 在正紧区间内，齐次正场 $h$。假设处于[同阶序列](../fieldpower/physical.md#同阶序列)，记
$$
    M=u^5\to0,\qquad h\asymp u^{11},\qquad
                  h(M-hM')\gtrsim u^{16}.
$$
用 $L_{xi}$ 表示原图沿一根横轴的实际二点，$\sum_iL_{xi}=M/h$。对固定 $x$，用该文的未归一测度 $\mathcal Q_x$ 读取终态表 $p$。记 $\mathcal G$ 为一组表，其上未再乘本点 $p_x$ 的真实球面磁化及二荷满足
$$
         m_x(p)\asymp u,\qquad c_2(p,x)\asymp u^4,\qquad
                        \mathcal Q_x(\mathcal G)\asymp u^{11}.       \tag{1}
$$
该组表的存在由所引同阶结论给出。所有比较均允许依赖于 (1) 的常数。

给定 $p$，将各处的场 $hp_i$ 接到同一个自由鬼点 $y$。令 $K$ 为加鬼点后的边强，普通点间是 $\beta p_i p_j$ 或零。取两组复坐标 $z,w$，写 $r_i=|z_i|^2$，包括 $r_y$。用 $E$ 表示此图的平均，给定整张 $r$ 后用尖括号读两张独立的圆周图。令
$$
 \begin{gathered}
 G_{ij}=\langle z_i\bar z_j\rangle,\qquad
 H_{ij}=\langle w_i\bar w_j\rangle,\qquad X=G_{xy},\quad Y=H_{xy},\\
 a_i=G_{xi}H_{yi},\qquad b_i=G_{yi}H_{xi},\qquad
 A_i=\langle z_x^2\bar z_y\bar z_i\rangle,\qquad
 B=\langle z_x^2\bar z_y^2\rangle .
 \end{gathered}
$$
这些量都含有半径。设 $0<c<C$，取
$$
                f=(X-cu)_+\wedge ((C-c)u).
$$
下文以 $\partial_i$ 表示 $r_i$ 导数。给定其余半径后，$X$ 随 $r_i$ 不减，由圆周 Ginibre 得到。折点处用几乎处处导数。

## 两个方向

对光滑有界表函数 $F$，
$$
 \boxed{\begin{aligned}
    E\sum_i a_i\partial_i F
       &=E[(X-Y)F]=E\sum_i b_i\partial_i F,\\
    E\sum_i A_i H_{yi}\partial_i F
       &=E[(B-2XY)F] .
 \end{aligned}}                                                     \tag{2}
$$
取 $F=f$ 也成立。逐点有
$$
 E[a_i\partial_i F]=E\, F\left[
    \mathbf1_{i=y} X-\mathbf1_{i=x}Y
    +\tfrac12\sum_j K_{ij}(G_{xi} H_{yj}-G_{xj} H_{yi})\right].     \tag{3}
$$
$b$ 的逐点式交换 $x,y$。

确实取复化的无穷小旋转 $D_i z_i=w_i,\ D_i\bar w_i=-\bar z_i$，在另外两个坐标为零。它给 $D_i r_i=w_i\bar z_i$。对 $z_x\bar w_y F$ 在该点分部，便得 (3)。求和时边项反对称消失。对 $z_x^2\bar z_y\bar w_y F$ 同样取总转动，得 (2) 第二行。对截断函数可用光滑逼近，有限图中 $X$ 关于 $r$ 光滑到边界，由角幂级数的逐点平衡看出。

按 $s_y$ 条件化有 $E[z_x\mid s_y]=m_x(p)z_y$ 和 $E[z_x^2\mid s_y]=c_2(p,x)z_y^2$，混合的 $z_xw_x$ 同理。$r_y$ 均匀，故
$$
 E X=m_x(p)/2,\qquad E B=2E(XY)=c_2(p,x)/3,\qquad
                 E[X^4\mid r_y]\le c_2(p,x)r_y^2 .                 \tag{4}
$$
末项用单位角的二次谐波至少为一次的四次方，再乘回半径。于是在 $\mathcal G$ 上 $E X^2\asymp u^2$。选定充分小的 $c$ 和充分大的 $C$，可使
$$
       E[(X-Y)f]\ge \tfrac9{10} E X^2
$$
在该组表上一致成立。损失至多为 $cu E X+E X^4/(Cu)^2+E(XY)$。

## 第一侧的端点

在 $\mathcal G$ 上有
$$
 E[a_y\partial_y f]\le \tfrac12 E X^2,\qquad
                    E[a_x\partial_x f]\lesssim u^4 .                \tag{5}
$$
第一项可将 $f$ 换成 $X$。固定 $r_y=v$ 后，余半径密度的对数导数为
$$
           \sum_i \frac{hp_i}{2}
                     \left(\frac{G_{yi}}v-\frac{H_{yi}}{1-v}\right).
$$
其均值为零，因为 $r_y$ 均匀。它随余半径不减，由[两块格条件](../disorder/charge.md#两个平面比较)与 $X^2$ 的协方差非负。故
$$
       E[a_y\partial_y X]\le
       \tfrac12\int_0^1(1-v)\frac d{dv}E[X^2\mid r_y=v]\,dv
                          =\tfrac12 E X^2 .
$$
第二项用 $a_x=r_xY$ 和 $r_x\partial_x X\lesssim X$，后者由固定荷的[局部度数](../disorder/charge.md#有限荷下的局部度数)得到。

对剩余位置的非负总和，还能限于 $r_x,r_y\ge\delta$，其中 $\delta>0$ 任取充分小的固定数，损失不超过 $C_1\delta u^2+C_1u^4$。确实对 $r_y\le\delta$ 用从 $\delta$ 到 $2\delta$ 降为零的截断 $\psi(r_y)$，在 (2) 第一行代入 $X\psi$，将 $a_i\partial_i f$ 放大为 $a_i\partial_i X$。上界为
$$
             E[X^2\psi]+E[X a_y|\psi'|]\lesssim\delta u^2
$$
由 (4) 立即得到。$r_x$ 的截断用 $EX^4\lesssim u^4$ 及 $a_x=r_xY$，$r_x$ 亦均匀，得到 $O(\sqrt\delta u^2+u^4)$。若要统一成线性的 $\delta$，在 (4) 交换 $x,y$，得到 $E[X^4\mid r_x]\le c_2(p,x)r_x^2$，按此估计第一项即可。

## 同一位置的角荷

取 $i\ne x,y$，令 $\omega$ 为第一平面的单位角，参照[八次双角比较](../fieldpower/volume.md#八次双角比较)记
$$
  C_{k,l}=\langle\omega_x^{k-l}\omega_i^l\bar\omega_y^k\rangle,
      \quad X_0=C_{1,0},\quad U=C_{0,1},\quad W=C_{1,2}.
$$
在 $a_i\partial_i f$ 的总质量中，对于任意 $D\ge1$，$A_i>D u^3 G_{xi}$ 的部分在 $\mathcal G$ 上至多为 $O(u^2/D)$。这由 (2) 第二行对 $F=f$ 的应用给出，右侧至多 $(Cu) E B$。在余下部分再限 $r_x,r_y\ge\delta$。则
$$
       X_0\asymp u,\qquad C_{1,-1}\lesssim D u^3 U,\qquad
                         U\lesssim D u C_{1,1}.                     \tag{6}
$$
最后一项确实需要一个方向的比较。双角给 $C_{1,-1} C_{1,1}\ge X_0^2 U^2$，而 Ginibre 给 $U\ge X_0 C_{1,1}$。如此 $U$ 与 $u C_{1,1}$ 可比，常数允许依赖 $D$。按该页的[条件角导数](../fieldpower/volume.md#条件角上的四个读数)及八次比较，得
$$
 \begin{aligned}
      a_i\partial_i f
        &\lesssim r_i^{-1/2} H_{yi}\, U W,\\
    (UW)^{25}
        &\lesssim_D u^{-130}
                      C_{1,-2}^{11} C_{4,2}^4 C_{5,2}^5 C_{5,3}^5 .
 \end{aligned}                                                       \tag{7}
$$
第一行的 $r_i$ 是平方半径。第二行只用 (6) 与 $C_{2,0}\ge X_0^4$，无需对该点对再限制 $C_{2,0}$ 的上界。

## 前缀接回

记 $\mathcal E F=\mathcal Q_x(E F)$，在全部表上积分，不先限制 $\mathcal G$。在 $r_x,r_y\ge\delta$ 上记 $P_i=\mathbf1_{\{r_x,r_y\ge\delta\}} r_i^{-1/2} H_{yi}$。有
$$
 \begin{aligned}
     \mathcal E(P_i C_{k,l})&\lesssim_\delta M^{k+2},
                    && (k,l)=(4,2),(5,2),(5,3),\\
     \mathcal E(P_i C_{1,-2})&\lesssim_\delta
                          M^3(L_{xi}+M^2)^2 .                       \tag{8}
 \end{aligned}
$$
说明这里使用真实球面前缀和两张有场角图的处理。先固定 $r_y=v$，把鬼点两个相位都定为零。剩余图在 $z,w$ 两平面上的实场分别为 $h p_j\sqrt v,h p_j\sqrt{1-v}$，总配分仍是前缀终态配分。补回第一平面角标签各自的半径，$H_{yi}$ 给一枚第二平面同号标签及 $\sqrt{1-v}$。在 $x$ 的代价有 $\delta$ 控制。在 $i$ 将少去的 $|l|+1$ 次半径按[半径与度数](../fieldpower/volume.md#半径和度数)的 Beta 积分付出局部度数的固定次幂。具体地，第一平面总次数至少为 $2|l|$，第二平面有一枚标签，故第一参数扣完仍至少为 $1/2$。所有角系数非负，可先省略 $r_x$ 的限制。

按[反向前缀 (9)–(10)](../disorder/charge.md#反向前缀)接回时，另在 $x$ 加一枚
$$
                   \xi_x=\sqrt v\,z_x+\sqrt{1-v}\,w_x
$$
沿前缀接场。它与场的单位方向收缩为一。若余图在 $i$ 有 $d$ 枚外腿，(9) 与实际新增分母还相差
$$
           \prod_{b=0}^{v_i-1}
                   \frac{4+d_i+d+2b}{4+d_i+2b}
                  \le C_d(1+v_i)^d ,
$$
$v_i$ 为前缀在 $i$ 的出发次数，$d_i$ 为原普通端数。这与 $x$ 的费用一同按[指定跨线](../pressure/interval.md#指定跨线数)的局部度数比较吸收。保留与场相接的指定标签，并按其平面选择求和。两处的所有外腿在同号情形都只能到场，每条路径只读一次实际场方向的投影，至多为一。因此第一行在全强度图上由同号比较得到。

第二行在 $x$ 有三枚 $z$ 及一枚新增标签，在 $i$ 有两枚 $\bar z$ 和一枚 $w$。在 $x,i$ 间至多两条跨线。设实际数为 $q$，其余 $7-2q$ 枚外腿全去场端，收缩系数有统一上界。按[指定跨线](../pressure/interval.md#指定跨线数)的同一真配对比较得 $C M^{7-2q} L_{xi}^q$。这里没有使用 $\sqrt{1-v}$ 的倒数，直接按 $v$ 积分即得 (8)。

## 位移限制

记 $\lambda$ 为在 $p\in\mathcal G$ 上以 $a_i\partial_i f$ 加权的 $\mathcal E$，限 $i\ne x,y$，再对 $i$ 求和。于是 $\lambda(1)\asymp u^{13}$。对任何 $0<b<10$，
$$
            \boxed{\qquad
                 \lambda(L_{xi}\ge u^b)=o(u^{13}) .
                    \qquad}                                        \tag{9}
$$
确实先按 (5) 后的截断和 (6) 前的估计去除例外，代价至多 $C_1(\delta+D^{-1}+u^2)u^{13}$。对余下部分，每个 $i$ 用 (7)、(8) 及 Hölder，除以 $u^{13}$ 后得到
$$
                   C_{\delta,D}\,u^{36/5}(L_{xi}+M^2)^{22/25}.
$$
在 $L_{xi}\ge u^b$ 时求和，利用 $M=u^5$ 和 $\sum L_{xi}=M/h\asymp u^{-6}$，上界为 $C_{\delta,D}u^{3(10-b)/25}$。最后令 $\delta$ 下降、$D$ 上升，得到 (9)。同一估计还使任意 $o(u^{-16})$ 个确定位置的总质量为 $o(u^{13})$，先不限制 $L_{xi}$，对前式两项分别求和即可。

此处的位移按初始真实横向核判别，而所有半径和两个圆周的角读数都取在同一张终态表上。第二个一次旋转给相同的总平均，却用 $b_i$ 替换 $a_i$。尚需比较把旋转限制在一处区域后出现的边项。
