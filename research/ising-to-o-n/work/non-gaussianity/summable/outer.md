# 任意固定有限分量的单远端没有零时间份额

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先送热力学极限。采用[单远端布朗占用](../arrival/hard.md#时间读数)的 W，即所有磁场标度极限都满足 Wick 分解。内尺度 $r$ 的二荷向内纪录指数满足 $1<\rho<3/2$，磁核为 $G(x)=1/|x|_2$。任取外尺度 $R\gg r$ 的宽二荷纪录，指数可为任一固定的 $3/2<\rho'<3$。记 $z=s^1+\mathrm i s^2$，$V(x,y)=\langle z_x\bar z_y\rangle$，$g_l=V(0,l e_1)$，$b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle$，$m_l=l^3 b_l$。

## 结论

有
$$
                 \boxed{\qquad T_0(u_r,u_R)/c_r\to1 .\qquad}         \tag{1}
$$
这里 $T_0$ 是[归一化的同点一访](../saturation/dust/metric.md)，$c_r=T_0(u_r,u_r)$。对 $R$ 级固定环带内任意格点 $w$，取光滑非负紧支内窗 $l$，给它格点权 $l(i/r)/(r^3\sqrt{g_r})$。在普通桥 $w\to l$ 上按位置除以 $r$、时间除以 $m_r$ 记录终点 $b$ 及实际占用测度 $L$。于是
$$
     \frac{\sqrt{g_r}}{V(w,0)}\,d\mu_{wl}(b,L)
        \ \longrightarrow\ l(b)\,db\,\operatorname{Law}(\mathcal L^b).
                                                                    \tag{2}
$$
$\mathcal L^b$ 是从 $b$ 出发的无限布朗运动占用，势核 $G/\sqrt2$。收敛对上述外端一致，包括有限组连续紧支时间窗的固定阶矩。没有要求 $R g_R/(r g_r)$ 或 $b_R g_r/(g_R b_r)$ 的正下界，也没有要求两个相距很远的端点之间每个尺度都满足纪录。(2) 是[单远端时间式](../arrival/hard.md#时间读数)在 $\ell=1$ 的结论。尚未断言每次格点触及在占用极限中可见。

## 只需原来那份真空测试有大指数

先给出[一根远腿的换位](weak.md)的一点加强。保留该文的 $s,g,b,W,f,h,Q,D$ 和 (1)，去掉该文的 (2)。若对某个 $A>0$ 有
$$
                  \langle e^{A\Re Q}\rangle\le M ,
$$
则有常数 $c_1>0$，不依赖 $A,M,D$，使
$$
              \langle z_W\bar z_f e^{c_1 A\Re Q}\rangle
                                \le C(A,M,D).                        \tag{3}
$$
普通或二荷纪录常数、分量数、固定几何和远窗比较常数允许进入 $c_1,C$。$Q$ 只用这一份非负权，$M,D$ 可非常大。

确实按旋转，$\langle|Q|^{2j}\rangle\le M\,4^j(j!)^2 A^{-2j}$。重做[一对近邻的求和](weak.md#一对近邻的可和性)。第一类和第三类中，两枚普通磁腿和至多两枚局部二荷因子各用八阶 Hölder，所有全窗因子合在一起用二阶。每盒的
$$
       \|Q_I\|_8\le C D(l/s)^{3-\rho}
$$
只须用[二荷的固定高矩](../../large-charge/tensorhardy.md#结论)且盒半径为 $O(l)$。事实上 $Y_{C l}\lesssim l^3 b^2(s/l)^{2\rho}$，由轴值及 $2\rho<3$。局部位置求和仍给 $(l/s)^{4-5\rho/2}$。其余若有 $j$ 个全窗因子，二阶代价至多 $M^{1/2}2^j j! A^{-j}$，$2n-2\le j\le 2n$。没有近对的项及第二类同理。由此对全部 $n\ge2$ 有
$$
            \langle z_W\bar z_f |Q|^{2n}\rangle
                \le C(A,M,D)\, C_2^{2n}(2n)!\, A^{-2n}
$$
而 $C_2$ 与 $A,M,D$ 无关。前两阶可用[真实时间的偶矩](weak.md#小实剂量和真实时间)处理。由同页 (5) 的级数，取 $c_1 C_2<1$ 就有 (3)。

## 稀疏壳的剂量

取[有序壳上的锥变换](../positive/boost.md#指数条件)的 $h,f,\psi,j_0$ 及 $k$ 枚壳，公比 $d$ 可取任意足够大的二次幂。置
$$
   d_j=d^{j+j_0},\qquad R_j=2 d_j r,\qquad
   v_j(x)=d_j^{-2}\psi(x/d_j),\qquad v=k^{-1}\sum_{j=1}^k v_j ,
           \qquad Q=\sum_i v(i/r) z_i^2/m_r .
$$
先固定 $k,d$ 才送格距。由[零余核](../plateau/selector.md)在每个固定倍率上 $b_{R_j}/b_r\sim r/R_j$。各 $R_j$ 也满足同一 $\rho$ 的纪录，常数独立于 $k,d$，只让格距的门槛依赖它们。因为在 $r$ 到 $R_k$ 之间按固定倍率极限及轴值不增比较即可，$r$ 以内则用原纪录。每份 $v_j(i/r)/m_r$ 支在 $Q_{R_j}$ 内第一坐标大于 $R_j/2$ 的区域，高度至多 $C_\psi/m_{R_j}$，$C_\psi$ 不依赖壳数与公比。

由[逐层实场 (1)](../radiallaw/shell.md#结论)，选 $d\ge D_k$ 后存在 $c_2>0$ 使
$$
                       \limsup_r\langle e^{c_2 k\Re Q}\rangle\le 2^k.
                                                                    \tag{4}
$$
取 $s=R_k$ 为 (3) 的内盒，外窗 $w$ 为光滑非负外厚壳，规范 $V(w,0)=\sqrt{g_r}$，并置 $W=\sqrt{g_s/g_r}\,w$。与[三、四分量的放大内盒](../positive/brown.md#放大内盒)相同，$W$ 满足[远窗条件 (1)](../plateau/relay.md#两个尺度)，常数独立于 $k,d$。内端窗 $F=h,f$ 的真实权及 $Q$ 的权都能用一个依赖 $k,d$ 的 $D$ 覆盖。换回 $w$ 只乘一个在固定 $k,d$ 时有界的数。由 (3) 和 (4)，
$$
                \limsup_r\langle z_w\bar z_F
                                   e^{c_1c_2 k\Re Q}\rangle<\infty .
$$
用[物理矩与桥的恒等式 (5)](weak.md#小实剂量和真实时间)，得到同一剂量下单弱桥占用及余图实二荷场的指数上界。于是对任一固定 $A$，$k$ 充分大时具备[有序壳的两条指数条件 (1)](../positive/boost.md#指数条件)。若分成固定 $m$ 组，每组 $k$ 枚，只须选 $d\ge D_{mk}$，使用总共 $mk$ 枚的结论。按该文的有限图 Rayleigh 比较和连续布朗有序乘积，得到 (1)。

结论 (1) 消去了单弱臂的零时间成分。两枚外腿同时到内区的总质量仍需要研究，单弱臂的归一化没有给出两弱臂的归一化。
