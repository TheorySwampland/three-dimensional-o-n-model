# 一份实场下纵横二点差的负谱与频带

**研究推导，待复核。** 三维最近邻铁磁单位球面模型，任意固定整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先送热力学极限。沿 W 和[可积牛顿纪录](../plateau/selector.md) $R$。和[随机实场的负谱](../plateau/white.md)相比，这里可用确定的非负实场、秩一非负增边，或两份图的正耦合且只测第一份。读的是**未中心化**的纵横二点差。给出纯格点的必要条件，尚未得到相反的上界。

## 三种磁源和一份无场四点矩阵

设 $X=\sqrt2\,s^1,\ Y=\sqrt2\,s^2,\ z=(X+\mathrm iY)/\sqrt2$，$g_R=\langle z_0\bar z_{R e_1}\rangle$，$b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$，$c_R=b_R/(\sqrt2\,g_R)$。取非负非零光滑紧支母窗 $f,\psi$，两支撑有固定坐标空带。用
$$
     n=R^3,\quad F_i=\frac{f(i/R)}{n\sqrt{g_R}},\quad
     \psi_i=\psi(i/R),\qquad M=X_F,\quad
     V_R=\langle M^2\rangle\to V=\int f\,p_f,\quad
     p_f(x)=\int\frac{f(y)}{|x-y|}\,dy.
$$
括号无下标为零场原律。选下列任一种权，除以配分后记为 $\langle\cdot\rangle_*$。两份图时测量只放在第一份。
$$
\begin{array}{c|c|c}
   \text{权}& \text{范围}& T\\ \hline
   e^{tM}& t>0& t^2\\
   e^{\lambda M^2/2}&0<\lambda<1/V&\lambda/(1-\lambda V)\\
   e^{\lambda M M'}&
           0<\lambda<1/V&\lambda^2 V/(1-\lambda^2 V^2)
\end{array}
$$
$M'$ 是另一份独立原图的同窗读数。各参数固定。后两种耦合只加在 $X$ 轴。另可不改原图直接用 $H^0$。置
$$
    H_{ij}=\frac{\psi_i\psi_j}{T n g_R}
                          \langle X_i X_j-Y_iY_j\rangle_*,
        \qquad
    H^0_{ij}=\frac{\psi_i\psi_j}{2 n g_R}
                          \langle z_i z_j\bar z_F^2\rangle,\qquad
        L=\int\psi^2p_f^2.
$$
下列断言对任一 $H$ 及 $H^0$ 一并成立。沿子列令 $c_R\to c$。以 $H_-,H_+$ 表按非负矩阵计的负、正谱部分。则
$$
   \boxed{\begin{gathered}
       0\le c\le N/(N+2),\qquad
       \operatorname{tr}H_+\to L,\qquad
       \operatorname{tr}H_-\to(1-c)L\ \ge\ 2L/(N+2),\\
       H\longrightarrow(\psi p_f)\otimes(\psi p_f)
                     \quad\text{于 Hilbert--Schmidt 范数}.
    \end{gathered}}                                                  \tag{1}
$$
所以宏观矩阵有秩一正极限，全部负特征值却须由趋零的各特征值合计出一份固定正的质量。

## 两个尺度之间

用边长 $C R$ 的格点立方体作 Fourier 表，$C$ 是固定充分大整数，使 $\psi$ 的格点支撑位于中央半边长的盒中。这里取周期坐标只是对测量矩阵换基。用 $k$ 表各分量绝对值不超过 $CR/2$ 的整数频率编号，实际角频率为 $2\pi k/(CR)$，只给边界编号选一次。令 $P_r$ 表到 $|k|_\infty\le R/r$ 的 Fourier 投影。若 $r\ll R$ 是[两尺度一访比](../arrival/ratio.md)所用的可积牛顿内纪录，满足
$$
            r\to\infty,\qquad \frac{R g_R}{r g_r}\to1,
                           \qquad\frac{c_R}{c_r}\to\theta ,
$$
则
$$
     \boxed{\qquad
             0\le\theta\le1,\qquad
        \operatorname{tr} P_r H_- \to (1-\theta)L .
           \qquad}                                                 \tag{2}
$$
频率截点 $R/r$ 可以乘任一固定正常数。取两档 $r\le s$，各自满足上式条件，则 $R/s<|k|_\infty\le R/r$ 的负谱投影迹趋于 $(\theta_s-\theta_r)L$，这里 $\theta_u=\lim c_R/c_u$。每次固定倍率的频带不携带正的极限质量。

还可以按特征值本身定位。任取固定 $0<\delta<1$，有
$$
 \boxed{\quad
     \liminf_R\sum_{\xi\in\operatorname{Spec}(H_-)}
              \xi\,\mathbf1_{\{(r/R)^{3+\delta}\le\xi
                                  \le(s/R)^{3-\delta}\}}
                           \ \ge\ (\theta_s-\theta_r)L .
         \quad}                                                      \tag{3}
$$
特征值含重数。以上两尺度断言只在所取端点满足普通磁振幅匹配时使用。特别若 $c_R/c_r\to0$，则 (2) 已要求在格点频率趋零且高于任意固定宏观频率的部分付出整份 $L$。

## 同号外腿形状不随实场改变

记 $w_i=\langle z_i\bar z_F\rangle$，$d=V_R^2-\langle M^4\rangle/3\to0$。对确定实场 $e^{u M}$，令 $m_i(u)=\langle X_i\rangle_u$。有
$$
 \begin{aligned}
        m_i(u)&=u w_i(\,1+o(1)\,),\\
     \langle X_iX_j-Y_iY_j\rangle_u
         &=\tfrac12 u^2\langle z_i z_j\bar z_F^2\rangle(\,1+o(1)\,).
 \end{aligned}                                                       \tag{4}
$$
误差在有界 $u$ 和所有标签上一致，零点按乘法式解读。两个括号的实际乘子对所有实 $u$ 均在 $[0,1]$ 内。

这是[同号标签的两侧交错 (3)](../../large-charge/uniformtilt.md#保留两侧的交错)。为明确任意 $N$ 的用法，在[球面模型的稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)中，固定负荷源 $F$，取正荷源 $sF$，则所得多项式有非负系数和非正实根。允许同时在正荷上的 $k=1,2$ 枚任意位置先求偏导。这两类结论均由总次数平衡，将正负荷源分别乘 $-\mathrm i,\mathrm i$ 后用上半面稳定性得到。除以各自常数项，未求导表和已求导表分别写成 $\prod(1+\lambda_l s)$ 与 $\prod(1+\mu_l s)$。按单标签交错逐步用
$$
        \lambda_l\ge\mu_l\ge\lambda_{l+k}
$$
（参数降序，余下补零）。亦可将相邻两表之比视为对数导数沿 $sF$ 的限制，在上半面虚部不正，因此实轴极点与零点交替，常数项正且在正半轴递减。对 $s\ge0$，已求导表除以未求导表的比介于 $(1+s\lambda_1)^{-k}$ 和一之间。未求导表在逼近极限为 $\langle e^{\sqrt{2s} M}\rangle$，故 $\sum_l\lambda_l^2$ 趋于 $d$。已求导表在未除首项前为
$$
        s^{-k/2}\left\langle z_{i_1}\cdots z_{i_k}
                                     e^{\sqrt{2s}M}\right\rangle
$$
的逼近，按总荷平衡即可。首项分别为 $w_i$、$\langle z_i z_j\bar z_F^2\rangle/2$。令 $s=u^2/2$，由实轴反号对称得 (4)。可以先在连通有限偶周期图做，再取热力学极限。

令 $\pi_R$ 为下列确定场 $u$ 的混合律。第一种取点质量 $\delta_t$，第二种从方差 $\lambda$ 的中心实高斯起步，第三种从原图下 $\lambda M'$ 的分布起步。后两种都再乘以 $\langle e^{uM}\rangle$ 归一化。给定 $u$ 以后，在第一图使用确定实场 $e^{uM}$，恰好得到所需律。由磁窗次高斯界 $\langle e^{uM}\rangle\le e^{u^2 V_R/2}$，后两种在所列参数中可用稍大平方指数去尾。因此
$$
                \int u^2\,d\pi_R\longrightarrow T
$$
由高斯积分给出。特别 $H_{ij}=(1+o(1))H^0_{ij}$ 逐项一致。

## 秩一主项和正的余量

写 $a_i=\psi_i w_i/\sqrt{ng_R}$，
$$
            D^0=aa^{\mathsf T}-H^0 .
$$
由[同号两腿的半正定界](../spur/mixed.md#同号两腿的双线性型)，$D^0\succeq0$，而 $0\le H^0_{ij}\le a_i a_j$ 逐项成立。对于带场版，写
$$
     B_{ij}=\frac{\psi_i\psi_j}{T n g_R}
                    \int m_i(u)m_j(u)\,d\pi_R,\qquad D=B-H .
$$
此时亦有 $D\succeq0$，因为确定场下 $\langle YY^{\mathsf T}\rangle_u-\operatorname{Cov}_u(X,X)\succeq0$，见[带场二次型界](../plateau/current.md#带场的二次型界)。由 (4) 和去尾可知
$$
      \|B-aa^{\mathsf T}\|_1\to0,\qquad
                      |D_{ij}-D^0_{ij}|\le o(1)a_i a_j,             \tag{5}
$$
其中 $\|\cdot\|_1$ 对矩阵表迹范数。第一项用 $v v^{\mathsf T}-u u^{\mathsf T}$ 的迹范数上界 $(\|v\|+\|u\|)\|v-u\|$ 即可。无场版按 $B=aa^{\mathsf T}$、$D=D^0$ 解读。

在 $\psi$ 支撑上 $w_i/\sqrt{g_R}\to p_f(i/R)$ 一致。由[同点荷方向 (1)](../symmetric/root.md#结论)有 $H^0_{ii}=(c_R+o(1))a_i^2$，而[同点两腿](../symmetric/loss.md#单点的两根普通腿)给出 $c\le N/(N+2)$。所以 $\operatorname{tr} D\to(1-c)L$。分离磁四腿的 Wick 极限及 $0\le H^0_{ij}\le a_i a_j\lesssim1/n$ 给 $H^0-aa^{\mathsf T}\to0$ 于 Hilbert--Schmidt 范数。具体可先取互距大于 $\epsilon R$ 的 $i,j$，积分两个 $F$ 腿时其近对部分用普通同号四点配对上界去掉，再送 $\epsilon$ 至零。由 (5) 得 $\|D\|_{\rm op}\to0$。

于是 $H$ 的最大特征值趋于 $L$，相应的秩一投影趋于 $a$ 所张成的投影，按算子或迹范数均可。又因 $H\preceq B$，$\operatorname{tr}H_+\le\operatorname{tr} B\to L$。这证明 (1)，并得到
$$
       \|H_+-aa^{\mathsf T}\|_1\to0,\qquad
                   \|H_- - D\|_1\to0 .                             \tag{6}
$$

事实上三个带场矩阵和无场矩阵有共同的负谱近似，
$$
                    \boxed{\quad\|H_- -D^0\|_1\to0.\quad}           \tag{7}
$$
为此用固定负源 $F$ 的
$$
           A(p)=-\nabla_p^2\log
                    \left\langle e^{z_p+\bar z_F}\right\rangle.
$$
按[同号三阶符号](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)，$0\preceq A(p)\preceq A(0)$ 对 $p\ge0$ 成立。按总荷平衡，
$$
     \langle YY^{\mathsf T}\rangle_u-\operatorname{Cov}_u(X,X)
                             = u^2 A(u^2F/2).
$$
而以对角矩阵 $\Psi$ 表 $\psi_i$，有 $D^0=\Psi A(0)\Psi/(ng_R)$。所以
$$
                 0\preceq D\preceq
                     \left(T^{-1}\int u^2\,d\pi_R\right)D^0 .
$$
上界系数趋一，两边迹又有同一极限，故 $\|D-D^0\|_1\to0$，与 (6) 合用即得 (7)。

## 真正的频率投影

在格点 Fourier 表上用 $C_m$ 表长 $m$ 的三维小立方体平均算子，权 $m^{-3}$，立方体一角为基点。对任意固定二进倍率 $b>0$，令 $m=br$（取足够大的 $r$），有
$$
           \operatorname{tr}(C_m^*C_m D^0)\to(1-\theta)L.            \tag{8}
$$
首先 $aa^{\mathsf T}$ 的贡献趋 $L$。至于 $H^0$，考察中心 $i/R$ 仍在 $\psi$ 支撑的小邻域中、同一个小立方体 $Q_i$ 内的平均
$$
       \frac1{2g_R m^6}
          \sum_{j,k\in Q_i}\langle z_j z_k\bar z_F^2\rangle
                    =\theta\,p_f(i/R)^2+o(1).
$$
这里用[两尺度一访比 (1)](../arrival/ratio.md#结论)与[双远腿常数](../arrival/together.md#结论)，内窗仍取 $r$ 的单位，母窗取边长 $b$ 的盒平均。两枚外窗均按 $F$ 加权，故极限系数恰为 $c_R/c_r$ 的极限。这一步只要加性误差，不必除以可能趋零的一访比。内窗的指示由光滑窗在一次范数中逼近，误差用同号四点逐项上界 $2w_jw_k$ 即可。若中心变化，先取 $i/R$ 收敛的子列再平移两外窗，误差亦用普通配对界，所以在所用中心上一致。把 $\psi_j\psi_k$ 换成 $\psi_i^2$ 并对 $i$ 求平均即得 (8)。

写 $\widehat D^0$ 为 $D^0$ 在 Fourier 基中的表示。$C_m^* C_m$ 的乘子 $\omega_m(k)$ 在 $[0,1]$ 内，由几何级数有
$$
       1-\omega_m(k)\lesssim(m|k|_\infty/R)^2,\qquad
       \omega_m(k)\lesssim(R/(m|k|_\infty))^2\quad(k\ne0).
$$
以 $m=br$ 的 (8) 先让 $b$ 小，给 $\sum_{|k|_\infty\le R/r}\widehat D^0_{kk}$ 的上界，再让 $b$ 大，给下界。这里只用 $\widehat D^0_{kk}\ge0$ 及总迹有界。两界相同，频率截点乘固定常数亦同。由 (7) 即得 (2)。

## 高频压缩的算子范数

对任意固定 $\varepsilon>0$，有
$$
   \boxed{\quad
      \big\|\mathbf1_{\{|k|_\infty>K\}}\widehat D^0
                    \mathbf1_{\{|k|_\infty>K\}}\big\|_{\rm op}
                         \lesssim_\varepsilon K^{-3+\varepsilon},
                               \qquad 1\le K\le CR/2 .
          \quad}                                                     \tag{9}
$$
这里的指示只乘相应的 Fourier 坐标。证明如下。对中心的同步阶数 $a$ 和只动第一端的阶数 $j$，令 $\Delta_{\rm c}$ 表同时移动 $i,l$ 一格的差分，$\Delta_1$ 表只移动 $i$ 一格的差分。方向可随次数任选。设 $u$ 表 $|i-l|_\infty$ 截在 $[1,R]$ 内，测量盒的外部按零延拓。先证
$$
   |\Delta_1^j\Delta_{\rm c}^a D^0_{il}|
           \lesssim_{a,j,\varepsilon}
             n^{-1} R^{-a}u^{-j}(R/u)^\varepsilon .                \tag{10}
$$
同步平移时可只移动 $\psi$ 及外窗 $f$，每次提取 $R^{-1}$ 后，余下各窗均受固定稍大的光滑非负窗控制，并保留坐标空带。这就由普通配对给 $j=0$ 时不付小幂的界。秩一部分的另一个差分也可如此处理。对四点部分，先用损失 $(R/u)^{2\rho}$ 代替 $(R/u)^\varepsilon$，其中 $1<\rho<3/2$ 是所用二荷纪录的指数。

具体地，把两个外窗各分成 $O((R/u)^3)$ 块，每块直径至多 $c u$，按[平滑磁窗的矩 (4)](../symmetric/chart.md#保持消矩的逐层平均)或同一行和界，各块的任一固定阶磁矩范数至多 $C (u/R)^3(R/u)^{\rho/2}$。将两个内标签在 $h\le c u$ 上都用该页消矩权平滑，代价各为 $C\sqrt{g_R}(R/h)^{\rho/2}$。由[局部插入的差分 (2)](../symmetric/chart.md#局部插入的差分)，移动第一内标签可付 $C_j u^{-j}$，因它与其余三个标签的距离皆有 $u$ 级下界，不要求两外标签互离。$c$ 在此取足够小。先取 $h\asymp c u$，再按同页从 $h$ 到 $Bh$ 的望远镜差逐级反推至格点，消矩阶 $J>\rho$ 给额外 $(h/u)^J$，可与一次平滑损失 $(u/h)^\rho$ 一起求和。展开四点式归一并叠加所有外块，得到所述较粗界。$u$ 有界时直接用零阶估计。

现对任何大固定阶 $J>j$ 插值，把幂损失改成 $2\rho j/J$。为说明离散情形，可只取同一坐标方向的 $\Delta_1^j$，以下分部已足够。以
$$
             H=\left\lfloor c u (u/R)^{2\rho/J}\right\rfloor
$$
为步长，用 $0,H,\ldots,(J-1)H$ 处的值作离散 Taylor 消元，$c$ 取得足够小。在 $H\ge 1$ 时，得到第 $j$ 阶差分受 $C_J(H^{-j}\sup|F|+H^{J-j}\sup|\Delta_1^J F|)$ 控制，$F=\Delta_{\rm c}^a D^0$，上确界只取到这些点和中间的格点。确实以 $\binom{x}{l}$ 作 Taylor 基、再用 $H^l$ 归一，各列在 $H\to\infty$ 时趋于非退化的 Vandermonde 型表，每个有限 $H\ge1$ 也非退化。$H=0$ 时直接用零阶界。若需混合方向，依次坐标作张量积的 Taylor 逼近，取各坐标次数 $<J$，总余项仍是 $O_J(H^J)$ 乘各轴纯 $J$ 阶差分的上界。取 $J$ 足够大即得 (10)。

按 $u$ 的二进档用光滑分割，分割只读 $i-l$，在相应档可付每次差分 $O(1/u)$。对 Fourier 系数的双和，以同步移动和单端移动分别作离散分部，得对任意充分大固定整数 $a,j$，
$$
   |\widehat D^0_{kp}|
    \lesssim \frac1{(1+|k-p|_\infty)^a}
       \sum_{u\ {\rm 二进}}
          (u/R)^{3-\varepsilon}
                      (1+u|k|_\infty/R)^{-j}
    \lesssim\frac{(1+|k|_\infty)^{-3+\varepsilon}}
                          {(1+|k-p|_\infty)^a}.
$$
$|k-p|_\infty$ 取周期距离。每档至多 $O(nu^3)$ 对位置， Fourier 双和的归一为 $1/(C^3 n)$。结合对称性及 Schur 估计得到 (9)。

## 特征值窗口

取 $P=P_r-P_s$，这里两端都如 (2)。由该式已知 $\operatorname{tr} P H_-\to(\theta_s-\theta_r)L$。小于 $(r/R)^{3+\delta}$ 的特征值至多贡献
$$
                     \operatorname{rank}(P)(r/R)^{3+\delta}
                                  \lesssim(r/R)^\delta\to0 .
$$
令 $Q$ 表 $H_-$ 中大于 $(s/R)^{3-\delta}$ 的谱投影，$E$ 为 $PQ$ 的像投影。由 (1)，$\operatorname{rank}E\le\operatorname{rank}Q\lesssim(R/s)^{3-\delta}$。这部分贡献
$$
 \begin{aligned}
        \operatorname{tr}(PQH_-QP)
          &\le\operatorname{tr}(EPH_-PE)\\
          &\le\operatorname{rank}(E)\|PD^0P\|_{\rm op}
                       +\|H_--D^0\|_1
           \ \longrightarrow 0 ,
 \end{aligned}
$$
末步由 (7)、(9) 取 $\varepsilon<\delta$。余下特征值的总和至少为它们在 $P$ 上的投影迹，得 (3)。

这些必要条件的负谱只涉及同一份自旋图，尤其不要求两份图逐格点耦合。$D^0$ 本身是正矩阵，格点对角较大而任一宏观测试方向都趋零。将这种矩阵的全部迹用有限个宏观特征方向逼近并无依据，排除 W 仍需在增长中的频带上另有估计。
