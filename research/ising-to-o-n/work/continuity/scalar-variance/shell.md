# 零场标记势的空间均值及外壳能量衰减

取[有序 XY 的零场纯态](potential.md)，沿用那里的 $x_i,y_i,v_i$。取 $R\ge1$ 为整数，$|f_i|\le1$，支撑于 $Q_R=[-R,R]^3\cap\mathbb Z^3$。记第一色的[短程扣除势](potential.md)为
$$
     U_i=U_i(f)=\frac{1}{R^2 x_i}\sum_k
                       (K^1_{ik}-a_i a_k C^\sigma_{ik})f_k .
$$
对无向最近邻边 $e=\{i,j\}$ 写
$$
      A_{ij}=\beta y_i x_j,\qquad c_e=A_{ij}+A_{ji},\qquad
                         |\nabla_e U|=|U_j-U_i|.
$$
以下距离取最大范数。常数只依赖温度与指定指数。取 $L=D R$，实数 $D\ge1$。

**结论。** 每个 $\epsilon>0$ 有
$$
 \boxed{\qquad
      \mu\sum_{i\in Q_L}|U_i|^2\le C_\epsilon R^3 D^{8/5+\epsilon}.
       \qquad}                                                      \tag{1}
$$
还有固定 $\eta>0$ 使
$$
 \boxed{\qquad
   \mu\!\!\sum_{\substack{e=\{i,j\}\\L\le |i|\le 2L}}
        c_e |\nabla_e U|^2\le C R D^{-\eta},
             \qquad 1\le D\le R^{21/10}.
       \qquad}                                                      \tag{2}
$$
可取 $\eta=1/100$。外壳取任一端点落在所列区间的边即可。第二色同样成立，且按[有效电阻绕行 (2)](../stem.md)，左侧也可换成 $\mu\sum|\nabla_e U|^2/D_e$。这时外壳向两边扩大固定距离后用 (2)，可在原厚度估计中改掉固定倍数的半径。

主要难处在输运算子的反对称项。先将随机电阻大的边在空间上分组，得到电阻乘以标记势平方的估计。坏孔中的替换误差另用高于 $5/4$ 的梯度可积指数支付。

## 一、两种空间梯度及局部高矩

以下 $\langle\cdot\rangle_L$ 表示在 $Q_{C L}$ 上求和后除以 $L^3$，$C\ge1$ 是任意所需的固定常数。对边求和时以各正方向各计一次，可以扩大 $C$。置
$$
                      \xi=R/L^3=R^{-2}D^{-3}.
$$
由[标记势的矩及能量](potential.md)和[小磁化的负次幂](../macro-potential.md#随机势在空间上的紧性)，
$$
      \sup_z\mu|U_z|^q\le C_q\qquad(1\le q<\infty),\qquad
                 \mu\sum_e c_e|\nabla_e U|^2\le C R .              \tag{3}
$$
说明第一式从盒平均到单点。核 $K^1_{ik}-a_i a_k C^\sigma_{ik}$ 逐项非负，取单点源即可。可用全 $Q_R$ 的源支配。对指定 $z$ 和每个 $w\in z+Q_R$，将 $z$ 移到 $w$，平移后源的支撑都在 $Q_{2R}$ 里。用 $Q_{2R}$ 上的全一源及其 $2R$ 定标支配，只付四倍。对 $w$ 平均即可用任意平移盒的矩估计。下文先取 $0\le f_i\le1$，最后对正负部分相加。

取[保留集及填满块](../road.md#三保留集合上的空间能量)的代表 $\pi(i)$，置 $\widetilde U_i=U_{\pi(i)}$。每个代表处 $x_{\pi(i)}\ge\lambda>0$，$|\pi(i)-i|$ 及每个代表的原像数有一致的拉伸指数尾。由该页 (11) 有平移协变的 $W_e\ge1$，具有一致的全部有限阶矩，使
$$
        \sum_e|\nabla_e\widetilde U|^2/W_e
                       \le C\sum_e c_e|\nabla_e U|^2 .
                                                                    \tag{4}
$$
零场时该页的小磁化估计可直接用[零场次高斯界](projection.md)及相同的几何证明。另有不同的权 $D_e\ge1$，满足
$$
    \sum_e|\nabla_e U|^2/D_e\le C\sum_e c_e|\nabla_e U|^2,\qquad
    \sup_e\mu D_e^p<\infty\quad(p<7/4)
                                                                    \tag{5}
$$
及[分离边的同时尾界 (7)](../stem.md)。注意 (5) 不涉及代表替换。

于是 $\widetilde U_i$ 也有一致的任意阶单点矩。确实对可能的代表位移 $z$ 使用 (3) 的两倍阶数及位移概率平方根，再求和。对 $1<q<14/11$，由 (5)、
$q/(2-q)<7/4$ 和 Hölder 得
$$
      \mu\langle|\nabla U|^q\rangle_L\le C_q \xi^{q/2},\qquad
      \mu\langle|U-\widetilde U|^q\rangle_L\le C_q \xi^{q/2}.         \tag{6}
$$
第二项的证明如下。对每个固定位移 $z$ 取一条长度 $O(1+|z|)$ 的确定路径。在 $\pi(i)=i+z$ 的事件上按此路求和，取 $q$ 次方后至多付路径长度的 $q-1$ 次方乘每边的 $q$ 次方。每个固定位移步 $i\mapsto e(i)$ 在空间中重数有界，对 $|\nabla_{e(i)}U|^q$ 用稍大的 $q'<14/11$ 次方与位移事件的概率作 Hölder。第一式可在任意平移后的盒中用，因为 (3) 给全格能量界。由拉伸指数尾，余下关于 $z$ 的和收敛。

以下两种带小损失的推论会用于不同位置。若 $V_e\ge0$ 是有一致全部有限阶矩的权，允许依赖 $R,D$ 及全环境，则
$$
 \begin{aligned}
 \mu\big\langle V_e (|\nabla_e U|^2+|U_i-\widetilde U_i|^2)\big\rangle_L
                    &\le C\xi^{63/100}\qquad (i\in e),\\
 \mu\big\langle V_e |\nabla_e\widetilde U|^2\big\rangle_L
                    &\le C_\epsilon\xi^{1-\epsilon}\qquad(0<\epsilon<1).
 \end{aligned}                                                      \tag{7}
$$
第一式取 $63/50<q<14/11$，将 $63/50$ 次幂交给 (6)，其它幂和 $V$ 用高矩。第二式取 (4) 左侧单项的 $1-\epsilon$ 次方，其余用 $W$、$\widetilde U$、$V$ 的高矩。这些论证只要求有界于所需的有限多个高矩。

## 二、对称性与空间插值

置 $L'=\lceil C L\rceil$。由扣除核的对称性，
$$
     \sum_{i\in Q_{L'}} x_i U_i
          =\frac{(L')^2}{R^2}\sum_{k\in Q_R} f_k x_k U^{[L']}_k ,
$$
其中 $U^{[L']}$ 为尺度 $L'$ 的全盒源势。由 (3) 的单点矩，得
$$
                \|\langle x U\rangle_L\|_q\le C_q/D
                                 \qquad(1\le q<\infty).             \tag{8}
$$
特别地，用任意小的 $\epsilon>0$，
$$
              \|\langle\widetilde U\rangle_L\|_q
                                     \le C_{\epsilon,q}D^{-1+\epsilon}.
                                                                    \tag{9}
$$
确实，代表落在两倍大盒中的项，按代表点整理后至多为
$\lambda^{-1}L^{-3}\sum_j n_j x_j U_j$，其中 $n_j$ 是原像数，$j$ 遍历扩大盒。对空间先用 Hölder，以 $x_j U_j$ 作权分成原总量的 $1-\epsilon$ 次幂和带 $n_j^{1/\epsilon}$ 的总量的 $\epsilon$ 次幂。再对概率用 Hölder、(8) 及全部固定阶矩。代表落在更远处的项，由位移尾和 (3) 给拉伸指数小的误差。

现在对 $\widetilde U$ 用离散 Sobolev–Poincaré。取 $p<2$ 充分近二，$r=3p/(3-p)>2$，$\theta=r/(2r-2)$，则
$$
 \begin{aligned}
     \langle\widetilde U^2\rangle_L
      &\le C_p\langle\widetilde U\rangle_L^2
       + C_p\langle\widetilde U\rangle_L^{2(1-\theta)}
                   \left(L^2\langle|\nabla\widetilde U|^p
                                             \rangle_L^{2/p}\right)^\theta ,\\
     \langle|\nabla\widetilde U|^p\rangle_L^{2/p}
      &\le\langle|\nabla\widetilde U|^2/W\rangle_L
                  \langle W^{p/(2-p)}\rangle_L^{(2-p)/p}.
 \end{aligned}
$$
第一式用 $1/2=(1-\theta)+\theta/r$ 的空间插值。格点不等式可在各单位立方体分成固定数目的单纯形后用分片仿射延拓得到，常数不依赖盒长。第二式末因子有全部有限阶矩。对第一式取期望，将能量的 $\theta$ 次幂按 Hölder 降到 (4) 的一阶量，其余因子用高矩及 (9)。注意 $L^2\xi=1/D$。取 $p\uparrow2$ 时 $\theta\downarrow3/5$，故
$$
              \mu\langle\widetilde U^2\rangle_L
                                \le C_\epsilon D^{-7/5+\epsilon}.   \tag{10}
$$
同一结论对 $U$ 成立，因为 (7) 首项给的 $\xi^{63/100}\le D^{-189/100}$ 更小。这就证明 (1)。

## 三、在大电阻边上读取代表点势

对任意有一致全部有限阶矩的非负 $V_e$ 和任意固定格点偏移 $a$，若 $i$ 是 $e$ 的某个端点，则
$$
                \mu\langle V_e D_e\widetilde U_{i+a}^2\rangle_L
                                          \le C D^{-11/10}.         \tag{11}
$$
这是按电阻大小再分组的一步。若直接对 $D_e$、$\widetilde U_i^2$ 用概率 Hölder，(10) 的衰减幂不足。

令 $\gamma=8/5$，$2\le t\le t_0:=\xi^{-1/\gamma}$。以边长
$l=\lceil t^{\gamma/3}\rceil$ 的不交立方块平铺，故 $l\le 2L$。对块 $Q$ 记 $N_Q$ 为以该块格点为起点、向正方向且满足 $D_e>t$ 的格边总数。则
$$
                  \|N_Q\|_p\le C_p\log^3(2t)\qquad(1\le p<\infty).
                                                                    \tag{12}
$$
事实上按三个方向和起点三个坐标模 $\lceil\log t\rceil+3$ 分组。在同组内任意不同格边相距至少 $\log t$，由[同时尾界 (7)](../stem.md)，取其中 $j$ 条的联合概率上界为 $C_j t^{-\gamma j}$。第 $j$ 个下降阶乘矩至多 $C_j l^{3j}t^{-\gamma j}\le C'_j$。先取到所需的整数阶，再对各组用三角不等式即证。

每个块略扩大为同心的固定倍数块 $Q^+$，大小只需覆盖 $i+a$。有三维格点估计
$$
          \max_{i\in Q^+} \widetilde U_i^2
               \le C l^{-3}\sum_{Q^+}\widetilde U_i^2
                             + C\sum_{e\subset Q^+}|\nabla_e\widetilde U|^2 .
                                                                    \tag{13}
$$
例如对 $\widetilde U$ 减去该块平均，在该块用 $2$ 到 $6$ 次幂的 Sobolev–Poincaré，再用计数测度下的六阶范数控制最大值。这里第二项没有 $l$ 的幂。

先不带 $V$，把每块的 (13) 乘 $N_Q$ 求和。第一项的代价 $l^{-3}\le t^{-\gamma}$，其余按位置保留 $N_Q$ 的权。由 (10)、(12) 和单点高矩，
$$
  \mu\left\langle\mathbf1_{\{D_e>t\}}\widetilde U_{i+a}^2
                \right\rangle_L
    \le C_\epsilon t^\epsilon\big(
                t^{-\gamma} D^{-7/5+\epsilon}+\xi^{1-\epsilon}\big). \tag{14}
$$
具体地，$Q^+$ 有一致有限重数，所有所用位置都在 $Q_{C' L}$。在第一项保留 $\widetilde U^2$ 的略低于一次的幂交给 (10)，余下用 Hölder 及高矩吸收。第二项用 (7) 的末式，其中权取覆盖该边的 $N_Q$ 之和除以 $\log^3(2t)$。所有对数均可并入 $t^\epsilon$，各处先取小于所需精度的损失。现在加入 $V_e$，同样对 (14) 用一次略低于一次幂的 Hölder，其余用高矩，仍得到 (14) 右侧，允许重新选择小损失。

对 $D_e\le2$ 直接用 (10)。对 $2\le t\le t_0$ 为二次幂的各组 $t<D_e\le2t$，将 (14) 乘 $2t$ 求和。若 $D_e>t_0$，用 $D_e$ 的略高于 $\gamma$ 阶矩及 $V_e,\widetilde U_{i+a}$ 的高矩，代价至多为 $C t_0^{1-\gamma}$。合并得到
$$
    \mu\langle V_e D_e\widetilde U_{i+a}^2\rangle_L
               \le C_\epsilon\left(D^{-7/5+\epsilon}
                              +\xi^{1-1/\gamma-\epsilon}\right).
$$
$t_0<2$ 时只用高矩即可。由 $\xi\le D^{-3}$ 及
$3(1-1/\gamma)=9/8>11/10$，取足够小的 $\epsilon$ 即得 (11)。

## 四、把反对称流写成空间散度

写 $e_\alpha$ 为正坐标单位向量，置
$$
      j_i^\alpha=A_{i+e_\alpha,i}-A_{i,i+e_\alpha}
        =\lambda_t[\beta\sin(\theta_{i+e_\alpha}-\theta_i)] .
$$
存在平移协变且有一致全部有限阶矩的实随机变量 $T_i^{\alpha k}$，满足
$$
          j_i^\alpha=\sum_{k=1}^3(T_i^{\alpha k}-T_{i-e_k}^{\alpha k}).
                                                                    \tag{15}
$$
确实[角流的次高斯界](../decouple.md#联合极限与散度)也适用于固定角边界，见[边界条件的说明](bridge.md#识别可测的磁场)。经条件 Jensen，任意有限支撑实系数的一列 $j^\alpha$ 的线性组合，$p$ 阶范数至多为系数平方和根乘 $C_p$。故可以对平方可和的核定义卷积。用格点正 Laplace 算子 $6-\sum_{\pm k}\mathsf T_{\pm e_k}$ 的格林核 $G$，取
$$
          T^{\alpha k}=\big(G(\cdot)-G(\cdot+e_k)\big)* j^\alpha .
$$
核的 Fourier 乘子为
$(1-e^{\mathrm i p_k})/\sum_l |1-e^{\mathrm i p_l}|^2$，其模平方近零至多 $C/|p|^2$，在三维可积。施以 (15) 的差分和得到单位乘子，证明 (15)。

## 五、壳的能量式

可取 $D\ge8$，其它情形用 (3)。令 $\phi_i$ 为非负光滑空间截断，在目标壳及其最近邻为一，支撑于 $L/2\le |i|\le 4L$，一阶、二阶格差分别为 $O(L^{-1})$、$O(L^{-2})$。用[短程扣除 (4)](potential.md#一条件协方差消去非局部源)及其伴随式得
$$
 \mu\sum_{i,j}\phi_i A_{ij}|U_i-U_j|^2
    =\frac2{R^2}\sum_i \phi_i\mu(v_i\eta_i U_i)
      -\mu\sum_{i,j} A_{ji}(\phi_i-\phi_j) U_i^2 .                 \tag{16}
$$
严格地说，先在全格齐次正场使用 $2U_i(BU)_i-(BU^2)_i$，保留 $q_iU_i^2$ 和 $q'_i\phi_i U_i^2$ 带来的吸收项，再固定 $R,L$ 令场趋零。[标记核的零场传递](potential.md#五零场的实际标记路)和固定组符号矩的局部重加权适用于这里的有限和。由[源的尾界 (5)](potential.md)与 (3)，右侧首项至多 $C R^{-2} L^3 e^{-c L^{1/4}}$，可略。

最后一项合并同一条无向边 $i,j=i+e_\alpha$，括号成为
$$
       (\phi_i-\phi_j)\left[\tfrac12 c_e(U_i^2-U_j^2)
                            +\tfrac12 j_i^\alpha(U_i^2+U_j^2)\right].
$$
在反对称流上用 (15) 作分部积分，格差作用在 $\phi_i-\phi_j$ 或 $U_i^2+U_j^2$。因此最后一项绝对值至多为
$$
  C L\,\mu\langle V_i U_i^2\rangle_L
    + C L^2\,\mu\langle V_e|\nabla_e U| (|U_i|+|U_j|)\rangle_L ,   \tag{17}
$$
其中权 $V_i,V_e$ 为常数加有限个有界位移处 $|T|$ 之和。第一项由 (1) 与高矩至多 $C R D^{-7/5+1+\epsilon}$。第二项把两个端值先换成代表值。由 (5)、(11) 和 Cauchy，代表值的代价至多
$$
         C L^2 \xi^{1/2}D^{-11/20}= C R D^{-1/20}.
$$
替换误差由 (7) 首式和 $2xy\le x^2+y^2$ 至多为
$$
     C L^2\xi^{63/100}
          = C R\, R^{-13/50}D^{11/100}
          \le C R\,D^{-13/105+11/100}.
$$
最后一步用了 $D\le R^{21/10}$，而 $13/105-11/100>1/100$。代回 (16)，得到 (2)。

这也指明了 $7/4$ 阈值的用途。未带权的差和代表替换误差要能取严格高于 $5/4$ 的指数，才能在外半径略高于 $R^3$ 时仍节省一个正幂。用分离边稀疏性处理 (11) 时，只需一个严格高于 $3/2$ 的指数。
