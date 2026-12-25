# 一张真平面上的根闭迹常数和剩余张量的损失

**研究推导，待复核。** 利用[真平面后的条件高斯律](mirror.md)，可以把[命中盒子的常数](../plateau/hit.md#命中盒子的常数)中计算实际预测方向的一步推广到一般宽纪录上的一张平面。在可积纪录上，三分量及以上还可从最大特征值中扣除一项。这里没有把一般磁核下的真实触面与参考过程在体内花去正时间等同。

## 结论

三维最近邻铁磁单位球面模型，固定有限 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)及 W。在[宽纪录](../tensor/apply.md#结论)的共同子列上用其 $g_R,b_R,G,K,\alpha$。令 $S_R$ 为第一坐标为零的整格平面，$y_R/R\to y$，$y_1>0$。记 $\theta$ 为关于这张面的反射，置
$$
               h=G(y-\theta y),\qquad
               k=K(y-\theta y)-2\alpha^2 h^2 .
$$
$P_R$ 为从 $y_R$ 到自身的普通根闭迹触面概率，按[反射图上的配对路](../../continuity/real-wick.md#反射图和二阶球谐)取。先取偶周期热力学上极限，再送格距。则
$$
        \boxed{\qquad
              \limsup_R\limsup_{\rm vol} P_R/b_R
                                 \le \tfrac N2\alpha h .
                 \qquad}                                            \tag{1}
$$
若另有可积纪录 $b_l\le C_0(R/l)^\rho b_R$，$1<\rho<3/2$，则
$$
        \boxed{\qquad
              \limsup_R\limsup_{\rm vol} P_R/b_R
                            \le \tfrac N2\alpha h-c\, k^{3/2}.
                 \qquad}                                            \tag{2}
$$
其中 $c>0$ 允许依赖 $N,\rho,C_0$ 及 $y_1$ 所在的固定紧子区间 $[a,b]\subset(0,\infty)$。特别在 $y_1=1/2$ 时，$h=1$ 且 $k=1-2\alpha^2$。这两式不要求普通核是牛顿核。

## 一点的两种预测

在有限偶周期图中条件于 $S_R$ 和相对的另一张整格平面，统记为 $\Pi_R$。记 $s=s_{y_R}$，写
$$
    m_R=\sqrt{2/g_R}\,E[s\mid\Pi_R],\qquad
    D_R=b_R^{-1}E[ss^*-I/N\mid\Pi_R].
$$
下文 $m_R$ 是向量。条件独立和反射使每一侧读数的预测二阶范数平方等于原读数与镜像的乘积期望。对于任意共同极限 $(m,D)$，有
$$
 \boxed{\qquad
     m\sim\mathcal N(0,h I),\qquad
     \mathbb E[D\mid m]=\frac\alpha2
                         \left(mm^*-\frac{|m|^2}{N}I\right).
            \qquad}                                                 \tag{3}
$$

先说明热力学极限的用法。在固定 $R$ 时，给定这两面的任意一侧局部有界读数的预测可在联合分布和全部固定阶矩上换成全格中给定一张面的预测。确实在全格中用该平面上的有界连续局部读数逼近预测于二阶范数。将差平方展开，原预测平方用镜像乘积，交叉项可把原预测换回一侧读数，均按固定局部测试收敛。全格等式由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)给出，固定 $R$ 时有界即给高矩。触面概率在有限周期图上可从上方改成触及两面中任一张的概率。

对归一磁腿、归一二荷各自在 $y$ 的 $\delta$ 邻域用光滑概率窗 $\varphi_\delta$ 替代。其预测在先格距、后 $\delta\downarrow0$ 时与点预测的二阶距离趋零。确实差的反射平方展开只用跨面正距处的磁或二荷两点，积分极限后由分离核连续性即可，见[二荷在反射后平滑](../plateau/hit.md#二荷只在反射后平滑)。故 $D_R$ 的二阶范数有界，$m_R$ 的高斯极限由[真面预测 (2)](mirror.md#给定截至一张平面的真自旋)得到。磁窗预测和点预测的二阶范数在这个逼近中一致有界。

为辨认条件均值，固定实单位向量 $v$ 与实对称无迹矩阵 $T$。以光滑窗 $\varphi_\delta$ 取得的向量磁预测记作 $m_{\delta,R}$，其第 $v$ 方向对应的未预测磁窗为 $U_{\delta,R}$。将 $D_R$ 的点也用同一窗替换，写作 $D_{\delta,R}$。置
$$
   V_\delta=G(\varphi_\delta,\varphi_\delta),\quad
   B_\delta=G(\varphi_\delta,\theta\varphi_\delta),\qquad
   H_j(u,c)=\left.\partial_t^j e^{tu-t^2c/2}\right|_{t=0}.
$$
按[条件高斯的多项式形式](mirror.md#给定截至一张平面的真自旋)，
$H_j(v\cdot m_{\delta,R},B_\delta)$ 在二阶范数下与
$E[H_j(\theta U_{\delta,R},V_\delta)\mid\Pi_R]$ 之差趋零。因此与 $T:D_{\delta,R}$ 相乘取期望时，极限可改用同侧的原张量窗和反侧的原 Hermite 多项式。用[分离磁链 (2)](../tensor/apply.md#结论)和[普通窗的积分版](../offdiagonal/window.md#结论)，其值是
$$
         \mathbf1_{\{j=2\}}\,
         \alpha(v^*Tv)\int \varphi_\delta(x)
                       [(G*\theta\varphi_\delta)(x)]^2\,dx .
$$
这里一枚张量可直接用窗积分版的 $Y^2-Z^2$。确实固定 $v$ 的正交群把 $T$ 平均成 $(v^*Tv)(vv^*-(I-vv^*)/(N-1))$，再取 $v^\perp$ 中各基向量分别作差。普通腿自身的缩并由 $H_j$ 抵消。

在固定 $\delta$ 的共同极限中，$H_j$ 张成一维高斯空间的稠密多项式族，故可代入特征函数，或直接用 Hermite 级数的二阶收敛。由 $B_\delta\to h$、跨面核的连续性和点预测的二阶逼近，得到
$$
 \mathbb E[(T:D)e^{\mathrm i t v\cdot m}]
       =-\frac{\alpha}{2}(v^*Tv)t^2 h^2 e^{-t^2h/2}.
$$
这正是用 (3) 的右侧代入的值。由 Fourier 唯一性即得 (3)。

## 可积时的条件方差

现在另假设 (2) 的可积纪录。记
$$
             \Theta=D-\frac\alpha2(mm^*-|m|^2I/N).
$$
对于任意实对称无迹矩阵 $T,U$，
$$
 \boxed{\quad
    \mathbb E[(T:\Theta)(U:\Theta)\mid m]
                       =\frac k4\operatorname{tr}(TU),\qquad
    \mathbb E\|\Theta\|_{\rm HS}^4\le C .
        \quad}                                                      \tag{4}
$$
四阶界可先在格点用[真面张量预测 (3)](../../large-charge/tensorhardy.md#结论)。令 $d=(y_R)_1\asymp R$，该界给
$\|T:D_R\|_4\le C_{N,T} b_R^{-1}\sqrt{Y_d/d^3}\lesssim1$，其中 $Y_d$ 是侧长 $2d+1$ 的盒内二荷两点和。末步用轴向上界及 $2\rho<3$ 求和。向量 $m$ 的高斯四次型有一致二阶矩，故 (4) 的范数界成立。

为证条件方差，先固定 $\delta$，从 $D_{\delta,R}$ 减掉[平滑磁场的二次项](mirror.md#张量余项的条件独立)的真面预测。对 $T$ 收缩，所得是同页的剩余张量 $E_{T,R}(\varphi_\delta)$ 的预测。按该页 (5)，在其任一联合极限中，两份剩余预测之积与 $m_\delta$ 的任一有界连续测试分离。对无界的线性张量测试先截断，用固定窗的一致高矩放开。该乘积的期望由反射和[剩余张量的二点](../frequency/residual.md#等式)给出，为
$$
          \tfrac14 \operatorname{tr}(TU)
            (\varphi_\delta,\theta\varphi_\delta)_{K-2\alpha^2G^2}.
$$
这里可沿进一步共同子列取得需要的全部窗和矩，不改变原先选出的 $(m,D)$ 的律。

核对所减的二次预测。对固定磁平滑尺度 $\epsilon$，先对平滑磁均值求有限网格近似。由条件高斯律，二次项的极限预测是用这批窗的预测向量代入的二次型，因为条件协方差在颜色上是标量。各预测向量共同高斯，其两点核是 $G(x-\theta x')$ 在两变量作磁平滑的结果，乘颜色单位阵。放开网格，再送 $\epsilon\downarrow0$，在 $\varphi_\delta$ 的支撑上这些向量按二阶连续的高斯场收敛，依据只是该跨面核在紧集上的连续性。因而再送 $\delta\downarrow0$，积分的二次预测在二阶范数下趋于 $\alpha m^*Tm/2$。这一顺序可以按[同页的对角列](mirror.md#张量余项的条件独立)实现。两份剩余预测分别有二阶收敛，故其积可配有界连续的 $m$ 测试取极限，上式右侧趋于 $k\operatorname{tr}(TU)/4$。这证明了 (4)。

## 正交补上的最大特征值

在有限图上取 $e_R=m_R/|m_R|$，零点任取单位方向。令 $U_R^\circ$ 是条件模型中两根外腿直接相连的点积权，按[反射图 (5) 的证明](../../continuity/real-wick.md#反射图和二阶球谐)，
$$
        \frac1N+b_R v^*D_Rv\le \frac{U_R^\circ}N
                    \qquad (|v|=1,\ v\perp e_R).
$$
而 $1-EU_R^\circ$ 是触及两张面之一的概率。故在取得上极限的共同子列上
$$
  \limsup_R\limsup_{\rm vol} P_R/b_R
       \le -N\,\mathbb E\lambda_{\max}(D|_{e^\perp}),
                           \qquad e=m/|m|.
$$
这里取的是二次型在正交补的压缩。点预测有二阶界，且 $m$ 几乎处处非零，足以传递期望。由最大特征值至少为平均特征值，及 (3) 给出的条件平均特征值 $-\alpha|m|^2/(2N)$，即得 (1)。

若 (4) 也成立，令 $Z$ 为 $\Theta$ 在 $e^\perp$ 上的压缩再去迹。因 $N-1\ge2$，在该正交补上无迹对称矩阵空间的维数为 $d_0=N(N-1)/2-1>0$。按 (4) 取依 $m$ 的正交投影，得
$$
      \mathbb E\|Z\|_{\rm HS}^2=d_0 k/4,\qquad
      \mathbb E\|Z\|_{\rm HS}
          \ge\frac{(\mathbb E\|Z\|_{\rm HS}^2)^{3/2}}
                       {(\mathbb E\|Z\|_{\rm HS}^4)^{1/2}}
          \gtrsim k^{3/2} \qquad (k>0).
$$
并且 $Z$ 也是 $D$ 在此补空间压缩去迹的结果。无迹对称矩阵的最大特征值至少是其 Hilbert–Schmidt 范数的固定正倍，故从 (1) 的右侧还可扣除 $c\,k^{3/2}$，即得 (2)。
