# 在两个方向各传一次，合并同号磁腿

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，任意固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。下文不假设 W。用[有向反平均值](../schur/report.md#结论)先从一枚真二荷向附近的每个点传，再反转背景，从一团里把两枚腿合回去。因而[同号两团的平均上界](../../xy-cft/endpoint/upper.md)及[任意点位的上界](../../xy-cft/endpoint/point.md)均可去掉三、四分量的限制。无需假设余下 $N-2$ 轴满足 Ginibre 的逐项符号。

## 一枚固定远腿

写 $z=s^1+\mathrm i s^2$，在 $C$ 内将点名作为有编号的角腿，
$$
     C(u+v-x-y)=\langle z_u z_v\bar z_x\bar z_y\rangle,\qquad
     G(u,v)=\langle z_u\bar z_v\rangle .
$$
异号同点不约去。距离取最大范数，$Q_r$ 为原点闭盒。写 $g_r=G(0,r e_1)$，
$$
        a_r=r^{-3}\sum_{Q_r}G(0,i),\qquad
        b_r=\sqrt{C(0+0-r e_1-r e_1)},\qquad d_r=b_r/a_r .
$$
取 $3/2<\rho<3$，充分大二进 $r$ 满足 $b_l\le C_*(r/l)^\rho b_r$ 于 $1\le l\le r$。由[普通增长及厚壳 (1)–(2)](../twoplane/regular.md#结论)，$a_r\asymp g_r$，并有固定的 $0<c_0<C_0$ 使
$$
  S=y+\{k:c_0r\le |k|\le C_0r\},\qquad
  \operatorname{av}_{k,l\in S} C(2y-k-l)\gtrsim a_r b_r .
$$
$\operatorname{av}$ 为均匀平均。

固定 $M\ge1$，远点 $x$ 只要求 $G(x,k)/G(x,y)\in[1/M,M]$ 于 $k\in y+Q_{(C_0+1)r}$。则存在固定 $\delta>0$ 使
$$
    \boxed{\quad
       C(2y-x-i)\gtrsim d_r G(x,y)G(y,i)
                       \qquad (i\in y+Q_{\delta r}).
      \quad}                                                       \tag{1}
$$
同一条件下，对任意 $x'$，含 $x'=x$，有
$$
    \boxed{\quad
       C(x+x'-2y)\gtrsim d_r
                         \operatorname{av}_{i\in y+Q_{\delta r}} C(x+x'-y-i).
      \quad}                                                       \tag{2}
$$
常数只依赖模型、纪录参数和 $M$。第二式对 $x'$ 不作远近要求。

## 两个方向

固定平衡背景 $+y,-x$ 后，令
$$
          A(k,l)=\frac{C(y+k-x-l)}{G(y,x)} .
$$
共轭背景给 $A^{\mathsf T}$。对任一这样的有向核，非空集合 $E$、非负起窗 $w$ 和终窗 $v$，有
$$
 \boxed{\qquad
    A(w,v)\ \gtrsim\
        \left(\max_{k\in E}
           \frac{\sum_{l\in E}A(k,l)}{|E|A(k,v)}\right)^{-1}
                                      \operatorname{av}_{k\in E} A(w,k).
       \qquad}                                                     \tag{3}
$$
这里只需 $A(k,v)>0$。在[有向式 (1)](../schur/report.md#结论)中取速率 $1/A(k,v)$，分母为 $\sum_{k,l\in E} A(w,k)A(k,l)/A(k,v)$。约去一份 $\sum_{k\in E} A(w,k)$ 即得，零值平凡。所有涉及的有限图式先固定位置与尺度，再取周期极限。

设 $U$ 为 $S$ 的均匀概率。由[一访弱腿比较](../twoplane/weak.md#第二端放到固定倍数的大胞)，
$$
       A(y,U)\ge\frac{\langle z_y^2\bar z_U^2\rangle}
                              {2G(y,U)}
                   \gtrsim b_r .                                  \tag{4}
$$
这里 $G(y,U)\lesssim a_r$，可直接用盒和的固定倍率比较。也可将
$G(y,\cdot)G(y,\cdot)^{\mathsf T}-\tfrac12 C(2y-\cdot-\cdot)$
的半正定性用于 $G(y,U)\delta_x-G(y,x)U$，舍去 $C(2y-2x)$ 项即得 (4)。

在 $S$ 上由[四标签三角](../../large-charge/labelexchange.md#三角不等式)，
$$
      A(k,l)\le 2G(k,l)+2G(y,l)\frac{G(x,k)}{G(x,y)},\qquad
      \sup_{k\in S}\operatorname{av}_{l\in S} A(k,l)\lesssim a_r .
$$
令 $D=y+Q_{\delta r}$，其中 $0<\delta<c_0/4$。对 $i\in D,k\in S$ 有 $G(k,i)\lesssim a_r$，常数不随 $\delta$ 改变。而 $G(y,i)\gtrsim g_r/\delta$，由一范数下界和[轴值逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)给出，取 $\delta<1/6$。故选定充分小的 $\delta$ 后，对全部这样的 $i,k$，
$$
  A(k,i)\ge
    \left(\sqrt{G(y,i)G(x,k)/G(x,y)}-\sqrt{G(k,i)}\right)^2
       \gtrsim G(y,i) .
$$
在 (3) 用 $w=y,v=i,E=S$，配合 (4) 即证 (1)。

现在在 (3) 中把核换成 $A^{\mathsf T}$，取 $w=x',v=y,E=D$。对 $i\in D$，已证
$$
 \begin{aligned}
     A^{\mathsf T}(i,y)&\gtrsim d_r G(y,i),\\
     \operatorname{av}_{j\in D}A^{\mathsf T}(i,j)
       &\le 2\operatorname{av}_{j\in D}G(j,i)+2M G(y,i)
          \lesssim_\delta G(y,i) .
 \end{aligned}
$$
这时 $\delta$ 已固定。分子、分母同时含有 $G(y,i)$，即使 $i=y$ 也一样。因而 $A^{\mathsf T}(x',y)\gtrsim d_r A^{\mathsf T}(x',\mathbf1_D/|D|)$，消去公共背景分母即证 (2)。

## 团平均与逐点界

设 $G(x,k)\asymp A_0>0$ 于 $Q_{(C_0+8)r}$，比较常数预定。取
$$
        U(i,j)=C(x+x'-i-j),\qquad K_y=U(y,y).
$$
存在固定有限个 $y_\nu\in Q_{4r}$，位置只按 $r$ 和常数选择，使对任意支于 $Q_{3r}$、$0\le f_i\le C r^{-3}$ 的实窗有
$$
    \boxed{\qquad
       \sum_{i,j} f_i f_j U(i,j)
                \lesssim d_r^{-1}\sum_\nu K_{y_\nu}.
            \qquad}                                                \tag{5}
$$
取 $Q_{4r}$ 内边长与 $\delta r$ 可比的小盒覆盖 $Q_{3r}$，每盒包含在以本盒中心 $y_\nu$ 为心的 $D$ 中，且相邻盒交集的大小至少为 $c_\delta r^3$，交叠图连通。例如以步长 $\lfloor\delta r/4\rfloor$ 的网格取该半径的小盒。对 $Q_{4r}$ 内三个点用背景 $+x'$ 以及 $+x,-i,-j,-k$ 的四标签三角，得
$$
       \sqrt{U(i,j)G(x,k)}
        \le\sqrt{U(i,k)G(x,j)}+\sqrt{U(k,j)G(x,i)} .
$$
故 $U(i,j)\lesssim U(i,k)+U(k,j)$。在同一小盒内取 $k=y_\nu$ 并平均两点，(2) 给出该盒的上界。两盒不同时，沿连接它们的盒链，在每个交集独立均匀取一点，反复用同一个三角式。每段两端的联合平均由该段所在盒内的独立均匀平均乘固定常数上控。对固定个数的小盒求和即得 (5)。

取三个充分大的二进半径 $r,s,R$ 都满足本文纪录，常数统一，$r,s\le R/10$。若 $|x-x'|\le r,\ |y-y'|\le s,\ |x-y|\ge R$，则
$$
       \boxed{\quad
          C(x+x'-y-y')\ \lesssim\ b_R^2/(d_r d_s) .
             \quad}                                                \tag{6}
$$
在 $0,Re_1$ 两团上用[正窗下界](../../xy-cft/endpoint/two.md#两团独立缩放)的非负概率窗，若密度还分别至多为 $C r^{-3},C s^{-3}$ 且两宽度均为 $R$ 的充分小比例，则相应两团平均还具有相同量级的下界。

说明为何 (5) 已足以用[逐点证明](../../xy-cft/endpoint/point.md)。该文对两个等宽的反射团先作整体平移，再用普通锚点可比及三角式，将各团两点的相关位移换成独立均匀的两点上界。此时逐团用 (5)，第二次用其共轭，即只余固定有限项真二荷二点。普通锚点要求的盒常数可先扩大到 $C_0+12$，在该文 (4) 中相应放大 $K$。所余二荷二点只用轴值上界及外纪录，故得到该文 (5)。其余所用的反射差、粗四标签上界、最大值吸收及不等宽的反射 Cauchy 均无分量限制。这样 (6) 不需把两团的中心间距也预先取为纪录半径。

这里没有证明平面角矩的一般 Gram 表示。两个方向都只需同一个平衡背景及其共轭，第二步使用的是第一步已得的逐点下界，直接把某个已知平均代入第二步并不足够。
