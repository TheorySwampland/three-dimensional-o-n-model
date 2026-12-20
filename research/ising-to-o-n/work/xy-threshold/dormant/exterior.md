# 任意外角的高次谐波与整片外部的一荷预测

取三维最近邻单位圆铁磁，$s_n\to\beta\in[\beta_\chi,\beta_m]$ 为逆温度，$\pi$ 为极限温度的零场自由立方盒热力学极限。令 $D_n$ 为包含越来越大原点邻域的任意有界格点区域，$\gamma_n^\eta$ 为域外自旋全部固定为 $\eta$ 时的域内 Gibbs 核，$\gamma_n^+$ 对应全部零角。以 $o$ 表示原点，写
$$
          M_n=\gamma_n^+(z_o)>0,\qquad z_x=e^{\mathrm i\theta_x}.
$$
固定有限窗 $A$，$\gamma_n^\eta$ 在 $A$ 上相对于乘积概率 Haar 测度的密度记作 $p_n^\eta$。对局部密度按共同转角投影，约定
$$
 {\cal P}_k p(\theta)=\int_0^{2\pi}e^{\mathrm i k t}
                       p(\theta+t\mathbf1)\,\frac{dt}{2\pi}.
$$
因此 $\int z^P{\cal P}_k p=\mathbf1_{\{\sum_x P_x=k\}}\int z^P p$，$\mathcal P_{\ge q}=\sum_{|k|\ge q}\mathcal P_k$。以下研究证明待复核。

## 结论

$M_n\to0$。固定整数 $q\ge2$、$l\ge0$，有
$$
            \boxed{\qquad
       \sup_\eta\|{\cal P}_{\ge q}p_n^\eta\|_{C^l}=o(M_n^q).
            \qquad}                                                   \tag{1}
$$
这一条对任意确定外角都成立。

令 $\sigma_n$ 为任意外角概率，只假设其内区平均律满足
$$
                 \int\gamma_n^\eta\,d\sigma_n(\eta)
                                    \longrightarrow\pi\quad\text{局部}. \tag{2}
$$
则有光滑的复密度 $b_A$，对每个有限 $p\ge1$，
$$
       \boxed{\quad
       \left\|\,\left\|{\cal P}_1p_n^\eta
                     -\gamma_n^\eta(z_o)b_A\right\|_{C^l}
                    \right\|_{L^p(d\sigma_n)}=o(M_n).
       \quad}                                                        \tag{3}
$$
$b_A$ 的总荷一读数恰为[普通系数](../separation.md) $a_P(\beta)$，其它读数为零。负一阶用共轭。条件 (2) 只看未归一的极限态，无相对速度要求。以下是三个特例。

* 取 $s_n=\beta$，$\sigma_n$ 为 $\pi$ 的域外边缘。任意支在 $A$ 的有界可测 $F$ 满足 $F(\theta+t\mathbf1)=e^{\mathrm i t}F(\theta)$ 时，
  $$
   \mathbb E_\pi[F\mid\mathscr F_{D_n^c}]
        =\left(\int F b_A\right)\mathbb E_\pi[z_o\mid\mathscr F_{D_n^c}]
                     +o_{L^p}(M_n).
  $$
  误差对 $\|F\|_\infty\le1$ 一致，可以同时给出**整个**外部。这里 $\mathscr F_{D_n^c}$ 包括所有域外自旋。
* 任意确定外角列，只要其局部律趋于 $\pi$，都有 (3) 中的确定性小量。特别包括全部外角落在同一个闭半圆的情形，半圆可随 $n$ 变化，亦可只要求同一内点合成的场在这个闭半平面内。
* 对 $\gamma_n^+$，(3) 直接以自身磁化归一。若外角落在长度至多 $2\delta<\pi$ 的弧内，则也可在 (3) 中除以实际复磁化 $\gamma_n^\eta(z_o)$ 而得到 $b_A+o(1)$，见[弧内的下界](sector.md)。

(3) 在一般平均情形用最大磁化 $M_n$ 标定。未证明可将其替成实际预测的 $L^p$ 范数，也未假设任意确定外角均满足 (2)。

## 对齐参考

可将域外全部点钉为零角，或只钉其紧邻域内的外层。由马尔可夫性，域内律正是全格取这组同向场、针强趋于无穷的结果。因此[任意同向场](ambient.md#结论)直接给
$$
       \gamma_n^+\to\pi,\qquad M_n\to0,\qquad
       \gamma_n^+(z^P)/M_n\to a_P\qquad\left(\sum_x P_x=1\right).
                                                                    \tag{4}
$$
未带源的固定窗口收敛这里也由内外大盒夹逼得到。把所有外角合成一个共同鬼点 $g$，每条内边以两个方向 $s_n/2$ 作有向箭头展开，约定 $z^P$ 对应散度 $P$。在源 $o-g$ 下归一化的箭头律局部趋于普通单源概率 $\mathcal Q_o$。事实上每个有限组下降阶乘都是 (4) 中的固定移荷比乘以已知边因子，[固定边重数尾](../../switch/visit/mark.md#余荷固定时的边占用矩)给出所有指数矩的一致上界。

还有
$$
                          \gamma_n^+(z_o^2)=o(M_n^2).                 \tag{5}
$$
在[融合系数的 Gram 证明](../coherence.md#融合系数的上半连续性)中用此域的鬼点作新增向量即可。对固定指标之间的 Gram 元用 $\gamma_n^+\to\pi$，对固定指标和鬼点的 Gram 元用 (4)。故新增向量在极限的原闭张成上的正交投影是原来的 $v_\infty$，其范数因[零融合](../zero.md#定理)为一。新增向量平方范数 $1-\gamma_n^+(z_o^2)/M_n^2$ 至多为一，便得 (5)。

给固定有限集 $B$，记 $m_B=\max_{x\in B}\gamma_n^+(z_x)=O_B(M_n)$。对支在 $B$ 的表 $P$，任意 $\sum P_x\ge q\ge1$，有
$$
 \left|\gamma_n^\eta(z^P)\right|
       \le\gamma_n^+(z^P)\le \|P\|_1^q m_B^q .                       \tag{6}
$$
第一步是[任意外角比较](../../continuity/order.md#正边界的极端性与四单位电荷)。第二步取带荷流和独立真空，在和方向选鬼点的一枚指定负腿，必连到某一正腿 $x$。沿这条开迹交换两份流，得到
$$
   \gamma_n^+(z^P)
            \le\sum_{x:P_x>0} P_x\,\gamma_n^+(z_x)\gamma_n^+(z^{P-x}).
$$
这里 $x$ 在表中表示一枚单位正腿，重复 $q$ 次得到 (6)。也见[两团交换](../separation.md#固定局部更改下的短程项)。对每个固定 $P$，若 $k=\sum P_x\ge q\ge2$，则右边还可换成 $o_P(M_n^q)$。由[有限移荷](../../embedding/energy.md#有界电荷的局部换位)，只须验证 $P=ko$。普通点间移荷用固定有限条内边即可，边重数估计不涉及鬼点度数。由[二端递减比](../../os/terminal.md)，$\gamma_n^+(z_o^k)\le \gamma_n^+(z_o^2)^{k/2}$，再用 (5) 即得。负荷反号。

## 在一份复测度中预留箭头

取可随 $n$ 变化的复数外部测试 $|u_n|\le1$。记
$$
 S_n(P)=\frac1{M_n}
     \int u_n(\eta)\gamma_n^\eta(z^P)\,d\sigma_n(\eta),
                   \qquad\sum_x P_x=1 .
$$
证明
$$
                      S_n(P)-a_P S_n(o)\to0.                         \tag{7}
$$
取有限内边集 $L$，包括每条边的两个方向。给定该集的箭头重数 $m$，置
$$
 \begin{aligned}
     w_n(m)&=\prod_{\vec e\in\vec L}
                        \frac{(s_n/2)^{m_{\vec e}}}{m_{\vec e}!},\\
     W_{n,L}&=\exp\left(-s_n\sum_{ij\in L}s_i\cdot s_j\right),\\
     T_{n,L}(m)&=\frac{w_n(m)}{M_n}
       \int u_n(\eta)\gamma_n^\eta
                  \big(W_{n,L} z^{\,o-\partial m}\big)\,d\sigma_n(\eta).
 \end{aligned}
$$
$W_{n,L}$ 删去整组边，$\partial$ 表示散度。对任意固定 $L$，充分大的 $n$ 时总质量为 $S_n(o)$，对更小的边集相容，这是恢复指数边权的绝对收敛展开。把 $u_n$ 换成一且统一用 $\gamma_n^+$，记所得普通单源概率在 $L$ 上的边缘为 $Q_{n,L}$。

在**删边图上**用任意外角比较，先取绝对值再取消删边图的归一化，得到
$$
            |T_{n,L}(m)|\ \le\
      Q_{n,L}(m)\,
      \frac{\int\gamma_n^\eta(W_{n,L})\,d\sigma_n(\eta)}
           {\gamma_n^+(W_{n,L})}.                                    \tag{8}
$$
这里原外角可在同一内点接入不同方向，比较时把每条外边分别对齐即可。(2)、(4) 表明最后的因子对每个固定 $L$ 都趋于一。该步骤不需要在放大的 $L$ 上控制配分比。

沿任意子列再取共同子列令所有固定窗口极限存在。由 (8) 及普通箭头的重数尾控制，各有限边集上极限相容，且复测度的全变差由 $\mathcal Q_o$ 的该边缘支配。于是极限给出 $\mathcal Q_o$ 上的复密度 $h$，$|h|\le1$。可先在柱函数上定义 $L^1(\mathcal Q_o)$ 的有界线性泛函，再取其对偶密度。

对任一有限边集 $J$，给定其它箭头后，普通流在 $J$ 内的权是固定散度下的阶乘边权。极限复测度也服从这一个重采样恒等式。确实把 $L$ 扩到包含接触 $J$ 的所有边，若 $m,m'$ 在 $J$ 外相同且在 $J$ 内散度相同，上式 $T_{n,L}$ 中的积分相同，只剩 $w_n(m),w_n(m')$ 的比。给定的界面与 $o$ 确定了内部散度。对这些式子取极限再扩大 $L$，即得该恒等式。故 $h$ 对每个 $J$ 在 $J$ 外可测到零集，沿递增穷竭成为一个尾变量。由[普通单源尾平凡](../../embedding/association/source-tail.md#结论)，$h$ 只能是常数，即该子列的 $\lim S_n(o)$。

最后给定 $P$，在固定边上安排非负箭头表 $k$ 使 $\partial k=o-P$。在 $T_{n,L}$ 中读
$\prod_{\vec e}(m_{\vec e})_{k_{\vec e}}/(s_n/2)^{k_{\vec e}}$，其中下标表示下降阶乘。降阶后恰得 $S_n(P)$。(8) 允许传递这一矩，极限为 $h a_P$。这证明 (7)。

取测试为固定荷残差的共轭相位，即得该残差除以 $M_n$ 在 $L^1(d\sigma_n)$ 中趋零。由 (6) 一致有界，故全部有限阶均如此。

## 从单词到密度

写 $B$ 为 $A$ 的全部外邻，$K_{s_n}(\theta,\xi)$ 为 $A$ 内给定 $B$ 取值 $\xi$ 时的 Gibbs 概率密度。对任意大固定 $d$，它在 $B$ 上的 Fourier 展开为
$$
  K_{s_n}(\theta,\xi)
     =\sum_{P:\operatorname{supp}P\subset B}
                   k_{n,P}(\theta)e^{\mathrm iP\cdot\xi},
 \qquad
       \|k_{n,P}\|_{C^l(A)}\le C_{d,l}(1+\|P\|_1)^{-d}.
$$
这是紧温度区间上的统一光滑性和逐变量分部积分。由共同转角不变性，
$k_{n,P}(\theta+t\mathbf1)=e^{-\mathrm i t\sum P_x} k_{n,P}(\theta)$。于是 $\mathcal P_{\ge q}p_n^\eta$ 只留 $|\sum P_x|\ge q$ 的项，(6) 和其定表小量逐项求和得 (1)。对 $\mathcal P_1$ 的项用 (7) 后的有限阶均值结论，即得 (3)，其中
$$
                   b_A=\sum_{\sum P_x=1} k_{\beta,P}\,a_P .
$$
这里 $|a_P|\le\|P\|_1$ 由 (4)、(6) 给出。对齐外角确实给出这个密度，故其 $A$ 内 Fourier 读数如前所述。

## 允许逐点指定场强

上述论证还适用于另一种标定。让 $V_n$ 为含越来越大原点邻域的任意有限子图，内边强度 $0\le J_e\le s_n$，在该邻域完全保留原强度。允许在邻域外加任意有限场，方向 $\eta$ 任意，模长由给定的逐点非负表 $H_n$ 控制，表支撑逃向无穷。以全格强度 $s_n$ 加上 $H_n$ 的**同向**场作为参考，$M_n$ 改为其原点磁化，设它为正。则 (1) 和在 (2) 下的 (3) 仍成立。

确实 (4) 直接用[任意同向场](ambient.md#结论)，(5) 证明不变。对 (6) 及删边后的比较，先对齐再增大场和普通边至全格参考，均由 Ginibre 控制。此时 (8) 分子中的 $W_{n,L}$ 仍只改动固定的满强度内边，分母和 $Q_{n,L}$ 同取全格参考，所以其它证明不变。域 $D_n$ 的固定角边界也可用这一形式，但此时全格比较磁化未必等于原来的 $M_n$，故前面直接用了同域对齐比较。

若场在某一共同闭半平面内，或者可逐 $n$ 选取单位方向 $e$，使各场在 $e$ 方向上的负投影绝对值总和一致有界，则 (2) 自动成立。这由[半平面首次触及界](../../lee/phase/exterior.md#共同半平面及其有限偏差)得到。具体地，任意两个固定内点间全部有限径向首达前缀的总权有界，常数由后一点的总入射强度和负投影总和控制。每个固定位点的总入射强度最终不超过 $6s_n$，任意固定步数下的前缀权只用固定内边和该律的局部削弱配分比。沿子列传至局部极限再放开步数，该文[自由闭迹比较](../../lee/phase/exterior.md#用自由闭迹作为参考)在极限温度的 Gibbs 态上给出它只能是 $\pi$。这也核对了前述随 $n$ 改变逆温度及区域时的半圆特例。对满足同一界的外角混合，由逐列成立得到一致性后积分即可。
