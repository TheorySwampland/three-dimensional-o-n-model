# 实场幂界与磁根的细尺度质量

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md#定理)先取同温周期热力学极限 $\pi$。[平移不变态分类](../../continuity/sphere.md)给此温度的撤场磁化为零。以下不要求 W。

## 结论

用[磁根及化学势](../onset/chemical.md#结论)的窗条件和归一化。记 $G(x)=\pi[z_0\bar z_x]$，$z=s^1+\mathrm i s^2$，$X_R=\sum_{Q_R}G$，$\bar g_R=X_R/R^3$。实窗 $M_R=\sum f_i s_i^1$ 的方差为一，$0\le f_i\le C/\sqrt{R^3X_R}$，支在边长至多 $CR$ 的盒内。写
$$
    \pi e^{tM_R}=\prod_j(1+p_j t^2/2),\qquad
    \nu_R=\sum_j p_j\delta_{p_j},\qquad
    \sum_j p_j=1,\qquad
    \Delta_R=\int v\,\nu_R(dv)=1-\pi M_R^4/3.
$$
取任意 $d>135/7$。对一切 $R\ge1,\ u>0$，
$$
 \boxed{\quad
 \int\frac{\nu_R(dv)}{1+v/u}
        \lesssim_d
       \left(\frac{u}{\bar g_R X_R^{2/(d-1)}}\right)^{(d-1)/(2d)},
 \qquad
       \Delta_R\gtrsim_d \bar g_R X_R^{2/(d-1)} .
 \quad}                                                             \tag{1}
$$
特别在 $u=\bar g_R$ 处，左侧至多 $C_d X_R^{-1/d}$。这里的积分也正是[单窗实场响应](../frame/escape.md#结论) $m_w(t)/t$ 在 $t=u^{-1/2}$ 的值，取 $w=f/\sqrt2$。

在 $X_l/X_R\le C(l/R)^\gamma$ 对 $1\le l\le R$ 成立的半径上，$\gamma>0$ 固定，则对每个 $\epsilon>0$，
$$
  \boxed{\quad
      \Delta_R/\bar g_R\gtrsim_\epsilon R^{14/71-\epsilon}.
  \quad}                                                            \tag{2}
$$
对 $0<\epsilon<14/71$ 还有 $\sigma>0$ 使
$$
         \int\frac{\nu_R(dv)}{1+v/u}
                 \lesssim_\epsilon R^{-\sigma}
        \qquad (0<u\le \bar g_R R^{14/71-\epsilon}).
                                                                    \tag{3}
$$
[宽二荷纪录](../twoplane/regular.md#结论)可取 $\gamma=3-\rho$ 且 $\bar g_R\asymp g_R=G(R e_1)$。若 $r\le R^{(14/71-\epsilon)/\rho}$ 也为同参数宽纪录，则对任意固定 $H$，$\nu_R[0,H g_R/g_r]\lesssim_{\epsilon,H} R^{-\sigma}$。这是[两尺度根表](../frame/escape.md#结论)在较小内半径范围的补充，不用两端荷比的下降。

## 棋盘与两种压强上界

以 $P(h)$ 记均匀实场每点增压。[撤场磁化的幂界 (2)](../../../../phase-diagram/work/anisotropy/combine.md)给 $P(h)\lesssim_d h^{1+1/d}$，$h\ge1$ 时直接用自旋模。由 $\log(1+x)\ge x/(1+x)$ 及[盒内棋盘 (4)](../../../../phase-diagram/work/neutrality/divide.md#盒内变更强度)，
$$
 \begin{aligned}
    \int\frac{\nu_R(dv)}{1+v/u}
       &\le u\log\pi e^{\sqrt{2/u}\,M_R}
        \le C u R^3 P\left(\frac{C}{\sqrt{u R^3 X_R}}\right)\\
       &\lesssim_d (uR^3)^{(d-1)/(2d)} X_R^{-(d+1)/(2d)} .
 \end{aligned}
$$
第一行把窗放大到整盒常数场用零场坐标矩非负。取 $u=\Delta_R$，左侧由 Jensen 至少 $1/2$，得 (1)。

在有 $\gamma$ 的半径上，[化学势分割 (4)](../onset/chemical.md#增压费用与任意阶截断)与[零磁化时的刚度](../../uniform-phase-diagram/ordering/stiffness.md#结论)还给同一积分的上界
$$
                  C\left[(l/R)^\gamma+ uR^3/l^2\right]
                              \qquad(1\le l\le R).
$$
固定足够小的 $l/R$ 得 $\Delta_R\gtrsim R^{-1}$，实际有 $R\Delta_R\to\infty$。于是
$$
    \frac{\Delta_R}{\bar g_R}\gtrsim_d
       \max\left(\frac{R^2}{X_R},X_R^{2/(d-1)}\right)
                         \ge R^{4/(d+1)} .
$$
让 $d$ 充分接近 $135/7$ 得 (2)。再取 $4/(d+1)>14/71-\epsilon/2$。在 (3) 所列范围，有 $uR\le R^{-\epsilon/2}$ 或 $u/(\bar g_R X_R^{2/(d-1)})\le R^{-\epsilon/2}$。前者取 $l=\lceil R^{1-\epsilon/8}\rceil$，后者用 (1)，即得 (3)。两尺度推论注意到内纪录给 $g_r\gtrsim r^{-\rho}$，且 $\nu_R[0,H u]\le (1+H)\int(1+v/u)^{-1}\nu_R(dv)$。

## 看不见的四次项

在同一有 $\gamma$ 的半径列上若 $\Delta_R\to0$，取子列使非增重排的 $p_{R,j}/\sqrt{\Delta_R}\to a_j$。设
$$
       E_d=\limsup_R \frac{\Delta_R}{\bar g_R X_R^{2/(d-1)}} .
$$
若 $E_d<\infty$，则
$$
                       1-\sum_j a_j^2\gtrsim_d 1/E_d .              \tag{4}
$$
取 $u=c_d\bar g_R X_R^{2/(d-1)}$，由 (1) 取 $c_d>0$ 足够小使 $\nu_R[0,u]\le1/2$。任意固定前 $m$ 个 $p_j$ 一共至多 $\sqrt{m\Delta_R}$。故
$$
          \sum_{j>m} p_j^2\ge u(1/2-\sqrt{m\Delta_R}).
$$
先除以 $\Delta_R$ 取极限，再送 $m\to\infty$ 就是 (4)。这一步实际不用 $\gamma$，也不假设化学势在同一列达到[相应的上界](../onset/chemical.md#极点剖面中的四次指数)。这些估计仍允许 $\Delta_R\to0$。
