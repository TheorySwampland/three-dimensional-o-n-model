# 一个小盒的低能概率与换荷所需能量

**研究定理，推导待复核。** 在[单侧真空的强局域点场](wedgeall.md#结论)中工作。以下首个估计只用 $2+1$ 维时空、正谱锥和严格类空交换。它用于比较[有序制备](coherent.md#结论)与没有点平台的情形。所有长度均以原连续理论的物理单位计。

## 真空侧与反向的代价

$\Omega$ 为平移不变单位向量，$P_*=\mathbf1_{\{H=0\}}$。设 $V_i$ 是在半径 $R$ 的同一双锥中局域的有界算子，$i$ 可数。令
$$
    N=\sum_i(\|V_i\Omega\|^2+\|V_i^*\Omega\|^2),\qquad
    E=\sum_i\|H^{1/2}V_i\Omega\|^2 .
$$
则有绝对常数 $C$ 使
$$
 \boxed{\begin{aligned}
   \sum_i\|\mathbf1_{\{0<H\le h\}}V_i\Omega\|^2
                         &\le C N R h,\\
   p_*=\sum_i\|(1-P_*)V_i\Omega\|^2
                         &\le C\sqrt{N R E}.
 \end{aligned}}                                                       \tag{1}
$$
若为有至多 $m$ 个标签的保幺操作，$N\le1+m$。无穷多标签时保幺性只给 $N$ 的第一部分为一。对同一平移生成元上的形式 $P_* V_i\Omega$，不要求零能量子空间是一维。

**证明。** 以 $\mu_+,\mu_-$ 表 $V_i\Omega,V_i^*\Omega$ 的能动量正谱测度分别相加。考虑
$$
         C(s,x)=\Im\sum_i
                (\Omega,[V_i^*,\alpha_{(s,x)}V_i]\Omega).
$$
按 Cauchy–Schwarz，$|C(s,x)|\le N$，且 $|x|>|s|+2R$ 时为零。以 $\varphi_h(x)=h^2e^{-h^2|x|^2/2}/(2\pi)$ 作空间平均，则
$$
 \begin{aligned}
  \int e^{-|p|^2/(2h^2)}
        \frac{R u}{1+R^2u^2}\,d(\mu_++\mu_-)(u,p)
    &=\int_0^\infty e^{-v}dv
                       \int\varphi_h(x) C(Rv,x)\,d^2x\\
    &\le C N R^2 h^2 .
 \end{aligned}
$$
两种排序有相反频率，交换子取虚部后相加。右端只用[交换子支撑的面积](shifter.md#有界量不能集中在单点)。若 $Rh\le1$，在 $h/2<u\le h$ 上有 $|p|\le u$，故权至少为 $cRh$。将 $h$ 逐次减半求和，即得第一式，$Rh>1$ 直接用总质量。对 $H>h$ 用 $E/h$，优化即得第二式。

## 有无平台的区别

若 $V_i$ 荷为 $b_i$，则由[扇区的零能原子](invariant.md#零能量的可见性)，
$$
         \sum_{b_i\notin\mathcal P}\|V_i\Omega\|^2
                \le p_* .
$$
故对任一固定非零 $b$，以下两项等价。

* 真实平台 $a_b^2>0$。
* 存在一列半径 $R\to\infty$ 双锥内的荷 $b$ 收缩 $V_R$，使 $\liminf\|V_R\Omega\|>0$ 而 $R\|H^{1/2}V_R\Omega\|^2\to0$。

取有序制备的第一项即得一个方向，它还给 $O(R^{-2})$ 能量及成功概率趋一。另一方向由 (1)。在无平台处，若另有[正方形检验](../realpacket/side.md#只检验一族正方形)，[局部收缩](../realpacket/charge.md#结论)的 $O(R^{-1})$ 能量已达此量级下界。只要求所取尺度上的正方形界。对可数项操作，若 $N$ 随 $R$ 增长，须相应保留 (1) 中的 $N$。

## 薄方片的系数

取 $\delta_R\to0$，$S=(-1/2,1/2)^2$。在 $(-\delta_R R,\delta_R R)\times RS$ 内取任一组局部齐荷保幺操作 $V_i$，允许随 $R$ 变化。假设 $N$ 一致有界，平均荷
$$
             q_R=\sum_i b_i\|V_i\Omega\|^2\to q\ne0
$$
逐个 $R$ 绝对收敛。用实际所选真空的 Maxwell 留数 $w$，包括热折点的左侧值。则
$$
           \boxed{\qquad
               \liminf_{R\to\infty} R^2 E
                            \ge \frac{q^2}{2 c_e^2 w}.
                      \qquad}                                      \tag{2}
$$
$w=0$ 时右端为无穷。可将 $N$ 一致有界放宽为 $N=o(R)$ 或直接要求 $p_*\to0$。由[恒源压强](../guard/equality.md#结论)和[空间排布](../match/channel.md#一次局部制备)所得的另一个下界在折点使用 $w_{t+}$，对可数项不要求这里的反向代价上界。

**证明。** 只需考虑 $R^2E$ 有界的列，故由 (1) 取包住薄方片的 $O(R)$ 双锥后有 $p_*\to0$。取任一实光滑紧支 $h$ 在单位闭方片的邻域恒为一，$h_R(x)=h(x/R)$，$g$ 为任意一份固定物理宽的积分一非负实时间 Gevrey 窗。记 $Q_R=Q(g,h_R)$。充分大 $R$ 时它覆盖每份操作，由[局部荷作用](shifter.md#覆盖荷的局部作用)与保幺性，
$$
               q_R=\sum_i(V_i\Omega,Q_R V_i\Omega).
                                                                    \tag{3}
$$
确实可在每项上对酉相位求导，求和后抵消 $\sum_i V_i^* V_i Q_R\Omega=Q_R\Omega$，其真空期望为零。这里局部齐荷算子可用生成代数中的任意单一 Fourier 分量，覆盖公式由正规性传到代数。

用下列一次型估计消去两端均不在零能量上的项，
$$
        |(v,Q_R v)|
               \le C c_e \|h_R\|_2\|v\|\,\|H^{1/2}v\|.              \tag{4}
$$
为核对无隙条件，先取有限能量带上的单位向量。宽度 $\tau$ 的空欧氏板中加恒定空间形状 $z h_R$ 的实磁通指数，板算子为 $B_\tau(z)$。由[纯磁通板界](fullmass.md#两种线性场)，当 $|z|\le a$ 时范数至多 $e^{\tau c_e^2 a^2\|h_R\|_2^2/2}$。故以该数减去 $(v,B_\tau(z)v)$ 所得函数实部非负。在半径 $a$ 的盘内对一次系数用实部平均给的上界，即不超过常数项的 $2/a$ 倍。除以 $\tau$ 后送 $\tau\downarrow0$，由[带间反演](real.md#从空板撤去到有限能带)，法向流期望的模至多
$$
      \frac2a\left(\|H^{1/2}v\|^2+c_e^2 a^2\|h_R\|_2^2/2\right).
$$
对每个实时间平移后的 $v$ 同样成立。对 $g$ 平均后优化 $a$，并按齐次性恢复 $\|v\|$ 得 (4)。固定 $R$，涂抹后的带差快降和线性场平方根界使 $Q_R(1+H)^{-1/2}$ 有界，故 (4) 延至整个能量型域。

将 $V_i\Omega=\xi_i+\eta_i$ 分成零能与正能两部分。由 (4)，
$$
       \sum_i|(\eta_i,Q_R\eta_i)|
               \le C c_e R\|h\|_2\, p_*^{1/2}\sqrt E=o(1).
$$
每份非零 $\xi_i$ 都是 $Z_{b_i}\Omega$ 的倍数，$Z_{b_i}$ 与平移和 $Q_R$ 交换。因此纯零能项消失，交叉项用 Cauchy 得
$$
                 |q_R|\le 2\sqrt E\,
                          \|H^{-1/2}Q_R\Omega\|+o(1).
$$
按[法向流真空正谱](../mass/flux.md#两种单场的能量界)，令 $\omega=\sqrt{|k|^2+R^2 M^2}$，
$$
 \begin{aligned}
   R^{-2}\|H^{-1/2}Q_R\Omega\|^2
     &=\frac{c_e^2}{2}\int d\rho(M)\int
              \frac{|k|^2}{\omega^2}
              |\widehat g(\omega/R)\widehat h(k)|^2
                                          \frac{d^2 k}{(2\pi)^2}\\
     &\longrightarrow \frac{c_e^2 w}{2}\|h\|_2^2 .
 \end{aligned}
$$
逆算子在零能量上取零，右边有可积支配。故 (2) 只须最后送 $\|h\|_2^2\to1$。

因此对 $q=b\in\mathcal P\setminus\{0\}$，若[中点横向判据](midpoint.md#结论)取等，(2) 的常数由[两项局部制备 (1)](coherent.md#结论)达到。没有纵向消失条件。

## 下界取等的向量条件

还可在 (2) 保留精确的平方余项。假设 $w>0$、$R^2E=O(1)$、$p_*\to0$，写 $d_i=(Z_{b_i}\Omega,V_i\Omega)$ 于 $b_i\in\mathcal P$，其它标签置 $d_i=0$，含 $d_i Z_{b_i}$ 的项也置零。取一列外窗 $h^{(R)}$ 在单位闭方片外留有覆盖所需的余量，$\|h^{(R)}-\mathbf1_S\|_2\to0$。前节的逆半次幂向量可用
$$
        B_R=R^{-1}\Pi_{\rm lc}H^{-1/2}
                  Q(g,h^{(R)}(\cdot/R))\,\Omega
$$
代替，其中 $\Pi_{\rm lc}=\mathbf1_{\{H=|P|>0\}}$。这里 $\|B_R\|^2\to c_e^2w/2$，去掉的部分范数趋零。确实上式积分对每个 $R$ 以 $\|h\|_2^2$ 统一控制，故极限适用于移动的 $L^2$ 逼近，正质量部分极限为零。$\|h^{(R)}\|_2$ 有界也足以使用 (4)。于是
$$
 \boxed{\quad
       R^2 E-\frac{q^2}{2c_e^2w}
           =\sum_i\left\|
               R H^{1/2}V_i\Omega-\frac{q}{c_e^2 w}\,d_i Z_{b_i} B_R
                  \right\|^2+o(1).
       \quad}                                                      \tag{5}
$$
这是把交叉项
$2\Re\sum_i(d_i Z_{b_i}B_R,RH^{1/2}V_i\Omega)=q+o(1)$
及 $\sum_i|d_i|^2=1-p_*$ 代入右端。故取等的全部能量向量在去掉相应中心酉元后，都趋向一枚确定的法向磁通波包乘各自零能幅度，误差按整列平方和算。这里允许 $B_R$ 随 $R$ 改变。

对[有序的两项通道](coherent.md#平滑列及补项)，用 $P_J$ 表 $\mathcal H_0$ 中单枚磁通的闭张成投影。按 $C_R,N_R$ 的次序令
$$
       v_R=\big(Z_b^* R H^{1/2} C_R\Omega,\ R H^{1/2}N_R\Omega\big).
$$
则该处选窗可同时满足
$$
 \begin{aligned}
    \left\|P_J v_R-\left(\frac{b}{c_e^2 w}B_R,0\right)\right\|&\longrightarrow0,\\
    \lim\|(1-P_J)v_R\|^2
            &=\frac{b^2}{2}\left(\lambda-\frac1{c_e^2 w}\right).
 \end{aligned}                                                       \tag{6}
$$
投影逐项使用。事实上 $N_R$ 的这一能量范数趋零。先固定有序制备的窗，由[横向腿的精确投影](transverse.md#真实单位磁通定下的方向)，在该处 (4) 的能量中，投影后只须将 $\lambda$ 换成 $1/(c_e^2 w)$，且这份投影全在正能光锥。在原来的阶梯选窗中保留这个极限，正交分解即得第二行。它正好用尽 (5) 的右侧差额，又 $d_C\to1,d_N\to0$，故第一行也成立。这给[横向刚度的等号](midpoint.md#结论)一种局部制备解释，即所构造通道的全部首阶能量都由一枚真实磁通的波包承担。
