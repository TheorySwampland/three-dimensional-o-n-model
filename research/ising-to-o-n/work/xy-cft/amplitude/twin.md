# 两个指定重根之间每条真实臂的首达时间

**研究推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，假设[非零全格距磁极限](../normalization.md)。取 $|x-y|_\infty=R\ge1$，在单份 $C(2x-2y)$ 上按真实配对取两条从 $x$ 到 $y$ 的普通桥，保留共同实际时间，按真二荷二点 $K(x-y)=C(2x-2y)\asymp b_R^2$ 归一。在每条臂的每个方向上取首次到达半径 $\lceil R/32\rceil$ 前的实际时间，不含出口的这次停留。这四段的最小时间为 $S$。有统一的 $C,c>0$ 使
$$
       \boxed{\qquad
                 \Pr\{S\le u\Gamma_R\}\le C u^c ,
                    \qquad 0<u\le1 .
       \qquad}                                                       \tag{1}
$$
这里 $\Gamma_R=R^3 b_R$，$b_R^2=K(Re_1)$。取不同访问点数或实际步数也成立。与[给定中间点](anchor.md)中 $a=b=y$ 相比，未归一上界由 $u^c g_R b_R$ 改为 $u^c b_R^2$，幂次允许缩小。

## 保持两根起始腿的首段

先只读 $x$ 处出发的两条首段，记任一 $[0,1]$ 值读数为 $F$。用 $M_{ac}(F)$ 记[双臂前缀 (2)](anchor.md#两臂首段的换端)的未归一质量，正腿同在 $x$，两枚负腿在 $a,c$，未读它们的配偶指派。取 $D$ 为以 $y$ 为心、边长 $r$ 为 $R$ 的小固定倍数的立方格块，令 $n=|D|$。以下说明有 $\theta>0$ 与 $C$ 使
$$
       \frac{\sum_{z\in D} M_{zz}(F)}{n b_R^2}
          \le C\left[
              K_0^3\frac{\sum_{a,c\in D}M_{ac}(F)}{n^2 b_R g_R}
                                +K_0^{-\theta}\right],
                \qquad 1\le K_0\le c_0 R .                          \tag{2}
$$
这是[两个磁窗的换端](../../non-gaussianity/fourarm/local.md#只用格点量的换端)在二荷有严格间隙时的变式。所引文的荷比慢变需改用固定幂，以下给出适用的输入和计算。

## 终点盒上的两种读数

按[首段的公共测度 (3)](../../non-gaussianity/fourarm/stop.md#首段的公共测度)读前缀，两个活动端为 $w_1,w_2$，余图普通二点为 $G_*$，$H_z(i,j)=C_*(2z-i-j)$。活动端振幅放在共同前缀测度 $d\nu$ 中，$D$ 的充分大固定倍邻域未改动。用 $\mu$ 表从 $w_1$ 到 $w_2$ 的普通桥，$\Pi$ 表从这两根同号腿到 $a,c\in D$ 的表并对 $a,c$ 求和，均用未归一单位。写 $\Theta$ 为后者两臂的合计时间。置
$$
     A=\Pi(1)/(n^2g_r),\qquad
     H=\frac{\sum_{z\in D} H_z(w_1,w_2)}{2\Gamma_r}
                         =\int T_D/\Gamma_r\,d\mu,\qquad
     B=\mu\{T_D>0\}.
$$
于是
$$
 \begin{aligned}
       2\Gamma_r\int F H\,d\nu &=\sum_{z\in D}M_{zz}(F),\\
         n^2g_r\int F A\,d\nu &=\sum_{a,c\in D}M_{ac}(F),\\
              \int F B\,d\nu &\lesssim b_R.
 \end{aligned}                                                       \tag{3}
$$
最后一式将第二臂反读，拼成从 $x$ 到 $x$ 的根闭迹，要求曾到达 $D$。用[同点触面](../../embedding/association/probe-mirror.md#混合界)及六面求和得上界。重根处两臂使用从短端首达起的前缀，只有 $B$ 所计的路保证两头的前缀确实分开。

对充分大的奇数 $p$ 及 $E\subset D$，
$$
 \begin{aligned}
  \int (T_E/\Gamma_r)^p\,d\mu+
       \frac{\int (\Theta_E/\Gamma_r)^p\,d\Pi}{n^2g_r}
         &\lesssim_p (|E|/n)^{p/4}(A+H),\\
  \frac{\int \Theta_J^p\,d\Pi}{n^2g_r}
         &\lesssim_p (r/l)^{15}\Gamma_l^p(A+H),
 \end{aligned}                                                       \tag{4}
$$
其中 $J$ 为边长 $l$ 的子胞。这里可用[两弱端的分格](../../non-gaussianity/fourarm/pair.md#合并两种时间)和[未用坐标](../../non-gaussianity/fourarm/sparse.md#分离项中的未用坐标)。具体所需的是 $g_j$ 同倍率比较、$X_j\asymp j^3g_j$、$b_i/b_j\lesssim(j/i)^{7/4}$ 与分离字上界，均由正规变化及[带号匹配](network.md)成立。辅助偶极用完整盒内短距二点下界。若要在分离字中额外保留一枚远普通腿的真实尺度，用其配对的长边即可。这些分格不要求 $d_i/d_j$ 为任意小幂，$1/4<(3-7/4)/3$。

## 小磁窗交错

令 $f$ 为 $D$ 上的均匀概率，$h=G_*(w_1,f)$，无连接时可略。设
$$
                       R_z=\frac{H_z(w_1,f)}{b_r h}.
$$
由[完整小窗到任意弱端](../arm/weak.md)的一次矩，$\sum_z R_z\le Cn$。对 $E=\{R_z>K_0\}$，由 (4) 与 Hölder，
$$
     \frac{\sum_{z\in E}H_z(w_1,w_2)}{2\Gamma_r}
          \lesssim_p K_0^{-1/4} B^{1-1/p}(A+H)^{1/p}.
$$
对其余点，将 $D$ 分为边长约 $l=\lfloor r/(C_*K_0)\rfloor$ 的小格胞 $J$，$C_*$ 充分大，$c_0$ 足够小。用[两个负磁窗交错 (2)–(6)](../../non-gaussianity/fourarm/local.md#两个磁窗不相同的交错)，对 $z\in J$ 得
$$
        H_z(w_1,w_2)\lesssim
           \frac{K_0}{g_l n l^3}
                     \int_{\{a\in J\}}\Theta_z\,d\Pi .               \tag{5}
$$
说明该步在本尺度输入下的移用。交错中取 $k$ 为 $J$ 上均匀概率，对 $sM_f+t\bar M_k$ 用有限图带荷实部不等式。所需的分母下界由
$$
      H_z(k,k)\gtrsim b_l g_l,\quad H_z(f,k)\lesssim b_l g_r,
      \qquad
      G_*(w_1,k)+G_*(w_1,z)+H_z(w_1,k)/b_l\lesssim h R_z
$$
和 $g_l/g_r\gtrsim r/l$ 给出。首个下界如[未动标记的分离三点](late.md#一枚未动的标记)，在 $J$ 内从 $z$ 向内取一组分离小盒，即使 $z$ 位于角落也可使平移后的两端仍在 $J$。混合项用[单远端](../../large-charge/onefar.md#结论)逐壳求和。末式用[内盒平均值](../../non-gaussianity/interior/trial.md#一条相反方向的平均值不等式)及两次同号三角，只需 $d_r\lesssim d_l$。因此所引交错中减去直接项后的分母仍至少为 $c b_l g_l h$，而逐条接回的时间上界未变。

在 (5) 求和，用 (4) 第二行对至多 $C(r/l)^3$ 个胞相加，再以 $a$ 各在一胞开 $p$ 次根，得
$$
   \frac{\sum_{z\notin E} H_z(w_1,w_2)}{2\Gamma_r}
        \lesssim_p
        K_0 \frac{d_l}{d_r}(r/l)^{18/p} A^{1-1/p}(A+H)^{1/p}.
$$
这里 $d_l/d_r\lesssim(r/l)^{1/2}$，因为 $D_2-2\Delta<1/2$。取 $p$ 充分大，合并两项，若 $H>A$ 则约去 $H^{1/p}$；$H\le A$ 时直接成立。因此
$$
                     H\lesssim K_0^3 A+K_0^{-1/4} B .
$$
按 (3) 积分即得 (2)。

## 反射一次将平均终点变为指定重根

对 $|z-y|\le R/16$ 有
$$
   \boxed{\qquad
         |M_{yy}(F)-M_{zz}(F)|\le
                       C b_R^2\sqrt{|y-z|/R}.
   \qquad}                                                         \tag{6}
$$
在实现 $|x-y|_\infty=R$ 的坐标上取正中附近的整数坐标面，反射记作 $\vartheta$。每一对 $x$ 处首段的振幅削弱限于 $x$ 侧。若 $W$ 为原指数、$W_p$ 为余振幅指数，$Z,Z_p$ 为对应配分，则
$$
    \Psi_F=\int F\,d\nu\ \frac{Z}{Z_p}
                  e^{W_p-W} z_{w_1}z_{w_2}
$$
是这一侧的读数。此处点名下标的 $z$ 指单位复自旋，活动端振幅已放入 $d\nu$。在有限对称自由盒上可先截断步数。故 $M_{yy}(F)=\langle\Psi_F\bar z_y^2\rangle$，并且
$$
       \|\Psi_F\|_{\rm RP}^2
          =\langle\Psi_F\,\overline{\vartheta\Psi_F}\rangle
                             \le K(x-\vartheta x) .
$$
事实上乘积对应 $x,\vartheta x$ 的两对首段各取同一读数。两处削弱支撑不相邻，指数增量相加，余图配分比正是[两头同时切开 (2)](../axis/both.md#两次切开)的乘积修正。两条路各连接两个不同的根，所以两头的这些首段必分开。去掉读数后有上界。截断后送自由穷竭，再放开截断；固定小盒内全部副本数有[带荷重数矩](../../switch/visit/mark.md#余荷固定时的边占用矩)控制。

对另一侧，令 $k(t)=K(te_1)$，则
$$
   \|z_y^2-z_z^2\|_{\rm RP}^2
      = K(y-\vartheta y)+K(z-\vartheta z)-2K(y-\vartheta z)
                       \lesssim b_R^2 |y-z|/R .
$$
这是因为三项均在 $k(R+O(1+|y-z|))$ 的两个轴向值之间，由[坐标和对角反射](../../large-charge/pointmirror.md#反射和链)得到。反射正性给 $k$ 对数凸，固定倍数上可比，故该区间内相邻差为 $O(b_R^2/R)$。$y=z$ 直接为零。用反射 Cauchy 得 (6)。

## 转回时间

令 $F$ 为 $x$ 侧任一首段时间至多 $u\Gamma_R$，先取 $u\ge1/\Gamma_R$。对 $a,c\in D$，由[固定标记 (1)](anchor.md)和同一证明中[缩小门槛](palm.md#缩小门槛与非常小的时间)，
$$
                         M_{ac}(F)\lesssim u^{c_1} b_R g_R .
$$
具体地，固定标记证明所取的 $R' u^\lambda$ 比本页半径更小时可直接使用，$R'=\min(|a-x|,|c-x|)\asymp R$。若不更小，则 $u$ 有固定正下界，改用总质量。取 $K_0=u^{-\lambda'}$，$\lambda'>0$ 充分小，(2) 的右边至多 $C u^{c_2}$。对 $|z-y|\le u^{c_2/6}r/4$ 用 (6) 再平均，移位点占比至少 $c u^{c_2/2}$，因此 $M_{yy}(F)/b_R^2\lesssim u^{c_2/12}$。

若 $u\Gamma_R<1$，第一枚停留也不得超过此阈值。在带荷表上按局部均匀单纯形分配，条件概率至多当地点的总接合数乘 $u\Gamma_R$，接合数的归一均值有界。与 $u=1/\Gamma_R$ 时的上界取小仍得正幂。最后反读及取并，得 (1)。对每一臂，首达以前的不同点数和步数都不小于已用的实际时间，故相同结论成立。
