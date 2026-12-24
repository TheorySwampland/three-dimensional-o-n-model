# 多份输入平均后，一份输入能留下的平滑读数

**研究推导，待复核。** 对[双输入标记](../reconnect/latent.md)的多输入变体，下面给出不随格点数增长的导数估计。只靠一份高斯噪声和输入的正交分解，可把一份输入上的非线性余量放进一阶中心化梯度及全部高阶梯度。将梯度估计换为原振幅上的方差还需要额外论证。

## 独立输入和独立噪声

给定任意有界实随机向量 $q\in\mathbb R^n$。取 $m$ 份独立输入 $q^a$，另有独立的标准正态向量 $Z$。令
$$
      O=\frac{\gamma}{\sqrt m}\sum_{a=1}^m q^a+Z,
                   \qquad \gamma=\sqrt{\tau/Y}>0 .
$$
对 $\varphi=\varphi(O)$ 取中心化且二阶范数至多一。对 $1\le r\le m$ 定义
$$
      f_r(x_1,\ldots,x_r)
               =\mathbb E[\varphi(O)\mid q^1=x_1,\ldots,q^r=x_r] .
$$
输入从公式右侧直接代入，给出光滑版本。写 $\Pi_r$ 为对每一份 $x_a$ 分别减去它的均值，这 $r$ 个算子相乘。以下 $\nabla$ 对第一份输入求导。因 $f_r$ 只通过和依赖这 $r$ 份输入，任选一份结果相同。导数用有序的坐标表，含重复位置，范数用 Hilbert–Schmidt 范数。

若 $Z$ 的 Hermite 多项式按系数 $t^\alpha/\alpha!$ 展开 $\exp(t\cdot Z-|t|^2/2)$ 定义，记作 $H_\alpha(Z)$。则
$$
 \boxed{\qquad
   \sum_{r=1}^m\binom mr\sum_{k=0}^\infty
        \frac{m^k}{k!\gamma^{2k}}
         \mathbb E\|\Pi_r\nabla^k f_r\|_{\rm HS}^2
                    \le1.
       \qquad}                                                      \tag{1}
$$
$\Pi_r$ 在求导**以后**用。事实上还可把 $r=0$ 的纯噪声投影加到左端，得到 $\mathbb E\varphi^2$。

固定大小为 $r$ 的输入编号集 $A$。对 $|\alpha|=k$ 用高斯分部，
$$
     \mathbb E[\varphi(O)H_\alpha(Z)
                    \mid (q^a)_{a\in A}]
       =(\sqrt m/\gamma)^k\partial^\alpha f_r .
$$
这是对平移后的噪声密度求导。二阶可积时可先用有界截断，固定图上全部输入有界，高斯平移及导数的似然在任意固定紧集上有一致二阶界，故可过极限。将左边的系数对 $A$ 内每份输入各自中心化，再乘回 $H_\alpha/\alpha!$，便是到一个闭子空间的投影。不同输入编号集或 Hermite 多重指标给出的空间相互正交。用到的平方范数因子为 $1/\alpha!$，而同一多重指标在有序导数中出现 $k!/\alpha!$ 次。按交换对称性数出全部输入编号集即得 (1)。

## 加和量的必要条件

令
$$
         F=\sqrt m\, f_1,\qquad d=\mathbb E\nabla F,\qquad
          R(q)=F(q)-d\cdot(q-\mathbb E q).
$$
对任意中心化单份读数 $H(q)$，写 $H_\Sigma=m^{-1/2}\sum_a H(q^a)$，有
$$
 \begin{aligned}
       \mathbb E[H_\Sigma\varphi(O)]
                 &= d\cdot\mathbb E[H q]+\mathbb E[H R(q)],\\
       |d|&\le\gamma,\qquad
        \mathbb E|\nabla R|^2\le\gamma^2/m,\\
       \mathbb E\|\nabla^k R-\mathbb E\nabla^k R\|_{\rm HS}^2
                 &\le k!\,\gamma^{2k}/m^k,\qquad k\ge2 .
 \end{aligned}                                                       \tag{2}
$$
首式按对称性直接得到，平均梯度是 $\gamma\,\mathbb E[\varphi(O)Z]$。其余来自 (1)。有界测试 $|\varphi|\le1$ 时还能对任何确定 $x$ 及 $k\ge2$ 用同一高斯投影得到
$$
        \|\nabla^k R(x)\|_{\rm HS}^2
                    \le k!\, m^{1-k}\gamma^{2k}.                   \tag{3}
$$

设 $\|\operatorname{Cov}(q)\|_{\rm op}\le C Y$ 及 $\mathbb E H^2\le1$。则 (2) 首式的第一项至多 $C^{1/2}\sqrt\tau$。在[振幅上界](../cascade/gauss.md#两次报告)的纪录上，上述矩阵条件由二荷两点的行和给出。若在一列 $m\to\infty$、$\tau\to0$ 上 $H_\Sigma$ 的预测方差仍有固定正下界，则有一列光滑中心化函数 $R$ 满足
$$
 \boxed{\qquad
     \|R\|_2\le1+C^{1/2}\sqrt\tau,\qquad
     |\mathbb E H R|\gtrsim1,\qquad
      Y\,\mathbb E|\nabla R|^2\le\tau/m.
              \qquad}                                               \tag{4}
$$
确实取标准化的预测作为测试即可。若 $H$ 还有一致的四阶矩，截到充分大的固定高度再定心缩放，仍可保留最后两个结论到固定倍数，且可同时有 (3)。这给出一个单方向 Poincaré 不等式的充分条件，但尚未证明原振幅律有相应常数。

## 两枚差的预标记

记 $H^-=(H^1-H^2)/\sqrt2$，$q_i^-=(q_i^1-q_i^2)/\sqrt2$。任何固定位置 $i$ 的标记 $H^-q_i^-$ 在报告上的平均只用到
$$
      \mathbb E[H^-q_i^-\varphi(O)]
       =\mathbb E\!\left[
           H(q)(q_i-\mathbb E q_i)\Pi_1 f_1(q)\right]
          -\mathbb E\!\left[
            H(q^1)(q_i^2-\mathbb E q_i)\Pi_2 f_2(q^1,q^2)\right].
                                                                    \tag{5}
$$
这是展开两份差并对称化的结果。这里不需要先在 $m$ 输入报告后断言有全体副本的格条件。若 $|q_i|\le1$，首项为 $O(m^{-1/2})$，次项为 $O(m^{-1})$，两项都可进一步用 (1)。当所需比较的原始质量为 $b$ 时，只用这里的绝对估计仍需 $m\gg b^{-2}$，这并不适合允许的缓慢增长。

## 对两块都至少二维的振幅读数

以下给出一个不依赖观测策略的充分复制数量。取任意固定有限 $N=d+e$，$d,e\ge2$，以两块 $A,B$ 分色。在三维最近邻的[周期磁化率端点](../../continuity/endpoint.md)取零场平移不变态，先送热力学极限。设 $z=s^1+\mathrm i s^2$，$b^2=\langle z_0^2\bar z_{R e_1}^2\rangle$，$n_0=R^3$，$Y=n_0 b^2$。用[可积二荷纪录](../twoplane/envelope.md#二荷纪录处的普通轴值)，即 $b_l\lesssim b(R/l)^\rho$ 对 $1\le l\le R$、固定 $1<\rho<3/2$。报告点都在 $Q_{CR}$ 中，$q_i=|P_A s_i|^2-d/N$。对固定实权 $|h_i|\le C/(n_0 b)$，令 $H=\sum_i h_iq_i$。则
$$
 \boxed{\qquad
    \operatorname{Var}(\mathbb E[H_\Sigma\mid O])
                     \ \lesssim\ \tau\left(1+\frac1{m b^{2/3}}\right) .
            \qquad}                                                \tag{6}
$$
这里不用 W。若 $m\gtrsim b^{-2/3}$，即有 $O(\tau)$，但 (6) 未给出 $m$ 比所有格距幂都小时的一致界。只留一维块时，以下第二次圆周计算缺少一根轴。

### 两个角差同时求和

在各块各指定两根轴，按原单位自旋写 $z^A=X+\mathrm iY'$、$z^B=Z'+\mathrm iW$，置 $T_i=z_i^A z_i^B$。给定两平面各自的半径和其余真实坐标，记这份条件平均为帽号。两平面角度相互独立，都是零场铁磁圆周图。用 $w_i=1/(n_0 b)$ 在 $Q_{CR}$ 上作包络，其余为零。记
$$
    T_w=\sum_j w_j T_j,\qquad
    K_i=\widehat{T_i\bar T_w},\quad
    X_i^*=\widehat{T_i^2\bar T_w^{\,2}},\quad
    U=\widehat{|T_w|^2}=\sum_i w_i K_i .
$$
三种条件平均都非负，且
$$
                         K_i^4\le X_i^* U .                        \tag{7}
$$
对每一张角图用[双角比较](../reconnect/cluster.md#固定半径的两窗双角比较)证明中的 $C(P)^2 C(Q)^2\le C(P+Q)C(P-Q)$，取 $P=i-j,\ Q=i-k$。两张图的结果相乘开根后，乘回各处的半径，得到
$$
       \widehat{T_i\bar T_j}\,\widehat{T_i\bar T_k}
          \le\sqrt{
             \widehat{T_i^2\bar T_j\bar T_k}
                         \widehat{|T_i|^2\bar T_jT_k}} .
$$
$|T_i|^2\le1$ 是给定的，乘 $w_j w_k$ 求和并用 Cauchy 即得 (7)。

### 同号的四根腿

写 $k_{ij}=\langle z_i^2\bar z_j^2\rangle$，有
$$
    \mathbb E X_i^*
        \le\sum_{j,k}w_jw_k\langle z_i^4\bar z_j^2\bar z_k^2\rangle
        \le6\left(\sum_j w_j k_{ij}\right)^2\lesssim b^2.           \tag{8}
$$
第一步在普通球面配对中把两平面的正端都换成同一根 $z$，反端都换为 $\bar z$。两色之间原来为零的配对内积只可能仍为零或变正，非零者不变。

说明第二步。在[平衡稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中只给 $i$ 正源，所有反源保留独立实变量 $t$。在旋转到上半平面的逼近多项式中将正源取为负实边界值，使原正源和每个原反源的乘积分别为 $t_j$。具体在 $Z(-\mathrm i x,-\mathrm i y)$ 里取 $x_i=-1$、其它 $x$ 为零、$y=t$。由两种荷的平衡，得到
$$
         P(t)=\langle\exp(z_i+\textstyle\sum_j t_j\bar z_j)\rangle
$$
的非负系数实稳定逼近。因此在正正交域内 $\partial_j\log P$ 随每个 $t_k$ 不增，对任意非负方向源微分后的非零多项式也成立。确实在逼近式中保留两个变量后，关于一个变量的对数导数作为另一个变量的函数将上半平面送到闭下半平面，取实轴无极点处的导数即可。同一变量用实根。于是
$$
       \frac{\partial_j^2\partial_k^2 P}{\partial_k^2P}
        =\frac{\partial_j^2\partial_k^2 P}{\partial_j\partial_k^2P}
                 \frac{\partial_j\partial_k^2P}{\partial_k^2P}
              \le\frac{\partial_j^2P}{P}.
$$
这里用到插入一次 $\partial_k$ 不会增加 $\partial_j\log$，在 $P$ 和 $\partial_jP$ 上各用两次。可先用连通有限图后按连续性处理零点。代入 $t=0$，二根反腿的导数带 $1/2!$，四根带 $1/4!$，即得六。末步由二荷轴值和 $2\rho<3$ 给出。

按[二荷矩界](../../large-charge/tensorhardy.md#结论)，$U$ 有固定阶的一致矩，因 $T$ 的实虚部均为无迹二次型。由 (7)、(8) 及 Hölder，
$$
 \begin{aligned}
     \sum_i w_i\mathbb E K_i^2
       &\le\left(\sum_i w_i\mathbb E K_i\sqrt U\right)^{2/3}
                 \left(\sum_i w_i\mathbb E X_i^*\right)^{1/3}\\
       &\lesssim b^{1/3}.
 \end{aligned}
$$
即
$$
                \mathbb E\sum_{i\in Q_{CR}} K_i^2
                                \lesssim n_0 b^{4/3}.                \tag{9}
$$

### 一次旋转后用梯度

在有限图从任意跨块一对实轴 $X,Z'$ 的共同旋转分部可得
$$
   \mathbb E[H R(q)]
      =\frac2N\sum_{X\in A,\ Z'\in B}
          \mathbb E\sum_{i,j}h_j X_iZ'_i X_j Z'_j\,\partial_i R(q) .
                                                                    \tag{10}
$$
实际 $R$ 是 (2) 的光滑余量，此处与尺度按自变量区别。取 $\mathcal R X=Z',\ \mathcal R Z'=-X$，对 $X_jZ'_j R(q)$ 分部并在两轴上求和即证。每一项都可再在两块内各取一根辅助轴，把四腿换成上面两张圆周图的条件均值。$q$ 完全由所给资料决定，而
$$
           \widehat{X_i Z'_i X_j Z'_j}
                              =\tfrac14\widehat{T_i\bar T_j}.
$$
所以 (10) 的绝对值至多为 $C(n_0 b^{4/3})^{1/2}(\mathbb E|\nabla R|^2)^{1/2}$，用 (9) 即可。这一结论先对固定窗口和测试在有限周期图使用，再送热力学极限，不要求在全格上指定条件圆周边界。由 (2) 得余量至多 $C\sqrt{\tau/(m b^{2/3})}$。原振幅协方差矩阵的算子范数是 $O(Y)$，$H$ 的方差为 $O(1)$，也都由二荷行和给出。合用 (2) 的线性项并对所有标准化测试取上确界，即证 (6)。

## 一维块和普通磁平方差

若 $A$ 是一维块，$B$ 至少二维，可改用一份磁窗。置
$$
   G(j)=\langle z_j\bar z_0\rangle,\qquad
   g_*=\frac{1}{n_0}\sum_{j\in Q_{C'R}}G(j),
                \qquad 0\le f_j\le C/(n_0\sqrt{g_*}).
$$
取 $C'$ 固定且充分大，使任两位置的差都在该盒中。$f$ 支在 $Q_{CR}$，允许再作固定倍数的小平移。记 $X$ 为第一块实轴，$Y',Z'$ 为第二块两根实轴，均不加 $\sqrt2$。令
$$
          H_f=X_f^2-(Y'_f)^2,\qquad
          a_3(i)=\langle X_iY'_iZ'_i X_fY'_fZ'_f\rangle .
$$
仍取前面的二荷纪录和报告。则
$$
   \boxed{\qquad
      \operatorname{Var}(\mathbb E[H_{f,\Sigma}\mid O])
          \lesssim\tau\left(1+
                 \frac{\max_i a_3(i)^{1/3}}{m b^{4/3}}\right)
          \lesssim\tau\left(1+\frac{g_*^{1/6}}{m b}\right).
               \qquad}                                              \tag{11}
$$
下标 $\Sigma$ 仍是 $m$ 份独立原图读数之和除以 $\sqrt m$。$H_f$ 不必由报告中的 $q$ 确定，(2) 的期望恒等式按条件平均直接成立。$g_*=O(1/R)$ 来自[单点轴值比较](../../continuity/prediction.md#逐点的尺度比较)及普通红外上界。因而 $b=R^{-1+o(1)}$ 时此处的充分复制数是 $R^{5/6+o(1)}$。

给定 $|X|$ 及第二块所取平面以外的真实坐标，余下为一张 Ising 符号图和一张独立圆周图。仍有 $q$ 固定。以下均值用帽号。写
$$
      A_i=\widehat{X_i X_f},\quad B_i=\widehat{Y'_i Y'_f},
       \quad V_X=\widehat{X_f^2},\quad V_Y=\widehat{(Y'_f)^2},
                \quad S_i=\widehat{Y'_i Z'_i Y'_f Z'_f}.
$$
各量非负，$A_i^4\le A_i V_X^{3/2}$。由[两窗双角比较](../reconnect/cluster.md#固定半径的两窗双角比较)还有 $B_i^4\le C S_i V_Y$。因此
$$
 \begin{aligned}
    \mathbb E(A_i B_i)^2
       &\le C\big(\mathbb E A_i B_i V_X^{3/4}V_Y^{1/2}\big)^{2/3}
                    (\mathbb E A_i S_i)^{1/3}\\
       &\lesssim b^{2/3} a_3(i)^{1/3}.
 \end{aligned}                                                      \tag{12}
$$
第二因子内按条件独立即得 $a_3(i)$。第一因子内的两份方差幂分别用 $1+V_X,1+V_Y$ 上控，再用各自条件图的相关不等式，得
$$
      \mathbb E A_i B_i V_X^{3/4}V_Y^{1/2}\le
       \langle X_i Y'_i X_f Y'_f
                               (1+X_f^2)(1+(Y'_f)^2)\rangle .
$$
圆周图中取余弦轴，余弦乘积的相关不等式可由角荷展开及 Ginibre 得到。为证右侧是 $O(b)$，同时平移 $i,f$ 一个 $Q_R$ 中的格点，再将各次平移后的 $f$ 放大到同一固定正盒窗。这里逐项放大允许使用实色配对非负。平均平移后，$X_iY'_i$ 的盒平均二阶范数至多为 $C b$，其余固定阶由[实色矩比较](../../continuity/real-wick.md)及 $g_*$ 的定义有界。故 Cauchy 给出所需估计。

在原图完整配对中，$a_3(i)=\langle z_i^3\bar z_f^3\rangle/48$，因为实色强制三条指定连线，而复色允许 $3!$ 个排列且每条线乘二。故按 (8) 同号源的论证，分成二腿加一腿，
$$
    48 a_3(i)\le3\langle z_i^2\bar z_f^2\rangle
                         \langle z_i\bar z_f\rangle\lesssim b\sqrt{g_*}.
$$
二荷项仍按共同平移，一荷项由定义直接求和。最后 $\mathcal R X=Y',\ \mathcal R Y'=-X$ 对 $X_fY'_f R(q)$ 分部，所得
$$
         \mathbb E H_f R(q)=2\sum_i\mathbb E A_i B_i\,\partial_iR(q).
$$
因而 (12) 与 (2) 同样给出 (11)。若一维块为第二块，交换两块并把报告反号即可。

在[张量无余项](../frequency/residual.md#等式)成立的牛顿平台上，$q$ 的光滑线性窗可以先在固定平滑半径用有限个这样的平方差作二阶逼近，再送平滑半径趋零。具体用各轴磁腿的同一非负核平滑，先对中心积分作有限格和，再对另一块的实轴平均。普通窗与 $g_*$ 需要同一单位，即 $g_*\asymp g_R$，这里在相应普通可积纪录上使用。若 $\tau\to0$ 且 $m\gtrsim g_*^{1/6}/b$，每枚固定平方差的预测方差均趋零，而归一复制和的逼近误差不随份数改变，故光滑线性窗的预测方差也趋零。这里没有给出任意 $m$ 的下界。
