# 真磁场与匹配高斯的精确四阶判别

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的非高斯伸缩协变磁极限，分量二点 $K(x,y)=|x-y|^{-q}$，无接触，$1<q=2\Delta<2$。设 $\mu$ 为紧支有限正测度，$I_q(\mu)<\infty$。固定 $t>0$。在 $\mu$ 上观测
$$
           Y=W+\sqrt t\,\Phi^1 ,\qquad
                  Y^{\rm G}=W+\sqrt t\,G ,
$$
即取有界窗 $f$ 时，信号为 $\Phi^1(f\mu)$ 或同协方差的中心高斯 $G(f\mu)$，$W$ 是独立标准白噪声。用可数的二进格胞表即可。则
$$
   \boxed{\quad
         \mathcal L(Y)\sim\mathcal L(Y^{\rm G})
                         \ \Longleftrightarrow\  \mathcal T(\mu)<\infty,
      \qquad
         \mathcal L(Y)\perp\mathcal L(Y^{\rm G})
                         \ \Longleftrightarrow\  \mathcal T(\mu)=\infty .
          \quad}                                                    \tag{1}
$$
$\mathcal T$ 为[四次迹 (1)](schatten.md)，可以无穷。结论对同时读两色亦成立。特别对 $d$ 维 Ahlfors 正则测度，$d>q$ 时，精确分界是 $d>4q/3$，等号在奇异侧。这里判别的是**匹配二点**的高斯实验，不同于与[纯噪声的平方判别](dichotomy.md)。

有限侧由[正预解式](schatten.md)给出。以下处理无穷侧。

## 局部四阶亏损的一致下界

令 $\sigma$ 为半径 $r$ 的球内任意有限正测度，$I_q(\sigma)<\infty$。则
$$
          -\kappa_4(\Phi^1(\sigma))
                        \ge c r^{-2q}\sigma(\mathbb R^3)^4 .         \tag{2}
$$
先取概率测度，固定 $0<\epsilon<1/4$ 使 $\epsilon^{-q}>4$。若无半径 $\epsilon r$ 的球带走至少一半质量，则两次独立取点以至少一半概率相距至少 $\epsilon r$。缩回单位球，用[同号点裂的严格亏损](../endpoint/square.md#结论)，按[两团各取两点](frost.md#同一批窗口的相对折扣)得到统一正下界。具体选直径为小量 $\delta\ll\epsilon$ 的有限盒分割，有两只相距至少 $\epsilon/2$ 的盒都带固定正质量。在各盒取一对同号点，两盒反号，亏损有固定正下界，其余项非负。测度窗可按正卷积逼近，并用内部旋转换回实色。

否则限制到一只半径 $\epsilon r$、质量至少一半的球，归一后重复。一直不停将有质量至少 $2^{-j}$ 的子测度在半径 $\epsilon^j r$ 球中，这与 $I_q$ 有限矛盾。若在第 $j$ 步停止，用亏损多线性核在正窗上非负，原亏损至少为
$c 2^{-4j}(\epsilon^j r)^{-2q}\ge c r^{-2q}$。得 (2)，不需相对行和条件。

## 四次迹的二进表达

在一张平移后的二进格上，$D$ 遍历第 $j\ge0$ 层半开立方，$r_j=2^{-j}$。记 $m_D=\mu(D)$，跳过零质量项，置
$$
       e_D=\mathbf1_D/\sqrt{m_D},\qquad
       \lambda_D=m_D r_j^{-q},\qquad
       a_D=\lambda_D^2,\qquad V_j=\sum_{D\text{ 第 }j\text{ 层}}a_D^2 .
$$
若 $j\ge k$，对第 $j$ 层的 $D$ 及第 $k$ 层的 $E$ 有
$$
 \begin{aligned}
   \sum_{D,E}a_D a_E |\langle e_D,e_E\rangle|^2
       &= r_j^{-2q} r_k^{-2q}\sum_{D\subseteq E}m_D^3 m_E\\
       &\le (r_j/r_k)^{2q/3} V_j^{2/3} V_k^{1/3}.                  \tag{3}
 \end{aligned}
$$
用 $m_D^3m_E=(m_D^4)^{2/3}(m_D m_E^3)^{1/3}$ 及 $\sum_{D\subseteq E}m_D=m_E$。两层相同时保持等号。

若 $\mathcal T(\mu)=\infty$，则至少有一张格使 $\sum_{j\ge0}V_j=\infty$。取各坐标平移 $0,1/3,2/3$ 的 $27$ 张格即可。确实近处任意两点都在其中一张格上同一只边长不超过两点距离固定倍的立方中，因为每档三个平移的边界在一维上相距至少边长的三分之一。因此 $K$ 逐点受常数核与这些格的核之和乘固定倍控制，一张格的核为
$$
      \sum_{j\ge0} K_j,\qquad
               K_j=\sum_{D\text{ 第 }j\text{ 层}}
                                     \lambda_D e_D\otimes e_D .
$$
只须说明每张格的四次迹受 $C\sum_j V_j$ 上界。对有限截断，(3) 正是 $\|K_j K_k\|_{\rm HS}^2$ 的上界。用循环迹和两种 Cauchy 切法取几何平均，
$$
       |\operatorname{Tr}K_i K_j K_k K_l|
             \le \left(\|K_iK_j\|_{\rm HS}\|K_jK_k\|_{\rm HS}
                      \|K_kK_l\|_{\rm HS}\|K_lK_i\|_{\rm HS}\right)^{1/2}.
$$
由 (3) 至多为 $C(V_i+V_j+V_k+V_l)$ 乘四个相邻编号差绝对值之和的指数衰减。依次求和即可。有限张格再用四阶 Schatten 三角不等式，去截断按非负积分取极限。反向每张格的核都逐点受 $C K$ 控制，四次迹保留同层项即给 $\sum_j V_j\le C\mathcal T(\mu)$。

## 一个可累积的四阶统计量

先设 $K$ 在 $L^2(\mu)$ 上有界。选一张 $\sum_j V_j=\infty$ 的格。记 $Y_D=Y(e_D)$，$b_D=E Y_D^2\le1+t\|K\|$。令
$$
      H_D=Y_D^4-6 b_D Y_D^2+3 b_D^2,\qquad
      S_N=\sum_{j\le N}\sum_{D\text{ 第 }j\text{ 层}}a_D H_D,
                    \qquad V_{\le N}=\sum_{j\le N}V_j .
$$
匹配高斯下 $E S_N=0$，真场下由 (2) 有
$$
                         E S_N\le -c t^2 V_{\le N}.
$$
在两种律下，令 $B=I+t K$，均有
$$
                 |\operatorname{Cov}(H_D,H_E)|
                             \le C_{t,K}\langle e_D,B e_E\rangle^2 .
$$
对真场展开 $H_D,H_E$ 后用[全阶截断的跨组配对](../../os/cluster.md#结论)，每组偶数腿，故至少有两条跨边。独立噪声可同时按高斯配对。具体地，若噪声配对已有跨边，就保留普通磁矩及噪声跨边，此时磁腿和噪声腿的全部配对总共有偶数条跨边；若噪声未跨，磁矩用协方差比较。格胞窗非负，允许两组重叠。每条其余边用共同二阶矩上界。

令 $M_N=\sum_{j\le N}\sum_D a_D e_D\otimes e_D$。因此
$$
   \operatorname{Var}(S_N)
       \le C\|B^{1/2} M_N B^{1/2}\|_{\rm HS}^2
       \le C'\|M_N\|_{\rm HS}^2\le C'' V_{\le N},
$$
最后一步将 (3) 按两层求和。取确定子列使 $V_{\le N}\ge l^2$，沿其应用 Chebyshev 和可和性。于是 $S_N/V_{\le N}$ 在高斯下趋零，在真律下上极限严格为负。这给互相奇异，含恰好对数累积的情形。

## 撤去算子范数前提

可取 $0\le w\le1$，使 $\nu=w\mu$ 上 $K$ 有界但 $\mathcal T(\nu)=\infty$。先取递增集合 $A_l=\{x:\int K(x,y)d\mu(y)\le l\}$，与[平方能量的降测度](dichotomy.md#把测度降到有界算子)相同。若一份限制已有无穷四次迹则完成。否则固定上节所用的格，删去任意一个 $A_l$ 后余部在此格仍有 $\sum_j V_j=\infty$，因为 $(u+v)^4\le8(u^4+v^4)$。故可逐次取不交差集 $D_i=A_{l_{i+1}}\setminus A_{l_i}$，使
$$
                1\le T_i=\mathcal T(\mu|_{D_i})<\infty .
$$
令 $\nu_i=T_i^{-1/4}\mu|_{D_i}$。各自的算子范数至多一，四次迹为一，且总质量趋零。

考虑真二点 Hilbert 空间 $\mathcal H=\dot H^{-(3-q)/2}$，用常数归一使其核为 $K$。映射 $J_i:f\mapsto f\nu_i$ 从 $L^2(\nu_i)$ 至 $\mathcal H$，范数至多一且紧，因为 $J_i^*J_i$ 是各自的紧协方差。对任一固定光滑紧支 $h$，$\|J_i^* h\|_2\to0$，因为 $K*h$ 在共同支撑上一致有界且 $\nu_i$ 质量趋零。按稠密性及等度有界，对全部 $h\in\mathcal H$ 都成立。故每个固定 $j$ 有 $\|J_i^* J_j\|\to0$，由紧性即可。取子列使所有不同编号间的算子范数之和有限。取这些 $\nu_i$ 的和为 $\nu$，对角直和有界，非对角项由上述和控制。四次迹保留各块即已无穷。

从原报告到 $\nu$ 上的报告，用 $Y(wf)$ 再加独立噪声 $W'(\sqrt{w-w^2} f)$。此降级对真场及匹配高斯都正确。所需可数窗的逼近如[二次统计量](dichotomy.md#一个确定的二次量)，只用 $I_q(\mu)<\infty$。降级后两律奇异，原律必奇异。这就完成 (1)。

对 $d$ 维 Ahlfors 正则测度，第 $j$ 层至多 $C r_j^{-d}$ 只立方有质量，每只至多 $C r_j^d$。前一界可按有限分色将其中取点后相距 $r_j$，再用下质量。由固定总质量及 Hölder，$V_j\asymp r_j^{3d-4q}$。因此临界等号也给无穷和。
