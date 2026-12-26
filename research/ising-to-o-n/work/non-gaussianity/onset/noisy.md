# 在越来越薄的一条带上复原真面预测

**研究推导，待复核。** 三维零场最近邻单位球面模型，固定有限 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。用[镜像两窗](gap.md)和[薄带的全部线性预测](../schur/strip.md)的 $3/2<\rho<2$ 宽二荷纪录、W 及共同子列。这里不用二荷平方可积，不对一个割内的各点依次假设矩阵消元。以下也是对多质量分支的必要条件。

用 $\mathbf X_i=\sqrt2 s_i$，$X_i$ 表第一分量，$V(i,j)=\mathbb E X_i X_j$，$g_R=V(0,Re_1)$。令 $f$ 为在 $x_1=R/4$ 的一枚光滑非负切向概率窗除以 $\sqrt{g_R}$，$\theta$ 为关于 $P=\{x_1=0\}$ 的反射。置
$$
       U=X(f),\qquad U' = X(\theta f),\quad
       m=\mathbb E[U\mid s_P],\quad
       B_R=\|m\|_2^2=V(f,\theta f),\quad
       L_R=\|\Pi_P U\|_2^2 .
$$
$\Pi_P$ 表向层上单点磁坐标的闭线性张成作投影。$B_R\to\mathcal B$、$L_R\to\mathcal L$，有两种或更多磁质量时 $\mathcal B>\mathcal L$。以下固定 $d=d_R\to\infty,\ d=o(R)$，$M\ge2$，$S=Q_{\lfloor MR\rfloor}\cap\{|i_1|\le d\}$，整条无限带记作 $D$。

## 平方误差及导数

给出 $S$ 上的报告
$$
        Y_i=\sqrt t\,\mathbf X_i+Z_i,\qquad t=A/d,\qquad 1\le A\le d ,
$$
其中 $Z_i$ 是独立标准 $N$ 维高斯。令 $u(Y)=\mathbb E[U\mid Y]$，对任意实表 $x\in(\mathbb R^N)^S$ 定义
$$
                    F(x)=\mathbb E_Z u(\sqrt t x+Z).
$$
存在与 $R,M,A,d$ 无关的 $c,C>0$，使
$$
 \boxed{\begin{aligned}
  \mathbb E|u(Y)-m|^2,\ \mathbb E|F(\mathbf X_S)-m|^2
      &\le C E_R,\qquad E_R=d/R+e^{-cA}+1/M,\\
  \sum_{k\ge1}\frac{\mathbb E\|\nabla^k F(\mathbf X_S)\|_{\rm HS}^2}
                           {k!\,t^k}
      &\le C E_R .
 \end{aligned}}                                                     \tag{1}
$$
导数在整个欧氏空间取，包含不同位置的混合导数，分母不含 $S$ 的点数。特别地可取
$$
       A=C_0(1+\log(R/d)),\qquad M=R/d
$$
于 $d\ge C_0(1+\log(R/d))$，$C_0$ 充分大。此时平方误差 $O(d/R)$，一阶总平方梯度 $O((1+\log(R/d))/R)$。只用 $d\to\infty$ 时可将 $A$ 截短到 $d$，仍有 $E_R=o(1)$。

令 $m_\pm$ 为给定 $D$ 上全部真自旋后 $U,U'$ 的条件均值。由[整层 Markov 性](../../ising-ii/plane.md)，只须分别读取 $+d,-d$ 上的自旋。以 $\theta_d$ 表示关于 $+d$ 层的反射。有
$$
  \mathbb E|m_+-m|^2= V(f,\theta_d f)-V(f,\theta f)
                  \le C d/R
$$
及另一侧的同一式。第一步用条件期望的塔性质及反射拼接。第二步在单层窗关于法向的正收缩谱上比较 $\lambda^{R/2-2d}$ 与 $\lambda^{R/2}$，其差至多 $Cd/R$。单层窗无反射的方差一致有界，由[面核行和](gap.md#硬命中至少收回线性预测)。

条件于整条带后两侧独立，故
$$
     \mathbb E\operatorname{Cov}(m_+,m_-\mid Y)
       =\mathbb E\operatorname{Cov}(U,U'\mid Y)
       \le C(e^{-c A}+1/M).
$$
末步先在偶周期体积应用[带噪声的实路估计 (2)](../../continuity/noisy-path.md#一条带削弱参数的路)，相应剂量是 $2t$。留在大盒的跨面路在带上访问至少 $d$ 个不同格点，按[给定步列后的估计](../schur/strip.md#真实带的衰减)支付第一项。出大盒的质量用六面反射及普通轴值 $g_{\lfloor M R\rfloor}\lesssim M^{-1}g_R$ 支付。该出界证明中转移距离可减小一个固定因子。这里取切向支撑在单位盒内，$M$ 有界时也可付全部质量。固定 $R,M,d$ 后只看有限组噪声记录，有限体积条件矩的平均传到热力学极限可直接用有界真自旋和高斯密度的共同上界。

于是反射对称性给
$$
  \mathbb E\operatorname{Var}(m_+\mid Y)
  =\mathbb E\operatorname{Cov}(m_+,m_-\mid Y)
     +\tfrac12\mathbb E\operatorname{Var}(m_+-m_-\mid Y)
  \le C E_R.
$$
这就给出 (1) 首行，因为 $u(Y)=\mathbb E[m_+\mid Y]$，第二个误差还可用 Jensen。最后对每个 $x$ 把 $u(\sqrt t x+Z)$ 关于 $Z$ 作 Hermite 正交展开。$k$ 次系数张量为 $t^{-k/2}\nabla^k F(x)$，按有序指标用平方范数除以 $k!$ 计费。左端级数恰为 $\mathbb E\operatorname{Var}(u(Y)\mid s_D)$，由首行上控。

## 同时消去带内任意线性读数

令 $A,M\to\infty$，仍可任意缓慢。用上述 $t=A/d$。存在支在 $S$ 的确定线性系数 $b=b_R^{\rm lin}$，使
$$
 \begin{aligned}
     F_0(x)&=F(x)-\sum_{i\in S} b_i x_i^1 ,\\
   \|F_0(\mathbf X_S)-(m-\Pi_P U)\|_2&\to0,\qquad
                \|\Pi_D F_0(\mathbf X_S)\|_2\to0 ,\\
 \sum_{k\ge1}\frac{\mathbb E\|\nabla^k F_0(\mathbf X_S)\|_{\rm HS}^2}
                           {k!\,t^k}&\to0 .                         \tag{2}
 \end{aligned}
$$
这里投影 $\Pi_D$ 允许任意有号系数及全部分量，不局限于均匀或平滑观测。$m-\Pi_P U$ 有中心高斯极限，方差 $\mathcal B-\mathcal L$。可同时保留任意固定多个正高度的窗，极限联合高斯，协方差按镜像内积减去平面线性投影内积计算。

确实，给定任意固定平滑紧支面窗 $a$，以 $R^{-2}/\sqrt{g_R}$ 计其权，把这列权在 $2d+1$ 层上均分得到 $b(a)$。带平均与原层之差按磁二阶范数趋零，因为层间距除以 $R$ 一致趋零，[薄端收敛](../replica/roughend.md)允许平行层重合。又有
$$
       t^{-1}\|b(a)\|_2^2\le C_a/(A R^2g_R)\longrightarrow0
$$
由 $R^2g_R\gtrsim R^2 b_R\to\infty$。连续平面投影的变分上确界可用这类 $a$ 逼近，离散投影方差已趋于该上确界。对逼近序列取充分慢的对角就得到 $X(b)-\Pi_P U\to0$ 于二次均值，且 $t^{-1}\|b\|_2^2\to0$。

由 (1) 得 (2) 的近似及导数估计。带内投影部分，注意
$$
 \|\Pi_D(m-\Pi_P U)\|_2
       \le\|m-m_+\|_2+\|\Pi_D U-\Pi_P U\|_2=o(1).
$$
最后一项用[薄带上的全部线性预测 (1)](../schur/strip.md#结论)。关于联合律，先将 $U,U'$ 和固定测试 $a$ 的面窗用窄体窗平滑，W 及面磁二阶收敛给出联合高斯极限。用[真平面条件律 (2)](../positive/mirror.md#给定截至一张平面的真自旋)得 $m$ 与平面测试的联合高斯律。具体地，单侧的磁特征函数给定平面后等于均值项乘确定高斯因子加一次均值下的消失项。乘平面特征函数再积分，除以确定因子即可。最后用上述线性逼近。整个论证可按任意有限列同时进行。

## 一列互不相关的极限方向

若 $G$ 的质量谱在某个有界区间有无穷多支撑点，则 (2) 的极限空间包含任意多个正交单位方向。可用同一枚非负非零切向窗 $c$，法向取任意多个不同正高度 $h_j$，各高度取整。对任意实系数 $\lambda_j$，极限方差是
$$
   \int |\widehat c(k)|^2
        \min_{a\in\mathbb R}\int
           \left|\sum_j\lambda_j e^{-h_j s}-a\right|^2\,dm_k(s)\,d^*k ,
     \quad s=\sqrt{|k|^2+\lambda},\quad dm_k=\frac{d\mu(\lambda)}{2s}
$$
其中 $\widehat G(\xi)=\int (|\xi|^2+\lambda)^{-1}d\mu(\lambda)$，见[单切频投影](gap.md#硬命中至少收回线性预测)。若方差为零，在一个非零切频上，指数和必在有积点的集合上常值。由解析性和指数无关性，全部 $\lambda_j$ 为零。故可在取极限前按这份有限维的极限内积正交化。

进一步，在取 $M=R/d$、$A=C_0(1+\log(R/d))\le d$ 时，这些方向能在一阶总能量
$$
                      O\big((1+\log(R/d))/R\big)                   \tag{3}
$$
的量级同时出现。为此需在 (2) 的逼近中另取 $\|b\|_2^2=O(1/R)$。若 $d Rg_R\to\infty$，则由 $\|b(a)\|_2^2\le C_a/(dR^2g_R)$ 直接可行。对于其它带宽，(3) 只对 (1) 中未扣线性项的方向作此断言。特别 $d=\lfloor R/\log R\rfloor$ 时 $dRg_R\to\infty$，因为 $R^2 b_R\gtrsim R^{2-\rho}$。这时只须在此带上对上述奇函数控制扣去全部线性坐标以后的方差。例如若有
$$
        \|(I-\Pi_D)H\|_2^2
          \le o(R/\log\log R)\,\mathbb E\sum_{i\in S}
                                       |\nabla_i H(\mathbf X_S)|^2
$$
对这组 $H=F$ 成立，就排除多质量。不要求对线性函数本身有谱隙增益。这里没有证明这份方差界。[回归纪录](recurrent.md)的 $\beta<2$ 情形必给出无穷多个方向。$\beta=2$ 时没有这些方向，以上论证不排除牛顿核。

## 不需指定带宽速率的判据

若对任意固定 $M,A$，对支在 $Q_{MR}$ 内的奇函数族 (1) 有
$$
       |(I-\Pi_D) F\|_2^2
                \le o_{M,A}(R)\,\mathbb E\|\nabla F\|^2
$$
一致于 $1\le d\le R/8$，则也排除多质量。事实上先固定 $M,A$，取 $d/R$ 足够慢地趋零，使 $o_{M,A}(R)/d\to0$。由 (1) 得 $\|(I-\Pi_D)F\|_2\to0$，故
$$
      \mathcal B-\mathcal L
          =\lim_R\|(I-\Pi_D)m\|_2^2
          \le C(e^{-cA}+1/M).
$$
让 $M,A$ 依次趋于无穷即得。同一估计还说明，在多质量反设下，可固定充分大的 $A,M$，再固定充分小的 $\epsilon>0$，在 $d=\lfloor\epsilon R\rfloor$ 获得非线性预测的正下界和 $O_{\epsilon,A,M}(R^{-1})$ 的总梯度平方上界。此处用 $\lim_{\epsilon\downarrow0}\limsup_R(\|\Pi_D U\|_2^2-L_R)=0$，若失败，取对角就是与薄带命题冲突的 $d=o(R)$。
