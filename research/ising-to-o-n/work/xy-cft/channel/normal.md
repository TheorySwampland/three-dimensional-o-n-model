# 整侧真角下固定一圈白噪声的条件总变差

**研究推导，待复核。** 沿用[轴向与面对角](axis.md)的三维自由 XY 在 $\beta_\chi$ 的全格记录。取格点反射 $\vartheta$ 过 $x_1=0$，$\mathcal A$ 为 $x_1\le0$ 的全部真自旋。令 $V_R\in\mathbb R^m$ 为固定有限组体积平方根单位的一圈实读数，允许轴向无迹分量和固定任意多次的面对角分量的线性组合。各空间权连续，紧支于同一个固定正距的前侧盒 $D\subset\{x_1>0\}$，$D_R=RD\cap\mathbb Z^3$。由[全部混合矩](axis.md#联合收敛与正性)有中心高斯极限 $\gamma$，要求其协方差正定。等价地，对任何非零线性组合，在至少一枚轴向或某次面对角的分量上，实际合成的连续空间权非零，这里把轴向系数始终写成无迹向量。

## 结论

无需磁场全格距假设，有
$$
                \boxed{\quad
       \mathbb E\|\mathcal L(V_R\mid \mathcal A)-\gamma\|_{\rm TV}
                                  \longrightarrow0 .
                \quad}                                             \tag{1}
$$
再假设有[非零全格距磁极限](../normalization.md)，$1<q=2\Delta<3/2$，$c_R=R^3 a_R^2$，$a_R^2=\langle s_0^1s_{Re_1}^1\rangle$。任取固定 $t,u\ge0$，在 $D_R$ 同时加下列两份独立计划和私有噪声的报告，给定真自旋后分别产生。

* 所有位置的二维标准高斯加 $\sqrt{t/c_R}\,s_x$。
* 各点以概率 $u/(2c_R)$ 独立保留真角，连每个位置及其精确角度一起给出。

令 $Y$ 为全部这些报告。则
$$
             \boxed{\quad
       \mathbb E\|\mathcal L(V_R\mid \mathcal A,Y)-\gamma\|_{\rm TV}
                                  \longrightarrow0 .
             \quad}                                                \tag{2}
$$
可对 $\mathcal A,Y$ 任作后处理，特别可以只给稀疏的真号表。这里保留整张带噪报告，没有先压到有限个宏观坐标。(2) 不把格点报告的剂量送到无穷，也未把 $\mathcal A$ 换成包围 $D_R$ 的完整外部。

## 条件特征函数

记 $\varphi$ 为 $\gamma$ 的特征函数，固定 $b\in\mathbb R^m$，置
$$
                       C_R=e^{\mathrm i b\cdot V_R}-\varphi(b).
$$
对 (1)，由[真整层 Markov 性](../../ising-ii/plane.md)，
$$
        \mathbb E|\mathbb E[C_R\mid\mathcal A]|^2
                          =\mathbb E[C_R\overline{\vartheta C_R}]
                          \longrightarrow0 .                         \tag{3}
$$
左右白噪声窗互离，故在极限独立。即使未给出磁极限，也可在任一子列先取共同磁极限，右侧总是趋零。

对 (2)，先在未改动的配置上将稀疏角独立作热浴刷新，$Y'$ 记改动后的报告。以 $\nu$ 为两份计划相同但全部读数用纯噪声和独立 Haar 角的参考。令 $L_y(S)$ 为给定真配置时 $Y'$ 的似然。给定 $\mathcal A$ 后，带 $C_R$ 的复测度对参考的密度为
$$
                     h(a,y)=\mathbb E[C_R L_y(S)\mid\mathcal A=a].
$$
用反射和单点积分，
$$
 \mathbb E_{\mathcal A}\int |h(a,y)|^2\,d\nu(y)
     =\mathbb E\!\left[C_R\overline{\vartheta C_R}
             e^{t O_R}\prod_{i\in D_R}
                           \left(1+\frac{u}{2c_R} H_i\right)\right], \tag{4}
$$
其中
$$
      O_R=c_R^{-1}\sum_{i\in D_R} s_i\cdot s_{\vartheta i},\qquad
      H_i=\int (p_i(\theta)-1)(p_{\vartheta i}(\theta)-1)
                                                    \frac{d\theta}{2\pi},
$$
$p_i$ 为[热浴密度](drift.md#热浴替换)。$H_i$ 一致有界，$\sum_i c_R^{-2}=o(1)$，故乘积的对数同 $u\sum H_i/(2c_R)$ 一致相差 $o(1)$。

有
$$
       \left\|c_R^{-1}\sum_{i\in D_R}
                      (H_i-2s_i\cdot s_{\vartheta i})\right\|_p
                   \le C R^{-\epsilon}p^{1-\epsilon}
                          \qquad(p\ge1).                            \tag{5}
$$
逐一按偶点与奇点分组。给定互补类全部真角，同一组中每个位置与镜像是相异点，全部这些点条件独立。$H_i$ 的一次谐波部分正是 $2s_i\cdot s_{\vartheta i}$ 的条件预测，误差给 $C\sqrt p R^{3/2}/c_R$。对二次至 $\lceil\log R\rceil$ 次，每一频率的项是 $2\cos k(\theta_i-\theta_{\vartheta i})$ 的条件预测，用[总荷次数至少三的镜像估计](../risk/mirror.md#估计)及 Jensen，吸收对数损失。更高次用有界邻场的阶乘衰减。即得 (5)。

由[同场重叠](overlap.md#同场镜像)，任一固定常数乘 $|O_R|$ 有一致的指数矩。故 (4) 右侧与
$$
                  \mathbb E[C_R\overline{\vartheta C_R}
                                          e^{(t+u) O_R}]
$$
之差趋零。此式自身也趋零。确实，将 $O_R$ 在两侧分别用相应的块平均替换，块边长 $\ell R$，归一后是有限个磁窗的二次多项式。由[块平均的重叠误差](coupling.md)，对 $q<b_0<3/2$，替换的二阶矩代价至多 $C\ell^{3-2b_0}$，只用固定正隙。可先截断指数至有界 Lipschitz 函数，利用上面的指数矩。一旦固定格块比例，极限中两张互离的白噪声表与全部这些磁窗独立，且各 $C_R$ 有中心化极限。先送 $R$，再送 $\ell$、撤截断即可。

由 (4) 对参考作 Cauchy 得
$$
         \mathbb E|\mathbb E[C_R\mid\mathcal A,Y']|
             =\mathbb E_{\mathcal A}\int |h(a,y)|\,d\nu(y)
                \longrightarrow0 .
$$
现在撤销刷新。保留点集为 $M$，有相邻保留点的概率至多 $CR^3/c_R^2=o(1)$。否则同时刷新 $M$ 保持整格 Gibbs 律。将 $C_R$ 改用刷新后的真样本，变化模至多 $C_b |M|R^{-3/2}$。将高斯报告的信号也改用这一样本，给定原样本与刷新样本时，总变差至多 $C_t\sqrt{|M|/c_R}$。两项平均都趋零，因为 $\mathbb E|M|\le C R^3/c_R$ 及 $q<3/2$。$\mathcal A$ 不变。对依赖 $\mathcal A$ 和全部报告的任意模至多一测试，配对误差相同。故对实际报告也有
$$
                    \mathbb E|\mathbb E[C_R\mid\mathcal A,Y]|
                                \longrightarrow0 .                 \tag{6}
$$

## 保留密度的局部平滑

以下只用实际的高斯和精确真角报告，(1) 时令两者都为空。记 $n=R^3$，取好报告事件
$$
      |M|\le\epsilon n,\qquad
              \max_{i\in D_R}\sqrt{t/c_R}|Y_i^{\rm Gauss}|\le1 .
$$
任意固定 $\epsilon>0$ 时其概率趋一，第二项由高斯尾和单位模给出。取 $v\in\mathbb R^m$ 为单位向量。把 $\sqrt n\,v\cdot V_R$ 写成所有最近邻边及面对角边上 $\cos k(\theta_i-\theta_j)$ 的线性组合。系数一致有界，且有常数 $a>0$ 使对所有充分大的 $R$，至少 $a n$ 条不同边上有一个系数的模至少为 $a$，一致于 $v$。这是因为各实际系数在固定步位移后与相应连续空间权的差一致趋零，面对角的两条方向取相反符号。权的平方和除以 $n$ 在单位球上一致离零。不同面对角方向、轴和频率都是不同的边及谐波。

删去碰 $M$ 的边，$\epsilon$ 取得充分小后仍有至少 $a n/2$ 条。贪心地选出至少 $a' n$ 条，任意两条的端点最大范数距都超过三。给定所选点对外的全部自旋和已有记录，点对之间独立。每一对只受有界邻场、内部的一条可能的最近邻键和报告带来的有界单点场影响，故其密度相对两个 Haar 的积有固定正下界和一致的各阶导数界。在 $\sqrt n\,v\cdot V_R$ 中，该点对的贡献有形式
$$
            \sum_k c_k\cos k(\theta-\phi)+U(\theta)+V(\phi),
                 \qquad \max_k |c_k|\ge a .
$$
$U,V$ 为次数和系数都有界的三角多项式，任何其它所选点对都没有出现在此表达式中。

这样的单对贡献在上述条件律下，特征函数模有统一上界 $\rho(s)$，满足
$$
 \rho(s)\le
 \begin{cases}
   e^{-c s^2},& |s|\le s_0,\\
   1-c_A,&s_0\le |s|\le A,\\
   C |s|^{-\epsilon_0},& |s|\ge1
 \end{cases}                                                       \tag{7}
$$
每个固定 $A>s_0$ 都有 $c_A>0$，$\epsilon_0>0$ 固定。第一项因 Haar 正下界及混合频率非零给出方差下界，且贡献一致有界。第二项由紧性及相位在连通环面上不恒定。第三项可直接用一维 van der Corput 估计。在任何一点至少有某个方向的某阶正阶导数非零，否则由解析性函数为常数。取所有允许的多项式和环面点的紧积，用有限个方向及有限阶覆盖，在每个坐标片内相应导数模有统一正下界。以光滑分片在这些片内沿所选方向积分，一阶时分部积分，高阶用导数下界的振荡积分估计，得到 (7)。

记 $f_R(b)$ 为 $V_R$ 给定 $\mathcal A,Y$ 后的条件特征函数。在好报告事件上，
$$
           |f_R(b)|\le \rho(|b|/\sqrt n)^{a'n}
$$
对每个固定 $b$ 几乎处处成立，即使所选点对依赖 $b$。因此在好事件上 $\int_{|b|>L}|f_R(b)|\,db$ 的上界在先送 $R$ 再送 $L$ 时趋零。确实，小参数段用高斯尾，中段有 $O_A(n^{m/2})$ 的体积乘指数小量。取 $A$ 充分大使 $C A^{-\epsilon_0}<1/2$，末段直接径向积分。

由 (3) 或 (6)，任一固定频率球内的 $|f_R-\varphi|$ 积分在均值下趋零。好事件上作 Fourier 反演，得条件密度与高斯密度的上确界差按均值趋零。在固定空间球中积分，再由原始二阶矩界送球半径至无穷。好事件以外直接用其概率控制总变差。于是得到 (1)、(2)。
