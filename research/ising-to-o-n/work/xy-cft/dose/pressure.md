# 磁增压、李杨边和实际热均值

**原格研究推导，待复核。** 取[同一份临界聚点的真实升温](whole.md#共同极限)，每向剂量 $t_R\to t$ 非负，$b=b_R(t_R)$，$y=3-e$，$y_h=3-\Delta$。$P_\infty(b,h)$ 是原格自由体压强，$h$ 沿第一轴。以下给出的量均可依赖 $Q$。

## 先取体积和先取格距

对实数 $H$ 有
$$
 \boxed{\begin{aligned}
  \Psi_t(H)
      &=\lim_R R^3[P_\infty(b,H/(R^3v_R))-P_\infty(b,0)]\\
      &=\lim_{m\to\infty} m^{-3}
          \log E e^{H\Phi_t^1(\mathbf1_{[0,m)^3})},\\
   \lim_{H\to0} 2\Psi_t(H)/H^2&=\chi_t/2,\qquad
                 \chi_t=\int_{\mathbb R^3}G_t(x)\,dx .
 \end{aligned}}                                                     \tag{1}
$$
允许无穷值。两份增压在实紧集上一致收敛，第一份允许移动 $t_R$。写 $\Psi_{R,t_R}$ 为第一份极限括号含前因子，$D_{m,R}(H)$ 为在相同齐次温度上只加一只格步边长 $mR$ 的胞场的对数增量。取 $m,k$ 正整数，$\theta=(m/(m+k))^3$。按[带空隙的平铺 (2)–(3)](../../../../particle-vortex-duality/work/thermal/equation.md#留下间隙的平铺)，
$$
       m^{-3}D_{m,R}(H)\le\Psi_{R,t_R}(H)
           \le (m+k)^{-3}
               \left[D_{m,R}(H/\theta)+C(1+m/k)^3\right].
$$
右侧对子胞依次加同向场，当前子胞到旧场的混合压强按相对角曲率计，在 $kR$ 宽的间隙中只用临界柱上盖。令 $m=k=1$，由[临界 Wick](../../os/cluster.md)的一致指数矩及凸性，在实紧集上先给两边归一后共同 Lipschitz 界。每个 $m$ 固定时用[升温磁律](whole.md#共同极限)，有界指标的近似误差由薄带的临界二点积分控制。故可先送格距再取 $k=\lceil m^{3/4}\rceil$，两界之差趋零。第二行至末行用固定 $m$ 的零场二次展开给下界，$\chi_t<\infty$ 时同色 Wick 另给上界，见[从小场读零频](../../../../particle-vortex-duality/work/thermal/equation.md#从小场读出零频)。

由[真实倍率变换](whole.md#缩放和临界处的区分)，
$$
   \Psi_t(H)=t^{3/y}\Psi_1(H t^{-y_h/y}),\qquad
                  \chi_t=t^{-(3-2\Delta)/y}\chi_1 \quad(t>0).
$$
在一切 $t\ge0$，$H\ne0$ 时，
$$
       0<\Psi_t(H)\le\Psi_0(H)=\Psi_0(1)|H|^{3/y_h}.
$$
正性可直接由一只子胞的磁二点非零得到，上盖用 Ginibre。尚未取不同临界聚点间的等号。

## 原格端点

以 $\alpha_b$ 表原格热力学李杨边，在 $b=\beta_c$ 置零。令 $\mathcal A_t$ 为 $\Psi_t$ 在零处的解析半径，零处不实解析时置零。由[可见谱底](mass.md#结论)和 (1)，
$$
 \boxed{\quad R^3v_R\alpha_b\to\mathcal A_t,\qquad
           X_R/\chi(b)\to1/\chi_t,\qquad
                \mathcal A_t=t^{y_h/y}\mathcal A_1\quad(t>0).
       \quad}                                                       \tag{2}
$$
两份比例极限在任一剂量紧段一致，随 $t$ 连续，且同时严格正当且仅当 $\mu_Q(t)>0$。$X_R$ 仍指临界盒和。

这里调用[沿移动温度的端点识别](../../../../particle-vortex-duality/work/mass/radius.md#沿任意移动温度)时，$\mu_Q(t)>0$ 的分支已有共同的 $0<c\le Rm_{\rm ax}(b)\le C$。在该范围，[实压强](../../../../particle-vortex-duality/work/mass/field.md#实压强与零点)及[端点无逃逸](../../../../particle-vortex-duality/work/mass/packing.md#极限的支撑)的输入是这些质量界、临界磁尺度界和实际临界比较，见下段。$\Psi_{R,t_R}(\sqrt x)$ 的导数是 $\int (1+s x)^{-1}\,d\lambda_R(s)$，$\lambda_R$ 的总质量为 $\chi(b)/(4X_R)$，支撑上端为 $(R^3 v_R\alpha_b)^{-2}$。实值唯一性给紧支测度的弱极限。上端趋于极限支撑上端，由端点无逃逸。极限上端严格正，否则 $\Psi_t$ 为正的二次式，与大场上盖矛盾。其倒数平方根由矩的根极限给出解析半径。极限总质量由 (1) 确定。

核对[端点检测条件 (3)](../../../../particle-vortex-duality/work/mass/perpendicular.md#结论)。取 $r=R$、$\zeta=(R^3 v_R)^{-1}$、$h=0$，只需 $\chi(b)/X_R\le C$。半径 $R$ 内直接补边到临界。外部按每点最长坐标 $j$ 分层，正转移从轴距 $R$ 起给 $C v_R^2 e^{-c(j-R)/R}$，层点数至多 $Cj^2$。相加得所需上界。这个核算不需要假设当温磁化率已经收敛。

若 $\mu_Q(t)=0$，由[磁谱底的二次下界](mass.md#结论)，$\chi_t=\infty$。用 $\Psi_{R,t_R}(H)\le H^2\chi(b)/(4 X_R)$，先送格距后送小场，得 $\chi(b)/X_R\to\infty$。若缩放边仍有正下界 $\epsilon$，则上面的测度支在 $[0,\epsilon^{-2}]$，从 $\log(1+s)/s\ge1/(1+s)$ 得
$\chi(b)/X_R\le4(1+\epsilon^{-2})\Psi_{R,t_R}(1)$，矛盾。恰等于零的剂量按定义处理。移动参数结论给连续性和一致性。(2) 的幂由增压伸缩即得。

## 热真空

若要保留纯热增压，在 $u=-t$ 上取[体压强 (3)](period.md#同一份反项在周期与体压强间消失)的完整左边。从 $u=0$ 起的导数是[当温单键 (1)](actual.md#结论)中的有号差，故沿同一原格列，所减热增压及其一阶导数在紧段上一致收敛。该处导数是对 $u$，换成 $t$ 要变号。此项与 (1) 的磁增压分开读取。
