# 任意整数荷的缩团修正与多项式代价

**研究推导，待复核。** 将[局部修正角](coat.md)的截断半径 $\delta>0$ 固定为**物理常数**。在一个比它小得多的团内放 $m=|b|$ 枚 $\operatorname{sgn} b$ 的单位荷，允许各自的截断球彼此重叠。目标是用普通概率读到[真实单点单位](../current/puncture.md#同一份原格族)的任意整数荷，避免缩团时产生 $e^{C/\lambda}$ 的代价。

## 公式

先固定格距 $\epsilon$ 并取[角律](../lattice/maxwell.md#定理一有涡线代价的-villain-权)的热力学极限。对团 $p=\sum_i d_i\delta_{x_i}$ 置 $P_p=\sum_i d_i p_{x_i}$，$u_p=\sum_i d_i u_{x_i}$，用[截断 Green 核](coat.md#定义)及[非中性行列式](../gauge/multiplet.md#逐点定标与任意内距)，记
$$
 \boxed{\quad
       W_p=\exp\{\mathscr D_\epsilon(p)+\|D u_p\|^2/(2c)\}
                      Z^p e^{-i(DP_p,Y)/c}.
      \quad}                                                        \tag{1}
$$
对两团 $p,r$ 总荷都为 $b$，两团各自的 $\delta$ 扩大支撑互离时，
$$
            E W_p\overline W_r=N_\epsilon(p)N_\epsilon(r) z(p-r),
       \qquad
            N_\epsilon(p)=e^{E(p)/(2c)+\mathscr D_\epsilon(p)} .      \tag{2}
$$
确实[梯度配方 (3)](coat.md#矩恒等式)中的确定性修正逐团相加，团内使用
$2(p,P_p)-\|DP_p\|^2=E(p)-\|Du_p\|^2$。
这一步保留了团内的全部自能与交叉项。

## 同一团的二阶矩

在单位球内选 $m$ 枚小球，闭包互离，各给一份光滑概率密度。将整份形状乘 $\lambda$，$0<\lambda\le1$，按相应格点求和归一。以 $x$ 为团心对 $W_p$ 作上述位置平均，再平均立方群，记 $D_{\lambda,\epsilon}(x)$。在每个固定非负紧质量段内有
$$
       \boxed{\quad
          \limsup_{\epsilon\downarrow0}
             E|D_{\lambda,\epsilon}(x)|^2
                      \le C_{b,\delta}\lambda^{-2\Delta_b} .
          \quad}                                                    \tag{3}
$$
这里先固定 $\lambda$，常数可依赖团内单位形状。不要求 $2\Delta_b<3$。

证明时把 (1) 写成 $m$ 个[单枚修正 (1)](coat.md#定义)的乘积再乘确定系数。$u_p$ 与单枚余势的全部内积除以 $c$ 一致有界，由 $\|Du_{x_i}\|_2^2=O_\delta(\epsilon)$。在固定 $\lambda$ 的互离位置上，由[相对行列式 (2)](../gauge/multiplet.md#逐点定标与任意内距)及[布朗余项缩放式 (3)](../lattice/fusion.md#布朗回路的有限部分)，系数的上极限至多
$$
     C_{b,\delta}
       \exp\{F_{\boldsymbol d}(\lambda\boldsymbol y)\}
                       \le C'_{b,\delta}
                               \lambda^{m\Delta_1-\Delta_b}.
$$
$\boldsymbol y$ 在未缩放形状内。没有出现团内 Coulomb 的 $e^{C/\lambda}$，因为 (1) 已经在整个团上一次去掉局部纵向涨落。

对模方中的 $2m$ 个单位标签，用[碰撞上界 (1)](smear.md#碰撞界)并把全部位置放回原形状。每个最近距离因子至多付 $\lambda^{-\Delta_1}$ 乘原形状上的因子，后者在网格 $\epsilon/\lambda$ 的体积元下有共同积分上界。两份确定系数和这些距离的总价格为
$\lambda^{2m\Delta_1-2\Delta_b}\lambda^{-2m\Delta_1}=\lambda^{-2\Delta_b}$。
立方平均可先用 Jensen。得到 (3)。


## 保持长距离的系数

在[连续单侧真空](../current/unique.md#结论)取固定 $t>0$。要求 $b$ 的点平台为零，未要求删去任何额外零测质量。记单点定标的反荷二点为 $S_b$，取 $R=\epsilon|x|$ 达到固定充分大物理值时，由 (2) 和[有号远端界](hinge.md#两端的单位)，
$$
   \left|
      \lim_{\epsilon\to0,\ \epsilon x\to z}
              E D_{\lambda,\epsilon}(x)
                              \overline{D_{\lambda,\epsilon}(0)}
                  - S_b(z)
      \right|\le C_b\lambda^{1/2048}/|z| ,
                          \qquad |z|\ge R_0 .                       \tag{4}
$$
固定窗口内的常数与单侧读法兼容。确实将每团与其中心的一枚总荷作板差。另一端的[固定镜距平方上界](../gauge/fusion.md#正时间板)和板差常数都对任意内距一致。在每个固定格距减去平移不变投影，按[预测 (2)](../../../ising-to-o-n/work/continuity/prediction.md#结论)用六个镜向的反射平方，两个位移项各付 $\lambda^{1/2048}$，再送格距。无需在合并前知道首项非零。

解释此处单侧的适用范围。沿[连续端点](../match/phase.md#点荷的有序判据)选逐层单侧真空；每层也可先取同侧的充分近普通质量以逼近当前有限组读数。单点定标平台趋零。任一固定 $\lambda$ 下，内部互离的点团的不变投影也趋零，否则在违反列用[投影传递 (1)](inherit.md#参数和结论)传给总荷点。两种团定标对固定直径只差共同有界的因子，这是[相对行列式](../gauge/multiplet.md#逐点定标与任意内距)中超过物理长度一的余项与单点之差绝对可和。于是旧的格点投影项在 (4) 中全部退出。每个固定 $\lambda$ 下的收敛在 $z$ 的分离紧集上一致。最后积分内部概率即得 (4)。

(3)–(4) 为[严格幂次](power.md)提供了可调的半径。固定物理近区只损失 $\lambda^{-2\Delta_b}$，远处已经可按 $\lambda$ 的正幂逼近。这里没有令 $\lambda$ 先于格距趋零。
