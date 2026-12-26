# 目标磁窗在首入前已经受到削弱

**研究推导，待复核。** 取[普通桥停时](stopping.md)的两枚非负权 $f,g$，先在任一有限零场铁磁 XY 图上令 $F_{ff}=1$。设 $F_{fg}=m>0$、$F_{gg}=W$、$s=\mathbb E[Z_f^2\bar Z_g^2]/m^2$。以 $\mathbb P_{fg}=R_{fg}/m$ 表起点 $f$、终点 $g$ 的普通桥概率，$\mathbb P_{ff}=R_{ff}$ 同理。以下用同一规则在两条桥上读停时，规则不能预看终点标签。

## 带任意停时的剩余值

令 $\sigma$ 在当前停留内部或刚到达新位置时判定，包括尚未知道是否在此处结束的时刻。允许 $\sigma=\infty$ 表示从未满足条件。$p$ 是此刻未消耗的点幅度，$M=F_{fg}(p)/m\le1$。对任意 $\mathcal F_\sigma$ 中的事件 $E\subset\{\sigma<\infty\}$ 有
$$
  \boxed{\qquad
   \mathbb E_{fg}[\mathbf1_E M]
      \le \sqrt{s\,\frac W{m^2}\mathbb P_{ff}(E)}
                                  + s .
         \qquad}                                                     \tag{1}
$$
若 $g$ 为一个单位点，末项可删去。对任意停时可先取有限个可用步和每步内的有限网格，再向下逼近真实停时。首次入盒只需在到达瞬间使用以下计算。

事实上置 $X=mF_{yg}(p)/F_{yf}(p)$，$y$ 为动态端点。[后半路 (3)–(5)](stopping.md#剩余响应与后半路)给
$$
     \mathbb E_{ff}[\mathbf1_E X A]
         =m^2\mathbb E_{fg}[\mathbf1_E A],\qquad
     \mathbb E_{ff}\left[\mathbf1_E
                  \frac{M^2 X^2}{W+M X}\right]\le s m^2 .
$$
对 $A=M$ 和第二个式子作 Cauchy。令 $L=\mathbb E_{fg}[\mathbf1_E M]$，即得
$$
                    L^2\le s\left[\frac W{m^2}
                                       \mathbb P_{ff}(E)+L\right].
$$
于是得到 (1)。为保留较小事件的代价，定义
$$
          s_E=\frac2m\,\mathbb E_{fg}
                               [\mathbf1_E F_{fg}(r)]\le s
$$
其中 $r$ 是末幅度。在以上两式可将 $s$ 整个换成 $s_E$，故
$$
        L\le \sqrt{s_E\,\frac W{m^2}\mathbb P_{ff}(E)}+s_E .
$$
单点版直接由去分母的 (5) 得到。

## 触盒的使用方向

给定 $A$ 包含 $g$ 的支撑，在首次进入 $A$ 时停止。$\mathbb P_{fg}$ 下停时几乎处处有限。在 $\mathbb P_{ff}$ 下只需估计 $\mathbb P_{ff}(\gamma\cap A\ne\varnothing)$ 就能对 $M$ 用 (1)。相反，若在 $\mathbb P_{fg}$ 下 $M$ 的均值有正下界，且 $s$ 足够小，则
$$
             \mathbb P_{ff}(\gamma\cap A\ne\varnothing)
                       \gtrsim \frac {m^2}{W s} .
$$
这是条件下的**下界**。实际在下面一批格点尺度，$M$ 的均值趋于零。

## 三维临界格点

取[母尺度](power.md) $R=2^j,j\in\mathcal A$，$f$ 支于 $Q_{3R}\setminus Q_{2R}$，取单位方差非负权，记 $L_f=\sum f$。单点起端也允许。$x\in Q_R$，$1\le l\le R/16$，$A=x+Q_{2l}$。考虑两种 $g$，其一是 $x$ 本身，其二是 $x+Q_l$ 上的均匀概率权。记 $d_R=b_R/u_R$。对任意
$$
         0<\nu<\frac{(2-p)^2}{p-1},
         \qquad \limsup_R \log_R X_R<p<2,
$$
有
$$
 \begin{aligned}
   \limsup_{\rm vol}\mathbb P_{ff}(\gamma\cap A\ne\varnothing)
               &\lesssim L_f^2\left[u_R b_R l^{2-\nu}+C l^3 e^{-c l^a}\right],      \tag{2}\\
   \limsup_{\rm vol}\mathbb E_{fx} M
               &\lesssim d_R l^{1-\nu/2}
                         + C R^C e^{-c l^a}.                         \tag{3}
 \end{aligned}
$$
这里 $a,c>0$ 只依赖模型和固定指数，$\limsup_{\rm vol}$ 表先固定 $R,l$ 再做自由盒穷竭。由合格半径的比较，$m\asymp u_RL_f$，$1\le L_f\lesssim u_R^{-1/2}$，且[两枚任意远腿的三点上界 (7)](power.md#一对近腿和两枚任意远腿)给 $U_{ff;zz}\lesssim L_f^2 u_R b_R$ 于 $z\in x+Q_{4l}$。故后一个盒里访问点数的期望至多 $C L_f^2 u_R b_R l^3$。一旦入 $A$，由[任意区间的穿越时间 (1)](../drift/speed.md#全部区间)直到再次出 $x+Q_{4l}$ 前有至少 $l^{1+\nu}$ 个不同点，除去 (2) 右边的指数尾。因为两端均在远壳，必定再出。对两端权求和给该尾中的 $L_f^2$。故得 (2)，再用 (1) 的单点版，$L_f^2$ 恰好消去，得到 (3)。若不要求 $\nu>0$，直接用连通性至少经过 $l$ 个点，两式均不需指数尾。

若 $l=2^i$ 且 $i\in\mathcal A$，设 $l/R$ 小于统一常数，则对均匀概率窗 $g$ 还有
$$
  \limsup_{\rm vol}\mathbb E_{fg} M
       \lesssim \frac{d_R}{d_l}
                         \left[1+\sqrt{l^{2-\nu}b_l}\right]
                            + C R^C e^{-c l^a}.                     \tag{4}
$$
确实 $W\lesssim u_l$。在中心 $x$ 用[近窗的裂腿界 (4)](../pole/split.md#二荷纪录处的一段)，取 $k=2l$。所需的 $t$ 比值由[母尺度间的相对幂](power.md#在含许多非高斯纪录的区间内支付)给出，$2l$ 的合格性和荷比比较由 $l$ 的固定倍率比较。故
$$
       U_{ff;gg}\lesssim L_f^2 u_R b_R/d_l,\qquad s\lesssim d_R/d_l .
$$
将 (2) 放入 (1)，用 $d_R=b_R/u_R, d_l=b_l/u_l$ 得 (4)。

特别地，(3) 在某固定 $\kappa>0$ 和 $l=\lfloor R^\kappa\rfloor$ 时按严格负幂趋零。此时在 $x$ 的整座幂长邻域尚未消耗任何时间，连到起点窗的剩余响应却已远低于原来。对 (4) 可在两母尺度相隔足够远、$l$ 至多为 $R$ 的充分小正幂时得到相同结论。若想使 $l$ 成为 $R$ 的固定小倍数，(2) 的访问点计数损失仍然过大。
