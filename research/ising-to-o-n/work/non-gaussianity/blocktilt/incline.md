# 极点实场下的真空圈软命中

**研究推导，待复核。** 取[全格磁预测](report.md)的三维最近邻、偶周期磁化率端点、该温度的周期热力学极限、W 和可积二荷纪录。固定有限 $N\ge4$。主窗支在立方体 $D$，取极点纵场 $tM$，$M$ 是场轴 $e$ 的方差一主磁窗，$t\eta$ 在固定正紧区间。这里使用[实场横向分解](../harmonic/transverse.md#结论)的共同子列。记
$$
        n=R^3,\quad \omega_i=1/n,\quad g=g_R,\quad b=b_R,\quad
           c_R=b/g\longrightarrow c>0,\qquad \theta=N/2.
$$
本页需要这份正下界。

## 结论

先在有限格上抽出全部纵场桥，再在余图取[无色真空圈](../insert/sample.md#真空圈的大小)，含零步圈。记各圈的实际时间为 $T_i^\gamma$，
$$
       L_\gamma(v)=\frac1{nb}\sum_i v(i/R) T_i^\gamma .
$$
令 $w\ge0$ 光滑内支在 $D$，$v\ge0$ 为内支有界连续或有限个直角盒上的非负阶梯函数。$v,w$ 的支撑可相同。沿上述子列，先热力学后格距，有
$$
  \boxed{\quad
        \limsup_R\mathbb E_t\sum_\gamma L_\gamma(w)
                    (1-e^{-c_R L_\gamma(v)})
           \le \theta\alpha\,\operatorname{tr}
                      \{w G\sqrt v(I+\sqrt v G\sqrt v)^{-1}\sqrt v G\}.
       \quad}                                                       \tag{1}
$$
$G$ 是 $D$ 上的单轴磁协方差积分算子，$\alpha=1/\sqrt2$。右边正是[零场软命中](soft.md#结论)的上界。这次要扣掉报告前已存在的纵场桥。下面的试探方向在每个根处只需有限个平滑空间窗，不要求纵场关于任何隔面反射对称。

## 负担方向误差的是磁预测

记 $s_i^u=u\cdot s_i$，$X_i^u=\sqrt2\,s_i^u$，$P_i^u=X_i^u/\sqrt g$。给出全部颜色的报告
$$
                     O_i=\sqrt{\omega_i v(i/R)}\,P_i+\xi_i
$$
其中噪声为独立标准实高斯。给定报告以后的自旋律只添实磁场，因每处平方模固定。定义
$$
     m_i^u=\mathbb E_t[P_i^u\mid O],\qquad
     A_i^{ur}=\mathbb E_t[s_i^u s_i^r\mid O],\qquad
     k_i=K_{ii}^{\circ}(O)
$$
其中 $K^\circ$ 是不接场腿的[直接路核](../../continuity/real-wick.md#被标记的一条路)。取横轴 $a\perp e$。报告前直接路核 $k_i^0=\mathbb E_t(s_i^a)^2$，因为 $a$ 为一根空轴。

[全轴报告削弱一条路](../replica/loopinfo.md#有限图恒等式)在纵场下同样给
$$
      N(k_i^0-\mathbb E_t k_i)
             =\mathbb E_t\sum_\gamma T_i^\gamma
                               (1-e^{-c_R L_\gamma(v)})\ge0 .       \tag{2}
$$
确实按[报告下的一条路](../../continuity/noisy-path.md)展开给定报告后的直接路，用带场报告密度消去其配分，积掉噪声。直接路的逐点实际时间为 $T_i$，余表半径平方为 $1-T_i$，故噪声高斯积分与原似然的常数项合计给 $\exp(-\sum_i v(i/R)T_i/(ng))$。旧纵场仍留在余表，故也可先抽旧场桥，再在留下的真空圈上读该削弱。开根时每色的权为 $1/N$。整个计算只对有限图，纵场与报告的极限无需交换。

任给有界的报告可测实数 $\psi_i$，在直接路协方差界中取 $a-\psi_i e/t$，得
$$
 \begin{aligned}
        A_i^{aa}-k_i
          \ \le\ &\frac{2\psi_i}t A_i^{ae}
           -\frac{\psi_i^2}{t^2}(A_i^{ee}-A_i^{aa})
           +\frac{\psi_i^2}{t^2}(k_i-A_i^{aa})\\
           &+\frac g2\left(m_i^a-\psi_i m_i^e/t\right)^2 .
 \end{aligned}                                                      \tag{3}
$$
取 $\psi_i=0$ 并用 (2) 得
$$
       \mathbb E_t(k_i-A_i^{aa})_+
             \le\mathbb E_t(A_i^{aa}-k_i)_+
             \le \tfrac g2\mathbb E_t(m_i^a)^2 .                    \tag{4}
$$

## 平滑的试探方向

以下 $\|u\|_\omega^2=\sum_i\omega_i |u_i|^2$。记 $F$ 为主窗在[磁窗单位](../largefield/mixed.md#设定与结论)的极限，$p=GF$。在 $w$ 的支撑附近，$p$ 连续且有正上下界。由[全格磁预测 (1)](report.md#结论)有
$$
 \begin{aligned}
   &\mathbb E_t\|m^e/t-p\|_\omega^2\to0,\qquad
                          \mathbb E_t\|m^a\|_\omega^2\lesssim1,\\
   &\sum_i\omega_i w(i/R)\mathbb E_t(m_i^a)^2
                \longrightarrow
                 \operatorname{tr}\{wG\sqrt v
                                   (I+\sqrt vG\sqrt v)^{-1}\sqrt vG\}.
 \end{aligned}                                                      \tag{5}
$$
此外，给定 $\epsilon>0$ 可取
$$
             \psi_i=\sum_{l=1}^{m} B_l(O)\varphi_l(i/R),
               \qquad |B_l|\le C_\epsilon,\quad
                             \varphi_l\in C_c^\infty(D),
$$
使
$$
       \limsup_R\mathbb E_t\sum_i\omega_i w(i/R)
                        (m_i^a-\psi_i m_i^e/t)^2<\epsilon .          \tag{6}
$$

说明单位和有限秩逼近。将报告输入写成 $\sqrt{\omega_i}P_i$，与[全格预测](report.md)的 $Y_i$ 只差一致可比的确定因子。零场单色协方差 $\mathcal G_R$ 的每个矩阵元是格点单色协方差除以 $ng$，分片常值嵌入后在 Hilbert–Schmidt 范数趋于 $G$，由分离核和可积纪录的短距支配即可。$\sqrt v$ 及 $w$ 的格点乘法在同一嵌入下作强收敛，故
$$
         B_R=\mathcal G_R\sqrt v (I+\sqrt v\mathcal G_R\sqrt v)^{-1}
$$
收敛于相应的 Hilbert–Schmidt 算子。给 $O$ 扣除纵场的确定线性预报后，其二阶矩矩阵在算子范数与匹配高斯模型相差 $o(1)$，见[磁二阶矩 (6)](report.md#固定次数再压缩空间)。于是每色线性预测的协方差与高斯值在迹范数相差 $o(1)$。纵轴需加回的确定平移在 $m^e/t$ 中正是 $p$ 的格点版本，见[主窗轮廓](../harmonic/mirror.md#真实镜面和预测方向)。这些给出 (5)。

在 $w$ 的支撑附近，将 $B_R$ 的极限在输出端除以 $p$，再以有限秩算子在 Hilbert–Schmidt 范数下逼近，两端都取光滑窗。相应的有限个报告读数可作有界截断，因[体窗次高斯界](../harmonic/tilt.md#有限个观测量与低空间模式)及标准噪声给一致四阶矩。由总均方预测即得 $\sum_i\omega_i w(i/R)\mathbb E_t(m_i^a-\psi_i p(i/R))^2$ 可任意小。固定这份有界逼近后，再按 (5) 把 $p$ 换成 $m^e/t$ 就得 (6)。

## 交叉项和纵横平方差

对每个固定 $\varphi\in C_c^\infty(D)$，有以下两个一次均值近似，
$$
 \begin{aligned}
      \sum_i\omega_i\varphi(i/R)\frac{2A_i^{ae}}{tb}
              &=\alpha\sum_i\omega_i\varphi(i/R)p(i/R)m_i^a+o_{L^1}(1),\\
      \sum_i\omega_i\varphi(i/R)\frac{A_i^{ee}-A_i^{aa}}{t^2b}
              &=\frac\alpha2\sum_i\omega_i\varphi(i/R)p(i/R)^2+o_{L^1}(1).
 \end{aligned}                                                       \tag{7}
$$
第一行用[带场混色预测](../largefield/row.md#在主窗上先读一条新桥)后给定报告。第二行用[每条桥各一次访问](../harmonic/sharp.md#任意固定数目的指定桥各一访)中 $2Q/t^2$ 的二次均值近似，取实部后给定报告。两行对实窗用光滑非负包络作差。此处只用有限个已固定的空间窗，因此在给定报告后再乘有界随机系数仍可取期望。

把 (3) 按 $\omega_i w(i/R)/b$ 求和再取期望。固定 (6) 所取的 $\psi$。按 (4)、(5)，第一行末项只付 $O_\epsilon(g/(t^2 b))=o(1)$。前两项按 (7) 合为
$$
    \alpha\mathbb E_t\sum_i\omega_i w(i/R)
                   \left(p(i/R)\psi_i m_i^a
                                -\frac12 p(i/R)^2\psi_i^2\right)+o(1)
        \le\frac\alpha2\mathbb E_t\sum_i\omega_i w(i/R)(m_i^a)^2+o(1).
$$
最后一项按 (6) 上极限至多 $\epsilon/(2c)$。左边按 (2) 为 (1) 左边取上极限前除以 $N$。送格距极限后再令 $\epsilon\downarrow0$，由 (5) 即得 (1)。

当 $c=0$ 时，固定精度报告的削弱参数也趋零，而且 (6) 的总均方误差还要除以 $c_R$。本页未控制这一情形。
