# 不用局部平方可积的两平面势窗口

**研究推导，待复核。** 三维零场最近邻单位球面，$N=4$。取偶周期磁化率端点 $\beta_*$，先取原温度的周期热力学极限，下文的有限支撑改动也可先在大偶周期上做。无需 W。这一页把[真实改键的短表法](../../../../phase-diagram/work/targetclock/reserve.md)用于站点二次势，得到[两种分面 (1)](sectorpair.md#结论)中的一致余项。特别是在真空二荷平方和可能大于标度单位时，仍可以在线性响应中先送格距、再送剂量。

## 有限图

写 $z=x_1+\mathrm i x_2,\ w=y_1+\mathrm i y_2$。取非负表 $v$，加势
$$
                        t\sum_i v_i(|z_i|^2-|w_i|^2).
$$
在 $z$ 平面读平衡复荷表 $P$，矩记为 $C_t(P)$。各枚腿有固定位置、正负号，异号同点保留两枚。给原图全部容许配对各开一组指定桥，按[两种分面](sectorpair.md)用 $e^{tL}R(T,t)$ 加权，合记 $\Pi_{P,t}$。$L=v\cdot T$ 是该组桥的总加权实际时间。则 $t\ge0$ 时
$$
 \boxed{\qquad
     C_{-t}(P)\le C_0(P)\le C_t(P),\qquad
     C_t(P)-C_{-t}(P)
          =\int(1-e^{-2tL})\,d\Pi_{P,t}
          \le 2t\int L\,d\Pi_{P,t}.
       \qquad}                                                     \tag{1}
$$
确实按同势的两块分面，条件角矩非负并随 $|z|^2$ 不减，振幅律满足 FKG。换用 $w$ 平面，保留同样的端点配对，恰好将势在指定桥上的指数反号。两块等维使余图的真空配分不动。这给出 (1)，也说明 $C_t(P)=\|\Pi_{P,t}\|$。这些比较均在有限图上成立。可允许一般正平方半径。

## 短表

取[初态三张表](../../../../phase-diagram/work/targetclock/chart.md)的 $D(l),B(l),W(P)$ 与 $\rho,\sigma$。在边长 $r$ 的格盒 $E$ 内给 $v$，盒外置零，设固定 $\theta>0$ 使
$$
                B(l)\sum_{i\in Q}v_i\le(l/r)^\theta
           \quad (1\le l\le r,\ Q\subset E\text{ 边长 }l).
$$
给定 $n$，对 $E$ 中至多 $n$ 个普通端或双荷端按该文取各自距离费用。则存在与 $n$ 无关的 $c>0$，使 $|t|\le c$ 时
$$
 \boxed{\qquad
    \int(1+L^p)d\Pi_{P,t}\le C_{n,p} W(P),\qquad
                |C_t(P)-C_0(P)|\le C_n |t|W(P)
                    \quad(p\ge1).
           \qquad}                                                 \tag{2}
$$
先做正剂量。确认短表和分格的输入。

* 活动平面仍有[两种荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，因为除去常数后为 $-2t\sum v_i|w_i|^2$。背景腿微分、可选腿一次截取及负荷变量齐次反演给[同一套标签交换](../../large-charge/labelexchange.md)。每一枚磁腿的配对上界也由这套交换得到。由 (1)，所有轴向下界保持。
* 若 $G,H,A$ 三类短表各自的初始逐腿上界至多放大两倍，则[短表递推 (1)](../../../../phase-diagram/work/targetclock/chart.md#由短表到长表)适用。每条指定桥切开偶数枚标记，交替染成两种异号双荷的做法仍然逐项成立。可先固定振幅在无场活动平面切开，也可直接用 $e^{tL}R(T,t)$ 在切口前后相同。于是[分格取大偶矩 (3)](../../../../phase-diagram/work/targetclock/reserve.md#已知短表界时的占时)中实际时间的证明不变。只需其时间部分，不用返回真实键导数。

在首次触及上述两倍门槛之前，把所获 $p=1$ 上界放入 (1)。取 $c$ 足够小即可避免触及。这里初态只需三个短表，充分大的周期可以同时给这些表留余量。其后再取任意固定 $n,p$。负剂量的一切时间矩由 $\Pi_{P,-t}\le\Pi_{P,t}$ 恢复，矩的变化量用 (1) 即可。这证明 (2)。对全用 $\sqrt2 x_1$ 的偶数普通腿，只需对各配对指定一套异号标记，用 (2) 逐项上控，距离选择可统一要求普通端互相分离。由[两种分面 (1)](sectorpair.md#结论)，此时有
$$
                 P(t)=P(0)+t M(0)+O_n(t^2 W(P)).
$$
这里 $P(t)$ 沿用该页的单色矩记号。

## 一只远盒的磁响应

取[远端窗口 (1)](../../../../phase-diagram/work/targetclock/distant.md)的几何。为免和剂量 $t$ 混淆，这里盒宽记为 $r$，两端 $x,x'$ 到盒的距离均为 $\asymp R$，端距为 $\asymp s$。$r,s\le R$ 及 $R$ 均为 $3/2<\rho<3$ 的合格二进半径。合点时 $b_s=d_s=1$，不用端距纪录。写
$$
    d_l=b_l/g_l,\quad m_r=r^3 b_r,\quad
    \Lambda=b_R^2/d_s,\quad \delta=b_R^2/(b_s b_r),
    \qquad v=\mathbf1_E/m_r .
$$
则在与三个尺度及其比值无关的固定窗口 $|t|\le c$，令 $G_t= C_t(x-x')$，有
$$
 \boxed{\qquad
   G_t=G_0+\frac{t}{2m_r}\sum_{i\in E} C_0(x+x'-2i)
                 +O(t^2\Lambda/b_r),\qquad
   \frac{G_t-G_0}{tG_0}\asymp\delta\quad(t\ne0).
       \qquad}                                                     \tag{3}
$$
这里 $C_t(x-x')$ 中的减号表示第二端带负荷。实际改动的是两平面的相反二次势。没有断言全分量同时提高逆温度时也有相同的正下界。

说明双端费用。将上节门槛加上[一枚远端 (2)](../../../../phase-diagram/work/targetclock/distant.md#先保留一枚远端)的两张表和该文的 $K_i=C_t(x+x'-2i)$、$U_{ij}=C_t(x+x'-i-j)$。$v$ 满足分格条件至多差固定倍数，取 $\theta=3-\rho$。在正剂量下，一枚远端的普通二点下界和本地轴点下界都由 (1) 保持。因而一远端递推、[两远端的分离标记 (3)–(4)](../../../../phase-diagram/work/targetclock/distant.md)逐项适用。这里的步骤只用带背景的同号交换、辅助偶极的下界以及对固定一条桥切开充分大的偶数枚标记。用上节的 (1) 保持这些有限种表的上界，便得
$$
         \int(1+L^p)d\Pi_{x+x'-2i,t}\le C_p\Lambda
                    \qquad(i\in E).
$$
如上用含同势的实际开桥质量，无需改动角图内的键。沿普通 $x,x'$ 桥切一枚时间标记便有
$$
            \int L^2d\Pi_{x-x',t}
                 =\frac1{2m_r}\sum_{i\in E}
                             \int L\,d\Pi_{x+x'-2i,t}
                 \lesssim \Lambda/b_r .
$$
切口前后的总占时一样，真实半径按原图计。这给[两种分面 (1)](sectorpair.md#结论)所需的 $B(t)$。在零剂量也按同一切口计算一次项，由[同号两团](../onset/pin.md)为 $\asymp\Lambda/b_r$。最后 $G_0\asymp b_s/d_s$，缩小 $c$ 即证 (3)。
