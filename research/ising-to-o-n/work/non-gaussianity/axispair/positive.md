# 真三荷投影的外端不需要磁 Wick 式

**研究推导，待复核。** 三维最近邻零场单位球面，$N=3,4$，取偶周期磁化率端点原温度的周期热力学极限 $\pi$。沿用[两色分格](visibility.md)的 $g_R,b_R,k_R,f$。本页外端只需 $3/2<\rho<3$ 的二荷纪录
$$
                  b_l\lesssim (R/l)^\rho b_R\qquad(1\le l\le R).
$$
不假设 W。

## 假设与结论

在[内档判据 (6)](visibility.md#在不合格内档的代价)中允许内档好点用任一固定 $0<\rho'<\infty$，与外端指数无关。若满足该判据，则仍有
$$
       \boxed{\qquad
          \pi[z_0^3\bar z_f^3]\asymp\sqrt{k_R}\,g_R^{3/2}.
                  \qquad}                                         \tag{1}
$$
这里 $f$ 是 $cR\le|i|\le CR$ 上非负概率窗，高度不超过 $C/R^3$，允许依格距变化。

普通窗之间的[三荷比较 (1)](../blocktilt/compare.md#结论)在此仍适用。确实该页 (2) 的单点根版只需[两团 (1)](../onset/pin.md#结论)及[普通增长 (1)](../twoplane/regular.md#结论)，都允许当前外端指数。后续 (3)、(4) 的壳传递只用这两个输入、热力学态的四标签三角及有向核反平均值。因此上界由把 $f$ 放到一个远侧盒作反射得到，所需的 $k_{\lfloor cR\rfloor}\lesssim_c k_R$ 由内档判据给出。

## 两个一次系数在盒上平均

沿下界失败的子列取[三色检验](../blocktilt/testcharge.md#先让两个一次系数消失)的 $A,B$ 小盒，中心为 $0,Re_1$，半宽稍后取充分小的固定倍 $R$。$i,j$ 在两盒内各自独立均匀取样。磁窗 $w$ 取为下节所选的有限个窗之和，各窗为离开两盒的概率窗除以 $\sqrt{g_R}$，高度至多 $C/(R^3\sqrt{g_R})$。记
$$
  X=z_i,\qquad Y=\bar z_j,\qquad U=s_w^1+\mathrm i s_w^3,
                         \qquad H=X^2Y^2.
$$
两盒充分小时 $\pi H\asymp b_R^2,\ \pi[HXY]\asymp k_R$，用[空带格差](../../continuity/prediction.md#跨空带的微分)和固定倍数控制。

先说明所用的窗可以取得
$$
                 \pi[HU^2]\lesssim b_R^2,\qquad
                 \pi[HU^4]\gtrsim b_R^2 .                          \tag{2}
$$
取 $r\le\epsilon R$ 为二进数，使 $l^{\rho_1}b_l$ 在不超过 $\epsilon R$ 的二进数中于 $l=r$ 最大，$\rho<\rho_1<3$。则 $r$ 是 $\rho_1$ 纪录，$r\asymp_\epsilon R$，后一性质由 $b_l\lesssim(R/l)^\rho b_R$ 及 $b_{\lfloor\epsilon R\rfloor}\ge b_R$ 即得。$\epsilon$ 是待取的小常数。两盒半宽取得小于 $r/100$。在每一盒中心 $x_0$ 的附近取两座半宽 $r/100$ 的格盒，中心在 $x_0+r e_2,x_0+2r e_2$。$w$ 取这四座格盒上均匀概率之和除以 $\sqrt{g_R}$。其二阶磁矩有界，由普通增长，常数可依赖已选取的 $\epsilon$。所有窗都在第二坐标的同一远侧。

上界可先把 $U^2$ 的两个位置固定，因它们同方向不自配，必须各接一处真点，故仅须估计同平面的 $C(2i-2j-p+q)$，其中 $p,q$ 是这两个窗点。若两者相近可先放开相接的限制，代价中使用 $G(p,q)$。具体在背景 $i-j$ 上作[带背景六点比较 (2)](../../large-charge/labelexchange.md#三角不等式)，得该表至多
$$
             C b_R^2(G(p,q)+g_R).
$$
这里 $G(i,j)\asymp g_R$，两处一访各至多 $C b_R g_R$，由两团上界，普通四腿用配对。积分即得 (2) 首式。

下界中四条 $U$ 全接真点，故只差正的固定倍数即为
$\pi[z_i^2 z_j^2\bar z_w^4]$。仅保留四座不同小盒各一条腿。先对指定位置 $p,q$ 在 $i$ 附近两盒及 $p',q'$ 在 $j$ 附近两盒，用
$$
                F_i=z_i^2\bar z_p\bar z_q,\qquad
                F_j=z_j^2\bar z_{p'}\bar z_{q'} .
$$
每份均值至少 $c b_r g_r$，由两团下界，常数与 $\epsilon$ 无关。各自减均值后，距本组中心 $10r$ 的六面反射范数至多 $C b_r g_r$，由[低阶逐点界](../armmass/commonthird.md#结论)用于八个标签。故[两侧传播 (2)](../../continuity/prediction.md#结论)给
$$
         |\pi[F_i F_j]-\pi F_i\,\pi F_j|\lesssim (r/R)b_r^2g_r^2 .
$$
取 $\epsilon$ 充分小，再定两盒大小，恢复四窗权重就有 (2) 次式。

## 同时标记一枚普通时间

取[两色读数](visibility.md#余图上的两色)的 $Y_i,H(E),\mathbb E_*$，为免与背景 $H$ 混淆，写
$$
              Z_E=\frac{\sum_{i\in E}Y_i}{R^3\sqrt{k_R}},
                   \qquad L_E=\frac{\sum_{i\in E}T_i}{R^3 b_R}.
$$
沿下界失败的子列，$\mathbb E_*(Z_A+Z_B)\to0$，仍由单次切口和窗比较。每个 $Z_E$ 有某阶 $m>2$ 的有界矩，由[分格递推](visibility.md#按标记分格)，其中分离时的 (5) 改用[任意内档 (2)](turn.md#结论)即可。另有 $L_E$ 的二阶矩有界，确实在好坏档都可对相距至少 $d/L$ 的 $h$ 枚普通时间标记切开同一桥。各标记点有两根腿无自配，用[逐点权 (1)](../armmass/commonthird.md#结论)给每处至多 $C_L(R/d)^\rho b_R$，两枚窗腿在同侧，分别用一座镜面把点集和两枚窗腿分开后只需通常四阶磁矩。照同一分格取 $h(3-\rho)>3$ 即得。所有路径式都先以热力学上极限读。于是
$$
    \mathbb E_*(Z_A Z_B+ Z_A L_B+Z_B L_A)\longrightarrow0 .
                                                                    \tag{3}
$$

同一桥切 $i,j$ 两次，第一项只留不同轴的两份标记，第二项只留 $i$ 处一根轴。按[两种时序和同图配对](../replica/vanishing.md#一条普通桥上的非负读数)，有
$$
 \frac{\overline{\pi[HXY U^4]}}{k_R}
       +\frac{\overline{\pi[HXU^3]+\pi[HYU^3]}}{b_R\sqrt{k_R}}
                                     \longrightarrow0 .            \tag{4}
$$
上横线指两位置平均。确实三枚 $U$ 的词恰留 $ij,iw,iw,jw$ 四条桥或交换 $i,j$，即一个 $Y$ 和一个裸 $T$。四枚 $U$ 的词恰留 $ij,iw,iw,jw,jw$，两个 $Y$ 选异轴即得。每次的配法数与缩并均为固定正数。

由 (2)，$\pi[H\exp(tU)]/\pi H$ 是 $(1+\lambda_1 t^2)(1+\lambda_2 t^2)$，两根参数均有上界和严格正底。用[两个极点间的比较 (1)](../harmonic/nativepair.md#两根极点间的比较)，三枚 $U$ 的上界也给一枚 $U$ 的上界。故可在两座小盒中选一对 $i,j$，使 (4) 两项都趋零，且 $\pi[HXU]+\pi[HYU]=o(b_R\sqrt{k_R})$。在[稳定表 (6)](../blocktilt/testcharge.md#两个自由变量和一个整块)中取 $m=2$，只需这里的 (2)、上述一次系数消失及 $\pi H,\pi[HXY]$ 的比较。所得
$$
         \pi[HXY U^4]/\pi[HXY]=\pi[HU^4]/\pi H+o(1)
$$
与 (2)、(4) 矛盾。于是 (1) 成立。直接把三荷的一根普通腿和二荷背景交换，会在一项中丢掉 $g_R/b_R$，故这里使用带一枚裸时间的 (3)。
