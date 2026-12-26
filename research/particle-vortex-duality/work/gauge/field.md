# 带任意外权的局部试探二次型

**研究推导，待复核。** 目标是将[带权角响应](../convex/packet.md)用于频带内任意二阶范数有界的测试。只对给定的一枚波作上界不够，因为外权可以破坏平移不变性。以下把误差放在与外权无关的非负二次型中，全平均后再用平移。在[频带估计](band.md)中使用本页结论。

用[短盒与标记](../convex/packet.md#向量包络的试探解)的全部条件，$a=d5^{-h_0},g=e\sqrt a,m=\sqrt{2B}g$，$B\in[B_*,5B_*]$ 充分大。$n$ 表粗环面边长，$s=5^{N-h_0}$。取 $\theta$ 为孔团相位，$K_\theta$ 是[固定相位标量积分的角 Hessian 扣除纯角项](../convex/phase.md#在角方向保留二次系数)，在不可变键上补零。像[常方向的平移平均](square.md#格上任意标量包络)一样，先把全部标记构造均匀平移，平移量也计入外部数据。$0\le P\le1$ 表可读全部离散表、保留数据、未旋转冻结数据和终点键的任意可测权，不读孔团相位和内标量。记
$$
    k_P(W)=\mathbb E P K_\theta(\bar W,W)
$$
及 $\mathcal P_n(W)$ 为[软钉高斯核](../convex/wave.md#自由角核与线性方程)对整张键表的角响应，不除体积。即
$$
      \mathcal P_n(W)=\tfrac12\operatorname{Tr}
                        (D_W G-Q_W^* G Q_W G),\qquad
       Q_W=H'(0)[W],\quad D_W=H''(0)[\bar W,W],\quad G=H^{-1}.
$$
这里 $H=H(0)$，含终点质量 $m^2I$，$H(A)$ 对两个实分量取未折叠经典 Hessian。各矩阵在实坐标上复化。$p$ 为粗格动量，$W(x)=b e^{ip\cdot x}$ 时以 $\mathcal P_n(p,b)=n^{-3}\mathcal P_n(W)$ 记乘子。

## 结论

固定非零实光滑紧支 $\psi$，取
$$
    l=g^{-1/16}/m,\quad V_l=l^3,\quad
        \psi_z(x)=\psi((x-z)/l),\qquad N_\psi=\sum_x\psi_0(x)^2 .
$$
给定 $C_0$，对任意频率支在 $|p|\le C_0m$ 的复键表 $W$，有
$$
 \boxed{\quad
   \frac1{N_\psi}\sum_z k_P(\psi_z W)
       \le\frac{\mathbb E P}{N_\psi}\sum_z\mathcal P_n(\psi_z W)
              +[C_{C_0}\,g^2/m+o_{B_*}(m)]\|W\|^2 .
 \quad}                                                            \tag{1}
$$
小量对 $P,W$ 一致，按体积、细层、高度的次序使用。常数可依赖固定 $\psi$，不依赖 $B_*$。右边第一项保留 $\mathbb E P$，其余部分可以用无权估计。

## 二次型的转移规则

在每个格点 $z$ 的支撑外留 $3l$ 格步余量，取整块并 $D_z$，体积至多 $C V_l$，用[带权试探的条件盒](../convex/packet.md#向量包络的试探解)。盒的形状、外围规范、好事件等都用同一平移规则，与 $W,P$ 无关。记 $\xi=\psi_z W$。将证
$$
       k_P(\xi)\le(\mathbb E P)\mathcal P_n(\xi)
                            +\sum_{j=1}^{J_0} B_{j,z}(\xi),         \tag{2}
$$
$J_0$ 固定，$B_{j,z}$ 是不含 $P$ 的非负 Hermitian 二次型，可对复方向作实虚极化。其定义作为一族随 $z$ 平移。只须逐项对 $W=b e^{ip\cdot x}$、$|b|\le1$、$|p|\le C_0m$ 证明
$$
            B_{j,z}(\psi_z W)
                      \le [C_{C_0}g^2/m+o_{B_*}(m)] V_l .         \tag{3}
$$
事实上 $\sum_z B_{j,z}(\psi_z W)$ 在无权平均后是平移不变的二次型。以平面波归一到二阶范数一，(3) 右边恰乘 $n^{-3}$，全体 $z$ 求和再除 $N_\psi\asymp V_l$ 就得到所需的乘子范数。以下各处的非负二次型先用真实无权概率求平均，即成为 $B_{j,z}$。不对左侧的 $k_P$ 使用平移不变性。

## 对任意局部测试选解

对整张 $\xi$ 取唯一解
$$
      H F_\xi+F_\xi H=Q_\xi .
$$
在标量条件积分中取 $F=\mathbf1_{D_z}F_\xi\mathbf1_{D_z}$，作用于 $Y=Z_{D_z}$。这是对 $\xi$ 的线性函数。对 (3) 的测试，仍有[平面波解 (4)](../convex/wave.md#解的一致界)的下列估计，
$$
  \|F_\xi\|\le C/m,\qquad
     \|H^{1/2}F_\xi\|+\|F_\xi H^{1/2}\|\le C,\qquad
  \sup_x(F_\xi G F_\xi^*)_{xx}\preceq C m^{-1}I,\qquad
       \|F\|_{\mathfrak S_4}^4\le C V_l/m .                         \tag{4}
$$
第三式逐实块理解。确实对任意单频 $q$ 及单位复向量，$Q_q$ 把 $k$ 移到 $k+q$，矩阵元的模至多 $C(|k|+|k+q|)$，由两个频率全零时反对称和空间指数尾得。除以 $\lambda(k)+\lambda(k+q)$，其倒数至多 $C/(m^2+|k|^2+|k+q|^2)$。故前两式及第三式的行平方界对任意 $q$ 一致，只需用 $(m+|k|)^{-4}$ 的三维频率平均。测试的 Fourier 系数绝对和在未归一平面波展开中一致有界，由 $\psi_z$ 的格差分及缩放即得。因此对其和使用三角不等式即可。最后用 $F_\xi F_\xi^*\preceq C G$ 和局部平方迹。

离 $\xi$ 的支撑 $l$ 格以外，$F_\xi$ 的两个指标中任一个走出时，核余项有 $C g^{-C'}e^{-c m l}$ 的算子界，允许再乘任意固定幂的 $g^{-1}$。更明确地，源 $Q_\xi(x,y)$ 有从 $x,y$ 到支撑的指数尾，按[矩阵对空间的指数共轭](../convex/wave.md#解的一致界)，取两指标到支撑的距离和作权函数，在两指标的平方和上得到
$$
   \sum_{x,y}e^{cm(d(x,\operatorname{supp}\xi)+d(y,\operatorname{supp}\xi))}
             |F_\xi(x,y)|^2\le C m^{-4}\|\xi\|^2 .
$$
这条尾界适用于任意 $\xi$。故 (4) 内可把 $F_\xi$ 换成限制解 $F$ 并按需要把 $G$ 换成 $G_D=H_{D_z D_z}^{-1}$。用 $G_D\preceq G|_{D_z}$ 或内部逆的指数比较即可。

## 条件积分的上界

取[真实试探的好事件及临时冻结](../convex/trial.md#固定物理盒的条件积分)，应用时把所用内盒改成上述 $D_z$，外围仍有固定物理余量。记真实条件协方差 $C_y$、条件均值 $m_y$、$H_D=H_{D_zD_z}$、一角标量项 $L_A$、$B_{A,\xi}=H''(0)[A,\xi]|_D$、$D_{A,\xi}=H'''(0)[A,\bar\xi,\xi]|_D$。物理背景实角 $A$ 按[反射规范](massive.md#规范与矩界)读取。尖括号为带好事件的无权期望。设 $M$ 为真实标量条件 Hessian，有
$$
 \begin{aligned}
    M&=H_D+L_A+T+U,\qquad
          -C_Bg^2 H_D\preceq T\preceq C_Bg^2 H_D,\qquad
                           -U_+\preceq U\preceq U_+,\\
   C_y&=G_D-G_D L_A G_D+E_y,\qquad
       \langle\|E_y\|_{\mathfrak S_1}\rangle
                   \le Cg^2V_l/m+o_{B_*}(mV_l).
 \end{aligned}                                                       \tag{5}
$$
$U_+$ 取[试探误差 (3)](../convex/trial.md#条件协方差比较的适用性)中的非负对角上界。该页 (2)、(4)、(5)、(7) 的均值、四阶和 Schatten 界都适用。所需更改仅为指向 $D_z^c$ 的指数小量从 $e^{-cm n_0}$ 改为 $e^{-cm l}$，及用 (4) 保证 $F$ 所需的每项平面波解界。特别对 (3) 的测试，
$$
    \sup_x\langle |(FY)_x|^4\rangle\le C/m^2 .
$$
这由条件 Brascamp–Lieb 及 $F G_D F^*\preceq (F_\xi G F_\xi^*)|_D$ 的逐行界得。此处在全空间用 $G_D$ 的零延拓受 $G$ 支配，由正定二次型的极大表示限制变分支撑即知。所有与好事件失败、圆盘切口、内部均值及远端尾有关的固定幂损失，可在选 $K'$ 前预取足够小的 $g^J$。这类代价由 $g^4\|\xi\|^2$ 这一非负型支付即可。

按[试探向量的变分下界](../convex/trial.md#试探向量)在 $D_z$ 上用 $F Y$ 乘同一圆盘切口。$P$ 在冻结前后均为固定外部量。与该处 (8) 相同，得
$$
 \begin{aligned}
  k_P(\xi)\le \Big\langle P\Big[
      &\tfrac12Y^{\mathsf T}(D_\xi+D_{A,\xi})Y
       -2\operatorname{Re}\langle FY,(Q_\xi+B_{A,\xi})Y\rangle\\
      &+\operatorname{Tr} F^*F+(FY)^*(H_D+L_A)(FY)
                               \Big]\Big\rangle+\text{误差}.         \tag{6}
 \end{aligned}
$$
被积式内尖括号是向量内积，$\xi$ 的矩阵在此限制到内盒。为保证 (2)，需先对任意 $\xi$ 给误差的非负二次型上界，不能用该波的上确界。各项如下。

* 直接二阶导展开的高次余项至多 $C_B g^2\ell^C\|\xi\|^2$，另有 $C\|\nabla\xi\|^2$。前者按[角导数的局部界](../convex/action.md#局部导数与纯角项)在两方向槽用指数行和。后者是纯角相互作用项。它逐中心消去任一局部梯度，故在每个中心附近减掉常量 $\xi(q)$，付两份位移差再按指数求和，由[格差分的平移界](square.md#只取角响应的上界)即得。对 (3) 的测试，$\|\nabla\xi\|\le C_{C_0}m\sqrt{V_l}$，符合 (3)。
* 混合导数的高次余项二阶范数至多 $C_B g^2\ell^C\|\xi\|$。与 $F Y$ 配对后，用
  $$
      C_B g^2\ell^C
       \big(m^{-1/2}\|\xi\|^2+m^{1/2}\langle\|FY\|^2\rangle\big)
  $$
  支付，(4) 给 (3)。$T,U$ 部分用
  $C_Bg^2\langle\|H_D^{1/2}F Y\|^2\rangle+\langle(FY)^*U_+ (F Y)\rangle$
  支付。后两项按 (4)、$U_+$ 的对角界及 $(FY)_x$ 的四阶矩，分别至多 $C_Bg^2 V_l$ 和 $C g^2 V_l/m$，触发惩罚的项在全平均中小于任意幂。

## 迹误差的非负二次型

(6) 中将标量二次矩换成 $C_y$，以[内区均值界](../convex/trial.md#条件协方差比较的适用性)及 $F_\xi$ 的尾支付，代价已计。将 (5) 代入。$D_\xi,F^*Q_\xi,F^*H_DF$ 在两个实分量上没有交叉块，故与 $G_D L_A G_D$ 的迹为零。$D_{A,\xi},F^*B_{A,\xi},F^*L_A F$ 则只有交叉块，与 $G_D$ 配迹为零。各处只用同一 $P$ 乘该逐配置恒等式。

写 $A_\xi$ 为对角乘子 $\sum_b e^{-c d(x,b)}|\xi_b|^2$，可固定缩小 $c$。有 $\pm D_\xi\preceq C A_\xi$，$\pm D_{A,\xi}\preceq C g\ell^3 A_\xi$。非自伴乘积按实部取型。定义
$$
   X=H_D^{1/2}F,\quad J_A=G_D^{1/2}L_A G_D^{1/2},\quad
     P_\xi=A_\xi+X^*X+Q_\xi^*G_D Q_\xi+B_{A,\xi}^*G_D B_{A,\xi}.
$$
$P_\xi$ 为矩阵值非负二次型。对所有上述六项与 $E_y$ 的配迹，总误差由
$C\langle\operatorname{Tr}P_\xi |E_y|\rangle$
支付。确实交叉项用平方和，$\|J_A\|\le C$ 由[实势的块平均估计](../convex/trial.md#一阶联络项与协方差的配对)。对 (3) 的测试 $\|P_\xi\|\le C_{C_0}$，理由是 $\|\nabla\xi\|_\infty\le C_{C_0}m$ 给 $\|G_D^{1/2}Q_\xi\|\le C_{C_0}$，$B_{A,\xi}$ 仍用该处块平均，$X$ 用 (4)。故这一非负型满足 (3)。

剩下与 $G_D L_A G_D$ 的配迹。令 $T_A=G_D L_A G_D$。$D_{A,\xi}$ 的误差用
$C g\ell^3\langle\operatorname{Tr} A_\xi |T_A|\rangle$
支付，由[一次项的迹范数](../convex/trial.md#固定物理盒的条件积分)为 $o_{B_*}(m V_l)$。另两项分别用以下非负型之和支付，
$$
 \begin{aligned}
   &g^2\|F G_D^{1/2}\|_{\mathfrak S_2}^2
           +g^{-2}\|B_{A,\xi}G_D^{1/2}J_A\|_{\mathfrak S_2}^2 ,\\
   &\|J_A X G_D^{1/2}\|_{\mathfrak S_2}^2
                       +\|X G_D^{1/2}J_A\|_{\mathfrak S_2}^2 .
 \end{aligned}
$$
第一行按 Hilbert–Schmidt 配对给 $|\operatorname{Tr} F^*B_{A,\xi}T_A|$，第二行给 $|\operatorname{Tr} X^*J_A X G_D^{1/2}J_A G_D^{1/2}|$。对 (3) 的窗，$F,G_D^{1/2}$ 的四次范数至多 $C(V_l/m)^{1/4}$，$B_{A,\xi}G_D^{1/2},J_A$ 的四次范数在四阶平均中另有一枚 $g$。由 Schatten 乘积和 $\|X\|\le C_{C_0}$，两行期望均至多 $C_{C_0}g^2 V_l/m$。至此所有误差都按 (2)–(3) 的方式控制，舍去 $P$ 仅在非负型中进行。

最后恢复全环面 $G,F_\xi$ 时按[压缩逆与自由迹](../convex/trial.md#恢复平面波的自由迹)的内部指数误差，代价至多 $g^4\|\xi\|^2$。主项在真实平均外只留 $\mathbb E P$，因为好事件的失败率乘固定多项式后仍可忽略。由 $HF_\xi+F_\xi H=Q_\xi$，取[线性解的迹等式 (3)](../convex/wave.md#自由角核与线性方程)，恰给 $(\mathbb E P)\mathcal P_n(\xi)$。证明 (2)，再按二次型转移规则得 (1)。
