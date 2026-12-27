# 给两个远端同一个零方向，三荷的两访多得半幂

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限 $\pi$。写
$$
    z=s^1+\mathrm i s^2,\quad g_r=\pi[z_0\bar z_{re_1}],\quad
    b_r^2=\pi[z_0^2\bar z_{re_1}^2],\quad
    k_r=\pi[z_0^3\bar z_{re_1}^3],\qquad
    C_h(i,j)=\pi[z_i^h\bar z_j^h].
$$
用[同轴的偶数背景](../replica/crossweak.md#偶数背景及两枚外腿)处理[保留普通桥的两访](../reconnect/third.md#两枚普通磁腿的同侧处理)。把两个普通端放在同一远侧时，两个各带一枚普通腿的奇数词各自给半幂。无须三荷已有非零磁投影。

## 结论

设 W。取 $3/2<\rho<2$，称 $r$ 为宽纪录指
$b_l\le C_0(r/l)^\rho b_r$ 在 $1\le l\le r$ 成立。令 $d$ 为宽纪录，$1\vee|i-j|_\infty\asymp d$。非负磁窗 $w$ 在离 $i$ 至少 $c R$ 的一张坐标面另一侧，$R\gg d$，$\pi|z_w|^2\le C$。用从 $w$ 到 $w$ 的[未归一普通桥](../traceaxis/active.md#普通链的绝对时间) $\mu_{ww}$，$T_i$ 是实际时间，$q=1-T$ 是余图，$V_q$ 是带余下半径的实磁二点（实色含 $\sqrt2$）。则对某个只依赖距离比较常数的 $c_0>0$，
$$
  \boxed{\qquad
       \int T_i T_j V_q(i,j)\,d\mu_{ww}
                   \lesssim k_{1\vee\lfloor c_0 d\rfloor}\,d/R .
         \qquad}                                                   \tag{1}
$$
比较常数可依赖纪录和给定的几何常数。$d$ 有界时不需纪录，也容许 $i=j$。桥恒等式可逐有限图使用再过热力学极限。下文的近反射上界只在极限态使用。

## 四个标签的平方根

令 $A=z_i,\ B=\bar z_j,\ U=s^1_w+\mathrm i s^3_w$。给 $A,B,U$ 的方向按 $\sqrt2\,s$ 取复系数，彼此的双线性内积为 $1,1/2,1/2$，各自平方为零。令 $H$ 为这些标签的任意偶数个之积，$M=\pi[H]>0$。有无额外倍数的
$$
 \left|\sqrt{M\pi[HABU^2]}-\sqrt{\pi[HAB]\pi[HU^2]}\right|
                         \le2\sqrt{\pi[HAU]\pi[HBU]} .             \tag{2}
$$
事实上对四枚编号标签 $L=(A,B,U,U)$，多项式
$\pi[H\prod(1+x_a L_a)]$ 系数非负，右半平面稳定，由[同纵轴零方向及一次截断](../replica/crossweak.md#偶数背景及两枚外腿)。选 $x_a=t v_a$，$v_a>0$，$\prod v_a=1$，所得偶多项式的零点全在虚轴，故二次项至少为 $2\sqrt{M\pi[HABU^2]}$。对三组互补二次项分别作几何平均即可取下确界，因为 $v_1v_j$ 可独立指定，$j=2,3,4$。反向不等式把前两个因子改为 $(x_a+L_a)$ 后同证，仍为偶多项式且稳定。任一系数为零时在下确界中取限。

## 近面费用

令
$$
      u_0=1,\quad u_1=\sqrt{g_d},\quad u_2=b_d,\quad
                u_3=\sqrt{k_{1\vee\lfloor c_0 d\rfloor}}.
$$
有 $C_h(i,j)\asymp u_h^2$ 于 $h\le2$，$C_3(i,j)\lesssim u_3^2$。进一步，在离 $i$ 有 $10d$（或固定充分大倍数 $d$）的六个坐标镜面上，
$$
      \|A^h B^{h-1}\|_{\rm RP}
      +\|A^{h-1}B^h\|_{\rm RP}
                                  \lesssim u_h u_{h-1}
                         \qquad(1\le h\le3).                       \tag{3}
$$
镜面平方总是配反射共轭。这里可直接用[同距三荷逐点界 (1)](../reconnect/three.md#等距量级的多点)。说明其假设的替换。

* 至多二重的分离同平面平衡表，每个一重或二重中心付 $u_1$ 或 $u_2$，上下两界都成立。由[全部有限分量的分离 Wick](../frame/rigid.md#分离词)，每条普通边在分离紧集上极限严格为正，且二荷系数 $\alpha=1/\sqrt2$。不需要牛顿核。加一个固定远盒的固定数光滑体窗也成立。下界保留互离的小盒，上界按[多处逐腿权](../armmass/commonthird.md#结论)对窗点付到其余窗点最近距离的 $-\rho/2$ 次幂，使用[普通增长](../twoplane/regular.md#结论)。平方核的幂 $\rho<3$，故在三维逐叶及二环求和有界。
* 其余[两个中心与普通窗](../reconnect/three.md#两个中心与普通窗)及[转移第三枚](../reconnect/three.md#把第三枚原腿放入另一张表)只用前项、三荷的单点反射上界及标签交换。故同一逐点界可用于任意固定数同平面分离的至多三重中心。对 (3) 只须四个分离中心；缩小 $c_0$ 使反射距离足够。有限个小 $d$ 则由单点有界及有限路径正性。

(3) 的局部词均净一荷，均值为零。取实虚部，按[六面传播 (1)](../../continuity/prediction.md#结论)送到与 $w$ 分开的正距镜面。普通腿只付其二阶界，得
$$
 \pi[A^h B^{h-1}U]+\pi[A^{h-1} B^h U]
                  \lesssim u_h u_{h-1}\sqrt{d/R}.
$$

## 逐级相乘

令 $D_h=\pi[A^h B^h U^2]$，$D_0=0$。在 (2) 取 $H=A^{h-1}B^{h-1}$，得
$$
 \sqrt{D_h}\le
    \sqrt{\frac{C_h(i,j)}{C_{h-1}(i,j)}}\sqrt{D_{h-1}}
                       + C u_h\sqrt{d/R}\qquad(1\le h\le3).
$$
只用到 $C_1,C_2$ 的下界。故 $D_3\lesssim u_3^2 d/R$。 两枚 $U$ 不能互接，在[实色配对](../../continuity/real-wick.md#被标记的一条路)中各赴一个中心，另有两条 $ij$ 内线。选择方向有两种，每种有 $3^2\cdot2$ 个配法，各乘 $1/4$，故
$$
    D_3=9\|\Pi(iw,ij,ij,jw)\|
       =\tfrac92\int T_iT_j V_q(i,j)\,d\mu_{ww}.
$$
最后是[两个时序的切口](../reconnect/third.md#把接线读成中心化局部词)，真点同址仍计两个时序。这给出 (1)。

更一般地，上述归纳只要 (3)、$C_h\lesssim u_h^2$ 和 $C_{h-1}\gtrsim u_{h-1}^2$ 对 $1\le h\le m$ 成立，就给 $D_m\lesssim u_m^2 d/R$。单独给到 $h=m$ 的近镜上界不足以代替低阶分母。
