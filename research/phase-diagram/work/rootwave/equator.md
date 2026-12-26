# 正交磁化偏短的逐块熵与严格三次化学势下界

研究推导，待复核。三维最近邻单位球面，固定整数 $N\ge3$，$\beta$ 在有序集内任一紧区间。记 $m=m_*(\beta)>0$，$\rho=\rho_*(\beta)>0$，$g$ 为沿第一格轴的一张内部平面的零场化学势体增压，$e=g^*$。以下不添加实场。所有常数可在上述温区统一。

## 结论

有 $c>0$ 使充分小的实 $\mu$ 满足
$$
  \boxed{\qquad
         g(2\mu)-4g(\mu)\ge c|\mu|^3 .
        \qquad}                                                     \tag{1}
$$
特别地有新的严格下界
$$
 \boxed{\quad
       g(\mu)-\tfrac12\rho\mu^2\ge c'|\mu|^3,\qquad
           \frac{x^2}{2\rho}-e(x)\ge c''|x|^3
           \quad (|\mu|,|x|\text{ 充分小}).
        \quad}                                                      \tag{2}
$$
这在[近三次的下界](expense.md#结论)中拿掉了正的小幂。这里没有确定三次项系数，也没有得到同阶上界。关键是偏移后有一根真实的正交坐标。对 XY 不用此论证。

## 一张真实的记录表

可取 $\mu>0$。令 $P$ 为化学势平面，$U$ 为一根正交单位内轴，$z$ 为每一点的 $P^\perp$ 投影。取周期盒，横截面为边长 $L$ 的正方形，时间长度 $H$，$V=L^2 H$。记 $\lambda_0$ 为零偏移时 $z$ 的边缘，$G_z(\mu)$ 为给定 $z$ 后所余平面角的对数配分增量。每个角图为零场圆周铁磁，边权乘两点平面半径。由角 Fourier 展开，
$$
        g_{L,H}(\mu)=V^{-1}\log\int e^{G_z(\mu)}\,d\lambda_0,
           \qquad d\lambda_\mu=e^{G_z(\mu)-V g_{L,H}(\mu)}d\lambda_0 .
$$
$\lambda_\mu$ 是偏移后记录的正概率。条件角图中用[共同无向图的倍增](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)，有 $G_z(2\mu)\ge4G_z(\mu)$。所以
$$
 \begin{aligned}
       V[g_{L,H}(2\mu)-4g_{L,H}(\mu)]
       &\ge \log\mathbb E_{\lambda_\mu}
                          \exp\{3(G_z(\mu)-Vg_{L,H}(\mu))\}\\
       &\ge 3\mathsf D(\lambda_\mu\Vert\lambda_0).
 \end{aligned}                                                       \tag{3}
$$
$\mathsf D$ 为相对熵。只需证明沿先长时间后大横宽的极限，右侧至少是 $cV\mu^3$。这一步只检验记录 $z$ 中的一根轴。

## 带偏移的块平均

先固定横宽送时间周期至无穷。由[剩余轴的奇隙](termination.md#结论)，关于 $U$ 反号为奇的时间转移相对全谱首值的范数至多 $e^{-\mu}$。确实先取同面场 $h>0$，再在固定横宽令 $h\downarrow0$，各转移和反号限制都在算子范数收敛。因而零实场的整个首空间都在偶扇区，允许有若干整荷同时居首。时间周期极限使用首投影除以重数。

令 $A=L^2$，时间转移除以首值记为 $T$，$S=A^{-1/2}\sum_{y} U_{(0,y)}$。对首空间中任一单位向量 $\psi$，由[层差的高斯估计 (3)、(4)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/spacing.md#一复旋转后的高斯平移)，
$$
       2\langle S\psi,(1-T)S\psi\rangle\le\beta^{-1}.
$$
取 $U$ 轴时没有 $\cosh\mu$ 因子。该估计直接对任意首向量取共轭范数界的二次系数，无需首值单重。$S\psi$ 为奇，故 $0<\mu\le1$ 时 $\|S\psi\|^2\le C/\mu$。按首投影平均有
$$
 0\le\sum_{y}\lambda_\mu\big(U_{(0,0)}U_{(l,y)}\big)
           \le C\mu^{-1}e^{-\mu|l|},\qquad
       \sum_{l,y}\lambda_\mu\big(U_{(0,0)}U_{(l,y)}\big)
                      \le C\mu^{-2}.                               \tag{4}
$$
这里沿用 $\lambda_\mu$ 表示柱极限，横向平移使层和也等于两份 $S$ 的矩。每枚二点都非负，因给定 $U$ 的绝对值和其余正交补坐标后，$U$ 符号是零场 Ising 铁磁，平面角配分只依赖这些给定量。

在周期盒上用边长 $R$ 的立方块 $B$ 铺砌，$R$ 为充分大的二次幂，$L,H$ 为 $2R$ 的倍数。设
$$
      E_B=\left\{\left|R^{-3}\sum_{x\in B} U_x\right|
                                  \le\epsilon/\sqrt R\right\}.
$$
取 $0<\epsilon<1$，暂时固定。按 (4) 及 Chebyshev，
$$
        \liminf_{H\to\infty}\lambda_\mu(E_B)
                       \ge 1-\frac{C}{\epsilon^2 \mu^2 R^2} .       \tag{5}
$$
本式只需有限时间下的二阶矩收敛。不要求对偏移后的全自旋复权使用概率估计。

## 零偏移时限制一个分量

固定充分小的 $\epsilon$，证明存在 $R_0(\epsilon)$ 使所有 $R\ge R_0(\epsilon)$，任取块集 $\mathcal S$，在充分长的时间周期上有
$$
        \lambda_0(E_B\text{ 对一切 }B\in\mathcal S)
                         \le p_*^{|\mathcal S|},
                  \qquad p_*<1/16 .                                \tag{6}
$$
可将 $L,H$ 取为 $2R$ 的二次幂倍数。$H$ 的下限可依赖 $R$。这一压强比较沿用[块模长负矩的两步迹比较](chaplet.md#每一块的尾费)，但此处事件只要求一个分量小，稳定它的内部群只有 $O(N-1)$。

按普通无场棋盘，(6) 左边至多为全部块都满足该条件的概率的 $|\mathcal S|R^3/V$ 次幂。全铺未归一配分沿两根横轴依次压到周期 $2R$，再取 $(L/(2R))^2$ 次幂。具体地，每次沿整周期的一半作转移，因各段的块条件有相同的两端反射，按[全铺块的迹压缩](shortage.md#全部指定块偏短)应用幂迹比较即可。也可用半步高斯分解把一段 $R$ 层含内部块条件的核写在相邻切口上，反射对称给自伴，偶次幂的 Schatten 范数比较给同一结果。分母普通无场配分至少为 $e^{V p_\infty}$，$p_\infty$ 为绝对体压强，这由各边长反复加倍即得。

现在在横宽 $2R$ 的柱上，时间方向每个 $R$ 层的块均值改用 $R+1$ 层、首末各一半。改变不超过 $1/R$。在 $R\ge\epsilon^{-2}$ 时可将原事件放宽为每段的四个横块都满足新均值的 $U$ 分量绝对值不超过 $2\epsilon/\sqrt R$。设普通时间转移为 $T_0$，层内作用两端各半。把 $T_0^R(s,t)$ 的内部积分限于该放宽事件，得核 $B_R(s,t)$。它实对称，逐点 $0\le B_R\le T_0^R$，且与稳定 $U$ 的群 $\mathcal K=O(N-1)$ 对易。记其不变子空间投影为 $\Pi$。非负核的范数可在非负最大特征向量上达到，对 $\mathcal K$ 平均后仍非零，故
$$
     \operatorname{Tr} B_R^{H/R}
         \le \operatorname{Tr} B_R^2
                   (\operatorname{Tr}\Pi B_R^2)^{H/(2R)-1}.          \tag{7}
$$

## 恰好补回一根失去的方向

记 $Z=\operatorname{Tr}T_0^{2R}$，$d=(N-1)/2$。下证
$$
        \boxed{\qquad
             \frac{\operatorname{Tr}\Pi B_R^2}{Z}
                        \le C\epsilon R^{-d}.
               \qquad}                                             \tag{8}
$$
用 $s,t$ 表示相隔 $R$ 的两层，$u(s),u(t)$ 为层均值，$\bar s$ 为边长 $2R$ 的全盒均值。对未截断的普通零场周期律，由[固定精度集中与层差尾](../doubling/aspect.md#几何与小场上端)，
$$
 \begin{aligned}
     \Pr\{|\bar s|<m/2\}+\Pr\{|u(s)-\bar s|>m/8\}
                              &\le C e^{-cR},\\
                \Pr\{|u(s)-u(t)|\ge w\}&\le C e^{-cR w^2}.
 \end{aligned}
$$
而 $B_R(s,t)^2$ 只保留两段同时满足放宽块条件的配置，所以必有 $|\bar s\cdot U|\le2\epsilon/\sqrt R$，这里把 $U$ 也作为内轴单位向量。给定全盒旋转轨道，在 $|\bar s|\ge m/2$ 时这一条件的概率至多 $C\epsilon/\sqrt R$，因全盒方向在球面均匀。**层差的模在这个旋转中不变。** 因此对任意 $w\ge0$ 有
$$
 \begin{aligned}
   \int_{\{|u(s)-u(t)|\ge w\}}
        \frac{B_R(s,t)^2}{Z}\,ds\,dt
      &\le C e^{-cR}+ C\epsilon R^{-1/2}e^{-cR w^2},\\
   \int_{\{|u_\perp(s)|<m/4\}}\frac{B_R(s,t)^2}{Z}\,ds\,dt
      &\le C e^{-cR} .
 \end{aligned}                                                       \tag{9}
$$
这里 $ds,dt$ 为层先验，$u_\perp$ 为在 $U^\perp$ 中的投影。第二行因为 $|\bar s\cdot U|$ 很小、$|\bar s|\ge m/2$ 且 $|u(s)-\bar s|\le m/8$ 会排除该事件。固定 $\epsilon$ 后增大 $R$，(9) 首行可写为 $C\epsilon R^{-1/2} e^{-c'R w^2}$，因为层差模至多二。

按 Haar 平均，
$$
         \frac{\operatorname{Tr}\Pi B_R^2}{Z}
              =\int\frac{B_R(s,t)B_R(g s,t)}{Z}\,ds\,dt\,dg ,
                                   \qquad g\in\mathcal K.
$$
沿用[层间亲和度中的角分解](../doubling/cap.md#一个方向决定的球冠)，将 $u_\perp(s)$ 与 $g u_\perp(s)$ 的夹角固定为 $\alpha$。其密度为常数乘 $\sin^{N-3}\alpha$，且给定角后的底测度在
$(s,t,g)\mapsto(g s,t,g^{-1})$ 下不变。这直接由变换保持原底测度及夹角得到，零投影的零测集可忽略。给定 $s,t$ 后夹角密度不变，所以只读 $s,t$ 的积分仍用 $ds\,dt$。

在 $|u_\perp(s)|\ge m/4$ 时，$u(s)$ 与 $u(g s)$ 相距至少 $(m/2)\sin(\alpha/2)$，至少一个离 $u(t)$ 达到 $(m/4)\sin(\alpha/2)$。对这两个事件分别作 Cauchy，对小投影事件同样处理。按 (9) 在给定角下得到
$$
             C\epsilon R^{-1/2}
                        e^{-c'R\sin^2(\alpha/2)}
$$
的上界。此处两个平方因子都带 $\epsilon R^{-1/2}$，所以 Cauchy 后也完整保留。再积夹角给 $C R^{-(N-2)/2}$，这正是 (8)。

## 棋盘的归一化及熵

[立方体压强](../thermal/casimir.md#结论)给
$$
             Z\le C R^d e^{(2R)^3 p_\infty}.
$$
将此式与 (8) 放入 (7)，用 $\operatorname{Tr} B_R^2\le Z$。时间周期的一次额外因子只须付一次。结合两根横轴的压缩及分母下界，全铺概率的 $R^3/V$ 次幂至多为
$$
          (C R^d)^{R/(4H)}
                  (C'\epsilon)^{\,1/8-R/(4H)} .
$$
先取 $\epsilon$ 足够小，继而按上述条件取 $R$ 足够大，最后 $H$ 足够长，得到 (6)。

现在令 $R$ 为不小于 $K/\mu$ 的最小二次幂，固定 $K$ 充分大使 (5) 的右边至少 $7/8$。令 $Y$ 为满足 $E_B$ 的块数，$n=V/R^3$。由 (6) 展开乘积得
$$
              \lambda_0 e^Y\le(1+(e-1)p_*)^n ,
$$
其中此处指数的自然常数与电荷能量的函数无关。另一方面固定横宽先送时间周期增长，有 $\lambda_\mu Y\ge3n/4$ 于充分长的周期。故
$$
       \mathsf D(\lambda_\mu\Vert\lambda_0)
          \ge \lambda_\mu Y-\log\lambda_0 e^Y\ge c_0 n .
$$
由 (3)，先送 $H$ 再送 $L$ 得 (1)，因为 $R<2K/\mu$。取体极限用[化学势的两重极限](../../../ising-to-o-n/work/continuity/charge-cusp.md#一两个热力学极限)。

最后 $g(\mu)\ge\rho\mu^2/2$ 由[任意温度的刚度下界](../../../ising-to-o-n/work/continuity/pressure-reverse.md#定理)成立。在 (1) 用 $\mu/2$ 得 (2) 首式。对共轭，若 $|\mu-x/\rho|\ge |x|/(2\rho)$，二次函数的极大值已损失至少 $x^2/(8\rho)$。其余处 $|\mu|\ge |x|/(2\rho)$，用 (2) 首式即得次式。
