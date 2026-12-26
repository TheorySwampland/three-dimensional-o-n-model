# 用一份线性高斯解测试真实角响应

**研究推导，待复核。** 使用[小正频率](twist.md)的 $k(w)=\mathbb E K_\alpha(\bar w,w)$，单盒估计用[真实标量协方差的迹比较](../gauge/massive.md)。这里的 $K_\alpha$ 在可变键以外补零。对局部测试只需上界，所以可再给定盒外标量，在较小的条件积分里给角导数的方差作下界。

## 局部平面波

用[软钉平面波](wave.md#自由角核与线性方程)的 $H=H(0),G=H^{-1},Q_p,D_p,F_p,\mathcal P_n$，$m=\sqrt{2B}\,g$，取 $0<|p|\le m$ 的周期频率，方向 $j$，实向量 $|b|\le1$。取实光滑紧支 $\psi$，$n_0=5^h=d/a$，任意中心 $z$，写
$$
    \varphi_x=\psi((x-z)/n_0),\qquad
    W_{x,i}=b_i e^{ipx_j},\qquad w_{x,i}=\varphi_x W_{x,i},
        \qquad V_\star=n_0^3,\quad N_\psi=\sum_x\varphi_x^2 .
$$
则有
$$
 \boxed{\quad
         k(w)\le N_\psi\,\mathcal P_n(p,b)
                    +C_\psi\frac{g^2}{m}V_\star
                    +o_B(m V_\star).
        \quad}                                                       \tag{1}
$$
常数可依赖 $e,\kappa,d,\psi$，与 $B$ 无关。$o_B(m V_\star)$ 除以 $m V_\star$ 后对 $B$ 在任意预定的充分大紧区间上一致趋零，容许先为此区间选共同的 $K'$。上界对所有中心、方向及充分大容许环面一致。向量幅度的限制可按齐次性放大。

## 固定物理盒的条件积分

取整块并的立方 $D$，在 $\varphi$ 支撑外保留至少 $3n_0$ 的格步余地，向外再留 $3n_0$，总数仍为 $O_\psi(V_\star)$。以 $\mathcal E$ 为下列条件的交，均只读离散表和终点键。

* 扩大盒只碰到[可变区](../current/patch.md#冻结的标量与可变的键)，站点在 $\Lambda$，键在 $\mathcal I$。
* 该盒内可用[反射延拓给的实角](../gauge/massive.md#规范与矩界) $A$，$\|A\|_\infty\le Cg\ell^3$，每一划分块中 $|A/g|^2$ 平均有固定上界。以实际圆周键的主面角作输入，故所用规范不读盒内标量。

有 $\mathbb P(\mathcal E^c)=o_{\rm pow}(1)$，第一项按[稀疏性 (3)](../current/patch.md#非负分解与另外两枚标记)取固定数目的物理盒，第二项用所引实角估计。在 $\mathcal E^c$ 上由[固定相位的逐键界 (3)](phase.md#固定相位的导数)，对 $k(w)$ 的贡献绝对值也至多 $o_{\rm pow}(1)V_\star$。这里 $o_{\rm pow}(1)$ 小于 $g$ 的任意固定幂。

在 $\mathcal E$ 上，对固定相位的标量律 $\pi$ 再给定 $\Lambda\setminus D$ 的全部标量，记所得条件律为 $\pi_y$，协方差为 $C_y$，内区均值为 $m_y$。本页尖括号 $\langle\cdot\rangle$ 表含 $\mathbf1_{\mathcal E}$ 的真实全平均，包含 $\pi_y$ 的积分。在共同规范中用[无折叠作用的局部微分比较](../gauge/smooth.md#用无折叠表或整个角响应)，在 $D$ 中取标量或角的一、二阶导数，真实负对数作用 $S$ 与未折叠作用 $V$ 加块惩罚 $P$ 之差至多 $C_{B,J}g^J$，二阶另带 $e^{-c d(x,y)}$。如[逆测试](inverse.md#场概率与记号)取 $J=12$ 即够。外部使用扩大盒的同一张表，盒外置零。实角微分时初始代表固定，不微分规范选择。对纯 Maxwell 二阶项，折叠与未折叠的差按[比较 (2)](response.md#结论)给 $C g^{-2}e^{-cR}\|Dw\|_2^2$，取 $K'$ 使之为 $o_B(mV_\star)$。这里 $D$ 在 $\|Dw\|$ 中表示外差分。

记 $H_D=H_{DD}$，$G_D=H_D^{-1}$，两者只读 $D$。设 $L_A=H'(0)[A]_{DD}$，$M=\partial^2_{Z_D}S$，则有
$$
 \begin{aligned}
 \langle \|C_y-G_D+G_D L_A G_D\|_{\mathfrak S_1}\rangle
                      &\le C_\psi g^2 V_\star/m+o_B(mV_\star),\\
 \langle \|G_D L_A G_D\|_{\mathfrak S_1}\rangle
                      &\le C_\psi g V_\star/\sqrt m,\\
 M&=H_D+L_A+T+U,\qquad M\ge c H_D,\qquad
                     -C_Bg^2 H_D\le T\le C_Bg^2 H_D .
 \end{aligned}                                                     \tag{2}
$$
这里 $T$ 为零数据相互作用的平移不变核减去其行和倍恒等，再乘 $g^2$ 及限制到 $D$。$U$ 的明确界见下节。

## 条件协方差比较的适用性

核实[条件标量迹估计](../gauge/massive.md#结论)在此处的变化。其使用的全部平均在这里有
$$
  \sup_x\langle |Z_x|^4+|A_x/g|^4\rangle\le C .
$$
标量由[真实模长的矩界](../guard/half.md#结论)，角由反射实势的逐行二阶界和[主值与真实面的比较](../guard/half.md#实面提升与角字符)。在例外事件与 $\mathcal E$ 的交中，角的点界足以支付代价。任一内站 $|Z_x|\ge\ell^3/2$ 或任一内块触发惩罚的总概率为 $o_{\rm pow}(1)$，正如[逆测试 (8)](inverse.md#逐站截断的逆测试)。这些都是对原正分解的平均，无需由改变后的全盒概率律再次换回原律。

$M$ 的强凸下界可用[实小表的证明](action.md#尺度与结论)加真实二阶小误差。沿用[Hessian 的分解](../gauge/massive.md#hessian-的分解)，此处把平坦经典负质量留在 $H_D$ 内，它改变的算子范数只有 $O(a^2)$。在 $M$ 的余项 $U$ 中，行和的质量误差为 $O(g^2)$，常数独立于 $B$，非零背景下相互作用的其余改变 $O_B(g^3\ell^C)$ 可合入。加上真实二阶误差和经典余项，得
$$
   |(v,Uv)|\le
       Cg^2\sum_{x\in D}
           \left(1+\sum_y e^{-c d(x,y)}(|Z_y|^2+|A_y/g|^2)\right)|v_x|^2
                 + Cg^2\ell^6\mathbf1_{\{\text{惩罚触发}\}}\|v\|_2^2 .
                                                                    \tag{3}
$$
经典部分的逐矩阵元界另带距另一指标的指数尾，故 $\langle U^2\rangle\le Cg^4 I$。上式只用扩大盒内的场。

还需以下伴随的 Schatten 界。若 $R_A$ 是线性读角的矩阵，满足
$$
         |R_A(x,y)|\le C e^{-c d(x,y)}
                           \sum_z e^{-c d(x,z)}|A_z| ,
$$
键位移按起点，允许左侧输出是键，则
$$
 \begin{aligned}
   \langle\|R_A G_D^{1/2}\|_{\mathfrak S_4}^4\rangle
                        &\le C g^4 V_\star/m,\\
   \langle\|G_D^{1/2} L_A G_D^{1/2}\|_{\mathfrak S_4}^4\rangle
                        &\le C g^4 V_\star/m .                     \tag{4}
 \end{aligned}
$$
第一式固定 $y-x,z-x$ 后为平移乘以 $|A_z|$ 或模受其控制的有界倍数。按 $\operatorname{Tr}[(R_A G_D R_A^*)^2]$ 展开，用角四阶矩及 $\operatorname{Tr}G_D^2\le C V_\star/m$ 后按四次范数的三角不等式求和。第二式因 $L_A$ 是一角两标量的纯虚 Hermite 形式，按[逐路拆差](../gauge/massive.md#迹估计)为 $D^* R_A+R_A^* D$ 型，且 $\|D G_D^{1/2}\|\le C$。因此 (4) 给出
$$
      \langle\|G_D^{1/2}(M-H_D)G_D\|_{\mathfrak S_2}^2\rangle
                      \le C g^2 V_\star/m+o_B(m V_\star).
$$
对 $L_A$ 再乘一份 $G_D^{1/2}$ 的四次范数，对 $T$ 用相对型界，对 $U$ 用 $\|G_D^{1/2}\|\le C/m$ 和 $\langle U^2\rangle$ 即可。另有 $\langle\|G_D L_A G_D\|_{\mathfrak S_1}\rangle$ 的 (2) 第二行，由左乘 $G_D^{1/2}$ 的二次范数。

对上界用 $C_y\le\mathbb E_{\pi_y}M^{-1}$ 的一次带余项预解式，下界用圆盘中乘平滑切口的 $\partial_Z S$ 作一次分部积分，正是[协方差双侧证明](../gauge/massive.md#上下两个协方差界)。这里 $\partial_Z S$ 逐站由真实一阶微分和小表导数界至多 $C_B\ell^C$，切口损失的任意多项式均可由上述稀有事件支付。$\|G_D T G_D\|_{\mathfrak S_1}\le C_B g^2\operatorname{Tr}G_D$，$\langle\|G_D U G_D\|_{\mathfrak S_1}\rangle\le C g^2\operatorname{Tr}G_D^2$。这给 (2) 首行。以上只对给定的实际条件积分做了二阶微分。另由[均值的插值估计 (6)](trace.md#线性源与三维迹)，在离 $D^c$ 至少 $n_0$ 的位置有
$$
                |m_y(x)|\le C_{B}g^{J-5}+o_{\rm pow}(1) .           \tag{5}
$$
确实在该插值中只需将条件内区换成 $D$，真实密度差的梯度仍由上节的同表估计给出。

## 试探向量

写 $\mathscr J_w=\partial_w S$，$B_A=H''(0)[A,w]_{DD}$，$Q_w=H'(0)[w]_{DD}$，$D_w=H''(0)[\bar w,w]_{DD}$，$D_{A,w}=H'''(0)[A,\bar w,w]_{DD}$。高阶导数只对已知经典密度求取。记 $Y=Z_D$。在给定条件积分中，
$$
 \begin{aligned}
  \partial_{Z_D}\mathscr J_w
       &=(Q_w+B_A)Y+\varepsilon_1,\qquad
       \|\varepsilon_1\|_2\le C_B g^2\ell^C \sqrt{V_\star},\\
  \partial_{\bar w}\partial_w S-g^{-2}(\bar w,H^{\rm f}w)
       &=\tfrac12 Y^{\mathsf T}(D_w+D_{A,w})Y+\varepsilon_2,\qquad
       |\varepsilon_2|\le C_B g^2\ell^C V_\star .
 \end{aligned}                                                      \tag{6}
$$
这里左端的括号表示双线性配对。由[局部导数 (7)](action.md#局部导数与纯角项)，对经典项先按标量反号展开，再在标量二次项中把角展开到一次，更高次按点界给 $C_Bg^2\ell^C$。含标量的相互作用均多一份 $g^2$。遗漏盒外标量的角导数有从 $\operatorname{supp}\varphi$ 跨到 $D^c$ 的固定格步指数尾。零标量的 $W_q$ 二次角导分别消梯度，且有独立于 $B$ 的指数界。对每个近中心，在它的 $n_0/2$ 邻域取梯度为 $w(q)$ 的线性函数，向外平滑截断到 $n_0$，差分一致有界。减去该梯度后，近键的剩余至多 $C(|p|+1/n_0)d(q,x)$。两槽同时减给每站 $C(|p|+1/n_0)^2$ 加指数小量。只需对距支撑 $n_0$ 内的 $O(V_\star)$ 个站使用，其余按到支撑的尾求和。由此得第二式的误差。直接从有界性估计这一纯角项会损失一阶。

取实坐标上的复线性试探矩阵
$$
                 F=\mathbf1_D\,\varphi F_p\,\mathbf1_D .
$$
以 $\langle u,v\rangle=u^*v$ 记复内积。条件方差按 $\operatorname{Var} X=\mathbb E|X-\mathbb E X|^2$ 取。对固定相位的 $\pi$，全方差分解给
$$
       \operatorname{Var}_\pi\mathscr J_w
                    \ge \mathbb E_\pi\operatorname{Var}_{\pi_y}\mathscr J_w.
$$
由[向量 Neumann 方程 (4)](inverse.md#边界上的梯度方程)的平方配方，对 $\pi_y$ 的任一切向向量 $v$，
$$
     \operatorname{Var}_{\pi_y}\mathscr J_w
        \ge 2\operatorname{Re}\mathbb E_{\pi_y}
                       \langle v,\partial_{Z_D}\mathscr J_w\rangle
                         -\mathfrak t(v,v),
$$
复向量取实虚两份能量之和。用 $v=FY$ 乘一份 $D$ 内的全圆盘平滑切口，任一站在 $3\ell^3/4$ 以外为零，全部在 $\ell^3/2$ 以内为一。逐站乘积的一阶导数逐坐标有界，边界项消失。去掉切口计算体积分时，平均误差为 $o_{\rm pow}(1)V_\star$，因为 (6)、[平面波解 (4)](wave.md#解的一致界)、点截断和 $V_\star=O(g^{-6})$ 给所有被乘项固定幂上界。

以下记 $E_{\rm err}=C_\psi g^2V_\star/m+o_B(mV_\star)$，常数允许逐式放大。对 $v=FY$，有
$$
      \sup_{x\in D}\mathbb E_{\pi_y}|v_x|^4\le C/m^2,\qquad
      \|H_D^{1/2} F\|\le C,\qquad
      \|F\|_{\mathfrak S_4}^4\le C V_\star/m .                      \tag{7}
$$
先用[平面波解的尾界](wave.md#解的一致界)舍去距 $\operatorname{supp}\varphi$ 超过 $n_0$ 的输入。留下的均值按 (5) 有二阶范数 $O_B(g^{J-5}\sqrt{V_\star})$，再乘 $\|F_p\|\le C/m$，即有 $|(F m_y)_x|\le C_B g^{J-9}+o_{\rm pow}(1)$。用相同凸性在任意实线性倾斜下给协方差界 $CG_D$，故中心化的每个实线性读数有该参数的高斯尾。由于 $G_D\le\mathbf1_D G\mathbf1_D$ 在 $D$ 上成立，且 $F_p$ 的支撑外截尾在这些行上指数小，[平面波解 (4)](wave.md#解的一致界)给 $(F G_D F^*)_{xx}\le C/m$，即得四阶界。第二项用普通梯度乘积式，$\|\nabla\varphi\|_\infty\le C/n_0$ 且 $1/n_0\le m$，第三项直接用同一平面波解的四次范数界。

将第一个 (6) 的 $\varepsilon_1$ 与 $FY$ 配对，平均代价至多 $C_Bg^2\ell^C V_\star/\sqrt m=o_B(m V_\star)$。由 (3)、(7) 与逐站场四阶矩，$\langle |(FY)^* U(FY)|\rangle\le E_{\rm err}$。惩罚项另由其触发概率和点上界支付。$T$ 项至多 $C_B g^2\langle\|Y\|_2^2\rangle=O_B(g^2 V_\star)$。故
$$
 \begin{aligned}
 k(w)\le \big\langle
      &\tfrac12Y^{\mathsf T}(D_w+D_{A,w})Y
       -2\operatorname{Re}\langle FY,(Q_w+B_A)Y\rangle\\
      &+\operatorname{Tr} F^*F+(FY)^*(H_D+L_A)(FY)
                                  \big\rangle +E_{\rm err} .
 \end{aligned}                                                      \tag{8}
$$
最外层括号是带好事件的平均。由 (5) 及距支撑的空间尾，所有 $Y$ 的二次读数都可只用 $C_y$ 配对，去掉均值的误差为 $o_B(mV_\star)$。具体地，读数中 $F$、$Q_w$ 和 $D_w$ 等矩阵可先截去离支撑超过 $n_0$ 的输入，[平面波解 (4)](wave.md#解的一致界)的指数尾即使付固定幂后仍小于任意幂。留下的均值范数至多 $C_B g^{J-5}\sqrt{V_\star}$，各二次型的算子范数用粗界 $C_Bm^{-2}$ 已够。

## 一阶联络项与协方差的配对

先看 (8) 中的 $D_w,F^*Q_w,F^*H_DF$。三者在两个实分量上无交叉块，算子范数有统一界。初、末两项由指数行和及 (7)。中间项用 $\|Q_w^*v\|_2\le C(\|Dv\|_2+m\|v\|_2)$，因为一角系数在空间落点反对称，所有同向键求和后平移不变，行和为零。具体地从每项 $\bar w_b v_y$ 减去 $\bar w_{x,i}v_x$，用 $\|\nabla w\|_\infty\le Cm$ 和核的统一指数尾求和。这里 $v$ 在 $D$ 外延零，先补齐两标量位置再相减。于是 $\|Q_w^*F\|\le C$。三者与 $G_D L_A G_D$ 的迹配对精确为零，因后者只有交叉块。由 (2) 可把 $C_y$ 换为 $G_D$，代价至多 $E_{\rm err}$。

另三项 $D_{A,w},F^*B_A,F^*L_AF$ 只有交叉块，故与 $G_D$ 的配对为零。第一项算子范数至多 $C g\ell^3$，与 $C_y-G_D$ 配对的平均代价至多 $C g^2\ell^3 V_\star/\sqrt m+o_B(m V_\star)=o_B(m V_\star)$。另两项也有统一算子界。确实对 (4) 前的矩阵 $R_A$ 及其伴随，用[块平均与位移估计](response.md#协变范数与指数权)在实势 $A/g$ 上的普通差分版本有
$$
       \|R_A v\|_2\le C g(\|v\|_2+\ell^7\|Dv\|_2).
$$
块上减平均的常数用点界 $\ell^3$ 乘块边 $O(\ell^4)$，把权改到另一点时至多再付位移的固定次幂。故 $\|R_A F\|+\|R_A^*F\|\le C$ 于维数相合的乘积。$B_A$ 属于此类，$L_A$ 再用前述拆差和 $\|DF\|\le C$。由此只需对这两项估计 $G_D L_A G_D$ 的迹配对。

令 $J_A=G_D^{1/2}L_A G_D^{1/2}$，$X=H_D^{1/2} F$。两项分别为
$$
 \begin{aligned}
       &\operatorname{Tr}\big(F^*(B_A G_D^{1/2})J_A G_D^{1/2}\big),\\
       &\operatorname{Tr}\big(X^* J_A X G_D^{1/2}J_A G_D^{1/2}\big).
 \end{aligned}
$$
在第二行把两份 $X$ 用算子范数支付。其余每行各有四个因子，各取 Schatten 四次范数。$F$ 和 $G_D^{1/2}$ 的四次范数至多 $C(V_\star/m)^{1/4}$，由 (7) 和自由迹界。$J_A$ 与 $B_A G_D^{1/2}$ 在取真实四次均值后各另有一份 $g$，见 (4)。故两项绝对值的平均至多 $Cg^2 V_\star/m$。这一估计避免了对 $F$ 单独使用 $1/m$ 而多损红外幂。

综上，由 (8) 得
$$
       k(w)\le\tfrac12\operatorname{Tr} D_w G_D
       -2\operatorname{Re}\operatorname{Tr}F^*Q_w G_D
       +\operatorname{Tr}F^*F
       +\operatorname{Tr}F^*H_D F G_D+E_{\rm err}.                 \tag{9}
$$
主项已是确定矩阵，去掉好事件的总质量因子只付 $o_{\rm pow}(1)V_\star$。

## 恢复平面波的自由迹

在 (9) 中可以把 $G_D$ 换成全环面 $G$，把 $F$ 换成 $\varphi F_p$，把各限制矩阵恢复为全矩阵。误差为 $o_{\rm pow}(1)V_\star$。事实上，$G_D$ 在离边界 $n_0$ 的内部与 $G$ 的差，由
$$
       G_D-\mathbf1_D G\mathbf1_D
              =G_D\,\mathbf1_D H\mathbf1_{D^c}G\mathbf1_D
$$
和[指数共轭](inverse.md#不随体积增长的粗界)得每元至多 $C m^{-C'}e^{-c m n_0}$。$H_D$ 与 $H$ 的指数矩界相同。$F_p$ 用[解的指数尾](wave.md#解的一致界)，其余已配 $\varphi$ 的角核用距支撑的固定速率指数尾。因 $m n_0\ge c/g$，这些截尾不受总环面体积影响。

对出现的 $Q_w$ 和 $D_w$，分别将 $w$ 的一枚或两枚包络 $\varphi$ 移至第一标量位置，改为 $\varphi Q_p$ 与 $\varphi^2 D_p$。核误差的行列和至多 $C/n_0$，在距支撑 $n_0$ 外另按指数尾。由 $\operatorname{Tr}\mathbf1_E G\mathbf1_E\le C|E|$，$D_w$ 的迹误差至多 $C V_\star/n_0$，$Q_w$ 一项用 $\|F_p\|\le C/m$ 至多 $C V_\star/(n_0m)$。两者均在 $E_{\rm err}$ 内，因为 $1/n_0=g^2/(de^2)$。最后一项用
$$
           \varphi H\varphi=\tfrac12(\varphi^2 H+H\varphi^2)+R,
            \qquad R_{xy}=-\tfrac12(\varphi_x-\varphi_y)^2 H_{xy}.
$$
$\sum_{x,y}|R_{xy}|\le CV_\star/n_0^2$，与 $F_p G F_p^*$ 的配对至多 $CV_\star/(mn_0^2)$。

其余四项都只有一份 $\varphi^2$。将它在迹中循环至首位，所乘的整张矩阵平移不变，因 $p$ 与 $-p$ 成对。故每项恰为未放包络的全迹乘 $N_\psi/n^3$。按[高斯解的恒等式 (3)](wave.md#自由角核与线性方程)，(9) 主项就是 $N_\psi \mathcal P_n(p,b)$，得到 (1)。
