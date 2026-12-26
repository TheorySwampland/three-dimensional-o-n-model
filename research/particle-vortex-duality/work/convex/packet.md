# 长波角响应的绝对平均误差

**研究推导，待复核。** 接[大正质量的留数](residue.md)。这一页把角 Hessian 的上界加上任意有界非负权，并把观测长度降到略大于质量长度。与磁通二阶矩配合，得到真实密度沿一份变分的二次导数在一阶精度内是确定的。

## 结论

用[真实正分解 (4)](../current/patch.md#冻结的标量与可变的键)，离散表、保留数据、未旋转的冻结数据及终点键所生成的 $\sigma$ 代数记为 $\mathscr A$。团角和可变标量都已积分，两个角乘子仍在密度内。沿用[留数计算的测试](residue.md#局部平面波给出的上界)，取实光滑紧支的 $\zeta$ 和一轴 $j$，令
$$
 \begin{aligned}
    &a=d5^{-h},\qquad g=e\sqrt a,\qquad m=\sqrt{2B}\,g,
       \qquad t=2Be^2/a,\qquad \alpha=g^2/m=e^2/\sqrt t,\\
    &r=a/L,\qquad V=r^{-3},\qquad m/r=L\sqrt t\ge g^{-1/8},\\
    &k_0=e_j\times\nabla\zeta,\qquad c_\zeta=\|k_0\|_2^2>0 .
 \end{aligned}
$$
这里 $\alpha$ 是小参数。以下把团角变量改记为 $\theta$，相应的固定相位 Hessian 记为 $K_\theta$。取实光滑紧支 $f$ 在 $\zeta$ 的支撑邻域等于 $x_j$，$F_x=f(rx)$，
$$
 \begin{aligned}
    &\lambda_0(x)=r^{-1}\zeta(rx),\qquad \chi_0=D\lambda_0,\qquad
                   u=D\lambda ,\\
    &w^0=\sqrt r F\chi_0,\qquad w=\sqrt r F u,\qquad
               v^0=Dw^0,\qquad O=(X_h,v^0) .
 \end{aligned}
$$
$\lambda$ 为[按团压平的表](../current/mask.md#两个格子)。用 $\mathcal I$ 上 $U\mapsto U e^{i\tau g w}$ 的变分，$D_w,H_w$ 分别为[完整角密度负对数的一次、二次导数](../current/patch.md#两次分部积分)。特别 $H_w$ 可由 $\mathscr A$ 读取。

取先每层容许体积、再细层 $N$ 的上极限。在固定充分大的 $B_*$ 下，容许 $B\in[B_*,5B_*]$、$L$ 在给定范围内依赖于 $h$，先取 $h\to\infty$ 再取 $B_*\to\infty$。记以上次序中除以相应尺度后的上极限为零的误差为 $o$，绝对误差用非负上界理解。则
$$
 \boxed{\quad
   \sup_{0\le P\le1,\ P\in\mathscr A}
       \mathbb E P\left[H_w-c_\zeta
                          -\alpha\frac{c_\zeta}{24\pi}\right]
                                =o(\alpha) .
 \quad}                                                            \tag{1}
$$
其中 $P\in\mathscr A$ 表示可测，不要求 $P$ 可微。再用[所有动量的二阶型](residue.md#所有动量的一致式)，得
$$
 \boxed{\quad
    \mathbb E\left|H_w-c_\zeta-\alpha\frac{c_\zeta}{24\pi}\right|
           +\mathbb E|D_w-O|^2=o(\alpha) .
 \quad}                                                            \tag{2}
$$
对 $h$ 先取极限的部分均可在任意上述固定紧段上一致处理。$L$ 在取体积及细层极限时固定。无须在 $L=1$ 处切换估计。

## 权与观测尺度

对每个容许的 $P$ 写
$$
       k_P(W)=\mathbb E P K_\theta(\bar W,W),\qquad
       \mathcal D_{r,P}=\mathbb E P
               [K_\theta(Fu,Fu)-K_\theta(u,F^2u)] .
$$
则[小正频率比较 (1)、(2)](twist.md#线性相位和结论)对这两个量原样成立，常数独立于 $P$。按证明的次序说明。

* [逆测试](inverse.md#不随体积增长的粗界)中由 $L\ge1$ 得到的 $\mu/r\ge c/g$，只用于将 $D_1$ 以外的指数尾变为任意固定幂的小量。现在 $\mu=m/\sqrt2$，$\mu/r\ge g^{-1/8}/\sqrt2$，仍有此性质。测试盒和加边后的盒均有 $O(V)$ 个站。$\mathcal I$ 离冻结区的距离仍按原盒格计算，故[线性源证明](trace.md#线性源与三维迹)中的均值衰减和线性核支撑不变。其余尺度要求只有 $r\le\mu$。
* [复参数比较](twist.md#复参数下的向量方程)中每个余项在取期望前估绝对值或正平方，故这些界也控制加权后的期望。权在标量和相位积分中固定。特别 $k_P(u)=\mathbb E P\operatorname{Var}_{\nu_U}(\partial_u\Psi)\ge0$，换成 $\mathbf1_{\mathcal I}\chi_0$ 的误差仍为 $o_{\rm pow}(1)V$。全纯推导不对外部表求导。[平移平均](twist.md#用所有平移作局部化)用的二次差同样先有绝对值界，故不用平移权。
* [压平后的逐点矩](../current/mask.md#逐点和全空间误差)只用 $\|\chi_0\|_\infty\le C$。求全空间和时 $\#\operatorname{supp}\chi_0\le C V$，按盒格求和可以付 $n_0=5^h$ 的固定幂。[相位二次差与两种角乘子](../current/patch.md#角二次型中的抵消)的误差界仍然都是 $o_{\rm pow}(1)$，因为 $\sup_x\mathbb E|(Dw)_x|^q\le C_q r^{3q/2}$，非零测试覆盖的面与块各至多 $C V$。折叠纯角核与原核的差有 $O(g^4)$ 的绝对均值上界，纯角二次型对 $c_\zeta$ 的其余误差至多 $O(r)+o_{\rm pow}(1)$，见[连续换算](residue.md#传给同一质量的长波下界)。这里 $r/\alpha\le2B g^{1/8}$，固定紧段上趋零。

由此，在每个固定紧段上有
$$
            \mathbb E P(H_w-c_\zeta)
                  =g^2r\,\mathcal D_{r,P}+o_{B_*}(\alpha).
                                                                    \tag{3}
$$
下标 $B_*$ 的小量只取到 $h\to\infty$。下文固定 $0<\eta<c_0$，$p=\eta m$，需要估计 $k_P(\chi_0 e^{ipx_j})$。各盒读数可用最接近 $p$ 的周期动量代替，误差在第一次极限消失。

## 向量包络的试探解

设
$$
             n_\star=g^{-1/16}/m,\qquad V_\star=n_\star^3 .
$$
本节 $p$ 取上述周期动量。令实三分量表 $\varphi$ 支撑在边长 $C n_\star$ 的任意格盒中，满足
$$
             \|\nabla^l\varphi\|_\infty\le C n_\star^{-l},
                              \qquad l=0,1,2 .
$$
记 $W_{x,i}=\varphi_i(x)e^{ipx_j}$。用[高斯平面波响应 (1)](wave.md#自由角核与线性方程)的记号，有
$$
     k_P(W)\le (\mathbb E P)\sum_x\mathcal P_n(p,\varphi(x))
                   + C g^2 V_\star/m+o_{B_*}(m V_\star).            \tag{4}
$$
常数对上述支撑和差分界一致，与 $B_*$ 无关。证明从[线性试探的真实积分](trial.md#固定物理盒的条件积分)出发，作下面三处调整。

**条件盒。** 标量积分立方 $D$ 取整块并，在支撑外留 $3n_\star$ 格步余量，$|D|\le C V_\star$，$n_\star$ 非整数时向上取整。外围实现实规范的盒仍可取固定物理边长。故例外事件及场的四阶矩同前。自由压缩逆的迹界只用 $|D|$，由[限制逆的迹](trace.md#线性源与三维迹)或立方上的正弦和仍有 $\operatorname{Tr}G_D\le C V_\star$，$\operatorname{Tr}G_D^2\le C V_\star/m$。原证明的其余空间尾在本盒只用 $m n_\star=g^{-1/16}$，固定幂损失乘上 $e^{-c m n_\star}$ 后均为 $o_{\rm pow}(1)$。因此[条件迹界 (2)](trial.md#固定物理盒的条件积分)和[内区均值 (5)](trial.md#条件协方差比较的适用性)适用，后者只需距边界至少 $n_\star$。权 $P$ 在额外冻结标量前后均为常数，方差的下界可乘上 $P$，所有误差按原无权绝对值支付。

**矩阵解。** 写 $H,G$ 为全环面高斯矩阵及其逆，$F_i,Q_i$ 为[线性方程 (2)](wave.md#自由角核与线性方程)中 $b=e_i$ 的解与右端。试探矩阵改为
$$
       \mathbf1_D\mathcal F\mathbf1_D,\qquad
                  \mathcal F=\sum_{i=1}^3\varphi_i F_i .
$$
[试探向量 (6)–(8)](trial.md#试探向量)及[混合迹估计](trial.md#一阶联络项与协方差的配对)保持成立。具体地，$\|\nabla W\|_\infty\le C(m+n_\star^{-1})\le Cm$ 给纯角项的二次小量及 $Q_W^*\mathcal F$ 的一致算子界。$\|\nabla\varphi_i\|_\infty\le C m$ 给每个解乘包络后的能量算子界。另两条四阶界对三项使用三角不等式即可。两实分量上交叉块的奇偶性不变，含一个 $A$ 的乘积仍可逐个用四次范数界。因此恢复全矩阵后得到
$$
 \begin{aligned}
   k_P(W)\ \le\ &(\mathbb E P)
        \left\{\tfrac12\operatorname{Tr} D_W G
           -2\operatorname{Re}\operatorname{Tr}\mathcal F^*Q_W G
           +\operatorname{Tr}\mathcal F^*\mathcal F
           +\operatorname{Tr}\mathcal F^*H\mathcal F G\right\}\\
          &+C g^2 V_\star/m+o_{B_*}(m V_\star).                     \tag{5}
 \end{aligned}
$$
这里 $Q_W=H'(0)[W]$，$D_W=H''(0)[\bar W,W]$。确定矩阵前的系数从 $\mathbb E[P\mathbf1_{\mathcal E}]$ 改到 $\mathbb E P$ 只用 $\mathbb P(\mathcal E^c)=o_{\rm pow}(1)$。

**自由迹。** 说明为何上述盒边已足够。记 $T_{i b}=F_b G F_i^*$，$d(x,y)$ 为格步距离，$l_m=1+|\log m|$。有
$$
 \begin{aligned}
    \sup_{x,y}\big(\|(G F_i^*)_{xy}\|
                    +\|(\nabla_x T_{i b})_{xy}\|\big)&\le C l_m,\\
             \sup_{x,y}\|(T_{i b})_{xy}\|&\le C/m .                 \tag{6}
 \end{aligned}
$$
由[解的乘子](wave.md#解的一致界)，$F_b$ 的频移至多 $m$，系数至多 $C/(m+|k|)$。第一行的两份核分别用 $(m+|k|)^{-3}$ 的频率平均，第二行用 $(m+|k|)^{-4}$ 的频率平均。按二进壳求和即得。

对 $D_W$ 与 $Q_W$，把角方向中的一枚或两枚包络移到第一标量位置。每次移动带 $C/n_\star$ 乘距离，这一距离由角核的指数尾吸收。对 $D_W$ 迹用 $\sup_{x,y}\|G_{xy}\|\le C$，对 $Q_W$ 迹用 (6) 第一行。总误差至多 $C V_\star l_m/n_\star$，因涉及的一个位置必有包络支撑。最后一项把 $\varphi_i H\varphi_b$ 换成 $\varphi_i\varphi_b H$，差额为
$$
      \sum_{x,y}\varphi_i(x)(\varphi_b(y)-\varphi_b(x))
                    \operatorname{tr}\big(H_{xy}(T_{i b})_{yx}\big)
$$
再对 $i,b$ 求和，此处两个下标都遍历三轴。把 $(T_{i b})_{yx}$ 换成 $(T_{i b})_{xx}$ 的误差至多 $C V_\star l_m/n_\star$，由 (6) 的差分界。随后 $H_{xy}$ 关于位移为偶，取相反位移的平均后只需包络二阶差，总界 $C V_\star/(m n_\star^2)$。以上代价均为 $o_{B_*}(m V_\star)$。

将各项中的两枚包络循环至迹的首位。其余矩阵的两份平面波相反，故对角块与站点无关。由[高斯解恒等式 (3)](wave.md#自由角核与线性方程)对任意常向量成立，每站保留 $\varphi(x)$ 代入该二次型，得到恰为 $\mathcal P_n(p,\varphi(x))$ 的贡献。(5) 因而给 (4)。

## 求和与绝对值

在[平移平均 (2)](twist.md#线性相位和结论)取 $D_\star=n_\star$，用
$$
               \varphi(x)=\psi((x-z)/n_\star)\chi_0(x)
$$
对每个中心 $z$ 应用 (4)。因为 $r n_\star\le g^{1/16}$，差分条件满足，所用中心至多 $C V$ 个。$\chi_0(x)$ 不换成中心值。主项逐站求和，除以 $N_\psi=\sum_x\psi(x/n_\star)^2\asymp V_\star$，只剩 $(\mathbb E P)\sum_x\mathcal P_n(p,\chi_0(x))$。局部化的误差除以 $m V$ 后至多 $C((m n_\star)^{-2}+(m n_\star)^{-4})$。由[高斯响应的极限 (5)](wave.md#质量尺度的精确极限)及 Riemann 和，按上极限理解，
$$
       \frac{k_P(\chi_0 e^{ipx_j})}{mV}
             \le (\mathbb E P)c_\zeta\Pi_1(\eta^2)
                   +C/B+o_{B_*}(1).
$$
具体地，上极限取左端减去右端中含 $\mathbb E P$ 的主项，无须假设 $P$ 有极限。代回加权的正频率比较及 (3)，得到
$$
   \alpha^{-1}\mathbb E P(H_w-c_\zeta)
       \le (\mathbb E P)c_\zeta \frac{\Pi_1(\eta^2)}{\eta^2}
            +C\eta^2+\frac{C}{B\eta^2}+o_{B_*}(1).
$$
依次取 $h\to\infty$、$B_*\to\infty$、$\eta\downarrow0$，用 $\Pi_1(s)/s\to1/(24\pi)$ 得 (1)。取 $P$ 为中括号内量为正的指示函数，故 (1) 就是正部的期望界。

还需无权平均的下界。由[连续帐篷窗换算](../current/coulomb.md#先给定质量再送长度)，$O$ 的二阶矩与该周期连续聚点中 $Y(L^{-3/2}k_0(\cdot/L))$ 的二阶矩相差至多 $O(r)$。这里固定 $h,L$ 后才取周期和细层极限。换算只用重标后的差分与 Riemann 和，误差按换元 $x=L y$ 一致于 $r$ 小的范围。由[所有动量的一致式](residue.md#所有动量的一致式)，各聚点均给
$$
         \mathbb E O^2=c_\zeta-\alpha\frac{c_\zeta}{24\pi}
                                      +o(\alpha).
$$
确实在重标动量 $q$ 的积分中，符号的自变量为 $|q|^2/(L^2t)$，由 $L\sqrt t\to\infty$ 及有界收敛即可。又由[两次分部积分 (9)](../current/patch.md#两次分部积分)，$\mathbb E D_w^2=\mathbb E H_w$，$\mathbb E D_w O=c_\zeta+O(r)+o_{\rm pow}(1)$。故
$$
          0\le\mathbb E|D_w-O|^2
           =\mathbb E H_w-c_\zeta-\alpha\frac{c_\zeta}{24\pi}
                                                  +o(\alpha).
$$
与正部上界合用就给 (2)。此步只用给定测试下的二阶矩，无需条件角响应的平方可积一致界。
