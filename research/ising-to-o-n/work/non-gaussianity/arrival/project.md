# 两个远端的无迹预测也允许在盒内作点分裂

**研究推导，待复核。** 使用[远反射 (3)](flux.md#任意盒内读数的两个极限)的内牛顿尺度 $r$、闭直角盒 $B$。对两个盒外点 $w,w'$ 采用该页 $W_w,W_{w'}$。本页只需假设盒预测满足
$$
 \left|\frac{P_r\mathbf S_w}{W_w}\right|^2,\qquad
 \left|\frac{P_r\mathbf S_{w'}}{W_{w'}}\right|^2
                  \quad\text{一致可积},                            \tag{1}
$$
其中 $\mathbf S=\sqrt2\,s$，$P_r$ 为给定 $B_r$ 内全部自旋的条件期望。比如 $s/r\to\infty$，内外均在牛顿平台，$A_s/A_r\to1$，$w/s,w'/s$ 位于离开零的固定紧区，[强预测 (1)](flux.md#两个远端可分别取真实预测)直接给出 (1)，因磁窗有一致高矩。固定 $3\le N<\infty$，取[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$、W 和内端的可积二荷纪录。先在充分大的偶周期图上计算，所有极限含先取热力学上极限。

记 $\operatorname{sym}(M)=(M+M^{\mathsf T})/2$，$\operatorname{tf}(M)=M-\operatorname{tr}(M)I/N$（对称矩阵），$M:H=\operatorname{tr}(M^{\mathsf T}H)$。对盒内读数 $F$ 只需用下面的有号测度
$$
     \mathcal S_T(F)
       = \frac{\langle(\mathbf S_w^{\mathsf T}T\mathbf S_{w'})F\rangle}
                     {W_w W_{w'}},\qquad
                        T=T^{\mathsf T},\quad\operatorname{tr}T=0 .
$$

## 结论

$\|\mathcal S_T\|_{\rm TV}$ 在盒内记录上一致有界。记
$$
    D(v)=\frac1{2m_r}\sum_i v(i/r)\operatorname{tf}(\mathbf S_i\mathbf S_i^{\mathsf T}),
               \qquad m_r=r^3 b_r,\qquad v\in C_c^\infty(B^\circ).
$$
令 $\mathbf X_r(k)$ 为 $N$ 轴内磁窗，取光滑紧支概率密度 $\eta$，
$\eta_{\epsilon,x}(y)=\epsilon^{-3}\eta((y-x)/\epsilon)$。则对每个 $\delta>0$，
$$
 \boxed{\begin{gathered}
     \lim_{\epsilon\downarrow0}\limsup_r
        |\mathcal S_T|\{\|D(v)-Q_\epsilon(v)\|>\delta\}=0,\\
     Q_\epsilon(v)=\frac\alpha2\int v(x)
           \operatorname{tf}\!\big(\mathbf X_r(\eta_{\epsilon,x})
                     \mathbf X_r(\eta_{\epsilon,x})^{\mathsf T}\big)\,dx .
 \end{gathered}}                                                     \tag{2}
$$
$|\mathcal S_T|$ 是对盒内条件平均后取的变差。对固定 $\epsilon$ 也可把积分换成有限和，先格距后细分。此结论本身只给依测度逼近，不能用它直接相减两个无界矩。

## 在一根轴上展开外桥

在盒外条件图上，固定盒内方向形成外场。用[实向量场比较](../../continuity/real-wick.md#被标记的一条路)记 $K^\circ$ 为两外腿经普通边彼此相连、不接到盒上自旋的条件路径权。按 $\mathbf S$ 单位它含原单轴权的二倍。写
$$
 \begin{aligned}
     M&=P_r\mathbf S_w/W_w,\qquad M'=P_r\mathbf S_{w'}/W_{w'},\\
     R&=\frac{\operatorname{sym}P_r(\mathbf S_w\mathbf S_{w'}^{\mathsf T})
                        -K^\circ I}{W_w W_{w'}},\qquad
     C=\operatorname{sym}(M M'^{\mathsf T})-R .
 \end{aligned}
$$
由条件协方差的算子范数上界 $C\succeq0$。对单位向量 $e$，取 $F$ 为仅依赖盒内全部 $\operatorname{pr}_{e^\perp}\mathbf S$ 的有界非负读数。则有
$$
 \boxed{\quad
       \left\langle F\,e^{\mathsf T}R e\right\rangle
       =\frac1{W_w W_{w'}}\int_{\{\gamma\text{ 命中 }B_r\}}
                               \langle F\rangle_q\,d\mu_{ww'}(\gamma)
       \ \ge\ 0 .
       \quad}                                                       \tag{3}
$$
这里 $\langle F\rangle_q$ 用扣掉整条外桥实际时间后的真实半径，盒内各投影的大小也随之改变。

为证第一项的路径式，先把 $F$ 取为正交补上的多项式。两枚 $e$ 腿不能接入任何所测坐标，所以必连成一条普通桥，余下的格点读数就在 $q$ 上。由紧空间上的多项式逼近及测度唯一性可读任意 Borel $F$。第二项 $K^\circ$ 的积分只留下避盒路径，理由是条件配分消去后，盒点未减半径，交界边只在盒外端受削弱，见[空轴预测的有限图展开](../../continuity/predict-ward.md#一任意共同的观测集)。这一步对任意盒内读数都适用。两项相减即得 (3)。

因此对上述正交补事件 $E$，
$$
       0\le\langle\mathbf1_E e^{\mathsf T}C e\rangle
          \le \tfrac12\langle\mathbf1_E (|M|^2+|M'|^2)\rangle .       \tag{4}
$$
取 $E$ 为全集，在各轴求和就有 $\langle\operatorname{tr} C\rangle\lesssim1$。又因为 $T$ 无迹，
$$
       |d\mathcal S_T|\le
          C_T\big(|M|^2+|M'|^2+\operatorname{tr}C\big)\,d\mathbb P
$$
成立于盒内记录。这给总变差界。

## 用多个正交补确定一个无迹张量

对实对称无迹矩阵 $H$，令 $\pi_e H$ 为限制到 $e^\perp$ 后在该空间内再扣去迹。存在有限个固定单位向量集 $E_j$，每集是一组基，及 $\kappa>0$，使得任一 $H\ne0$ 都有某个 $j$ 满足
$$
                       \|\pi_e H\|>\kappa\|H\|
                            \qquad(e\in E_j).
$$
确实 $\|\pi_e H\|^2$ 是球面上非恒零实解析函数，因可在 $e^\perp$ 内放入不同本征值的两个本征向量。这里用 $N\ge3$。故可选出一组基使它们都非零，再用单位矩阵球面上的紧性取有限覆盖。

对 $H=D(v)-Q_\epsilon(v)$，事件 $\{\|\pi_e H\|>\kappa\delta\}$ 只看 $e^\perp$ 的全部真实投影。在原物理律下该事件的概率先格距后 $\epsilon$ 取限为零，因为[内端零余核](../plateau/selector.md)给[磁 Wick 平方](../frequency/residual.md#等式)的二阶逼近。由 (1) 和 (4)，它在 $e^{\mathsf T}Ce$ 加权后也趋零。对每一组基，
$\operatorname{tr}C\le C_j\sum_{e\in E_j} e^{\mathsf T}Ce$。将 $\{\|H\|>\delta\}$ 按各基的上述事件交集覆盖，就在 $\operatorname{tr}C$ 加权后同样趋零。再用 (1) 即得 (2)。

对固定 $\epsilon$ 的有限和逼近，或只给定任一磁窗时的紧性，同理可读。有限和的误差在原律下有一致二阶逼近，由磁窗有限阶矩和光滑窗族的一致连续性即可。单个磁向量的情形用 $\operatorname{pr}_{e^\perp}$ 代替 $\pi_e$，单位向量球面的有限覆盖同样成立。因此 $\mathcal S_T$ 在任一固定的磁窗表上有紧的变差。联合多个实张量读数时可对各项误差分别处理。
