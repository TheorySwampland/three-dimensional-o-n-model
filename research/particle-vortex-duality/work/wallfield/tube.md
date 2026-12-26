# 齐次实质量和单侧真空的直管比较

**研究推导，待复核。** 把[归一化直管比较](../radial/history.md#结论)从零质量增量推到[实际的两份单侧律](../current/unique.md#结论)。保留原证明的[两阶局部提取](../radial/expansion.md#结论)和带权正历史估计，以下只补改变质量所需的输入与取极限次序。得到的[反射空间结论](neutral.md)不使用有隙真空中的实时间算子结论。

## 结论

取原齐次 GG，固定 $\kappa,d,e$ 和共同的反项处方，$J=*F/(2\pi)$，$c_e=e/(2\pi)$。令 $\mathcal T_I$ 表任一实紧质量段 $I$ 上的压强可微点及折点的两个单侧值。固定有限条互有正距离、长度严格正的有向直段 $\Gamma_\alpha$，端点荷 $q_\alpha=\delta_{x_\alpha}-\delta_{y_\alpha}$。令 $\eta_\rho$ 为[光滑径向单位核](../radial/path.md#同一条路的两种读法)，$s_{\rho,\alpha}=\eta_\rho*\Gamma_\alpha$，$\rho=d5^{-l}$。每一段可选
$$
       W_{\alpha,\mathrm p}
           =\mathsf m_1(x_\alpha)\mathsf m_{-1}(y_\alpha),\qquad
       W_{\alpha,\rho}
           =\exp\{-J(s_{\rho,\alpha})/c_e^2\}.
$$
点单极按[逐点乘法定标](../current/puncture.md#同一份原格族)，保留点间作用。令
$$
     C_t(\boldsymbol\sigma)=
      \frac{\big\langle\prod_\alpha W_{\alpha,\sigma_\alpha}\big\rangle_t}
           {\prod_\alpha\langle W_{\alpha,\sigma_\alpha}\rangle_t},
                       \qquad \sigma_\alpha\in\{\mathrm p,\rho\}.
$$
角括号为真实点律及源的积分。先取连续律，随后
$$
     \boxed{\quad
       \lim_{l\to\infty}
          \sup_{t\in\mathcal T_I}
          \max_{\boldsymbol\sigma}
          \left|\log C_t(\boldsymbol\sigma)-
                 \log C_t(\mathrm p,\ldots,\mathrm p)\right|=0 .
          \quad}                                                     \tag{1}
$$
实管和点单极的单段分母可很不相同，结论只比较各自除过单段真空值的正数。

## 先选共同周期

在略大实紧段内，先取 $t$ 属于[避开所有层例外质量的稠密可微点集](../current/unique.md#用有序比较从零增量传递)。固定格距 $\epsilon=a_N=d5^{-N}$，在每层冻结的中心加 $\tfrac12 t\epsilon^2\sum_x|Z_N(x)|^2$，沿任意充分大共同容许周期送体积。同一有限环面计算所有段的联合表、单段及全部选择。固定层的点荷可用有限弦移位，实磁源可用指数矩截断，故[层唯一性](../current/layer.md#结论)给同一热力学值。所用锐窗及标记辅助周期的除数都能在这一步满足。先在这些 $t$ 证明对数误差上界，**常数**对整个紧段共用，允许热力学和去格距的收敛门槛依赖 $t,\rho$。

对每个选择按[整数弦和实管的共同正积分](../radial/tube.md#确切的正积分)构造 $s=s^{\mathrm p}+s^{\mathrm r},A_N,F,B_F,H(s),\mathbb Q_s$。$H(s)$ 是有限环面的正 Poisson 表特征值，$\mathbb Q_s$ 是在拉回后按指数差改权再归一的真空增广律。该恒等式逐格成立，因为确定联络的变化保留全部站模长。设 $q_{\alpha,\mathrm p}=q_\alpha,\ q_{\alpha,\rho}=\eta_\rho*q_\alpha$，$G=(-\Delta)^{-1}$。由[点源联合变换](../lattice/phase.md#结论)及[两段换算 (4)](../radial/path.md#同一条路的两种读法)，固定 $\rho$ 充分小后，
$$
 \log C_t(\boldsymbol\sigma)
   =-c_e^{-2}\sum_{\alpha<\beta}
      \langle q_{\alpha,\sigma_\alpha},G q_{\beta,\sigma_\beta}\rangle
     +\lim_N\lim_n\log\frac{H(s)}{\prod_\alpha H(s^\alpha)}.            \tag{2}
$$
$n$ 为周期边长的格步数。确定二次式逐对交叉，实管支撑互离消去同点内积，点定标常量全消。固定 $\rho$ 时，实管的逐面离散与光滑测试读数的差由[补偿磁通的二阶连续性](../guard/compensate.md#记号和结论)消去，确定纵向项直接取极限。因各段分离，(2) 的第一项随 $\rho\to0$ 趋于全点值。

## 拉回读数的质量一致界

这里要检查的是[沿段的小势 (3)](../radial/representative.md#拉回概率)。所需概率是除以**本身**带权配分的，不能只在普通真空上控制细管。以下 $\mathfrak f$ 为动能单位最细真面，$P$ 为闭面投影，$U_q$ 为同单位的确定纵向面，$q=\partial s^{\mathrm p}$ 含 $k$ 个单位点，$\Delta_1$ 为逐点指数。沿用[实源配方](../guard/charge.md#正实源的相对界)
$$
    W_q(v)=H_q e^{-\|Pv\|^2/2}
                \mathbb E_q e^{(v,\mathfrak f-U_q)},\qquad
    v_0=-2\pi *^{-1}s^{\mathrm r}/g_N .
$$
这里 $H_q=H(s^{\mathrm p})$，$H(s)=W_q(v_0)$，$W_q$ 与上节的逐段 $W_{\alpha,\sigma}$ 分开。对拉回后的最细真空面 $X_N$，有
$$
  \mathbb E_{\mathbb Q_s} e^{(u,X_N)}
    =e^{\|Pu\|^2/2-(u,PF/g_N)}
                       \frac{W_q(v_0+u)}{W_q(v_0)} .                \tag{3}
$$
确实拉回前为荷 $q$ 的实倾斜。$X_N=\mathfrak f-F/g_N-v_0$，而 $U_q=(1-P)(F/g_N+v_0)$。代入即得，保留了与 $v_0$ 的交叉项。

在固定 $\rho$ 的上述两次极限内，分母的下界是
$$
    \liminf_N\liminf_n \epsilon^{-k\Delta_1}W_q(v_0)
                                   \ge e^{-C(1+\rho^{-1})}.         \tag{4}
$$
说明 $\rho^{-1}$ 的幂次。$H_q\asymp\epsilon^{k\Delta_1}$ 来自[紧段双边比较](../guard/plate.md#负质量与逐站夹逼)和[互离行列式](../current/puncture.md#实源的一致界)。$\|v_0\|\le C/\rho$，一阶均值用[补偿后的共同矩界](../guard/compensate.md#记号和结论)只付 $C/\rho$。由[实倾斜协方差下界](../gauge/duplicate.md#扇区与源)，对 $\log W_q$ 在零作下支撑，二阶损失至多真空亏量
$$
       \tfrac12\{\|Pv_0\|^2-\mathbb E_0(v_0,\mathfrak f)^2\}.
$$
在连续律上按[高动量亏量 (1)](../gauge/ultraviolet.md#结论)至多为 $C\int |p|^{-1}|\widehat{s_{\rho}}(p)|^2\,d^3p$，$s_\rho$ 表全部实管之和。每段取轴向和横向分量，以 $|p_\perp|^{-1}$ 控制权，沿轴向用区间的 Plancherel，横向积分径向光滑截断得 $C/\rho$。相加即 (4)，常数对紧段一致。无点时 $H_q=1$。

分子在定层送周期后用[任意多枚互离单位荷的穿点实源界](../radial/lowpass.md#结论)，至多 $C\epsilon^{k\Delta_1}(1+\|v_0+u\|^2)^{2k\Delta_1}$，无荷时至多一。取 $u$ 为 $\lambda$ 倍任一范数有界的粗面测试的转置提升，实平均收缩，且 $\|PF/g_N\|\le C$ 由[几何界 (4)](../radial/tube.md#统一的几何界)。故 (3) 给
$$
        \limsup_n\mathbb E_{\mathbb Q_s}e^{\lambda(v,X_j)}
                       \le C e^{C/\rho+C\lambda^2},\qquad \|v\|\le C_1 .
                                                                    \tag{5}
$$
只需 $N$ 在固定 $t,\rho$ 后足够大。这里每个高度及反射盒内所需的测试可先在该层选定，送体积时支撑有限。对 $a_j\ge\rho^{4/3}$ 的层，及整数弦全部层，仍用[沿段格路填面](../radial/representative.md#拉回概率)。其它层用 (5) 估计反射延拓后的势，阈值 $C_2g_j^{-3/4}$ 的平方支配 $C/\rho$，取 $C_2$ 大即可求和。故原小势事件及从粗向细的保持均成立。

## 在同一实质量上使用两阶提取

这里列明[正历史证明](../radial/history.md#可变的停止高度)在改变 $t$ 时使用的条件。取 $g_j=e\sqrt{a_j},\ \ell_j=-\log g_j$。有限次所需的截尾精度先定，再重选共同的高层锐窗，最后取 $h$ 足够大。

* **局部作用。** 从 $j$ 看，质量方向输入为 $\beta_j=t a_j/(2e^2)$，全部 $j\ge h$ 均在 $|\beta_j|\le1/2$，每层的冻结误差在充分大环面上仍有余量。按[紧段高层递推](../guard/plate.md#负质量与逐站夹逼)及[无移除导数 (5)–(7)](../convex/action.md#任意固定的质量增量与锐窗)，相互作用和定阶导数有共同局部界。经典能量、确定的[软钉磁核](../radial/pin.md#磁隙和多步均值)、纯 Maxwell 提升与 $t$ 无关。全局相位和电荷共轭仍保持。因而[参考行 (3)、(5)](../radial/row.md#内区的两阶)的允许槽型未变，$W$ 的系数在**同一个** $t$ 上取，宽管中的 $R^{-3}$ 差是两个确定输入之差，仍由该共同局部界和[小表一步恒等式](../convex/join.md#小表一步恒等式)支付。子层正曲率来自固定父表时的软钉和自由键核。这里只用这个隙，无须未钉的终点标量凸性。因此[多步高斯传递](../radial/carry.md#每一层的代价可加)和[两阶提取 (1)–(2)](../radial/expansion.md#结论)逐质量可用，共用 $C\ell_j^C g_j^{1/4}$ 的一步误差。固定高度换背景时比较的是同一个真空函数在两份靠近数据上的值，其导数界一致。校正系数差趋零的证明中先合并有限层，再用该页的多步几何尾，亦对 $t$ 一致。
* **窗口内的正积分。** [真空守卫](../guard/half.md#结论)对给定下端以上的质量成立，[实际活动梯度](../gauge/smooth.md#结论)在实紧段可取任意固定幂精度。故[单标记正边缘](../convex/surface.md#终点测度)及条件密度比较均可用。用的是[原窗比较的局部步骤](../failure/lower.md#逐站缩窗)，带权部分取直管自己的两阶作用及[分离段条件比 (2)](../radial/history.md#将各段的校正放在同一闭盒)，不采用大荷行列式常数。多项式校正的加权行尾、窗内散度和逐步保留只用上条子层下界及固定对数幂余量。由此该页 (3) 两个方向和 (4) 的误差仍取
    $$
         \delta_k=C\sum_{j\ge k}
                (\ell_j^C g_j^{1/4}+e^{-c\ell_j^3}).
    $$
* **恢复相对质量。** [该页 (5)–(8)](../radial/history.md#归一常数和终点势平移)先从固定 $k_0$ 上真空守卫概率至少 $1/2$ 及有界 $D_{k_0}$ 出发。每步 $|d_j|\le C\ell_j^C g_j^{-2}$，故归一常数的对数上界仍为 $C\ell_k^C g_k^{-2}$。截管后的主损失 $C\ell^C g^{-8/3}$ 使用的是真空次高斯界、正规行导数及终点角平移，均在同一紧段有效。因而[剩余方差和局部平移](../convex/split.md#剩余方差)取 $R_*=\lceil g^{-17/18}\rceil$ 仍给相对于原配分的单面尾。拉回后的理想标量由[任意实倾斜的比较 (1)](../guard/charge.md#结论)控制，各角字符只多确定相位。再用 (5) 给最细面及沿管实势，按[最高失败层](../radial/history.md#真实拉回守卫及同一份终点集合)求和，失败质量至多 $Ce^{-c\ell_h^3}$，按先固定 $\rho$ 再送 $N$ 的上极限读。

于是对给定几何，$h$ 足够大、$l$ 再足够大，仍有
$$
 H(s)=e^{-B_F-\sum_\alpha d_{>h}^\alpha+O(\delta_h)}
                \int_{G_h}\exp\{-\textstyle\sum_\alpha D_h^\alpha\}
                                                       d\mathsf m_h . \tag{6}
$$
误差按[原对数比](../radial/history.md#结论)理解。$G_h,\mathsf m_h$ 在同一 $t,N,n$ 上对所有段选择和子表共用。固定 $h$ 后换成整数弦，各 $D_h^\alpha$ 的差在 $G_h$ 上的上确界随缩管趋零，以上界的两次上极限计。这里没有把不同质量的边缘作比。

## 传到指定端点

在 (2) 用 (6)，联合表与各单段的 $d_{>h}^\alpha$ 精确相消。$B_F$ 的交叉项按截断外的几何极限趋于全点值。两份正积分的对数差用作用差的上确界控制。因此在所选稠密集上对每个充分大的 $h$，
$$
        \left|\log C_t(\boldsymbol\sigma)
                     -\log C_t(\mathrm p,\ldots,\mathrm p)\right|
                        \le C\delta_h+\omega_h(l),\qquad
                              \lim_{l\to\infty}\omega_h(l)=0 .       \tag{7}
$$
右边只依赖质量紧段和固定几何。保持 $l,h$ 固定，沿该稠密集从指定一侧趋于任一目标质量。按[实磁源及点核的单侧极限](../current/unique.md#真实磁通倾斜的质量序)，(7) 左边的有限多个积分逐一收敛且极限严格正，故同一上界成立。再送 $l\to\infty$，最后 $h\to\infty$，即得 (1)。无需把有隙点的真空稠密性对质量取极限，也无需对每个任意偶周期单独建设直管正历史。
