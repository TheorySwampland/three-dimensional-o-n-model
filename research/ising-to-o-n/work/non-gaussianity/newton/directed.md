# 固定一枚远腿，沿有向四点核把二荷向外传递

**研究推导，待复核。** 三维最近邻零场铁磁单位球面模型，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。用 [XY 的区间传递](../ratio/arm.md#两种端点)的思路，保留整段共用的有限远窗。这里的长步付距离比的平方。短步只用终端尺度的一个普通磁窗有小亏损，且不要求对三枚格点的 Wick 误差作逐点估计。

## 同一张表上的传递

记 $z=s^1+\mathrm i s^2$，
$$
      G(i,j)=\langle z_i\bar z_j\rangle,\quad g_R=G(0,R e_1),
      \quad X_R=\sum_{i\in Q_R}G(0,i),\quad a_R=X_R/R^3,\quad
                   b_R^2=\langle z_0^2\bar z_{R e_1}^{\,2}\rangle .
$$
$Q_R$ 是最大范数盒。固定常数 $C_0$。半径 $R$ 的普通磁条件是 $a_R\le C_0 g_R$。以下全是二进半径。固定满足普通磁条件的充分大终点 $s$。取小常数 $\eta>0$，置
$$
       D_R=2R e_1+Q_{\lfloor\eta R\rfloor},\qquad
       W=\text{在 }10s e_2+Q_{\lfloor\eta s\rfloor}
                         \text{ 上的均匀概率}.
$$
对点集 $E\subset D_R$，记 $f_{R,E}=|D_R|^{-1}\mathbf1_E$。用
$$
       A(i,j)=\frac{\langle z_0 z_i\bar z_W\bar z_j\rangle}{G(0,W)},
       \qquad
       P_R(E)=\frac{A(0,f_{R,E})}{g_R}
$$
及对窗的线性延拓。特别 $A(0,j)$ 中有两枚原点同号腿。$A$ 逐项非负，一般不对称。

可取 $\eta>0$、整数 $m_0\ge1$ 和 $c>0$ 只依赖模型及 $C_0$，具有如下性质。取
$$
          r<R\le s,\qquad m=\log_2(R/r)\ge m_0,
$$
两半径均满足普通磁条件。给任意 $E'\subset D_R$，$|E'|\ge |D_R|/2$。则

* **长步**始终有
  $$
             \boxed{\quad P_R(E')\ge c\,2^{-2m} P_r(D_r).\quad}    \tag{1}
  $$
* **短步**固定任意 $M\ge m_0$，取 $m\le M$。存在只依赖模型、$C_0,M$ 的 $\epsilon_M>0$。若下文 (5) 中的 $R$ 级磁窗有 $d_R\le\epsilon_M$，则有某个 $E\subset D_r$ 且 $|E|\ge|D_r|/2$，使
  $$
             \boxed{\quad P_R(E')\ge c\,P_r(E).\quad}             \tag{2}
  $$
  常数 $c$ 与 $M$ 无关。可对每一步从后向前选 $E$。

最后一步有
$$
                  P_s(E')\le P_s(D_s)\lesssim b_s/g_s .             \tag{3}
$$
这里及以下用到的普通磁条件可在各半径采用不同的预定常数，统一取最大值即可。

### 用有向反平均值约分

由[四标签三角式](../../large-charge/labelexchange.md#三角不等式)，
$$
     A(i,j)\le 2G(i,j)+2G(0,j)G(i,W)/G(0,W).
$$
对任意满足普通磁条件的 $R$，$g_{R/2}\lesssim a_R$，轴向对数凸性给 $g_{C R}\asymp_C g_R$，$C\ge1$ 固定。因此由 $g_{|i|_1}\le G(0,i)\le g_{|i|_\infty}$，在 $Q_{4s}$ 有 $G(i,W)\asymp g_s$。对 $i\in D_r$，
$$
                \sum_{j\in D_r} A(i,j)\lesssim X_r .
$$
只用[盒和的固定倍率比较](../../large-charge/tensorhardy.md#轴值和与盒内和)。

记 $f=f_{R,E'}$。若对某个 $E\subset D_r$ 有 $A(i,f)\ge l g_R>0$ 于 $E$，在[有向反平均值 (1)](../schur/report.md#结论)中使用平衡背景 $z_0\bar z_W$、两端 $0,f$ 及中间速率 $\mathbf1_E(i)/A(i,f)$，得
$$
 \begin{aligned}
     A(0,f)
       &\gtrsim
        \frac{(\sum_{i\in E} A(0,i))^2}
             {\sum_{i,j\in E} A(0,i) A(i,j)/A(i,f)}\\
       &\gtrsim l g_R\, A(0,f_{r,E})/a_r,\qquad
                  P_R(E')\gtrsim l\,P_r(E).                       \tag{4}
 \end{aligned}
$$
分子为零时直接用非负性。此处需要反平均值的**有向**版本，使分母里的反向核消失。先在足够大偶周期图上使用，再取极限。所有窗在固定尺度只有有限项。

### 长步的两条轴

对所有 $i\in D_r,\ j\in D_R$，有
$$
       G(i,j)-G(0,j)\gtrsim (r/R)g_R,\qquad
       |G(i,W)-G(0,W)|\le C(\eta+2^{-m_0})(r/s)g_s .
$$
说明常数选择。沿第一轴，在 $[3R/2,5R/2]$ 的轴向下降量每步至少 $c_1 g_R/R$。如[轴向锥差分 (3)](../../large-charge/conedrop.md#纪录处的轴差分)，由[单点预测的轴比较](../../continuity/prediction.md#逐点的尺度比较)在充分大的固定倍处至少下降一半，再用凸性。第一、二阶格差在这些点的 $R/4$ 邻域内至多 $C g_R/R,C g_R/R^2$，由[跨空带的微分](../../continuity/prediction.md#跨空带的微分)及普通磁条件。故从 $j$ 向原点移 $i_1$ 步时仍有至少一半的单步下界，余下两坐标只损失 $O(\eta r g_R/R)$。在第二轴的 $10s$ 附近同样有格差上界。第一坐标在第二轴的中心差为零，由二阶格差，横移至多 $C(\eta s+r)$ 时第一格差至多 $C(\eta+r/s+1/s)g_s/s$。其余两坐标各移动至多 $\eta r$ 步，即得第二式。所有格差常数在 $\eta$ 足够小、$m_0$ 足够大时可预先统一。

将 $\eta$ 取小、$m_0$ 取大，由 $s\ge R$ 和 $G(0,W)\asymp g_s$，
$$
        G(i,j)-\frac{G(i,W)G(0,j)}{G(0,W)}
                          \ge c_2(r/R) g_R .
$$
两个被减量均为 $O(g_R)$。四标签三角式对两份配对开根作差，故
$$
          A(i,j)\ge
         \left(\sqrt{G(i,j)}-
               \sqrt{G(i,W)G(0,j)/G(0,W)}\right)^2
                           \gtrsim (r/R)^2 g_R .
$$
非负窗版可先对 $W$ 上的格点使用，再以二范数反三角作平均。对 $j$ 在 $E'$ 上平均，在 (4) 取 $E=D_r$ 即证 (1)。这里没有使用 XY 的一次行列式差界。

### 短步只需一枚真点

固定非负光滑函数 $\phi$，支在 $(-4,4)^3$，在 $[-3,3]^3$ 上为一。定义
$$
    U_R(i)=R^{-3}\phi(i/R),\qquad
    f_*=\frac{U_R}{\sqrt{G(U_R,U_R)}},\qquad
    d_R=1-\frac13\langle(\sqrt2\,s^1_{f_*})^4\rangle .              \tag{5}
$$
由普通磁条件 $G(U_R,U_R)\asymp g_R$，且 $G(W,f_*)\lesssim g_s/\sqrt{g_R}$。对任意 $J\subset D_r$ 且 $|J|\ge |D_r|/2$，令 $a=f_{r,J}$，仍记 $f=f_{R,E'}$。置
$$
  \Delta(b,d)=G(b,W)G(d,f)+G(b,f)G(d,W)
                    -\langle z_b z_d\bar z_W\bar z_f\rangle .
$$
$\Delta$ 在实列上对称半正定。可用[两端窗同号亏损 (1)](../../../../phase-diagram/work/doubling/twin.md#结论)，或直接用[空轴的实二次型 (2)](../schur/gram.md#何处确实半正定)固定 $W,f$，取两倍并按标签配对。因只有两种正负配对，真点处也有
$$
              0\le\Delta(0,0)\le 2G(0,W)G(0,f)\lesssim g_s g_R .
$$

另一方面 $a,f\le C_M\sqrt{g_R}\, f_*$。按[一根弱腿的逐配对误差 (3)](../unmarked/extra/weak.md#结论)，以 $W$ 为唯一弱腿，另三枚腿为 $a,a,f$，对两份配对分别有
$$
         0\le \Delta(a,a)
           \le C_M g_R^{3/2} G(W,f_*) d_R^{1/16}
           \le C'_M g_s g_R d_R^{1/16}.
$$
这一步使用的是每个确定非负子窗上的界，与子集个数无关。没有把弱端的实际响应替换成磁窗标准差。由半正定 Cauchy，
$$
           |\Delta(0,a)|\le C_M'' g_s g_R d_R^{1/32}.
$$
选择 $\epsilon_M$ 足够小，得到
$$
           A(a,f)\ge G(a,f)- C_M''' g_R d_R^{1/32}
                              \ge c_3 g_R .
$$
末步仅用两窗质量至少一半和 $g_{C R}\gtrsim g_R$，故 $c_3$ 与 $M$ 无关。若 $A(i,f)<c_3g_R/2$ 的位置达到 $D_r$ 的一半，用它们作 $J$ 即矛盾。取其补集为 $E$ 并用 (4)，得 (2)。这绕开了先在原点作空间平滑后再要求逐点误差小的问题。

### 末端反射

取格点镜面 $x_1+x_2=s$。原点镜像是 $(s,s,0)$，原点一侧 $z_0^2$ 的反射范数至多为 $b_s$。$D_s$ 及 $W$ 都在另一开侧，离镜面至少 $cs$，故 $z_W z_{f_{s,D_s}}$ 的反射平方至多为 $C g_s^2$，由四标签三角上界及普通磁比较。于是 $A(0,f_{s,D_s})\lesssim b_s$，即 (3)。

## 任意内端厚壳的起步

给 $3/2<\rho<3$，允许 $r$ 是二荷纪录，即 $b_h\le C_1(r/h)^\rho b_r$ 对 $1\le h\le r$ 成立。在 (2) 的**第一步**可将 $D_r$ 换成[普通增长 (2)](../twoplane/regular.md#结论)的厚壳 $S_r$，$E$ 则要求 $|E|\ge(1-\epsilon_0)|S_r|$，其中 $\epsilon_0>0$ 可任意预定。将 $m_0$ 加大固定量，使 $S_r\subset Q_R$ 且 $s$ 大于壳外径的至少 $64$ 倍。$f_{r,E}$ 用 $|S_r|$ 作分母。确实 (4) 的行和不变，短步证明只需把 $|J|/|S_r|$ 下界换成 $\epsilon_0$。常数允许依赖 $\epsilon_0$ 和厚壳参数。

对充分大的这类 $r$，有
$$
                  \boxed{\qquad P_r(E)\gtrsim b_r/g_r .\qquad}     \tag{6}
$$
这里 $\epsilon_0$ 取充分小的固定值。具体地，以 $U$ 表 $S_r$ 上均匀概率，由厚壳下界和[弱腿下界 (6)](../reconnect/product.md#任意两尺度的二荷下界)，
$$
    \langle z_0^2\bar z_U\bar z_W\rangle
       \ge\frac{G(0,W)}{2G(0,U)}\langle z_0^2\bar z_U^2\rangle
                           \gtrsim g_s b_r .
$$
由[远端在大壳平均 (1)](../twoplane/average.md#结论)在半径 $10s$ 使用 $W$，对全部 $i\in S_r$ 有 $A(0,i)\lesssim b_r$。这里用 $g_{\lfloor10s/4\rfloor}\lesssim g_s$ 和 $B(|i|)\lesssim b_r$，$B$ 为该页的 $\rho$ 包络。故删去 $\epsilon_0$ 比例以后仍有 (6)。第一步可取固定倍率 $2^{m_0}$，所需普通磁条件由内端[固定倍率比较](../twoplane/envelope.md#二荷纪录处的普通轴值)及盒和比较成立。若这一比较的常数随首步倍率增加，只在首步内单独使用，并不改变以后长步的 $m_0$。
