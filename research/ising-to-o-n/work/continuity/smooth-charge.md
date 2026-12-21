# 低频曲率与体化学势之间的定量比较

三维最近邻单位球面铁磁模型，固定 $\beta>0$ 和有限整数 $N\ge4$，零场 $m_\beta=0$。$g$ 为[单平面体化学势增压](density-energy.md)。在唯一平移不变态中，以第一格轴为时间，设
$$
    F(k)=\widehat{\mathcal K}_{11}(0,k,k),\qquad
    f(\eta)=2g(\eta)/\eta^2,\qquad r=\lfloor N/2\rfloor .
$$
曲率用[单个单位平面](pressure-reverse.md)的弧度规范。$F$ 在 $0<k<\pi$ 上连续不减。以下为研究证明，待复核。

## 结论

对任意 $0<\epsilon\le1/4$、$0<k<\eta\le1$，有常数 $C=C_{\beta,N}$ 使
$$
                 \boxed{\quad r F(k)
                            \le(1+\epsilon) f(\eta)+\frac{C}{\epsilon^2}
                                   \left(\frac{k}{\eta}\right)^2 .\quad}        \tag{1}
$$
特别可取 $\epsilon$ 为 $(k/\eta)^{2/3}$ 的常数倍，得到加性误差 $O((k/\eta)^{2/3})$。这个方向只需 $k\ll\eta$。直接切掉横向块间边需要 $k\ll\eta^2$。改进来自用实旋转平滑过渡，再用正矩阵几何平均消去过渡区中不保持各平面的项。普通线段插值只用于对易荷。

## 一　允许逐点变化的时间偏移

在边长 $M$ 的横向周期正方形 $B$ 上，$A=M^2$。记无层内权的单步张量积转移为 $C$，各点卷积核为 $\exp(\beta s\cdot s')$。令 $W$ 是横向层内的实作用。给每个位置 $x$ 一个反对称矩阵 $T_x$，写 $Q(T)$ 为对应自伴荷生成元之和，偏移后竖边旋转 $\exp(-\mathrm i T_x)$。相对于零偏移原图的每点对数首值为
$$
   P_B(T,V)=\frac2A\log
     \frac{\|C^{1/2} e^{Q(T)/2} e^{V/2}\|}
          {\|C^{1/2} e^{W/2}\|} ,
$$
其中 $V$ 是任意有界实层内作用。有限周期时间的幂迹取长度极限给此量。

若两个表在每个位置对易，则 $P_B$ 在相应两对 $(T,V)$ 的线段上凸。因 $C$ 与两组荷对易，竖直复参数只在乘积左右各给一个幺正因子。按[三线证明](density-energy.md#二与齐次磁场的联合凸性)先在最左作共同的有限谱截断，再送截断消失。另有
$$
 \begin{aligned}
  |P_B(T,V)-P_B(T,V')|&\le\|V-V'\|_\infty/A,\\
  P_B(T,W)&\le\frac\beta A\sum_x(\cosh\|T_x\|_{\rm op}-1).
 \end{aligned}                                                       \tag{2}
$$
第二式逐边取模后比较算子范数，不要求所有点选同一内部平面。

## 二　消去混合平面项

把时间偏移写成 $U_x=\exp(-\mathrm i T_x)$。这些矩阵恰为正定 Hermite 矩阵与复正交群之交，取主对数即可还原。对两套逐点矩阵 $U,U'$，作逐点几何平均
$$
                U\#U'=U^{1/2}
              (U^{-1/2}U'U^{-1/2})^{1/2}U^{1/2}.
$$
结果还在此交集。这是 $XU^{-1}X=U'$ 的唯一正定解，故对称且与酉共轭相容。将 $P_B$ 以 $U$ 为变量记成 $\widetilde P_B$。有
$$
 \widetilde P_B(U\#U',W)\le
       \tfrac12(\widetilde P_B(U,W)+\widetilde P_B(U',W)).             \tag{3}
$$

给出有限维证明。在每点截断至球谐次数不超过 $D$。实正交群在球谐上的作用按齐次调和多项式代入逆矩阵延拓为复正交群表示。正定元在此表示下仍正定，因其对数是实反对称生成元的纯虚倍。因此表示保持正平方根及几何平均。用 $\Pi$ 表示各点截断的张量积投影，以 $L(U)$ 表示上述张量积表示。时间转移截断后的二次型为
$$
                 \langle v,L(U)v\rangle,\qquad
                v=\Pi C^{1/2}e^{W/2}u .
$$
对正矩阵 $A_1,A_2$，$X=A_1\#A_2$ 满足
$|\langle v,Xv\rangle|^2\le\langle v,A_1v\rangle\langle v,A_2v\rangle$，只须对 $A_1^{1/2}v,A_1^{-1/2}Xv$ 用 Cauchy。取 $\|u\|=1$ 的上确界，再令 $D\to\infty$ 得 (3)。这里各有限截断的正型递增到全型，单点幂级数也直接给任意固定偏移下的迹类性，次数 $d$ 的球谐只读原核中次数至少 $d$ 的项，偏移至多放大 $e^{d\|T_x\|_{\rm op}}$。

记 $J_j$ 为第 $j$ 个平面的单位生成元。对 $j=1,\ldots,r$ 依次在 (3) 取 $U'=S_j U S_j^{-1}$，$S_j$ 在第 $j$ 平面上为负单位，在其余方向为单位。总是对全层用同一 $S_j$，所以右边两项相等。每步都得到与当前 $S_j$ 对易的表，同时保持之前的对易性。最后所得表对应 $\sum_j t_j(x)J_j$，至多一维的余轴上为零。若原来 $\|T_x\|_{\rm op}\le\mu$，则 $|t_j(x)|\le\mu$，由上述 Cauchy 式把两个输入的 $e^\mu I$ 上界传递到几何平均，逆矩阵则给下界。原本已分块的点逐点保持。

## 三　过渡的代价

令 $T=\sum_j J_j$。把横向平铺成边长 $l$ 的方形，每块任取一组符号 $s=(s_1,\ldots,s_r)$，满足 $\prod_j s_j=1$。可在 $\mathrm{SO}(N)$ 内取 $R_s=\exp H_s$ 将 $T$ 共轭为 $\sum s_j J_j$，且 $\|H_s\|_{\rm op}\le\pi$。将负号平面两两配对，在一对平面各取一轴，把这两轴张成的二维空间转过 $\pi$ 即可。各组符号的选择固定下来。

取 $1\le d\le l/8$，记 $y$ 为点在本块中的相对位置。令 $\theta(y)$ 为到该块边缘格点的距离除以 $d$ 再截于一，$R_x=\exp(\theta(y)H_s)$。记 $\Omega_x=R_x T R_x^{-1}$ 及
$W_R(u)=\beta\sum_{x\sim x'}(R_x u_x)\cdot(R_{x'} u_{x'})$，每边一次。对 $0<b\le1/4$ 和 $\mu=(1-b)\eta$，有
$$
 \begin{aligned}
 P_B(\mu\Omega,W)
  &=P_B(\mu T,W_R)\\
  &\le (1-b)P_B(\eta T,W)+b P_B(0,W+(W_R-W)/b)\\
  &\le (1-b)g_B(\eta)+C/(bld).
 \end{aligned}                                                       \tag{4}
$$
第一行按每一点真实转动换元，第二行用第一节的凸性，末行 $g_B$ 是同一截面上单平面偏移的增压，用了[荷合并 (1)](charge-sum.md#定理)。

验证误差。将 $R_x$ 换为 $\widetilde R_x=\exp(\theta(y)H_s/b)$，则 $P_B(0,W_{\widetilde R})=0$。跨块的边两端都是单位矩阵。同块的边只读 $\Delta\theta$，把 $\exp(tH_s)$ 在零点展开到一次，余项对任意实 $t$ 都不超过 $C t^2$。故
$$
    \|W+(W_R-W)/b-W_{\widetilde R}\|_\infty
            \le C b^{-2}\sum_{x\sim x'}|\Delta\theta|^2
            \le CA/(b^2ld).
$$
最后使用每块至多 $Cld$ 条变化边，单条变化至多 $1/d$。代入 (2) 得 (4)。

对 $\mu\Omega$ 用第二节的几何平均，得到逐点对易的 $\mu\sum_j h_j(s,y)J_j$，其中 $|h_j|\le1$，若 $\theta(y)=1$ 则 $h_j=s_j$。这些系数只依赖块符号与块内位置。由 (3)，新表的增压仍满足 (4) 的上界。

## 四　只留指定的频率

令 $G=\{s\in\{\pm1\}^r:\prod_j s_j=1\}$。取周期四的 $v(a)\in G$，每个分量在周期内和为零。$r$ 偶数时各分量一同交替。$r$ 奇数时前三分量依次取
$(+++),(+--),(-+-),(--+)$，其余分量一同交替。这样即使 $N=6$ 也不需要用实旋转把所有平面同时反号。

按边长 $4ml$ 的大方形 $D$ 分组小块，$M$ 取 $4ml$ 的倍数。每个 $D$ 独立取均匀 $\xi_D\in G$，在其内第 $(a,c)$ 个小块取 $s=\xi_D v(a)v(c)$，用逐分量乘法。记 $h_j(x)=h_j(s,y)$。对固定 $j$，不同 $D$ 的 $\xi_{D,j}$ 是中心正交单位随机变量，因为 $r\ge2$。表 $h_j$ 对 $\xi_{D,j}$ 的投影系数是
$$
   u_{j,D}(x)=\mathbf1_D(x)v_j(a)v_j(c)\,w_j(y),\qquad
          w_j(y)=|G|^{-1}\sum_{s\in G}s_j h_j(s,y).
$$
这里 $|w_j|\le1$，除占比至多 $Cd/l$ 的边条以外均等于一。

取偶周期时间 $n$，时间偏移恒为上一节所得的对易表。对每份有限环面，给定全部平面半径及余坐标，各平面角独立。用[条件圆周的二次下界](density-energy.md#二与齐次磁场的联合凸性)再用 Jensen，得到每点对数配分增量至少为
$$
        \frac{\mu^2}{2nA}\sum_j
                 (h_j,\mathcal K^{B,n}_{11}h_j).
$$
每个表沿时间恒延拓。各单平面曲率相同且半正定。因此对符号取平均后，可按 Bessel 只保留各自 $\xi_{D,j}$ 的投影，不需要不同平面间符号独立。按横向平移不变性，各大方形的贡献相同。

记 $u_j$ 为一个 $D$ 上的系数，向横向格子补零。依次送 $n,M$ 趋于无穷，左边用 (4) 及 $g_B(\eta)\to g(\eta)$。右边对每个实横表，任意两时间层间的曲率配对非负，异层由法向反射、同层由正性。因此可先保留固定有限距离的时间差，取局部极限后再送距离趋于无穷。与[时间 Fejér 公式 (4)](pressure-reverse.md#一零磁化时的格点输入)完全相同，得
$$
      \frac{\mu^2}{2}\sum_j\int
           \widehat{\mathcal K}_{11}(0,p)
                   \frac{|\widehat u_j(p)|^2}{|D|}
                   \frac{dp}{(2\pi)^2}
            \le (1-b)g(\eta)+\frac{C}{bld}.                         \tag{5}
$$

取 $l=\lfloor\pi/(2k)\rfloor$。令 $m\to\infty$。各 $u_j$ 在 $D$ 内是周期 $4l$ 的表，沿任一横轴的周期和均为零。故 (5) 的平方谱弱收敛到离散谱，两个频率分量的绝对值都至少为 $\pi/(2l)\ge k$。这可对每个固定平移取自相关极限直接看出。总质量至少 $1-Cd/l$。极限谱避开原点，曲率在其支撑上连续，由[横向单调性](../infrared/decay.md#一条直线足够)至少为 $F(k)$。于是
$$
            r(1-Cd/l)F(k)
                  \le\frac{f(\eta)}{1-b}+\frac{C}{bld\eta^2}.       \tag{6}
$$
取 $b=c\epsilon$、$d=\lfloor c\epsilon l\rfloor$，$c>0$ 充分小即得 (1)。若 $c\epsilon l<2$，由 $F\le\beta$ 直接放大 (1) 的常数。

## 五　固定中心需要的另一方向

固定 $N\ge5$。若对某个 $0<\alpha<1$ 和 $0<C_0<r\alpha$ 成立
$$
            f(\mu)\le C_0 F(\mu^\alpha)
                             +o(1/\log(1/\mu))\quad(\mu\downarrow0),
                                                                       \tag{7}
$$
就有 $f(\mu)\log(1/\mu)\to0$，从而[普通自由盒在原点沿全部整数半径收敛](../center-plane/tilt-cost.md#结论)。确实选 $C_0/r<\gamma<\alpha$，在 (1) 取 $k=\mu^\alpha,\ \eta=\mu^\gamma$ 及充分小的固定 $\epsilon$。写 $H(t)=t f(e^{-t})$，则
$$
             H(t)\le \frac{C_0(1+\epsilon)}{r\gamma}H(\gamma t)+o(1).
$$
系数严格小于一，迭代至固定紧区间给有界，再取上极限给零。特别 $N=5$ 且 $C_0=1$ 时只要任取一个介于 $1/2$ 与 $1$ 之间的指数能满足 (7)。

式 (1) 已无条件得到。(7) 仍缺。已有的[体压强上界](pressure-stiffness.md)先固定预测盒再取偏移极限，只给二次系数，未控制 (7) 中两种小参数同时变化的误差。
