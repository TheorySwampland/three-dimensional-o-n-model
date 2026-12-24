# 真实外桥命中与两枚真根的增量

**研究推导，待复核。** 三维最近邻零场单位球面铁磁，固定有限 $N\ge3$，用[偶周期磁化率端点](../../continuity/endpoint.md#定理)的平移不变态。先送热力学极限。以下用[真实盒内的无迹预测](project.md)给出[内盒比较](../summable/pivot.md)以外的一个充分条件。它不读盒缝副本数，也不要求 $P$ 有任何高度界。尚未得到条件中命中质量的所需下界。

## 结论

取二进 $s\ge r$ 及[两级通量](amplify.md#结论)的 $U=v_r,W=v_s,D=W-U,\mathcal E(r,s), b_r,b_s$。本页的 $b_r$ 是带几何尾的可和费用。令 $\mathbf X_i=\sqrt2\,s_i$，$z_i=s_i^1+\mathrm i s_i^2$，
$$
      V(f,g)=\langle z_f\bar z_g\rangle,\qquad
      S_P(f,g)=V(P,f)V(P,g)-\tfrac12\langle z_P^2\bar z_f\bar z_g\rangle.
$$
固定充分小的 $\delta>0$，取 $B=Q_{\lfloor\delta r\rfloor}$ 为格盒。$P$ 是 $Q_{\delta r/4}$ 内任意格点概率。

在有限偶周期图上记 $M_f=\mathbb E[\mathbf X_f\mid s_B]$。对非负窗 $f,g$，$\mu_{fg}$ 表质量为 $V(f,g)$ 的[普通球面桥](../traceaxis/active.md#普通链的绝对时间)，记
$$
 \begin{aligned}
       k_B(f,g)&=\frac1r\left(\mathbb E M_f^1 M_g^1
                             -\mu_{fg}\{\text{桥访问 }B\}\right)\ge0,\\
       K&=\limsup_{\rm 盒长\to\infty}
               \big[k_B(U,U)+2k_B(U,W)+k_B(W,W)\big] .
 \end{aligned}
$$
非负性用[任意观察集的真实预测 (1)](../../continuity/predict-ward.md#一任意共同的观测集)。$K$ 也就是 $k_B(U+W,U+W)$ 的上极限。所有命中均为格步命中。置
$$
       m=K+\mathcal E(r,s)+b_r+b_s,\qquad
       \mathcal L(x)=x(1+\log_+(1/x)),\quad \mathcal L(0)=0 .
$$
则
$$
   \boxed{\qquad S_P(D,D)\lesssim_\delta\mathcal L(m).\qquad}       \tag{1}
$$
特别若在[重启估计](../summable/reset.md#在每段内挑一枚参考窗)的每个长子段内，前 $\lceil\exp(C\sqrt L)\rceil$ 个下标中能选一处 $r$，对该段末端 $s$ 有 $K\lesssim L^{-4}$，则 (1) 可直接用在旧根上。端点和单腿费用都按该页取成 $O(L^{-4})$，故 (1) 右端为 $O(L^{-4}\log L)$，满足所需的 $O(L^{-3})$。这条推论不需要另选一枚平滑参考根。

## 对有界盒内读数取两个差

沿用[真实投影的路径分解](project.md#在一根轴上展开外桥)，不除以该页的远点单位。对非负 $f,g$ 支在 $B$ 外，定义
$$
  \begin{aligned}
  R_{fg}&=\operatorname{sym}\mathbb E[\mathbf X_f\mathbf X_g^{\mathsf T}\mid s_B]
                                  -K^\circ(f,g)I,\\
  C_{fg}&=\operatorname{sym}(M_f M_g^{\mathsf T})-R_{fg}.
  \end{aligned}
$$
$K^\circ$ 是给定 $s_B$ 后两外腿在外图直接接合的权，按 $\mathbf X$ 的规范。由[实场协方差比较 (1)](../../continuity/real-wick.md#被标记的一条路)对每对点及反向同时应用，
$$
                 C_{fg}\succeq0,\qquad
        \mathbb E\operatorname{tr}C_{fg}=Nr\,k_B(f,g).
$$
第二式因 $\mathbb E K^\circ(f,g)$ 恰为避开 $B$ 的桥质量。半正定只用于 $U,U$、$U,W$、$W,W$ 三组，未用于 $D,D$。

取实对称无迹矩阵 $T$，$\|T\|_{\rm op}\le1$。对模至多一的盒内读数 $F$，两腿都取差得
$$
 \begin{aligned}
    \frac1r\left|\langle F\,\mathbf X_D^{\mathsf T}T\mathbf X_D\rangle\right|
   &\le \frac1r\mathbb E|M_D|^2+
              N\big[k_B(U,U)+2k_B(U,W)+k_B(W,W)\big].
 \end{aligned}                                                       \tag{2}
$$
这里的第一项在热力学上极限为 $O(\mathcal E(r,s))$。确实固定盒 $B$，给定 $s_B$ 的外点预测二阶范数收敛到全格值。可见[空轴预测的有限观察集极限](../steep/capacity.md#下界与上界相合)，也可直接用有限个格点的边缘密度，它们在任意固定支撑上一致有界、等度连续且有正下界，故弱收敛即给密度一致收敛。全格上用[近面通量比较 (6)](weight.md#读出盒缝的局部函数)对 $F$ 取对偶，所有有界中心化实 $F$ 都允许，因为[原证明](../reconnect/flux.md#证明)只用近面反射平方及零均值。反射平方至多 $\|F\|_2^2$，对第一色有 $|\langle F X_D^1\rangle|^2\lesssim r\mathcal E(r,s)\|F\|_2^2$，其它颜色相同。这给所称估计。

于是全格上的任一盒内 $F$ 满足
$$
      \boxed{\quad
         |\langle F\bar z_D^2\rangle|\lesssim r m\|F\|_\infty .
           \quad}                                                   \tag{3}
$$
只须分别对 $\bar z_D^2$ 的实部和虚部用 (2)。本页也可将 $K$ 替成更小的
$r^{-1}\limsup\mathbb E\|\operatorname{tf}(C_{WW}-2C_{UW}+C_{UU})\|_{\rm HS}$，
在 (2) 中改用矩阵内积的 Cauchy 即可。

## 把两枚真根同时平移

令 $P_x=\tau_xP$，取概率 $\nu$ 等于 $Q_{\delta r/4}$ 上的均匀律。对实读数
$$
               Z=r\sum_x\nu(x)\operatorname{Re} z_{P_x}^2
$$
有
$$
       \|Z\|_l\lesssim_\delta l,\qquad
          |\langle\bar z_D^2 Z^l\rangle|\le r\,C_\delta^l l!
                               \qquad(l\ge1).                        \tag{4}
$$
第一式用[两点核的无迹二次插入 (1)](../positive/quadratic.md#两根正轴及两根负轴)，取矩阵 $H=r\sum_x\nu(x)P_x P_x^{\mathsf T}$。所需的迹至多常数乘
$$
             r^2\sum_{x,y}\nu(x)\nu(y)V(P_x,P_y)^2\lesssim_\delta1 .
$$
最后一步先用概率 Jensen 展开两端，再用 $V(i,j)\lesssim(1+|i-j|)^{-1}$ 的平方在 $O(r)$ 盒上行和至多 $C r$。整个计算未使用 $V(P,P)\lesssim r^{-1}$。

第二式先把 $D$ 的两枚负腿替换为 $U+W$，上控展开后各项的模。对 $Z$ 的每个因子保留 $z_{P_x}^2,\bar z_{P_x}^2$ 各一半，两种的系数都非负。在荷平衡的每项中，以[根式交换 (1)](../reconnect/exchange.md#结论)对真空逐对抽走两枚指定负腿及其正伙伴。每次至多付 $O((l+1)^2)$ 乘最大配对项，可再用所有伙伴的和上控。抽出二点 $V(P_x,U+W)$ 各至多常数，因两枚壳的高度和红外点值。两枚伙伴若属于同一份因子，去掉该因子后付 $C r$。若属于两份，所余的两枚磁腿在各自平移平均后合计付 $O(r)$。确实每枚在取回 $r$ 倍以前是高度至多 $C_\delta r^{-3}$ 的非负组合，普通磁四阶范数至多 $C_\delta r^{-1/2}$，由[逐对抽取](../reconnect/exchange.md#结论)或固定阶二点上界得到。对未抽到的整份因子可重新合并为 $Z$ 的幂，因完整平面荷矩非负。用 Hölder 及第一式，伙伴的选择数和上述固定次多项式都可吸收到 $C_\delta^l$。由 $l^l\le e^l l!$ 得到 (4)。所有这些估计均可先在固定窗下取热力学极限，再令 $l$ 变化。

## 在零点取回一次系数

写 $F(t)=r^{-1}\langle e^{\mathrm i t Z}\bar z_D^2\rangle$。固定 $r,s$ 时它是整函数，$F(0)=0$。由 (4)，在某个固定半径 $2c_\delta$ 的复盘上 $|F(t)|\le C_\delta$。在实轴上 (3) 给 $|F(t)|\lesssim m$。故
$$
                        |F'(0)|\lesssim_\delta \mathcal L(m).       \tag{5}
$$
例如对 $0<m<1$，取 $n=\lceil\log_2(2/m)\rceil$，将 $F(c_\delta x)$ 的 Taylor 式截至 $n$ 次，在 $[-1,1]$ 上余项至多 $C_\delta 2^{-n}$。所得多项式 $p$ 在该区间模至多 $C_\delta m$。$z^n p((z+z^{-1})/2)$ 是次数至多 $2n$ 的多项式，在单位圆内模至多同一常数，外部放大至多 $|z|^{2n}$，由最大模原理对逆多项式应用即可。在 $z=\mathrm i$ 处取半径 $1/(4n)$ 的圆用 Cauchy，得 $|p'(0)|\lesssim_\delta nm$。$m=0$ 时沿实轴的值已给零，$m\ge1$ 直接用 (4)。

按总荷平衡，
$$
                 F'(0)=\frac{\mathrm i}2
                         \sum_x\nu(x)\langle z_{P_x}^2\bar z_D^2\rangle .
$$
再用[单腿通量](../reconnect/flux.md#证明)的 $|V(P_x,D)|^2\lesssim\mathcal E(r,s)$，得到 $\sum_x\nu(x)S_{P_x}(D,D)\lesssim_\delta\mathcal L(m)$。最后由[同层平移的势差](amplify.md#一枚真根的平移平均)，
$$
                    S_P(D,D)\le2S_{P_x}(D,D)+C(b_r+b_s)
$$
对每一枚所用平移成立。这里令 $\delta$ 固定足够小，或将该文平移支撑的固定常数放宽一次。平均后即证 (1)。
