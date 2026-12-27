# 双本和报告中只截断一枚未来振幅

**研究推导，待复核。** 结合[磁开关](../cascade/switch.md)和[双本和](twinscan.md)。开关给出与后验振幅二点的逐项比较。随后只作单点截断，不作两点交换。与[实际无序对](twinmark.md)的原图实验不同，本页在两个输入上均使用固定的磁窗倾斜。

## 模型和时钟

取三维最近邻 $N=3,4$，原温度偶周期磁化率端点的热力学极限 $\mu$，$D$ 为单实色自身方差归一的四阶亏损乘 $de$。在[同侧几何](../discovery/front.md)上，取
$$
  0<\eta\le1/100,\qquad \rho=1+\eta,\qquad
       \gamma=1-3\eta,\quad \beta=1-2\eta,\quad n=R^3,\quad
                     b=b_R,\quad Y=n b^2
$$
的二荷纪录。这里 $\beta$ 只表幂次。$q_i=|s_{i,A}|^2-d/N$，$d,e$ 各为一或二。设 $X,Y_{\rm spin}$ 各取一块中不乘 $\sqrt2$ 的实轴，$X_f$ 方差为一，
$$
       A=\cosh(\sqrt{d/N} X_f),\qquad
       B=\cosh(\sqrt{e/N}(Y_{\rm spin})_f),\qquad
       d\nu(P=p,Q=q,s)=\frac{A^pB^{1-q}}{\mu((1+A)(1+B))}\,d\mu(s),
           \quad p,q\in\{0,1\}.
$$
按[开关初值 (1)](../cascade/switch.md#两个相反方向的开关)，$P,Q,q_i$ 联合满足格条件，$\operatorname{Cov}_\nu(P,Q)\lesssim D$，$h_i^T=\operatorname{Cov}_\nu(T,q_i)\asymp b$，$T=P,Q$。在 $I$ 内有 $0\le C_{ij}(0)\lesssim b^2(R/(1+|i-j|))^{2\rho}$。$\nu$ 的自旋边缘关于 $\mu$ 的密度在每一固定阶有一致界。

取两份独立 $\nu$，写 $L^\pm=(L\pm L')/\sqrt2$，只给 $U_j=q_j^+$ 作逐面高斯报告，$V_j=q_j^-$。与[原双本实验](twinscan.md#先验和速率)相同用
$$
       R_{ij}=\widehat{V_iV_j},\qquad a_i^T=\widehat{T^- V_i},\qquad
       K^T_{ij}=\operatorname{Cov}_s(T^-V_i,U_j) .
$$
在第 $k$ 面 $J_s$ 取
$$
   \frac\tau{\lambda_j}
       =Y\left(1+\frac1b\sum_T a_j^T\right)^2+
                   \sum_l t^{-\gamma}\sum_{v:\,v_1\in B_l(k)} R_{jv},
       \qquad j\in J_s,\quad t=l/R .                                \tag{1}
$$
$B_l(k)$ 是对齐二进块，$v$ 限于 $I$。每点只读自己的一个单位时段，$e_i$ 是所在面结束时刻。$R,a$ 都是非负鞅。两份的开关也放入各自的格条件，第二份全部反序，包括开关。与原双本实验相同，每个长 $l$ 的块有系数 $\tau t^\gamma$ 的[顺序时钟界](twinscan.md#不同时刻的一份交叉费用)，且
$$
       \mathbb E\int\sum_j\lambda_j a_j^P a_j^Q\,ds
                                      \lesssim D+\tau^2 .            \tag{2}
$$
确实原证明 (3) 至 (5) 没有用逐列分母的最后一项，$h_i^P,h_i^Q$ 在那里也不需要相等。

## 上下界

下文每个 $T=P,Q$ 各有一份能量
$$
      L_i^T=\mathbb E\int_0^{e_i}\sum_{j\in J_s}
                               \lambda_j |K^T_{ij}|^2 ds .
$$
若 $D/\tau\to0,\ \tau\to0$，则
$$
         \sum_{i,T} L_i^T\gtrsim Y.                                  \tag{3}
$$
事实上 $a_i^T$ 到 $e_i$ 的鞅增量二阶矩就是 $L_i^T$。若总和比 $Y$ 任意小，按 Doob，在均匀活跃点及其自身时段两份 $a_j$ 都至少 $cb$ 的概率接近一。又 $\mathbb E[(\tau/(Y\lambda_j))^{1/2}]\lesssim1$，由鞅性和[初值薄层行和](../discovery/slab.md#预定方向的费用)。故 (2) 左边至少 $c'\tau$，矛盾。

对任意一对在读数时刻都有
$$
                          |K^T_{ij}|\le C R_{ij}.                    \tag{4}
$$
再取 $t=l/R$，$l$ 为二进数，写 $j\in D_{i,t}$ 表 $l\le i_1-j_1<2l$，$l=1$ 时还包括同面。则
$$
  \boxed{\quad
   \mathbb E\int\sum_{j\in J_s\cap D_{i,t}}\lambda_j
        \big(|K^T_{ij}|-C_\eta b t^{-1-4\eta}a_j^T\big)_+^2\,ds
                     \lesssim_\eta\tau b^2 t^{10}.
   \quad}                                                           \tag{5}
$$

## 无序对和单点截断

固定历史后，补抽一份独立的双本后验，以星号区分，$\Delta L=L-L^*$。写 $\mathcal U$ 为所有序坐标和星号样本对应的无序对，这里包括 $P,Q,P',Q'$ 及两份的振幅。对任意三份线性量有
$$
     \operatorname{cum}_s(L,M,H)=\tfrac12\mathbb E_s[
                  \Delta L\Delta M(H+H^*-2\widehat H)] .
$$
因 $V_i,T^-$ 在给定报告后均值为零，$K$ 正是三阶累积量。$T^-+T^{-*}$ 在 $\mathcal U$ 下已知。$V_i$ 是序坐标的递增线性量，$U_j$ 的第二份系数翻号即为 $V_j$。按[无序对的格条件](../discovery/gap.md#一张非负密度)有
$$
 \left|\mathbb E_s[\Delta V_i\Delta U_j\mid\mathcal U]\right|
          \le \mathbb E_s[\Delta V_i\Delta V_j\mid\mathcal U] .
$$
用 $L=V_i,M=U_j,H=T^-$ 及 $T$ 有界，得 (4)。对 $i$ 的 $V_i$ 换成 $T^-$，同样有以 $2a_j^T$ 为积分的非负上界。

为证 (5)，对 $t$ 的时间范围按[分段](stripprice.md#设置与判据)切为有界多个对齐块的子段。末面到 $i$ 的距离至少是 $l$ 的固定倍数，同面仅在 $l=1$ 允许。将 $q_i$ 换成[单点消矩平均](../cascade/response.md#两个不同半径的平滑误差) $A_i$，半径 $c l t^\eta$，半径有界时可取点质量。对任意固定阶 $p$ 可取次数充分大，使
$$
   \|\mathbb E_\mu[q_i-A_i\mid\text{末面及以前真自旋}]\|_p
           \lesssim b t^{20},\qquad
                  \|A_i\|_{p,\nu}\lesssim b t^{-1-3\eta} .
$$
第二式用 $\rho(1+\eta)\le1+3\eta$ 及[二荷盒矩](../../large-charge/tensorhardy.md#结论)。在本段 $T^-$ 只取决于过去的开关，所有报告的似然也在过去。故对 $T^-(V_i-A_i^-)$ 先换成两份实际过去与开关给出的预测，再用本段时钟，其后验均值的增量二阶矩至多 $C\tau b^2 t^{40}$。这就支付更换误差。

最后用 $L=T^-,M=U_j,H=A_i^-$。$H+H^*$ 是线性和，给定 $\mathcal U$ 已知，且 $\widehat H=0$。令 $M_*=b t^{-1-4\eta}$，截去 $|H+H^*|>M_*$ 的部分，用上一段的第二个无序对上界。为严谨处理尾部，用[单点截断 (9)](../cascade/response.md#截断一枚未来点)中的光滑截断。具体将 $x=H/M_*,y=H^*/M_*$ 代入
$$
    x+y-\phi(x+y)=\big[1-\psi(x)+\psi(x)(1-\psi(y))\big]
                                      [x+y-\phi(x+y)],
$$
其中 $\phi(u)=u$ 于 $[-1,1]$，$\psi=1$ 于 $[-1/4,1/4]$，$\psi$ 支在 $[-1/2,1/2]$，两者光滑紧支。对 $\phi$ 作 Fourier 积分后，每个可分项至少一边有尾指示。故该边任一固定阶范数可取得任意给定的 $O(t^A)$，由更高阶的平均矩即可。乘 $\Delta T^-\Delta U_j$ 展开时，将 $U_j,U_j^*$ 各自减掉同一后验均值，得到一份固定读数与 $U_j$ 的后验协方差，乘上另一份固定读数的后验均值。此处始终保留整个 $U_j$。按[时钟的高阶估计 (3)](../discovery/tilt/leg.md#一段时钟的高阶估计)、Doob 及积分三角，尾部的平方积分开根至多 $C_A\sqrt\tau M_* t^A$。该时钟的证明只需在任意子段开始处条件化的平方积分界，双本也成立。取 $A$ 足够大，得到 (5)。
