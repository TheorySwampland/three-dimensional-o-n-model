# 四分量的两根近臂与两根远臂取等

**研究推导，待复核。** 取[两臂外逃估计](escape.md#结论)的全部假设，现令 $N=4$。即三维最近邻零场单位球面，偶周期磁化率端点，W，磁盒和上指数二，最内端 $r$ 为有[近胞选择](../reconnect/cell.md#内端的选择)的共同回归半径，$r\ll t\ll s$，外端 $s$ 为可积牛顿纪录，$s g_s/(r g_r)\to1$，$c_t/c_r$ 有正下界。先送偶周期热力学体积。

## 结论

沿用[前缀页](retreat.md#目标与缺口)记号，有
$$
           \boxed{\qquad
               \frac{B_4(h_r,h_t,h_s^2)}{\sigma_r}
                              =M_3(r,t)q_{ts}+o(1).
                  \qquad}                                           \tag{1}
$$

四分量的额外条件只在读取前缀时使用。给定一条桥连接 $a,b$，在其余图上抽取前两根真实坐标，记合计平方半径为 $\rho$，用单位自旋规范。按真实时间在 $tQ_D$ 上取极大连续段 $I$，定义
$$
 A_I^l=\sum_i\frac{v_i T_i^I}{t^3u_4(t)}
           \,\frac12[z_i^2\bar z_{p_i}\bar z_{P_i}]_{\rho,tQ_l},
      \qquad
 L_I=\sum_i\frac{v_i T_i^I}{t^3 b_t},
$$
下标 $\rho,tQ_l$ 是自由边界圆周图。固定 $l\ge1$，$D>4l$，$p_i,P_i$ 在所用标记处都支于小盒内。与前缀页的上界不同，此处直接使用整桥以后留下的实际 $\rho$，无须另加未读轨迹的时间。

以 $A,L$ 表[条件角图](../reconnect/angular.md#结论)的全图量。逐样本有 $0\le\sum_I A_I^l\le A$。而且
$$
         \int (A-\sum_I A_I^l)\,d\widehat\mu_{ff}
                   \le\nu_4^{ff}\big(E_p(l)\cup E_P(l)\big).
$$
因为按[两次圆周比较](retreat.md#只看一段的局部上界)，自由图夹在真实留盒项和全图项之间。由[小窗不逃逸](retreat.md#最内侧的一臂不逃逸)和[另一枚近端的上界](escape.md#结论)，先送格距、再送 $\eta\downarrow0$，上式趋零。

令 $c=\kappa/(2\sqrt2)$。若只有一段进入 $tQ_l$，则仅这一段可能给非零读数。若有多段进入，记此事件为 $E$，直接使用
$$
       \sum_I(cL_I-A_I^l)_+
          \le |cL-A|+\big(A-\sum_I A_I^l\big)+cL\mathbf1_E .
$$
第一项在参考 $\widehat\mu_{ff}$ 下由角图预测趋零。第三项积分的上极限至多 $C l/D$，由[参考桥标记后再访](retreat.md#只看一段的局部上界)的布朗估计。

在 $L_I>0$ 处取筛选 $(c-A_I^l/L_I)_+$，否则取零。这份筛选有界，在一枚按 $L$ 取样的时间标记处，只须读向两端的首次出盒前缀和末图中前两根实际坐标。用第三、四轴的平面开这两条臂，前两轴都可以作为实横场同时给出，由[两源圆锥](../../continuity/cone-source.md#两个独立荷源及定向作用)。故[二臂前缀支配](threeprefix.md#末端和已读资料)将上述估计传给 $\widehat\mu_{WW}$，即
$$
      \limsup_{\eta\downarrow0}\limsup_{\rm 格距}
                 \int(c L-A)_+\,d\widehat\mu_{WW}
                  \le C l/D.
$$
送 $D\to\infty$ 即得下界。$\int A\,d\widehat\mu_{WW}=\|\nu_4^{WW}\|$，再按前缀页的常数换算和[已得上界](escape.md#结论)得到 (1)。本证明也允许 $q_{ts}\to0$，此时给的是绝对误差。
