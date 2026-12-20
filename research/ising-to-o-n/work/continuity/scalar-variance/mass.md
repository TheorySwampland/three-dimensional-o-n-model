# 有序 XY 弱场的二阶矩一致可积与唯一预解核

取三维最近邻 XY 的固定有序温度，沿单位向量 $e$ 施加均匀场 $he$，$0<h\le1$。用[有序弱场](../../lee/resolvent.md)的自由穷竭极限 $\nu_h$ 及同一组输入。记零场正向磁化为 $m>0$，$M(h)=\nu_h(e\cdot s_0)\ge m$，$Y_i=e^\perp\cdot s_i$，$K_h(i-j)=\nu_h(Y_iY_j)$，$|x|=|x|_\infty$。特别使用
$$
  K_h\ge0,\qquad h\sum_x K_h(x)=M(h),\qquad
  h^2\sum_x |x|^2 K_h(x)\le6\rho(h)\le6\beta .                       \tag{1}
$$
最后一式是[齐次场刚度](../../lee/stiffness.md)在三个坐标上的二阶矩式。

**定理。** 存在 $C_\beta<\infty$，使所有 $R\ge1$ 有
$$
 \boxed{\qquad
   h^2\sum_{|x|\ge R}|x|^2 K_h(x)
                       \le C_\beta \min(1,(hR^2)^{-1/4}).
       \qquad}                                                      \tag{2}
$$
故终点律 $hK_h(x)/M(h)$ 下 $h|x|^2$ 一致可积。由[二阶矩亏损中的等价判据](../../lee/defect.md#全序列的一致可积判据)，[弱场定理](../../lee/resolvent.md)的每个子列算子都等于
$$
                            D=-(\rho/m)\Delta .
$$
因此在所引定理的正轮廓 $a$ 下，横向极限沿全部尺度具有协方差 $m(-(\rho/m)\Delta+a)^{-1}$。此结论处理的是弱场二阶矩的大位移端，未据此认定严格零场的横向振幅等于 $m^2/\rho$。

与[带对数的预测估计](screen.md)相比，这里只与一份确定的磁源作一阶配对。[带终点标签的角度输运](transport.md)使配对中的速度逐点有界，且在远离磁源处的二阶矩小。这样可以保留符号协方差的衰减，并对所有窗口半径求和。

## 一、两个分离的磁源

先用整数 $R\ge2$，只需考虑 $hR^2\ge1$。令 $u_i,v_i\in[0,1]$，$u$ 的支撑包含于 $Q_{R/8}=\{|x|\le R/8\}$，$v$ 支在 $\{3R/4\le |x|\le 3R\}$。写
$$
                F=h\sum_i u_i Y_i,\qquad G=h\sum_i v_i Y_i.
$$
两者均值为零，一致范数均至多 $C R^3$。将证
$$
                   0\le \mathbb E(FG)\le C R(hR^2)^{-1/4}.          \tag{3}
$$

对任意补集有限的观察集 $S$，写 $\mathcal F_S$ 为其真实自旋信息，
$$
 H_S=\mathbb E(F\mid\mathcal F_S),\qquad W(S)=\mathbb E H_S^2,\qquad
                    \Gamma(S)=\{i\in S:\exists j\sim i,\ j\notin S\}.
$$
$W$ 单调。若 $S\subset\{|x|\ge R/4\}$，则
$$
                            W(S)\le CR .                             \tag{4}
$$
用[真自旋预测的容量界 (5)](../predict-ward.md#二真自旋截面上的旋转)，取在 $Q_{R/8}$ 上为一、在 $Q_{R/4}$ 外为零的线性截断，边差至多 $C/R$。为明确无限体积传递，先对预测整个 $\{|x|\ge R/4\}$ 在有限自由盒用该式。条件期望只读固定一层的自旋，由同一个内区 Gibbs 核给出，故可取局部极限。再用 $W$ 的单调性得 (4)。

以下只取
$$
           \{|x|\ge 2R/3\}\subset S\subset\{|x|\ge R/4\}.             \tag{5}
$$
此时 $H_S$ 是 $\Gamma(S)$ 上的光滑函数，$\mathbb E FG=\mathbb E H_S G$。取坐标使 $e=(1,1)/\sqrt2$，用[小正场的符号分解](field.md)的 $t$ 与 $\lambda_t$。$U_S=\lambda_t H_S$。因 $\Gamma(S)$ 与 $G$ 支撑相距至少 $R/12-2$，按该文 (2) 的证明给定 $t$ 后用符号正关联，得
$$
               |\mathbb E(FG)-\mathbb E(U_S G)|
                               \le C R^{12}e^{-c R^{1/4}}.          \tag{6}
$$
各处所需的符号协方差为
$\mathbb E(C^\sigma_{ij}+C^\tau_{ij})\le C e^{-c|i-j|^{1/4}}$。作用在任意两个有界符号函数时，只需再乘其一致范数之积并对两支撑求和。

## 二、速度与截面导数

有一组仅依赖于 $t$ 的随机变量 $0\le w_i\le1$，满足
$$
 \mathbb E(U_S G)=\mathbb E\sum_i w_i\partial_i U_S,\qquad
     \mathbb E w_i^2\le\mathbb E w_i\le C h\sum_j v_j K_h(i-j).        \tag{7}
$$
特别地，在离 $\operatorname{supp}v$ 至少 $R/40$ 的位置，由 (1) 得
$$
                         \mathbb E w_i^2\le C/(hR^2).                \tag{8}
$$
证明 (7) 时，先对局部光滑象限角函数在有限自由盒用[角度输运 (3)、(8)](transport.md)。把速度同自旋一起取局部弱子列。$t$ 是自旋的连续函数。各坐标速度在 $[0,1]$ 中，故有共同子列，再关于全格 $t$ 取条件均值得 $w_i$。保留所有局部公式和上界。对 $U_S$ 使用[截面近似](screen.md#三相隔的两个截面)中同样的有限正边界符号核近似。此处需要导数的一阶范数可求和。对于固定的 $S,R$，在支撑之外，导数只有与一个邻域得分的条件协方差。有限正边界由[钉扎比较](field.md#正钉扎的代价)逐环境支配，故这些导数的一阶范数有可和的拉伸指数尾，允许传递。

写 $B_l(i)=\{x:|x-i|\le l\}$。当它不碰 $F$ 的支撑时记
$$
            \Delta_l(i,S)=W(S\cup B_l(i))-W(S\setminus B_l(i)).
$$
若它不碰 $\Gamma(S)$，只在下面显式指示的项中按零计。设 $L$ 是不超过 $R^{1/8}$ 的最大二次幂，以下允许只考虑充分大 $R$。我们先证
$$
 \begin{aligned}
 |\mathbb E(U_S G)|\le{}&
 C(hR^2)^{-1/4}
     \sum_{\substack{l=2^j\\1\le l\le L}}
          e^{-c l^{1/4}}\!
          \sum_{i:\,\operatorname{dist}(i,\Gamma(S))\le 2l}
                                     \sqrt{\Delta_{2l}(i,S)}
       +C_P R^{-P}.                                                 \tag{9}
 \end{aligned}
$$
这里 $P$ 可取任意固定正数。所有实际用到的小盒远离 $F,G$。

按[象限角导数公式](field.md#对数密度的异点偏导)，以 $D_i$ 表示作用指数的 $t_i$ 导数，它只依赖 $B_1(i)$ 且一致有界。则
$$
            \partial_i U_S=\lambda_t(\partial_i H_S)
                             +\operatorname{Cov}_{\lambda_t}(H_S,D_i).
$$
前一项仅在 $\Gamma(S)$ 上出现，平方积分至多 $C\Delta_2(i,S)$，由[截面导数](screen.md#一固定截面与双向改动)的同一条件方差计算得到。用 (8) 与 Cauchy 后符合 (9)。

对第二项按球的半径依次从 $H_S$ 中减去 $H_{S\setminus B_1(i)}$、再减到 $H_{S\setminus B_2(i)}$，继续按二次幂减到 $H_{S\setminus B_L(i)}$。若 $i$ 距截面大于 $2L$，无需作此分解，直接使用符号协方差尾。若仅在删去 $B_{2l}$ 后才首次触及截面，则此前各项恰为零，因为这些操作都没有移走 $H_S$ 所读的任何点。

处理普通的一项
$$
       A=H_{S\setminus B_l(i)}-H_{S\setminus B_{2l}(i)} .
$$
它只读 $B_l(i)$ 外自旋，且 $\mathbb E A^2\le\Delta_{2l}(i,S)$。令
$$
       Z_i^l=\lambda_t(D_i\mid \sigma,\tau\text{ 在 }B_l(i)^c)
                                      -\lambda_t D_i.
$$
则 $\mathbb E[w_i\operatorname{Cov}_{\lambda_t}(A,D_i)]=\mathbb E[w_i A Z_i^l]$。$Z_i^l$ 一致有界，且
$$
 \mathbb E|Z_i^l|^2\le C e^{-c l^{1/4}} .
$$
事实上在给定 $t$ 后，左边的条件值等于 $D_i$ 与 $Z_i^l$ 的条件协方差。先只观察有限多个外点，按两符号系的正关联将其控制在常数乘
$\sum_{x\in B_1(i),\,y\notin B_l(i)}(C^\sigma_{xy}+C^\tau_{xy})$
之内。取外点穷竭的二阶投影极限，再平均 $t$。故
$$
 \begin{aligned}
 |\mathbb E[w_i A Z_i^l]|
    &\le (\mathbb E A^2)^{1/2}
              \left(\min(C/(hR^2),C e^{-c l^{1/4}})\right)^{1/2}\\
    &\le C(hR^2)^{-1/4}e^{-c' l^{1/4}}\sqrt{\Delta_{2l}(i,S)} .
 \end{aligned}
$$
首个差 $H_S-H_{S\setminus B_1(i)}$ 只需有界性和 (8)。最后一项 $H_{S\setminus B_L(i)}$ 的模至多 $CR^3$，与 $D_i$ 的配对按同一投影尾处理。对 $i$ 求和只损失多项式因子，距截面超过 $2L$ 时直接按距离求和。因 $L\gtrsim R^{1/8}$，这些余项是 $O_P(R^{-P})$，得 (9)。

## 三、多尺度随机截面

构造同一个随机观察集 $S$，使其必满足 (5)，且对每个二次幂 $1\le l\le L$，
$$
 \mathbb E_{\rm cut}
     \sum_{i:\,\operatorname{dist}(i,\Gamma(S))\le2l}
                    \sqrt{\Delta_{2l}(i,S)}\le C l^C R .             \tag{10}
$$
关键是多项式只付在 $l$ 上。与[单尺度截面](screen.md#二随机起伏截面)相比，同时留出所有粗细的随机参数，并按截面的局部斜率分层。

对每个二次幂 $s\le L$，取网宽 $D_s=\lceil A s^2\rceil$，$A$ 为充分大的绝对常数。在网格 $D_s\mathbb Z^3$ 上用
$$
           p_{s,a}(x)=\prod_{\nu=1}^3(1-|x_\nu-a_\nu|/D_s)_+ .
$$
每层分片和为一，各点至多八项非零。只留支撑触及 $Q_R$ 的参数。令 $\xi_{s,a}$ 独立，密度 $(2s)^{-1}e^{-|t|/s}$，并置
$$
  \psi(x)=|x|+\sum_{s,a}p_{s,a}(x)\xi_{s,a},\qquad
             S_{z,\xi}=\{x:\psi(x)\ge z\}.
$$
该规则只用于 $R/6\le |x|\le 5R/6$，更内处恒不选，更外处恒选。取 $z$ 在 $I=[R/3,R/2]$ 上均匀。令
$$
              E=\{|\xi_{s,a}|\le sR^{1/4}\ \text{对全部参数}\}.
$$
在 $E$ 上起伏幅度至多 $2LR^{1/4}=o(R)$，故 (5) 成立。且 $\Pr(E^c)\le C R^3e^{-R^{1/4}}$。随机截面的定义是对 $\xi$ 条件于 $E$，再独立取 $z$。在估计非负量时可以去掉这个条件，至多多付二的因子。

固定 $i,l$，取整数 $n\ge1$ 为 $B_{4l+2}(i)$ 内最近邻差 $|\psi(x)-\psi(y)|$ 的最大值的上取整，最小取一。给定任意固定常数 $B$，将 $A$ 选得充分大，则在原乘积律下
$$
                 \Pr(n\ge k)\le C_B l^3 e^{-Bk},\qquad k\ge1.         \tag{11}
$$
确实每条边在每层至多涉及十六个系数，绝对值至多 $3/D_s$。用双边指数变量的绝对值矩母函数，
$$
 \mathbb E \exp(B|\psi(x)-\psi(y)|)
       \le e^B\prod_{s=1,2,4,\ldots}
                            (1-3Bs/D_s)^{-16}<\infty .
$$
在小盒内作并集界即得 (11)。

在 $E$ 上若 $i$ 距 $\Gamma(S_{z,\xi})$ 至多 $2l$，则 $i$ 及整个 $B_{2l}(i)$ 均在使用阈值规则的范围内。此时
$$
       |z-\psi(i)|\le C n l,\qquad
       |z-\psi(x)|\le C' n l\quad(x\in B_{2l}(i)).
$$
这些常数为绝对常数。因而对所有 $i$ 和 $z\in I$ 的计数测度乘 Lebesgue 测度再乘 $\xi$ 原概率，事件
$$
        E,\qquad n=k,\qquad\operatorname{dist}(i,\Gamma(S))\le2l
$$
的质量至多 $C_B R^3 k l^4 e^{-Bk}$。

对给定 $i$，取第 $l$ 层满足 $p_{l,a}(i)\ge1/8$ 的一个标签 $a$。在 $B_{2l}(i)$ 内它至少为 $1/16$，只需把 $A$ 取大。故在上述事件上，仅把 $\xi_{l,a}$ 移动 $\pm K k l$，就能将整个 $B_{2l}(i)$ 分别选入或删去，$K$ 为可在选 $B,A$ 之前固定的绝对常数。于是令 $\mathcal W(z,\xi)=W(S_{z,\xi})$，$e_{l,a}$ 为该参数的单位向量，有
$$
 \Delta_{2l}(i,S_{z,\xi})
          \le \mathcal W(z,\xi+Kkl e_{l,a})
                       -\mathcal W(z,\xi-Kkl e_{l,a}).               \tag{12}
$$
右边全局非负。对其按原乘积律积分，将一个坐标平移至多 $Kkl$ 时该坐标密度比至多 $e^{Kk}$。因此对这一层的全部标签求和、再对 $I$ 积分，所得上界为
$$
   2Kkl e^{Kk}\,
       \mathbb E_\xi[\mathcal W(R/3,\xi)-\mathcal W(R/2,\xi)]
                  \le C k l e^{Kk} R .
$$
第一步利用 $\sum_a\partial_{\xi_{l,a}}\mathcal W=-\partial_z\mathcal W$，因为一层全部参数同移对所有使用规则的点作用相同。对阶梯函数的此式及密度换元，可以先在 $(z,\xi)$ 联合空间以非负光滑紧支核卷积，作普通导数计算后送核半径到零，例外超平面在 $\xi$ 分布下零测。第二步在 $E$ 上用 (4)，在其补集用 $\mathcal W\le C R^6$。每个标签至多对应 $C D_l^3$ 个 $i$，故在 $n=k$ 那组事件上 $\Delta_{2l}$ 的总积分至多 $C D_l^3 k l e^{Kk}R$。

将这个上界与前面的质量界用 Cauchy 相乘并取平方根，再除以 $|I|\Pr(E)\gtrsim R$，得第 $k$ 组对 (10) 的贡献至多
$$
                  C_B R\, D_l^{3/2} k l^{5/2}e^{-(B-K)k/2}.
$$
先取 $B>K+1$ 再选 $A$，对 $k$ 求和即可。所有 $l$ 共用这一个截面的分布。

## 四、环带及结论

将 (9) 对截面平均。由 (10) 与 $\sum_l l^C e^{-c l^{1/4}}<\infty$，再用 (6)，即得 (3)。小 $R$ 用常数补足。

在 (3) 中取 $u=\mathbf1_{Q_{R/8}}$，$v$ 为所列外环带的指示。每个 $R\le |z|\le 2R$ 都有全部 $i\in Q_{R/8}$ 满足 $v_{i+z}=1$。由 $K_h\ge0$，
$$
      h^2\sum_{R\le |z|\le 2R}|z|^2 K_h(z)
                  \le \frac{C}{R}\mathbb E(FG)
                  \le C(hR^2)^{-1/4}.
$$
在 $R,2R,4R,\ldots$ 相加得到 (2)，$hR^2<1$ 直接用 (1)，非整数半径向上取整即可。

特别地，按 $\nu_h$ 产生的终点概率 $hK_h(z)/M(h)$，变量 $\sqrt h\,|z|$ 的任意固定 $p<5/2$ 次正矩一致可积。若在 (9) 中用
$\min(a,b)\le a^{1-\epsilon}b^\epsilon$ 替代几何平均，任意 $0<\epsilon<1$，则全文相同，(2) 的指数可换为 $(1-\epsilon)/2$，常数允许依赖 $\epsilon$。这给出每个固定 $0<p<3$ 的同一一致可积结论。
