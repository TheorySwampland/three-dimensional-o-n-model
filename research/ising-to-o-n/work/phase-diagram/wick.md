# Q1　逐项配对上界与有限环的同时估计

沿用[单侧荷源](charge.md)的全部有限图假设，$N\ge3$，$z_i=Y_i+\mathrm i Z_i$，记
$$
 G_{ij}=\langle Y_iY_j\rangle,\qquad K_{ij}=\langle z_i\bar z_j\rangle=2G_{ij}.
$$
这里 $Z_i$ 表示另一横向自旋分量。以下允许任意重复的格点。记 $A=e^2$。

## 一　从生成函数到每一个系数

对两列各 $k$ 个标签 $x_i,y_i$，
$$
 \boxed{\quad 0\le\left\langle\prod_{i=1}^k z_{x_i}
                                  \prod_{j=1}^k\bar z_{y_j}\right\rangle
 \le \frac{k^{2k}}{(k!)^2}\operatorname{per}(K_{x_i y_j})_{i,j=1}^k
 \le A^k\operatorname{per}(K_{x_i y_j})_{i,j=1}^k .\quad}           \tag{1}
$$
$\operatorname{per}$ 为无符号行列式。特别地，所有标签之间的距离和每一种配对均得以保留。

先证明所需的容量估计。对 $k$ 个变量的非负系数 $k$ 次齐次多项式 $F$ 设
$$
             \operatorname{cap} F=\inf_{v_j>0} F(v)/\prod_j v_j .
$$
若 $F$ 为非负线性式之积，则
$$
           [v_1\cdots v_k]F\ge \frac{k!}{k^k}\operatorname{cap} F .   \tag{2}
$$
给出 Gurvits 容量论证以明确这里的常数。可把假设放宽为实稳定，即各变量都在开上半平面时没有零点，另允许零多项式。非零非负线性式之积满足此条件。偏导及代入零保持稳定或给零。代入零用从上半平面逼近及 Hurwitz 定理。偏导时，视为最后一个变量的多项式，最高次系数由该变量代 $\mathrm i R$ 再除以 $(\mathrm i R)^d$ 取极限得到，亦由 Hurwitz 在其余变量的开上半平面乘积内不消失。此处 $d$ 为关于该变量的次数。若 $d>0$，逐纤维用 Gauss–Lucas 定理即可。这两处 Hurwitz 也可限制到过候选零点的复直线上使用。

固定前 $k-1$ 个正实数，最后变量的一元多项式 $f(t)$ 只有非正实根，因实特化仍稳定且系数非负。若 $f(0)>0$，把实根分解补足 $k$ 个因子（可加常数因子），算术几何平均给出
$$
     f(t)\le f(0)\left(1+\frac{t f'(0)}{k f(0)}\right)^k,\qquad t>0 .
$$
令 $c_k=((k-1)/k)^{k-1}$，$c_1=1$。优化右边除以 $t$ 的值，得 $f'(0)\ge c_k\inf_{t>0} f(t)/t$。常数多项式用 $t\to\infty$，$f(0)=0$ 则用 $t\downarrow0$。故求一次导再代零，容量至少保留 $c_k$ 倍。迭代即得 (2)。

现在固定 $v_j>0$，设 $a_i=\sum_j K_{x_i y_j}v_j$。对任意 $u_i>0$，[荷矩对数凹性 (2)](charge.md) 给出
$$
 \left\langle\left(\sum u_i z_{x_i}\right)^k
              \left(\sum v_j\bar z_{y_j}\right)^k\right\rangle
                  \le k!\left(\sum u_i a_i\right)^k.
$$
左端系数全非负。取 $u_1\cdots u_k$ 项再除以 $k!\prod u_i$（即先取带变量的整项），令 $u_i=1/a_i$，得到
$$
 \left\langle\prod_i z_{x_i}\left(\sum v_j\bar z_{y_j}\right)^k
       \right\rangle\le k^k\prod_i a_i .
$$
若有 $a_i=0$，用 $u_i=1/(a_i+\epsilon)$ 后取极限。再取 $v_1\cdots v_k$ 项，除以 $k!\prod v_j$ 后取下确界。对 $\prod_i a_i$ 使用 (2)，其相应系数正是 permanent，得 (1)。同点出现多次仍分配不同的形式变量。

## 二　谱范数半径内的行列式界

令 $H$ 为任意实对称矩阵，$|H|$ 为逐项绝对值，
$$
             T=K^{1/2}|H|K^{1/2},\qquad Q_H=Y^{\mathsf T}H Y-Z^{\mathsf T}H Z .
$$
则在 $A\|T\|_{\rm op}<1$ 时
$$
 \boxed{\quad \log\langle e^{Q_H}\rangle
 \le-\tfrac12\log\det(1-A^2 T^2)
 \le \frac{A^2\operatorname{tr}T^2}{2(1-A^2\|T\|_{\rm op}^2)} .\quad} \tag{3}
$$
写 $Q_H=(z^{\mathsf T}H z+\bar z^{\mathsf T}H\bar z)/2$。每一阶只保留两种荷次数平衡的项，对系数取绝对值后用 (1)。由 Wick 公式，每项都不超过把 $Y,Z$ 换成协方差 $AG$ 的两份独立实中心高斯、$H$ 换成 $|H|$ 后的对应项。两个高斯积分分别给出 $\det(1\mp A T)^{-1/2}$。先逐偶阶比较，再对非负项求和，奇阶均为零。最后按特征值估计。

同样，$Y=(z+\bar z)/2$ 的每份 $2k$ 点矩逐项由协方差 $AG$ 的实高斯控制。因而两独立系统的横向分量 $Y,Y'$、协方差 $G,G'$ 和任意矩形实核 $D$ 满足
$$
 \log\langle e^{Y^{\mathsf T} D Y'}\rangle
 \le-\tfrac12\log\det(1-A^2 U U^{\mathsf T}),\qquad
 U=G^{1/2}|D|{G'}^{1/2},\quad A\|U\|_{\rm op}<1 .                    \tag{4}
$$
两份分别逐阶比较即可。各向同性零场的点积重叠可用 Hölder 将 $D$ 换成 $ND$ 后套 (4)。相对[重叠指数矩](../large-charge/overlapradius.md)，这里的适用半径由最大奇异值决定，代价是保留一个固定常数 $A$，没有达到高斯的最优常数一。

## 三　给所有有限环同时加权

在[无限图](infinite.md)中令 $h_e$ 是任意有限支撑实边权，$k_e(L)$ 为有限环 $L$ 在边 $e$ 上的副本数。写
$$
 l_h(L)=\sum_e h_e k_e(L),\quad
 F_N(v)=\log\left(1+\frac2N(\cosh v-1)\right).
$$
以下 $G$ 是纯态的横向二点，限制在权所在各边的端点。定义零对角对称矩阵 $H_{ij}=\frac\beta2\sinh h_{ij}$，无权处填零，仍用 (3) 的 $T$。若 $A\|T\|_{\rm op}<1$，则
$$
 \boxed{\quad
 \log\mathbb E_\beta\exp\left(\sum_{L\ {\rm 有限}}F_N(l_h(L))\right)
 \le\beta\sum_e(\cosh h_e-1)-\tfrac12\log\det(1-A^2T^2).
 \quad}                                                              \tag{5}
$$

先在纵向正场周期图给两横轴的边耦合分别乘 $e^{h_e}$ 和 $e^{-h_e}$。外腿开链颜色固定为纵向，闭环颜色独立均匀。故配分比正是左侧对数内的期望，取有限图全部闭环。自旋端的指数改变量等于
$$
 Q_H +\beta\sum_{e=ij}(\cosh h_e-1)(Y_iY_j+Z_i Z_j).
$$
第二项逐点至多为 (5) 首项，第一项用 (3)。按[正场撤场](infinite.md#一加场再撤场)取局部极限，右侧仅有有限矩阵，严格谱间隙最终保持。左侧只取交支撑且长不超过 $M$ 的闭环并截断指数，所得为有界局部函数，因 $F_N\ge0$ 可以逐次去截断。这样无需把无限路径当作一种额外的独立颜色。

## 四　三维盒内不带尺度修正的尾界

记 $B$ 为边长 $S\ge2$ 的立方体，$n_B(L)$ 为环在盒内的访问数。用[盒磁化率](crowd.md)的记号
$$
 X_S=\sum_{|x|_\infty\le S}G(0,x),\qquad
 B_S=\sum_{|x|_\infty\le S}G(0,x)^2 .
$$
常数可以依赖 $N$ 与正紧逆温范围。对 $0\le t\le c/X_S$，
$$
 \boxed{\quad
 \log\mathbb E_\beta\exp\left(c_N\sum_{L\ {\rm 有限}}
       \min\{t^2 n_B(L)^2,t n_B(L)\}\right)\le C t^2 S^3 B_{3S}.
 \quad}                                                              \tag{6}
$$
确实取 $h_{ij}=t(1_B(i)+1_B(j))/2$，每次访问恰贡献 $t$。有 $F_N(v)\ge c_N\min(v^2,|v|)$，由零点的二次项、无穷远的斜率和紧致性即得。矩阵 $|H|$ 的行和为 $O(t)$，$G$ 的行和为 $O(X_S)$，后者用[尺度比较 (3)](crowd.md)。$X_S$ 有一致正下界，故可限制 $t\le1$。再用
$$
 \operatorname{tr} T^2\le\||H|G\|_{\rm HS}^2
 \le \||H|\|_{\rm op}^2\operatorname{tr}G^2\le C t^2 S^3 B_{3S}.
$$
$G(0,0)$ 有一致正下界，首项 $O(t^2 S^3)$ 也被吸收。

特别地由[横向点态界](infinite.md)有 $X_S\le CS^2$ 和 $B_{3S}\le CS$，故对所有逆温，
$$
 \Pr\left(\sum_{L\ {\rm 有限}}
 \min\left\{\frac{n_B(L)^2}{S^4},\frac{n_B(L)}{S^2}\right\}>u\right)
 \le C e^{-cu},\qquad u\ge1 .                                        \tag{7}
$$
这同时限制所有有限环。单环在盒内占据至少 $\delta S^3$ 次的概率至多 $C e^{-c\delta S}$。若某列尺度还有 $S^3 B_{3S}\le C_0 X_S^2$，则 (7) 中可把 $S^2$ 换成 $X_S$，常数再依赖 $C_0$。不满足此条件时，[分层选盒](crowd.md)仍有独立价值。

(5) 的右侧包含体积阶的二次代价。即使 $\chi$ 有限，单靠对整个大盒取常数 $t$，仍不能把这一项按一条稀疏长环的长度吸收。以上结论没有给出跨温度的符号。
