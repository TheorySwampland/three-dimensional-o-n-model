# 不对称高斯边与半张连续记录

研究推导，待复核。三维最近邻，$N\ge3$。对一对温度，只记录偶点在一根轴以外的坐标。与[半格的符号比较](../resample/hazard.md)相比，这里直接允许记录有统一的加性误差，包括偶点活动轴振幅任意接近零的情形。若再加一列邻域平方和，可以作不依赖温差的 Lipschitz 临界读数。两种结论均未给出温度不同时真实半表的耦合。

记 $E$ 为偶点集，$O$ 为奇点集，$s_i=(X_i,p_i)$，$X_i$ 是活动轴，$p_i$ 是正交投影。固定正紧区间
$$
       I\subset(0,\sqrt{0.253N}],\qquad
       \lambda,\lambda'\in I,\qquad
       \Delta=\lambda'-\lambda>0,\qquad b=\lambda^2,\quad b'=(\lambda')^2 .
$$

## 两温结论

存在 $a_0>0$，只依赖于 $N,I$。取两张实际原表的任意耦合，其中 $m_*(b')=0$，第二张按平移不变态抽取。令
$$
               D_R=\sum_{i\in E\cap Q_{R+1}}
                            (|p_i'-p_i|-a_0\Delta^2)_+ .
$$
有如下结论，$c_1,C>0$ 可以依赖两温。

* $N=3,\ m_*(b)=0,\ b\in\mathcal D_3$，第一张也取平移不变态。则
  $$
              \boxed{\quad \Pr(D_R\le c_1|Q_R|)
                                     \le C e^{-c_1|Q_R|} .\quad}     \tag{1}
  $$
  不要求第二点发散。
* 任意 $N\ge3,\ m_*(b)>0$，第一张取任一给定磁化方向的有序纯态。则 $\Pr(D_R\le c_1|Q_R|)\to0$。允许磁化平行于 $X$，此时所读的所有坐标均无均值差。

比较时所有奇点原自旋都可任意变化。两个端点没有使用中间温度的相。

## 两端系数

取充分大的 $c$，令
$$
    c_i=c\ (i\in E),\qquad c_j=100/c\ (j\in O),\qquad
    t_i=\sqrt{c/12}\ (i\in E),\qquad t_j=\sqrt{12/c}\ (j\in O).
$$
记 $u_i^2=c_i-6t_i^2>0$。每条边报告
$\lambda(t_i p_i+t_j p_j)+\xi_{ij}$，每个点另报 $\lambda u_i p_i+\zeta_i$，所有噪声为独立标准 $(N-1)$ 维高斯。各报告乘上本点的系数 $t_i$ 或 $u_i$ 再相加，记其长度为
$$
        z_i(\lambda)=\left|\lambda\left(c_i p_i+\sum_{j\sim i}p_j\right)
                      +g_i\right|,\qquad
        g_i=t_i\sum_{j\sim i}\xi_{ij}+u_i\zeta_i .                   \tag{2}
$$
给定报告，活动标量 $S_i=\lambda X_i$ 的条件规格为各点球面先验受垂直场 $\lambda z_i(\lambda)$ 倾斜后的投影，另有作用
$$
                  \sum_{ij}S_i S_j+\tfrac12\sum_i c_i S_i^2 .
$$
事实上逐边补平方，$t_it_j=1$ 正好消去所有垂直相互作用。每个点补出的 $-\lambda^2 c_i |p_i|^2/2$ 给出上述自项。接触盒的边也这样处理，盒外纵边界按原值取。候选试验把 $\lambda,z_i(\lambda)$ 换成 $l,z_i$，仍保留 $c_i$。用自由盒或外值 $+l$ 的正边界盒，另允许均匀场 $0\le h\le1$ 作用于 $S$。

由[高精度比较 (1)](precision.md#结论)，当 $c$ 充分大时，两份试验的所有非负系数单项矩满足
$$
     z_i'-z_i\le B_i(l'-l),\qquad
     B_i=\begin{cases}
             c+\kappa\sqrt c &i\in E,\\
             6.5 &i\in O
          \end{cases}
     \quad\Longrightarrow\quad
            \langle F\rangle_{l',z'}\ge\langle F\rangle_{l,z},
                    \qquad l'\ge l.                                 \tag{3}
$$
偶点所需的 $A$ 可取 $6\max I+1$，正外界只占原有邻边。奇点用[不计自项的方差估计](vertical.md#所有维数的激活余量)，在 $N\ge3$ 有
$$
     H\frac{1+\gamma(H)}{1-\gamma(H)}
      \ge \tfrac{3\sqrt3}2(N-1)>6.5\,(0.253N).
$$
这里 $H=l z_i$，$\gamma(H)=H m_N'(H)/m_N(H)$，$m_N=(\log\Phi_N)'$。这使 $l^2 V_N(l z_i)$ 非降，$V_N(H)=m_N(H)/H$，故[标量方差比较](../resample/moment.md#结论)可用，奇点自项是固定的非负二次式。由对 $h$ 积分，(3) 也比较自由盒的外场增压
$$
       P_R(l,z;h)=|Q_R|^{-1}
              \log\left\langle e^{h\sum_{Q_R} S_i}\right\rangle_{l,z;0}.
$$

## 在真实参数处的读数

以下固定 $c$。令 $z=z(\lambda)$，先将这列数保持不变。对候选 $v>\lambda$，$v^2 V_N(v z_i)$ 至少为原值的 $v/\lambda$ 倍，因为 $m_N$ 递增。故该试验支配垂直场仍为 $\lambda z_i$、活动尺度平方为 $\lambda v$ 的试验。$v<\lambda$ 时反向。自项系数 $c_i/2$ 不变。

在 $m_*(b)=0,\ N=3$，沿用[高斯探测器的中间核比较](../resample/detector.md#中间核与原记录)。上述固定垂直场的中间核改变活动尺度时，振幅配分中的自项变为
$\exp(\sum_i c_i\lambda v |X_i|^2/2)$，其比值沿与符号配分相同的方向单调。因此所有固定 $c_i>0$ 都适用该比较，且这里无需大记录标记。对每个固定 $v<\lambda$，自由二点的记录平均有正指数质量，正边界盒中心均值平均趋零。对每个固定 $v>\lambda$，若 $b\in\mathcal D_3$，则正极限均值在两色点上的期望均严格正。用到的是该文引入的[真实符号弱侧](../resample/decay.md#结论)和[强侧](../resample/order.md#结论)，两边符号键系数分别严格小于、大于 $b$。在 $v=\lambda$ 记录平均的正极限均值为零，若 $b\in\mathcal D_3$ 则记录平均的自由磁化率无穷。这里端点无磁化也可由下一段直接得到。平均自由二点在端点的辨认采用[同一探测器的端点论证](../resample/detector.md)，只要求正确的条件核及正极限均值为零。

任意 $N\ge3$、真实参数处，在平移遍历的零场态取磁化向量 $m_*(b)v_0$。则正边界盒均值的空间平均几乎处处趋于 $\lambda m_*(b)|(v_0)_X|$。这是[由标量条件核恢复纵磁化](../../../ising-to-o-n/work/phase-diagram/freeze.md#二从标量模型恢复纵磁化)的同一证明。下界用全正边界支配任意外界的均值绝对值，真实盒均值作条件期望。上界将该文恢复横向平均的线性统计换成
$$
     \frac1{|Q_R|}\sum_{i\in Q_R}
                     \frac{\lambda u_i p_i+\zeta_i}{\lambda u_i} .
$$
这正是原横向平均加独立高斯，方差 $O_c(|Q_R|^{-1})$。原条件密度的边界代价仍为 $e^{O(R^2)}$，故该文的压强指数矩上界保持。这里取偶子格平移作遍历平均。按 [Barez 定理 1、2](https://hexagonmath.org/pdf/2612.07648v1#page=1)，在本题的各向同性三维最近邻模型，有限指数子格不变的零场 Gibbs 态平移不变，平移遍历态在此子格下也遍历。后一条也可将子格遍历分解用于 Gibbs 态，再用原平移遍历性得到。独立噪声是混合过程。正边界盒平均的极限也等于两色正极限单点期望的平均，由正极限下界和距边界足够远处各取固定小盒上界即可。

若 $m_*(b)>0$ 且 $(v_0)_X=0$，固定报告的 $v>\lambda$ 试验也有严格正的正极限均值。把原自旋朝 $X$ 旋转小角度 $\varphi$，保留噪声，则报告长度变化至多 $\lambda(c_i+6)\varphi$。取 $\varphi>0$ 使这些变化皆不超过 $B_i(v-\lambda)$，由 (3) 及上一段，正边界空间平均的下限至少 $\lambda m_*(b)\sin\varphi$。若 $(v_0)_X\ne0$，单用 (3) 即可。

## 不读奇点时的平方误差

在 (2) 两份试验共用噪声。记 $e_i=(|p_i'-p_i|-a_0\Delta^2)_+$，$i\in E$。偶点用逐项三角不等式，奇点只读邻接偶点，分别得到
$$
 \begin{aligned}
 z'_i-z_i&\le c\Delta+c\lambda' a_0\Delta^2
                       +12\max I+c\lambda'e_i &&(i\in E),\\
 z'_j-z_j&\le 6\Delta+6\lambda'a_0\Delta^2
                 +200(\max I)/c+\lambda'\sum_{i\sim j}e_i &&(j\in O).
 \end{aligned}                                                       \tag{4}
$$
取 $c=D^2/\Delta^2$，先把 $D$ 取充分大，再把 $a_0$ 取充分小。这样在去掉 $e$ 项后，右侧分别至多是 $(c+\kappa\sqrt c/2)\Delta$ 和 $6.25\Delta$。令 $v=\lambda+\eta\Delta,\ v'=\lambda'-\eta\Delta$，对当前两温取充分小的 $\eta>0$，则这些量仍小于 $B_i(v'-v)$。由 (3) 降低第二列记录的超额，再对每个配分的对数用垂直场的 Lipschitz 界，得
$$
               P_R(v',z';h)\ \ge\
                    P_R(v,z;h)-C_c D_R/|Q_R| .                       \tag{5}
$$

在 (1) 的条件下，第一份的平均增压至少 $c_2 h-C/R$，用正极限均值和两次去边即可。第二份至多 $C h^2$，用弱侧指数衰减和[条件标量的 GHS](../disorder/tangle.md#模型与结论)。取充分小的固定正 $h$，两者相隔固定正量。对各自的真实表用[固定误差的体积集中](../resample/smear.md#体积集中与小损失)，这里每条边和每点独立高斯的影响只改变常数 $C_c$。故 (5) 给 (1)。

在第一份有序的情形，第一份增压以趋一概率至少 $c_2 h-C/R$，仍由正极限均值的空间平均得到。第二份用 (3) 放大至真实参数，由 $m_*(b')=0$ 知其平均增压为 $o(h)+O(1/R)$。具体地，先用正边界，再在内点放大到固定小盒的正边界均值，对场从零到 $h$ 积分。先取小盒充分大，再取 $h$ 充分小，用的正是端点正均值为零。第二份仍有体积集中，于是得到所述依概率结论。

## 另加一列邻域平方和

现在只在偶点读数，允许保留
$$
          P=(p_i)_{i\in E},\qquad
          W_j=\left(\sum_{i\sim j}X_i\right)^2,\quad j\in O .
$$
第二列不给出任何单个 $X_i$ 的符号。固定取充分大的 $c$，不再随温差改变。给任何 $|p_i|\le1,\ 0\le W_j\le36$，在候选 $l\in I$，各奇点独立补一份 $p_j(l)$。具体在单位球面上取密度正比于
$$
       \exp\left(l^2\sum_{i\sim j}p_i\cdot p_j\right)
                         \cosh(l^2\sqrt{W_j} X_j),
$$
只用其垂直坐标。给定实际的偶点原自旋，奇点为独立的球面线性倾斜，积分掉 $X_j$ 的符号后正得到上式。因此在 $l=\lambda$，只给定两列数值也是这一乘积条件律，代入 (2) 有完整的真实报告边缘。

可用共同随机数使每个 $p_j(l)$ 同时关于 $l,W_j,(p_i)_{i\sim j}$ 有一致的 Lipschitz 常数。给一个构造。将单点归一密度记为 $f$，在上述紧参数集上一致光滑且有严格正下界，$\cosh$ 的幂级数保证在 $W_j=0$ 也如此。在球面解零均值的 $-\Delta u=f-1$，其解对参数光滑，例如在球谐级数中除以非零特征值即可，反复作用球面 Laplace 算子给出与任意固定阶导数相容的一致快速衰减。对 $0\le t\le1$ 用向量场 $\nabla u/(1-t+t f)$ 推动均匀随机点。连续性方程给时刻 $t$ 的密度 $1-t+t f$，而有界的一阶导数给轨道关于参数的统一 Lipschitz 界。

以同一高斯噪声构造 $z(l;P,W)$。由 (2) 和上一界，固定两列时 $z_i$ 关于 $l$ 的速度在 $i\in E$ 至多 $c+C$，在 $i\in O$ 至多 $6+C/c$。这里和下式 $C$ 与 $c$ 无关。固定 $l$ 时，设 $D_P,D_W$ 为两列差的最大范数，则
$$
      |z_i(l;P',W')-z_i(l;P,W)|
       \le\begin{cases}
            C(cD_P+D_W) & i\in E,\\
            C(D_P+D_W/c) & i\in O .
         \end{cases}                                                 \tag{6}
$$
因而取 $c$ 充分大后，每条曲线均可用 (3)，并且关于 $l$ 留下两色各至少 $\kappa\sqrt c/2$、$1/4$ 的速度余量。

若 $l>\lambda$，可选 $v\in(\lambda,l)$ 充分接近 $\lambda$，使 $z_i(l;P,W)-z_i(\lambda;P,W)\le B_i(l-v)$。由 (3)，候选试验支配 $(v,z(\lambda;P,W))$ 的固定记录试验。$l<\lambda$ 时反向。于是对于几乎每张真实半表，条件下几乎每条曲线满足以下结论。

* 在 $N=3,\ m_*(b)=0,\ b\in\mathcal D_3$，标量冻结磁化临界点恰为 $\lambda$，端点无磁化，弱侧具有正指数质量。
* 任意 $N\ge3$，原态为有序定向纯态且活动轴与磁化方向正交，标量冻结磁化临界点也恰为 $\lambda$，端点无磁化。

均只在 $I$ 内断言。确实固定记录试验的正极限均值一处为正就沿所有边传递，故由两色平移的遍历性，正期望给几乎处处有序。弱侧指数界由记录均值界及 Borel–Cantelli 得到。先取可数稠密参数再用 (3) 即有同时结论。

## 有限盒温标

取 $N=3,\ m_*(b)=0$，$h_R=R^{-1/2}$。用上述共同随机数，每份试验先取
$$
    \inf\big\{l\in I:P_R(l,z(l;P,W);h_R)\ge h_R^{3/2}\big\}
$$
再平均掉构造中的全部随机数，记为 $\Theta_{R,c}(P,W)$，空集的下确界用 $\max I$。此量只读 $Q_{R+1}$ 的偶点和 $Q_R$ 中奇点对应的 $W$。有
$$
 \boxed{\begin{aligned}
      |\Theta_{R,c}(P',W')-\Theta_{R,c}(P,W)|
            &\le C(\sqrt c\,D_P+D_W/\sqrt c),\\
       \Pr\{\Theta_{R,c}<\lambda-\epsilon\}&\longrightarrow0,\\
       b\in\mathcal D_3\quad&\Longrightarrow\quad
                    \Theta_{R,c}\to\lambda\quad\text{依概率}.
 \end{aligned}}                                                       \tag{7}
$$
首式用 (6) 除以各色速度余量，先对共同随机数逐份比较。后两式按[有限盒校准](../resample/calibration.md#冻结温度的两侧)，固定误差时用上节的 $v$ 将 $l=\lambda\pm\epsilon$ 夹到固定记录试验。弱侧的平均增压至多 $C h_R^2$，强侧几乎处处最终至少 $c_2 h_R$，使用 $R^{-1}=o(h_R)$。再用有界性平均随机数。

例如若 $I$ 的内部全为三分量无磁化发散参数，在有限偶周期 $L$ 记
$$
     T_j=\sqrt{W_j+\left|\sum_{i\sim j}p_i\right|^2},\qquad
     Y_j=T_j m_N(\lambda^2 T_j),\quad j\in O .
$$
对任一支于内部的非负光滑紧支测试 $\psi$，有精确积分极限
$$
      \lim_{R\to\infty}\lim_{L\to\infty}
            \int_I 2\lambda\psi(\lambda)
               \operatorname{Cov}_{\lambda^2,L}
                 \left(\Theta_{R,c},\sum_{j\in O}Y_j\right)\,d\lambda
                       =\int_I\psi(\lambda)\,d\lambda .             \tag{8}
$$
事实上给定偶点，原总边能的条件均值就是 $\sum_{j\in O}Y_j$。$\Theta_{R,c}$ 不含原参数，故被积式是 $\psi$ 乘有限周期平均的总导数。分部后按周期局部极限和 (7) 即得。该式没有预设发散区间存在，也没有排除这种热响应。
