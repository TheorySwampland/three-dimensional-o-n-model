# 一荷对整个外部自旋的定量预测

采用[任意外角](exterior.md)的三维最近邻零场 XY，自由立方盒热力学极限 $\pi$，原点齐向磁化 $W_L$。$\mathscr E_L$ 为 $Q_L^c$ 的全体自旋生成的事件域。以下假设 $\beta_\chi<\beta_m$，在候选开温带同一满测温度集上陈述，证明待复核。

## 结论

每个固定总荷一的格点整数表 $P$ 及每个 $\epsilon>0$ 都有
$$
 \boxed{\quad
   \mathbb E_\pi\left|
       \mathbb E_\pi[z^P-a_P z_o\mid\mathscr E_L]\right|
             \le C_{\beta,P,\epsilon}\,
                 W_{\lfloor L/32\rfloor} L^{-3/32+\epsilon}.
   \quad}                                                           \tag{1}
$$
这里 $a_P$ 是普通一荷系数。对固定有限窗 $K$，存在 $\sigma>0$，使每个支在 $K$、按整体旋转变为一荷的有界 Borel 读数 $f$ 都有
$$
 \boxed{\quad
   \mathbb E_\pi\left|
      \mathbb E_\pi\left[f-\left(\int f b_K\right)z_o
                         \mid\mathscr E_L\right]\right|
          \le C_{\beta,K}\|f\|_\infty W_{\lfloor L/32\rfloor} L^{-\sigma}.
   \quad}                                                           \tag{2}
$$
$b_K$ 是[局部复密度](exterior.md#结论)。事实上 (2) 可在外部平均以前对 $\|f\|_\infty\le1$ 取上确界。也可以同时保留密度的每个固定阶导数。以上两式没有把较小同心盒的齐向磁化换成实际预测的一阶范数。使用较小盒是为了在盒内平移放置局部读数。

## 在内切面作有符号展开

在零场自由态中，先选一张外立方盒 $D$，令 $\eta$ 为外自旋，$\gamma^\eta$ 为域内条件核，$\gamma^+$ 为外角全零时的域内核。再于 $D$ 内取立方盒 $B$，读数、原点及辅助点 $z$ 在 $B$ 内。$c_B$ 表示 $B$ 的自由读数，$F$ 是由 $B$ 指向余区 $A=D\setminus B$ 的全部跨边。记
$$
        V_F=\exp(-\beta\sum_{e\in F} C_e),\qquad
        \rho_F=\frac{\pi(V_F)}{\gamma^+(V_F)},\qquad
        d=P-o,\qquad r(P)=\frac{c_B(P-z)}{c_B(o-z)} .
$$
有
$$
 \begin{aligned}
 &\mathbb E_\pi|\gamma^\eta(z^P)-r(P)\gamma^\eta(z_o)|\\
 &\qquad\le
   \frac{\rho_F}{c_B(o-z)}
   \sqrt{\,2[\gamma^+(C_d X_z)-c_B(d)\gamma^+(X_z)]\,
                                \gamma^+(z^{P+o-z})\,}.              \tag{3}
 \end{aligned}
$$
$X_z$ 表示 $\cos\theta_z$。

确实把 $F$ 展为两方向箭头，计数为 $n$，阶乘权为 $w_n$，留在 $B,A$ 的插入分别为 $\alpha_n,\omega_n$。则
$$
 \gamma^\eta(z^P)=\gamma^\eta(V_F)
               \sum_n w_n c_B(P+\alpha_n)\gamma_A^\eta(z^{\omega_n}).
$$
这里 $\gamma_A^\eta$ 不含穿过 $F$ 的作用。对差取绝对值，由[任意角度比较](../../continuity/order.md#正边界的极端性与四单位电荷)以 $\gamma_A^+(z^{\omega_n})$ 控制余图读数的模。只有 $\gamma^\eta(V_F)$ 还需外部平均，结果正是 $\pi(V_F)$。对剩余非负权 $w_n\gamma_A^+(z^{\omega_n})$ 应用 Cauchy–Schwarz，使用[整数荷行列式](../rank.md#两对任意一荷)
$$
 \begin{aligned}
 &|c_B(P+\alpha_n)c_B(o-z)
                   -c_B(o+\alpha_n)c_B(P-z)|^2\\
 &\qquad\le
     2\operatorname{Cov}_B(C_d,C_{z+\alpha_n})\,c_B(P+o+\alpha_n-z).
 \end{aligned}
$$
恢复跨边指数即得 (3)。例如余弦协方差中的 $C_{z+\alpha_n}$ 在 $B$ 的积分里可以换成 $z^{z+\alpha_n}$，因为其余插入对共同反射为偶。这一步对 $\eta$ 不需要任何半面条件。

还有相同辅助点的不带外角版本，
$$
 |a_P-r(P)|
  \le\frac{1}{c_B(o-z)}
       \sqrt{2[b_d(z)+c(d)-c_B(d)]\,a_{P+o-z}}.                      \tag{4}
$$
此处 $c$ 为 $\pi$ 的荷矩，
$b_d(z)=\tfrac12(a_{z+d}+a_{z-d})-c(d)$。在全格的自由大盒中取真实外腿 $-y$ 于 $B$ 外，比较
$c(P-y)-r(P)c(o-y)$。整块 $B$ 外的有源读数现在是正系数，取绝对值后无须比较两种配分。完全相同的求和将 (3) 右端的 $\rho_F$ 换成一，$X_z$ 换成 $C_{z-y}$，末一读数换成 $c(P+o-z-y)$，两个读数同在未变动全图上计算。先送大盒，再除以 $G(y)$ 送 $y$ 远去，得 (4)。

## 选盒与只用最近邻的预算

以下先取足够大二进数 $n$，设
$$
                 m=\lfloor n^{3/8}\rfloor,\qquad
                 R=\lceil m^{1/3}\rceil,\qquad B=Q_m .
$$
准许 $D$ 是 $Q_n$ 的任一平移，满足其中心离原点至多 $n/4$。设 $W=W_{\lfloor n/4\rfloor}$。有
$$
                      0\le \log\rho_F\le C m^2 W^2\le C_\beta.       \tag{5}
$$
事实上在全格和齐向 $D$ 中同步把 $F$ 的强度从零升至原强度，积分两者的一键均值差。齐向较大，把全格换成自由 $D$ 后差值由[任意削弱的盒外增量](cap.md#任意削弱的盒外增量)的相同证明控制在 $2W^2$。具体地，外角场带来的点积增长不超过两端磁化之积的两倍，受削弱后端点磁化仍不超过 $W$。$|F|\le C m^2$，用[正边界磁化](cap.md#结论)即得 (5)。

取固定连通近邻边集 $J$，其顶点集包含 $o$ 和 $K$，若有必要加上一条边。对其中任一条边 $e$，每个足够大的 $n$ 可同时选定 $D$ 和 $R\le |z|_\infty\le2R$，使
$$
  \frac{\operatorname{Cov}_{\gamma^+}(C_e,X_z)}{\gamma^+(X_z)}
              + b_e(z)\le C_{\beta,J} R^{-3}\log^3(2n)
                        \qquad(e\in J).                              \tag{6}
$$
还同时有
$$
  0\le\gamma^+(C_e)-c_B(e)\le C_{\beta,J}m^{-1}\log^2(2m).            \tag{7}
$$

证明 (6)。在任意候选紧温带上，对未平移的 $Q_n$ 齐向盒取内点 $v\in Q_{n/2}$。沿温度对 $\log m_v^+$ 微分，所有协方差项非负。由于 $m_v^+\gtrsim n^{-3/2}$，得到
$$
 \int_a^b\sum_{f\text{ 为内边}}
       \frac{\operatorname{Cov}_{+}(C_f,X_v)}{m_v^+}\,d\beta
          \le C\log(2n).
$$
下界来自在全格只钉住一个外邻点，再钉全部外邻点，使用[候选温带的二点下界](reach.md#两个预备估计)。对 $v$ 求和后，在二进 $n$ 上用 Markov 及可和性，几乎处处总和为 $O_\beta(n^3\log^3(2n))$。在 $Q_{n/4}$ 平均观察点 $u$，对所述壳平均 $z$，取 $f=u+e,\ v=u+z$。每个固定方向和起点偏移的对应是单射，故每项平均至多 $C_\beta R^{-3}\log^3(2n)$。零场 $b_e(z)$ 用[通量预算](../profile.md#单位源和温度预算)有同样的平均上界。对有限个 $e$ 相加，取一组不超过平均值的 $u,z$，再平移 $-u$ 即得 (6)。(7) 中由全格到齐向盒的增量至多 $2W^2$，自由小盒亏损用[表面压强 (2)](current-window.md#盒内点积误差)，均在所需范围内。

## 从最近邻到单词

置 $k=1+\|P\|_1$，固定 $0<\theta<1$。下文 $C$ 可以依赖 $\beta,J,\theta$。由 (6)、(7)，有
$$
 \begin{aligned}
  b_d(z)+c(d)-c_B(d)&\le
         C(2k)^{Ck}[m^{-1}\log^3(2n)]^{1-\theta},\\
 \frac{\gamma^+(C_d X_z)}{\gamma^+(X_z)}-c_B(d)
       &\le C(2k)^{Ck}[m^{-1}\log^3(2n)]^{1-\theta}.
 \end{aligned}                                                       \tag{8}
$$
给出所需的高阶依赖。写 $D_J=\sum_{e\in J} C_e$。$d=P-o$ 是至多 $C_J k$ 枚带方向的 $J$ 中近邻差之和，因此 $e^{D_J}$ 的非负余弦展开中 $C_d$ 的系数至少为 $(2k)^{-C_J k}$，调大常数即可包括所有 $k$。所有待比较的协方差和两图差，对每个这样的余弦均非负。所以只须对 $e^{D_J}$ 证明不带 $(2k)^{Ck}$ 的估计。

在 $J$ 上同步加 $t\in[0,1]$ 强度。单边协方差乘配分平方，或两图单边差乘两配分，均为 $J$ 上边强的非负系数级数。具体地，外场取连接共同鬼点，缺失的边和场取零。零场全格相对于自由 $B$、齐向 $D$ 相对于自由 $B$ 都是逐边增加。用[加倍代价 (8)](current-window.md#配分比与加倍的代价)的 Hölder 比较，在 $t=0$ 与某个充分大的固定增量之间插值，低端幂次为 $1-\theta$，配分因子只付固定代价。高端的单边差至多二。高端的单边与 $X_z$ 协方差至多 $C\gamma^+(X_z)$，因为这是带一枚 $z-g$ 源时单边的有界移荷，增边后的源矩至多是增边前的固定倍数。对 $b_e(z)$ 先用真实 $z-y$，高端上界同理为 $C G(z-y)$，再除以 $G(y)$ 送远。于是这些单边上界对 $0\le t\le1$ 都成立，只把 (6)、(7) 的右端取 $1-\theta$ 次幂并另乘常数。

对协方差用
$$
  \operatorname{Cov}(e^{D_J},X_z)
      =\langle e^{D_J}\rangle[m_z(1)-m_z(0)]
$$
及其中磁化差的单边积分，$C_{z-y}$ 同理。对增图前后 $\langle e^{D_J}\rangle$ 的差，先对两对数作相同积分，再用两者一致有界即可。这证明 (8)。

其余所需量满足
$$
  \begin{aligned}
   c_B(o-z)&\ge c G(z), \qquad \gamma^+(X_z)\le W,\\
   \gamma^+(z^{P+o-z})&\le C k^2 W G(z),\qquad
                  a_{P+o-z}\le C k^2 G(z).
  \end{aligned}                                                      \tag{9}
$$
第一个下界用小盒自由点积与全格之间的[齐向控制](cap.md#任意削弱的盒外增量)，其差为 $O(m^{-3/4})$，小于 $G(z)\gtrsim R^{-3/2}\gtrsim m^{-1/2}$ 的固定小倍数。第二行在齐向图中保留两枚标号 $-z,-g$，在全格中改为 $-z,-y$ 后送 $y$ 远去。按[一次跨接](../separation.md#固定局部更改下的短程项)的证明，先选这两枚负腿中的一枚反转与其相连的开迹，另一枚仍须与 $P+o$ 中的正腿相连。于是至多付 $k^2$ 乘两个跨接二点。到 $z$ 的二点至多是 $C G(z)+2W^2$，到 $g$ 的至多 $W$。这里 $K$ 固定，普通二点的固定位移比较一致。到 $y$ 的二点除以 $G(y)$ 取极限为一。

将 (8)、(9) 代入 (3)、(4)，并用 $|\gamma^\eta(z_o)|\le W$，得
$$
 \mathbb E_\pi|\gamma^\eta(z^P-a_Pz_o)|
       \le C (2k)^{Ck} W\, m^{-1/4+\theta/2} \log^{3/2}(2n).          \tag{10}
$$
式中 $\gamma^\eta$ 线性作用在括号内的整个读数上。给一般 $L$，取 $L/4<n\le L/2$ 的二进数，所得平移盒 $D$ 在 $Q_L$ 内。由 DLR 和条件期望的收缩，给定 $\mathscr E_L$ 也有 (10) 的界。$W\le W_{\lfloor L/32\rfloor}$，且 $m\asymp L^{3/8}$，故对固定 $P$ 令 $\theta$ 足够小即证 (1)。

## 取局部密度

将 $K$ 扩大到含原点。对以上 $D$ 中的任意外角及 $K$ 上密度 $p^\eta$，有
$$
 \sup_{|\operatorname{Im}\xi_j|\le t,\ j\in K}
   |{\cal P}_1 p^\eta(\xi)|\le C_K W \exp(C_K e^{2t}),
                          \qquad t\ge0.                              \tag{11}
$$
具体地，在 $K$ 处作一次条件更新。作为内角的函数，更新密度整解析，分母只用实外邻角，固定 $K$ 时有正常数下界。对外邻角取任意固定有限阶导数，内角在所述带内时均有 $C\exp(C e^{2t})$ 的上界，由各边余弦的显式指数式得到。沿用[从单词到密度](exterior.md#从单词到密度)的展开，只保留外邻模板总荷一的项。每项的条件读数至多是模板长度乘 $W$，由[一次场腿配对 (6)](exterior.md#对齐参考)得到。对外邻角用充分多次固定阶的分部积分，求和即得 (11)。同一估计也适用于 $W b_K$，此时用 $|a_P|\le\|P\|_1$。

把每个内角沿其 Fourier 指标有利的方向移线，取 $t=\frac14\log(2+k)$，得到 $K$ 上总荷一的每项密度系数至多 $C W e^{-c k\log(2+k)}$。任意固定阶内角导数只添多项式因子。故 (10) 中把 $z^P-a_P z_o$ 正确地分作两个谐波系数后，也有此阶的确定性上界，第二项中用 $|\gamma^\eta(z_o)|\le W$ 即可。固定 $\theta=1/8$，对
$k\le c_0\log L/\log\log L$ 用 (10)，$c_0$ 足够小，使前面的增长因子至多 $L^{1/64}$。其余用 (11) 的移线估计。每个 $k$ 只有 $O_K(k^{|K|})$ 个模板，两个和都至多为 $C_{K,\beta} W L^{-\sigma}$，某个 $\sigma>0$。于是第一谐波密度扣去 $\gamma^\eta(z_o)b_K$ 后，其任意固定阶 $C^l$ 范数的外部均值有该上界。再对较远外部取条件期望并测试即可。若开始时扩大了 $K$，最后只需取边缘。这证明 (2)。
