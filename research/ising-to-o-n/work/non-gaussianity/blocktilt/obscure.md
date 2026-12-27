# 非零余核迫使留轴预测有严格的恢复误差

**研究推导，待复核。** 采用[留轴矩阵](reservoir.md#结论)的三维最近邻零场单位球面模型、固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)原温度周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录及共同子列。这里回到真实平面上的概率空间。以下不需要饱和。

## 两份资料

记 $\Pi$ 为给定时间零层全部真自旋的条件期望。取严格正侧一点 $x$，记
$$
      h=G(x-\theta x),\qquad
      k=K(x-\theta x)-2\alpha^2h^2 ,
$$
$\theta$ 为零层反射。固定两根正交颜色轴 $e,j$。除格距外省略位置下标，用
$$
 \begin{aligned}
      m_{u,R}&=\Pi\sqrt{2/g_R}\,s^u(x),\\
      D_R&=\Pi\big[((s^e(x))^2-(s^j(x))^2)/b_R\big],\\
      Q_R&=D_R+\tfrac\alpha2 m_{j,R}^2 .
 \end{aligned}
$$
真面余项写作 $Z_R=Q_R-\alpha m_{e,R}^2/2$。

在负侧连同零层，允许给出以下资料 $\mathcal A_R$：

* 全部 $e^\perp$ 真自旋坐标，因而知道 $e$ 轴绝对值。
* 任意内部键的 $e$ 色 FK 开闭记录，给定真自旋以 $1-\exp\{-2J_{ab}[s_a^e s_b^e]_+\}$ 独立开放。也可给出其余各轴的内部开闭记录。

可取全部或任意子资料。设 $P_{\mathcal A_R}$ 为原概率空间中对这份资料的条件期望。则
$$
 \boxed{\qquad
      \|(P_{\mathcal A_R}Q_R)_-\|_2\longrightarrow0,\qquad
      \liminf_R\|Q_R-P_{\mathcal A_R}Q_R\|_2\gtrsim_x k^{5/2}.
       \qquad}                                                      \tag{1}
$$
尤其只要在这些资料下可同时以二次均值恢复 $D_R$ 和 $m_{j,R}^2$，即有 $k=0$。若对每个固定 $x$ 都可恢复，便有 $K=2\alpha^2G^2$ 在全部非零位移成立。确实相应真面余张量在每个点的平方范数极限都为零，用跨面二点的 Cauchy，再以坐标反射隔开两点即得。

## 正部判别回到真面

只须先处理最大的资料。写 $P_{\mathcal A_R}$ 为 $P_A$。给定这份资料，在正侧按[FK 纵轴收缩](bond.md#把开边并入给定资料)进行[一组卫星](reservoir.md#只放一组卫星)检验。此处可以用真条件期望替代 Walsh 预测。纵轴反号仍为对称，卫星系数误差先在真面预测的二阶范数下趋零，再作 $P_A$ 是收缩。正侧原读数投影到 $\mathcal A_R$ 等于先过 $\Pi$ 再作 $P_A$，这是整层条件独立和开边只用非正侧自旋的结果。于是任一共同分布聚点上
$$
                   P_A D+\tfrac\alpha2(P_A m_j)^2\ge0 .             \tag{2}
$$
这里 $P_A D,P_A m_j$ 表所列格点量的联合极限。证明时不须给无限资料引入条件图。先对非正侧有限位置和有限开边作检验，格距固定时由柱或偶周期送热力学极限。对各有限卫星词的条件期望用有界鞅收敛放开资料，实根或恒零的多项式集合闭合。再按原次序送格距、卫星距离及卫星数即可。

由 Jensen，$P_AQ_R\ge P_AD_R+\alpha(P_Am_{j,R})^2/2$。用[真面各阶矩](../frame/predict.md#结论)，(2) 的负部收敛可传到二阶范数。再对任何子资料用 Jensen 即得 (1) 首式。这里不要求从横向真值单独读到 $m_{j,R}$。

## 真预测的负部

任取真面共同聚点 $(Z,m_e)$。由[真面条件二阶矩 (1)](../frame/predict.md#结论)，
$$
         m_e\sim\mathcal N(0,h),\qquad
         \mathbb E[Z\mid m_e]=0,\qquad
         \mathbb E[Z^2\mid m_e]=k/2,\qquad \mathbb E Z^4\le C_x .
$$
假定 $k>0$。在 $B=\{|m_e|\le t\}$ 上有 $\Pr(B)\asymp_x t$，$0<t\le1$。故
$$
 \begin{aligned}
   2\mathbb E[Z_-\,;\, B]
       &=\mathbb E[|Z|\,;\,B]
         \ge\frac{\mathbb E[Z^2\,;\,B]^{3/2}}{(\mathbb E Z^4)^{1/2}}
          \gtrsim_x (kt)^{3/2},\\
   \mathbb E[(Z+\tfrac\alpha2 m_e^2)_-\,;\, B]
       &\ge c_x (kt)^{3/2}-C_x t^3 .
 \end{aligned}
$$
取 $t=c'_x k$，$c'_x>0$ 充分小，因 $k\le 2\alpha^2 h^2$ 可保持 $t\le1$。由 Cauchy 得
$$
                 \liminf_R\|(Q_R)_-\|_2\gtrsim_x k^{5/2}.
$$
结合首式及负部映射的一阶 Lipschitz 性得到 (1)。只要 $Q_R$ 自身可恢复就够，并不要求两项分别可恢复。

## 允许用反射范数逼近

还有一条无需恢复整个有号量的判据。令 $A_R\ge0$ 为非正侧横向真值的任意局部读数，满足 $\sup_R\|\Pi A_R\|_2<\infty$，无需 $\|A_R\|_2$ 有界。则
$$
                      \liminf_R \mathbb E[Q_R\,\Pi A_R]\ge0 .         \tag{3}
$$
格距固定时读数可以有界，界依赖格距。可允许非负截断按反射范数逼近。因而若存在这类 $A_R$ 使
$$
                     \|\Pi A_R-(Q_R)_-\|_2\longrightarrow0 ,
$$
也必有 $k=0$。更定量地，(3) 使该逼近的二阶误差下极限至少为 $c_x k^5$。

为证 (3)，对横向量 $A_R$ 采用[单轴 Walsh 内积 (2)](../fock/walsh.md#只变换一根轴)。$\nu(\theta A_R)$ 非负且二阶范数等于真面预测的二阶范数，先按固定格距送柱宽。对 $D_R$ 的内积直接转到该基。对 $m_{j,R}^2$，先从正侧用固定小半径 $\delta$ 的光滑磁窗 $X_j(\eta_\delta)$ 作点逼近。设该窗方差极限为 $V_\delta$、镜像协方差为 $B_\delta$。用
$$
           X_j(\eta_\delta)^2-(V_\delta-B_\delta)
$$
作正侧读数。其真面预测和 Walsh 预测分别在二阶范数下逼近各自点磁预测的平方。此处先固定 $\delta$ 用[条件高斯律](../positive/mirror.md#给定截至一张平面的真自旋)，再用[横向点预测的各阶矩与逼近](reservoir.md#在带内消掉横向平方)送 $\delta\downarrow0$。因此两边内积的替换误差均趋零，所需仅是 $\|\Pi A_R\|_2$ 一致有界。Walsh 侧的第一因子是[正半定矩阵 (1)](reservoir.md#结论)中 $j$ 方向的格点近似，其负部由一致高矩在二阶范数趋零。与第二个非负因子用 Cauchy 即得 (3)。最后以 $(Q_R)_-$ 替换 $\Pi A_R$ 时，内积成为 $-\|(Q_R)_-\|_2^2$，得到所声称的误差下界。

(3) 使用的是 Walsh 非负性，任意依赖纵轴符号的非负半空间读数并不自动满足。同样，真面上有号测试的线性稠密性本身还不能给该非负逼近。
