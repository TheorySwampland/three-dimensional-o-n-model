# 给定普通桥时接触的一次预测不依赖新增弱臂的总数

**研究推导，待复核。** 用[接触预测](bead.md)的三维最近邻球面、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、W、可积二荷牛顿内尺度 $r$ 和同向光滑外窗 $W$，两端的 $c$ 匹配同一正极限，不限制磁振幅之比。先送热力学极限。令 $f$ 是非负光滑紧支内窗，取 $\int f=1$，不假定 $G(f,f)=1$。

用 $\Lambda_k$ 表在第零条 $f\to f$ 普通桥之外，另开 $k$ 根 $f\to W$ 共同桥的测度。$k=0$ 时写 $\mu=\mu_{ff}$。给定第零条的全部格点资料后余量为 $Q$，记
$$
 \begin{aligned}
    H_k(Q)&=\tfrac1{k!}\langle z_f^k\bar z_W^k\rangle_Q,\qquad
                   H_0=1,\quad z=s^1+\mathrm i s^2 ,\\
    M_{0j}(v)&=\frac1{nb^2}\sum_i v(i/r)T_i^0 T_i^j,
              \qquad n=r^3,\quad b=b_r .
 \end{aligned}
$$
在余图 $Q$ 上开这 $k$ 根新桥，不除以其质量 $H_k(Q)$，积分 $M_{01}(v)$ 所得记作 $C_k(v)$，$k\ge1$。

## 结论

每个固定 $k\ge1$ 和固定连续紧支实窗 $v$ 满足
$$
        \boxed{\qquad
          \int |H_k(Q)-1|\,d\mu+
          \int |C_k(v)-C_1(v)|\,d\mu\longrightarrow0 .
        \qquad}                                                   \tag{1}
$$
两项都可乘旧桥紧区时间的任意固定次幂。这只是对第零条资料的投影，未将 $\Lambda_k$ 在前几根弱臂上的投影与低阶表直接等同。

## 余图的两根亏损

由[普通桥后的远端响应](column.md#结论)，$h=H_1(Q)$ 在 $\mu$ 下二阶趋一。且对全部固定 $k$，
$$
                 \int H_k(Q)\,d\mu\longrightarrow G(f,f) .
$$
确实取 $k$ 枚同向零腿 $\omega\cdot\mathbf B_W$ 和 $k+2$ 枚纵向普通腿 $X_f$，其中 $\omega=e_1+\mathrm i e_2$。远腿都须接 $f$，余下二枚 $f$ 互接，每种接法等权。用[同向换腿 (1)](rotate.md#结论)及普通磁矩的 Wick 极限，得每份接法的质量趋于 $G(f,f)$。

在 $Q$ 上取 $p(s)=\langle\exp(z_f+s\bar z_W)\rangle_Q=\sum H_j(Q)s^j/j!$。由[两个独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)的稳定性和荷配平，可用非负系数实根多项式逼近。其根倒数参数记为 $\lambda_i\ge0$，则
$$
                 \sum_i\lambda_i=h,\qquad
                 \sum_i\lambda_i^2=h^2-H_2(Q)=d .
$$
等式以先取逼近极限理解。故 $d\to0$ 于一次范数。逐项计重复下标给
$0\le h^k-H_k\le\binom{k}{2}h^{k-2}d$，$k\ge2$。结合 $\int H_k\,d\mu$ 的已知极限，非负性把依概率收敛加强到一次范数。

## 在第三个零方向插入同点两腿

固定任意余图 $Q$ 及格点 $i$，用 $\mathbf X_E=\sqrt2\sum E_j s_j$，自旋含实际半径。取共同纵轴的三个零方向 $v_0,v_1,v_2$，两两内积为一。可取 $e_1^\perp$ 中夹角 $120^\circ$ 的三根实单位向量 $u_j$，令 $v_j=\sqrt{2/3}(e_1+\mathrm i u_j)$。对 $a,b'\ge0$ 置
$$
 \begin{aligned}
       J&=a v_1\cdot\mathbf X_f+b' v_2\cdot\mathbf X_W,\\
       F(t,\tau)&=\langle
              e^{tJ+\tau v_0\cdot\mathbf X_{\delta_i}}\rangle_Q .
 \end{aligned}
$$
则 $F(t,0)=p(ab't^2)$，并且 $F_{\tau\tau}(t,0)=t^2\sum_{l\ge0} B_l t^{2l}/l!$。若 $L_i(E,E')$ 表余图 $E\to E'$ 桥在 $i$ 的未定标时间积分，就有
$$
           B_0=a^2 L_i(f,f)+2ab' L_i(f,W)+b'^2 L_i(W,W).
$$
这是两腿在 $i$ 处切开的公式。更一般地，记 $D_{k,i}$ 为余图 $k$ 根 $f\to W$ 的第一根在 $i$ 的时间积分，则
$$
                      [a^k b'^k] B_{k-1}= 2 D_{k,i}.                \tag{2}
$$
两根 $i$ 腿互相不能相接，且其余只有同一 $f$ 组及同一 $W$ 组。各组各 $k$ 枚时，必须从每组取一枚接给 $i$。编号数 $2k^2(k-1)!$，乘 $(k-1)!/(k!)^2$ 得二。

对每个固定 $l\ge1$ 有
$$
     |B_l-B_0(ab' h)^l|
             \le C_l B_0 (ab')^l h^{l-1}\sqrt d .                  \tag{3}
$$
说明同号交错的使用。按[球面实锥管](../../continuity/cone-source.md#实铁磁图)，$F$ 有右半平面稳定多项式逼近，两次对 $\tau$ 求导仍然稳定。直接将导数比传到整函数上计数。各次在 $\tau=0$ 后关于 $t$ 依次为偶、奇、偶，三式在零的阶依次为 $0,1,2$。这是因为同一 $v_j$ 自接为零，一次、二次插入各要求至少一、二根 $J$ 腿。$a,b'$ 先取正，零值由极限得到。

在右半平面，两个相邻的导数比 $F_\tau/F$、$F_{\tau\tau}/F_\tau$ 于 $\tau=0$ 实部非负，因沿 $\tau$ 的一元对数导数有此性质。三个整函数自身按逼近均只在虚轴有根，由奇偶性和 Hurwitz 即得。相邻比在原点有一阶零点，其余零极点交错，见[虚轴上的交错证明](../../large-charge/uniformtilt.md#保留两侧的交错)。去掉原点幂，两次插入后 $t^2$ 的根倒数参数 $\eta_i$ 满足
$$
          ab'\lambda_i\ \ge\ \eta_i\ \ge\ ab'\lambda_{i+2}.
$$
在每个固定格图，因自旋有界，整函数关于 $t^2$ 至多为半阶，故无一次指数因子。若有恒零的退化情形，可先用正耦合、正半径和正窗逼近。由此 $\sum\eta_i$ 与 $ab'h$ 的差至多 $ab'\sqrt{2d}$，且 $\sum\eta_i^2\le(ab')^2d$。再用计重复下标的估计即得 (3)。

将 $a,b'$ 在有限组非负数上取值，以 (2) 插值，有
$$
  |D_{k,i}-h^{k-1}L_i(f,W)|
    \le C_k h^{k-2}\sqrt d\,
           \big(L_i(f,f)+L_i(f,W)+L_i(W,W)\big),\qquad k\ge2 .      \tag{4}
$$
没有按 $d$ 的大小选择 $i$，也没有 $V_Q(W,W)$ 的费用。

## 积回第零条的时间

在 (4) 乘 $|v(i/r)|T_i^0/(nb^2)$ 求和，右边最后的括号给一致有界的一次矩。前两项由[接触高矩](bead.md#固定阶界和一条未用的普通桥)的同一证明，它允许固定数目的同向弱腿，只需指定表中没有远腿直接相接。第三项在 $i$ 处将第零条和 $W\to W$ 的尾段交换，恰得两根 $f\to W$ 的接触积分，即可用同一界。因此 (4) 给出 $C_k-C_1\to0$ 依概率。

对任意旧桥事件 $E$，
$$
           \int_E |C_k(v)|\,d\mu
              \le \left(\int_E H_k\,d\mu\right)^{1/2}
                       \left(\int M_{01}(|v|)^2\,d\Lambda_k\right)^{1/2}.
$$
第二因子有固定阶界，第一因子用已经证明的 (1) 第一项即可，故有一致可积性。乘普通时间幂时相同，另用 $\Lambda_k$ 的高矩去掉大值尾。于是得到 (1)。
