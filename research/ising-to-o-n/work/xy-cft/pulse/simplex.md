# 四份高斯报告的精确单纯配对

**条件定理，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$，假设[非零全格距极限 W](../normalization.md)及[固定格架迹配对](dense.md)的上游推导。用[同一信号的单纯余链](../sampling/simplex.md)和[指数精度的三形式](gaussian.md)，把非零迹变为只涉及四份、五份实际高斯报告的指数小谱隙。补入的独立高斯按重心系数精确配方，所以单纯形上的每个点都有原来的真实分布。还可在[四活动行的算子](../sampling/replica.md)上给出到指数高次数都保持非零的同一项。

## 一套固定窗

按[固定光滑窗设计](../sampling/window.md)取球表 $D_l$，令
$$
              S_i=\sqrt2\,\Phi(g_i),\qquad Y=S+G ,
$$
其中一个指标可包括整胞内的各个实方向，维数 $n\le C l^3$。$G$ 为独立标准高斯。固定格架原点和朝向。由[移动交点 (1)](anchor.md)和[高端配对 (1)、(5)](gaussian.md)，几乎每份参数设计在每个充分大整数 $l$ 上都有光滑三形式 $\omega$，满足
$$
 \begin{gathered}
     \sup_y\|\nabla^k\omega(y)\|\le C_k l^C,\quad
        \big\|\|d\omega(Y)\|\big\|_2\le e^{-c l},\\
       \left\|\tau E_G[(Y^*\omega)_0(e_1,e_2,e_3)]-
                  \operatorname{tr}T\right\|\le e^{-c l}.           \tag{1}
 \end{gathered}
$$
$\tau$ 用公共平移的三阶伸缩常数项，$Y^*$ 在真磁窗一起平移而噪声固定时拉回。也可取[不再截断面量的版本](tube.md)。只用原报告律下的微分误差。以后把这份设计固定。

取 $a\ge1$，一行读
$$
                 X^j=a S+G_j,
$$
各 $G_j$ 为给定真场后独立的标准高斯。记 $\mu_m$ 为 $m$ 行的真实联合律。$a$ 可随 $l$ 变化。先给次数 $r$ 的交错函数空间 $\mathcal C^r\subset L^2(\mu_{r+1})$，微分 $\delta_r$ 取按行号交错删去一行的和。所有微分有界。下面证明
$$
    \boxed{\quad
      \operatorname{tr}T\ne0\quad\Longrightarrow\quad
      \sup_{a\ge1}\lambda_{\rm s}(l,a)\le e^{-c' l},
      \qquad
      \lambda_{\rm s}=\inf_{f\in\mathcal C^3,\ \delta_3 f\ne0}
          \frac{\|\delta_3 f\|_2^2}
               {\operatorname{dist}(f,\operatorname{im}\delta_2)^2}.
      \quad}                                                       \tag{2}
$$
若只取 $a$ 在 $l$ 的固定幂以内，给出显式检验函数和与其配对的三循环。任意更大的 $a$ 可只用降级。常数 $c'$ 可小于 (1) 的 $c$。

## 保持信号和方差的插值

重心坐标 $q_0,\ldots,q_r\ge0$，$\sum q_i=1$，取 $q_1,\ldots,q_r$ 为正向参数。令 $W$ 为另一份独立标准高斯。对 $a>1$ 置
$$
       F(q)=a^{-1}\sum_{i=0}^r q_i X^i+d(q)W,\qquad
               d(q)=\sqrt{1-a^{-2}\sum_i q_i^2}.
$$
对 $r$ 形式 $\zeta$ 定义
$$
          (\mathcal I_r\zeta)(X^0,\ldots,X^r)
                         =E_W\int_{\Delta^r}F^*\zeta .
$$
各面上是同一个规则，置换顶点按方向变号。因此
$$
                      \delta_r\mathcal I_r\zeta=\mathcal I_{r+1}d\zeta .
                                                                    \tag{3}
$$
对固定 $q$，$F(q)=S+\widehat G$，$\widehat G=a^{-1}\sum q_iG_i+dW$ 是标准高斯，而且各切向速度
$$
         U_i=\partial_{q_i}F
                   =a^{-1}(G_i-G_0)-\frac{q_i-q_0}{a^2 d}W
                        \qquad(1\le i\le r)
$$
与 $\widehat G,S$ 独立。确实均为高斯线性组合，$\widehat G$ 的方差恒定，故各方向的互协方差为零。这里不要求 $U_i$ 彼此独立。

对于欧氏外形式范数及 $r\ge1$ 固定，有
$$
           \|\mathcal I_r\zeta\|_{L^2(\mu_{r+1})}
                \le C_r a^{-r}
                        \big\|\|\zeta(Y)\|\big\|_2 .                \tag{4}
$$
为证，固定 $q$ 后，$U_i$ 各空间坐标相互独立，行间协方差为
$$
             H=a^{-2}(I_r+\mathbf1\mathbf1^{\mathsf T})
                         +a^{-4}d^{-2} v v^{\mathsf T},
                             \qquad v_i=q_i-q_0 .
$$
因此对给定的 $F(q)$，$\zeta(F(q))(U_1,\ldots,U_r)$ 的平方均值为 $r!\det H$ 乘 $\zeta(F(q))$ 的外形式范数平方。把 $U$ 写成 $H^{1/2}$ 乘独立高斯行，展开不同列集的行列式即得。秩一加项给 $\sqrt{\det H}\le C_r a^{-r}/d$。用
$$
             d^{-1}\le(1-\textstyle\sum_i q_i^2)^{-1/2}
                         \le (1-\max_i q_i)^{-1/2}
$$
及单纯形上的可积性，先用条件 Jensen 再用积分三角不等式，得 (4)。常数与报告维数无关。

$a=1$ 时同样定义，顶点上速度的定义无关紧要。可在同一组 $S,G_i,W$ 上取 $a\downarrow1$，对光滑有界的 $\zeta,d\zeta$ 用刚才的可积上盖取二阶极限，(3) 也成立。在 $r=3$ 取 $\alpha=\mathcal I_3\omega$。由 (1)–(4)，
$$
         \|\alpha\|_2\le C a^{-3}l^C,\qquad
                   \|\delta_3\alpha\|_2\le C a^{-4}e^{-cl}.         \tag{5}
$$

## 三循环及常数

令 $\dot S_b$ 为第 $b$ 个方向的磁窗平移导数。给定真场后行密度的得分为 $a\dot S_b\cdot G_i$。对 $f\in\mathcal C^3$ 定义
$$
 \mathcal A(f)=\tau E\left[
       f(X^0,X^1,X^2,X^3)\,
          \det\big(a\dot S_b\cdot G_i\big)_{1\le i,b\le3}
                                                  \mid\Phi\right].
$$
按[平移弱矩 (2)](../hodge/band.md#两端都用弱矩)，取真场 $4/3$ 阶和速度、噪声的固定高阶矩，得
$$
      \|\mathcal A(f)\|\le C a^3 l^C\|f\|_2,\qquad
                         \mathcal A(\delta_2 h)=0.                 \tag{6}
$$
第二式先在有界余链上用[准确项的平移消去](../sampling/simplex.md#不消失的单纯配对)。删去某个带得分行即有该行的条件均值为零。删去第零行后是三个给定场的密度微分的外积，把其一换为密度本身即为原函数，各固定次数的平移微分在真场上有固定阶矩；其公共平移外微分在 $\tau$ 下消失。再用第一式和有界余链的稠密性。

有精确公式
$$
       \boxed{\qquad \mathcal A(\mathcal I_3\omega)
                      = \tau E_G[(Y^*\omega)_0(e_1,e_2,e_3)] .
              \qquad}                                              \tag{7}
$$
确实给定真场及 $\widehat G$，$U_i$ 的条件均值为零，且
$$
           E[U_i(a\dot S_b\cdot G_j)\mid \widehat G,\Phi]
                                 =\mathbf1_{\{i=j\}}\dot S_b,
                      \qquad 1\le i,j\le3 .
$$
在行列式的每一项上用高斯配对。两个 $U$ 相配会在三形式的两个槽中给单位矩阵乘标量，交错使其为零。余下的每个 $U_i$ 只能与本行的得分相配。于是对三个 $U$ 的评值后得到 $3!\,\omega(F(q))(\dot S_1,\dot S_2,\dot S_3)$。积分单纯形体积恰为 $1/3!$，故得到 (7)。这一步已将首行以外的三行全部交错，若只取三枚给定方向的得分乘积，右边会多出 $1/6$。

由 (1)、(6)–(7)，迹非零时
$$
                 \operatorname{dist}(\alpha,\operatorname{im}\delta_2)
                                        \ge c_* a^{-3} l^{-C}.     \tag{8}
$$
结合 (5) 给 (2)，实际上还多一个 $a^{-2}$。用到 $\delta_3\alpha\ne0$，下节给出连续行的说明。

## 连续行上的准确项

对这里的每张表，任意固定次数 $r\ge1$ 有
$$
        \ker\delta_r=\overline{\operatorname{im}\delta_{r-1}} .
                                                                    \tag{9}
$$
固定 $l,a$，可不要求常数一致。由[体窗压强 (1)](../comparison/source.md)，对 $m$ 行的 Lebesgue 密度
$$
       p_m(x)=C_n\exp(-|x|^2/2+\psi_m(x)),\quad
       \psi_m(x)=\log E\exp\left(a S\cdot\sum_i x_i-ma^2|S|^2/2\right)
$$
有 $-C\le \psi_m(x)\le C(1+|x|^\rho)$，其中 $\rho=3/(3-\Delta)<2$。下界由 Jensen，$\psi_m$ 凸。沿单位射线在大 $R$ 处的一阶导数上界由 $[R,2R]$ 割线控制，为 $O(R^{\rho-1})$，故 $p_m$ 在所有射线上从同一半径起递减。于是对 $t\in[1/2,1]$，$t^{-mn}p_m(x/t)\le C p_m(x)$。按有界连续函数逼近，$f_t(x)=f(tx)$ 在 $t\uparrow1$ 时二阶收敛到 $f$。

若 $\delta_r f=0$，则 $\delta_r f_t=0$，因各密度处处正。对固定 $t<1$，用独立标准高斯 $Z$ 在第一行取平均，$h_t(x)=E_Z f_t(Z,x)$。它在 $\mu_r$ 下有二阶矩。确实 $\mathcal L(tZ,tX)$ 对 $\mu_{r+1}$ 有有界密度比，分子比标准高斯多一个固定负二次幂，吸收 $\psi_r$ 的次二次上界。把 $(Z,x)$ 代入闭余链等式后平均，即得 $f_t=\delta_{r-1}h_t$。令 $t\uparrow1$ 得 (9)。若只应用于本页 $\alpha$，其增长至多多项式，也可直接插入一行独立高斯。

## 四行算子的指数多次迭代

令 $R=R_{4,0}$ 为[四活动行的正半定收缩 (1)](../sampling/replica.md#信号和行)。在本页的次数记号，
$$
       I-R=\tfrac15\delta_3^*\delta_3
                         +\tfrac14\delta_2\delta_2^* .             \tag{10}
$$
确实 $\delta_3^*/5$ 为先在首位插一行再按其真实条件律平均，作用于 $\delta_3 f$ 后得到 $f$ 减去 (1) 每项的首个条件均值之交错和。$\delta_2^*/4$ 作用在 $f$ 上恰给每项的后一个条件均值；再交错求和即第二项。由 (10)，$R$ 保持 $\mathcal Z=(\operatorname{im}\delta_2)^\perp$，两项各在对方像上消失。按[隐藏变量恒等式 (3)](../sampling/simplex.md#精确的隐藏变量恒等式)也可直接得到正半定性及收缩。

取使 $\operatorname{tr}T$ 配对非零的固定实线性泛函，在 (6) 取相应分量的 Riesz 向量 $A\in\mathcal Z$。对每个整数 $N\ge0$ 有
$$
 \begin{aligned}
 |\langle R^N A,\alpha\rangle-\langle A,\alpha\rangle|
       &\le N\|A\|_2\|\delta_3\alpha\|_2,\\
 |\langle R^N A,\alpha\rangle-\langle A,\alpha\rangle|
       &\le \sqrt{N/5}\,\|A\|_2\|\delta_3\alpha\|_2 .
 \end{aligned}
$$
第一行由 (10) 逐步相减。第二行在 $\mathcal Z$ 上用 $(1-x^N)^2\le N(1-x)$，$0\le x\le1$，并用 $\delta_3$ 消去 $\mathcal Z$ 的正交补。故若迹非零，存在固定 $c_1>0$ 使
$$
 \boxed{\qquad
     \|R^N A\|_2\ge c_* a^3 l^{-C}
                   \qquad(0\le N\le a^2 e^{c_1 l}) .
       \qquad}                                                      \tag{11}
$$
还可在 $A$ 上投影到 $R\ge1-a^{-2}e^{-c_1 l}$，得到同一下界，适当减小 $c_1$。因为 (5)、(10) 控制了 $\mathcal Z$ 上 $\alpha$ 在补谱段的二阶范数，(7) 的配对主要留在这段。

在[满上端三循环 (3)](../sampling/replica.md#满上端平移循环)取每行信号 $aS$，仅用前四行。按该文行号平均的四链起点 $a_4$ 与 $A$ 至多相差一个整体符号。确实其同伦先选没有第四行活动的唯一三面，在首位插第四行。保留真实上端的部分交错后即 (6)。另一部分先遗忘第四行，三活动行上的测试为三份密度的微分外积，按 (6) 的公共平移论证恒零。故 (11) 可直接用于该起点，不必先估计其它移动时刻的和。

(2) 和 (11) 是非共形的必要条件。条件只涉及固定有限窗及同一真场上的四、五行。在该高斯表上排除 $\mathcal Z$ 中的这种近一谱，或只排除它对 $A$ 的作用，仍须新的下界。
