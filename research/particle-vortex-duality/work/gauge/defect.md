# 局部角响应与真实磁通方差的差

**研究推导，待复核。** 按[从正频率读长波角响应](../convex/twist.md)的选数与记号。$a=d5^{-h},\ g=e\sqrt a,\ \ell=-\log g,\ s=5^{N-h}$，$t_h=2Be^2/a$，$m=\sqrt{2B}g=\sqrt{t_h}\,a$。用固定相位的标量积分扣除纯角 Hessian 后的
$$
            k(w)=\mathbb E K_\alpha(\bar w,w) ,
$$
角方向以未除 $g$ 的真实键角计，不可变行列取零。$\mathbb E$ 是原正分解上的全平均。对任意固定的充分大 $B$ 紧段，取高处锐窗常数 $K'$ 足够大，预留[局部光滑比较](smooth.md#结论)与[低频观测](observation.md#正活动积分上的舍入)所需的全部固定幂次。幂次只用盒体积 $O(g^{-6})$、有界阶导数与测试支撑，和 $K'$ 无关。该选择仍满足[正分解的条件](../current/patch.md#结论)。

## 结论

取 $\varphi\in C_c^\infty(\mathbb R^3;\mathbb C^3)$ 固定，$w(x)=\sqrt m\,\varphi(m(x-z))$。则
$$
 \boxed{\quad
       m\,k(w)\le
             \int \Pi_1(|p|^2)|\widehat\varphi_T(p)|^2
                                      \frac{d^3p}{(2\pi)^3}
                       +\frac{C_\varphi}{B}+o_B(1).
 \quad}                                                            \tag{1}
$$
$\Pi_1$ 为[有质量极化](screening.md#极化与全窗极限)。误差按先送每层体积、再去格距、最后 $h\to\infty$ 的上极限理解。对格点中心 $z$ 一致。$C_\varphi$ 与 $B$ 无关。固定紧支与有限个几何形状时可对其有界线性组合一致使用。特别，取 $D_\star=A/m$，$0<\eta$ 固定，$a_0$ 为常实向量，$\psi$ 实光滑紧支，令
$$
    w_\star(x)=a_0\,\psi((x-z)/D_\star)e^{i\eta m x_j}.
$$
则
$$
 \boxed{\quad
    \limsup_{A\to\infty}\limsup_{B\to\infty}
       \limsup_{h\to\infty}\limsup_{N\to\infty}\limsup_{n\to\infty}
       \sup_z\frac{k(w_\star)}{m D_\star^3}
        \le \|\psi\|_2^2\,\Pi_1(\eta^2)|P_{e_j^\perp}a_0|^2 .
 \quad}                                                            \tag{2}
$$
本页只需上界。关键在于先把固定相位角 Hessian 换为较小标量积分盒的上界。局部化后余项恰为一份**可平方估计的一阶导数**。

## 额外冻结标量

只须实 $\varphi$。取[低频观测](observation.md#结论)中的嵌套固定物理盒，以 $z$ 为内点，余量固定。标量盒 $D$ 用[带孔正分解](../current/patch.md#非负分解与另外两枚标记)的整块并，必要时调整盒边，不缩小余量。$\Omega$ 可再取一个更大立方作反射，所有变分离其边界有固定物理距离。令 $\mathcal E$ 为离散种子表 $S$ 在所用区域及固定足够大的盒格余量内为空的事件，含新增的两种失败标记。由该页 (3)，$\mathbb P(\mathcal E^c)$ 小于 $g$ 任意幂。这里支撑的物理直径为 $O_\varphi(a/m)$，故无论中心如何选择，仅需排除固定数目的 $d$ 盒。

在 $\mathcal E$ 上有 $D\subset\Lambda$，$I\subset\mathcal I$，且 $D,\Omega$ 全部在标记及冻结带的远处。固定[孔的相位 $\alpha$](../convex/phase.md#同步相位与正测度)、离散表、键及保留数据，再固定 $\Lambda\setminus D$ 的标量，改用仅积分 $Z_D$ 的负对数 $\Psi_D$，仍含 $D$ 内的原块标量惩罚 $g^2\sum_Q |Q|F(z_Q)$。纯角守卫乘子保留在 $\Psi_D$ 外。由[条件 Hessian 公式 (5)](../convex/phase.md#固定相位的导数)和全方差分解，
$$
   \mathbb E\,\mathbf1_{\mathcal E}\partial_w^2\Psi
          \le\mathbb E\,\mathbf1_{\mathcal E}\partial_w^2\Psi_D .    \tag{3}
$$
确实两边直接二阶项相同，左边减去的方差还包括新增冻结数据下条件均值的方差。$\partial_w$ 是以实际角 $U\mapsto U e^{i\tau w}$ 计的方向导数。$\mathcal E$ 仅依赖离散表，在此积分不变。其补集上[固定相位的空间尾](../convex/phase.md#固定相位的导数)及纯角核的逐站界只损失固定多项式，故可忽略。$\mathcal E$ 上纯角核 $H^{\rm f}$ 在 $w$ 方向可以用 $H_s$ 代替，误差按[纯角比较 (2)](../convex/response.md#结论)小于预留的高幂。

令 $D_w$ 是全部相关正密度的负对数沿 $U\mapsto U e^{i\tau g w}$ 的一次导数，使用 $\Psi_D$ 并含角守卫。对 $O=(X_h,D_1w)$，$X_h$ 为真粗面，$D_1$ 为键到面的外差分，在 $\mathcal E$ 上 $O$ 可由局部面主角读取，且
$$
                  \partial_\tau O=\|D_1w\|^2 .
$$
按[两次 Haar 分部积分 (9)](../current/patch.md#两次分部积分)用于此次额外冻结，得到
$$
 \begin{aligned}
      \mathbb E\mathbf1_{\mathcal E} O D_w
           &=\mathbb P(\mathcal E)\|D_1 w\|^2 ,\\
      \mathbb E\mathbf1_{\mathcal E} D_w^2
           &=g^2\mathbb E\mathbf1_{\mathcal E}\partial_w^2\Psi_D
                                                 +o_B(g^4 N_m),
                                  \qquad N_m=m^{-3}.                \tag{4}
 \end{aligned}
$$
边界仍由同一组平坦角乘子处理，外部标量一经固定不会增加角截断。实际作用的一、二阶导数在此域逐项有[局部界](smooth.md#结论)，条件积分只损失固定多项式。所有受影响的角乘子仅有 $O_\varphi(g^{-C})$ 项，按[乘子的矩估计](../current/patch.md#两种角乘子)其对数二阶导数之和在平均绝对值下小于任意幂，且对数一阶导数之和的平方也同样小。此处在原正测度上估计，不要求固定孔形下亦有这些尾。

合并 (3)–(4)，展开 $D_w-O$ 的平方；$\mathcal E^c$ 上用真面次高斯性。由 $(w,H_sw)\ge\|D_1w\|^2$，
$$
       g^2 k(w)\le \|D_1 w\|^2-\mathbb E O^2+
                \mathbb E\mathbf1_{\mathcal E}|D_w-O|^2
                                          +o_B(g^4 N_m).          \tag{5}
$$

## 回到无标记的局部观测

下面证明
$$
             \mathbb E\mathbf1_{\mathcal E}|D_w-O|^2
                  \le C_\varphi g^4 N_m+o_B(g^4 N_m).              \tag{6}
$$
给完整正分解添[实角坐标 (4)](observation.md#反射立方上的坐标)的独立高斯。在 (4) 末段的导数估计后可先去掉角乘子的一阶项。其余 $g\partial_w\Psi_D$ 在 $\mathcal E$ 上至多为 $C_B g^{-C}$，故计算平方时可再要求[实角规范 (1)](observation.md#结论)的事件 $E$，包括 $x_Q\le S$，$S$ 取大于角平均门槛。实际角变化用变化前固定的 $\lambda$，不对规范的可测选择求导。

给定全部外围数据和一份这样的角表 $g X$，用[未折叠的局部导数比较](smooth.md#结论)。在 $D$ 内整个标量圆盘积，未积分作用的 $g\partial_w$ 导数与 $V$ 的相应导数之差至多任给的高幂。条件密度也可换成 $V$ 加原惩罚的积分，因两作用之差的振幅沿圆盘积内线段积分一阶标量误差后仍是所需高幂。这里[外围判定和相位](../convex/phase.md#所用变量与输入)不读内标量，卷入 $D$ 及其余地的全表均小，远处允许任意合法移除。$D$ 外标量再置零的代价小于任意幂，由[外部标量插值](observation.md#正活动积分上的舍入)。在当前 $X$ 上混合惩罚和额外角惩罚全为零，所以
$$
     g\partial_w\Psi_D=(X,H_s w)+S_w(X)+O_B(g^4),
            \qquad O=(X,D_1^*D_1 w).
$$
$S_w$ 定义见[局部角导数](score.md#结论)。这些是逐配置的局部替换，未在带孔积分上对人工纵向势作分部积分。

在 $\mathcal E\cap E$ 上分别估两项的平方。它们只读终点键与添入的独立高斯，故非负积分可按全部种子及相位求和后用原正增广律的对应期望上界。正分解对原读数的保持见[保留端换元](../guard/hole.md#换元与全部外部因子)及[团相位换元](../convex/phase.md#同步相位与正测度)。由[观测的平均界 (2)–(3)](observation.md#结论)，两项分别至多 $C_\varphi g^4N_m+o_B(g^4 N_m)$ 和 $C_\varphi m^2$。固定 $B$ 时 $m^2=o_B(g^4N_m)$，故得 (6)。

## 真实方差和粗面模板

令 $\lambda=a/m=1/\sqrt{t_h}$，$h_\varphi=\operatorname{curl}\varphi$，$h_{\varphi,\lambda}(x)=\lambda^{-3/2}h_\varphi(x/\lambda)$。固定 $h$，体积及细层两次极限后，$O$ 是一枚[帐篷模板](../diagonal/projection.md#两次极限)合成窗 $k_h$ 上的 $Y$。按[合成窗比较](../current/photon.md#从粗面读一个横向窗)，以 $az$ 为中心平移后
$$
                  \|k_h-h_{\varphi,\lambda}\|\le C_\varphi m .
$$
这只用格步比 $a/\lambda=m$ 小，合成窗重标到大小一后，帐篷重叠之和为一，$m^{-3/2}D_1 w$ 为对应导数加 $O(m)$。中心依赖环面时，先平移原格真面读数再取该极限。

要保留一阶系数，纯 Maxwell 方差误差需二次精度。写 $C_s$ 为[纯面条件协方差](../diagonal/projection.md#有限环面)，$v=D_1w$ 在其像内。由[变分公式](../current/heavy.md#纯角能量的长波归一)，
$$
    0\le\|v\|^2-(v,C_s v)
          \le (v,(C_s^\dagger-I)v)
          =(w,H_sw)-\|v\|^2
          \le C\|\nabla v\|^2=O_\varphi(m^2).
$$
在前两次极限，$(v,C_sv)\to\|P_T k_h\|^2$。另一方面
$\mathcal D_t(u)=\|P_T u\|^2-\mathbb E_t Y(u)^2$
是半正定型且至多 $\|u\|^2$。由[有质量极化 (1)](screening.md#极化与全窗极限)，
$$
   \mathcal D_{t_h}(h_{\varphi,\lambda})
           =\frac{g^2}{m}
              \left[\int\Pi_1(|p|^2)|\widehat\varphi_T(p)|^2
                            \frac{d^3p}{(2\pi)^3}+o_B(1)\right].
$$
确实 $e^2\lambda=g^2/m$。故由该型的 Cauchy–Schwarz，换到 $k_h$ 只付 $O_\varphi(m^2+m\sqrt{g^2/m})=o_B(g^2/m)$。以上对任意周期聚点成立，给出 (5) 中前两项之差的极限系数。用 (6) 并乘 $m/g^2$，余项为 $C_\varphi g^2/m^2=C_\varphi/(2B)$，即 (1)。

## 局部平面波

对 $w_\star$ 取 $\varphi(x)=a_0\psi(x/A)e^{i\eta x_j}$。常相位不影响 $k$。实、虚方向分别用 (1)，因 $w_\star$ 与 (1) 的窗相差因子 $1/\sqrt m$，除以 $mD_\star^3$ 后右侧为 (1) 的积分除以 $A^3$ 及 $C_\varphi/(B A^3)$ 和趋零项。先令 $B$ 任意大。置 $p=\eta e_j+q/A$，主项变成
$$
   \int \Pi_1(|p|^2)\,|P_{p^\perp}a_0|^2|\widehat\psi(q)|^2
                                  \frac{d^3q}{(2\pi)^3}.
$$
$\Pi_1(|p|^2)\le |p|/16$，由支配收敛与 Parseval 得 (2)。在常向量单位球上一致性只用有限维极化，或在上述各上界直接取单位球上确界。接[正频率与长波的两次比较](../convex/twist.md#线性相位和结论)时可保持先 $h$ 后 $B$ 后 $A$ 最后 $\eta\downarrow0$ 的顺序。
