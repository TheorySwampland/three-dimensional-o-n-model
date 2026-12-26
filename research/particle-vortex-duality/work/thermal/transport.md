# 升温前后同一个单流的比较

**研究推导，待复核。** 沿用[升温窗口](window.md)的 $\beta_c=\beta_\chi,G,X_R,A_R,z_R,\Phi_R,\epsilon$。只比较齐次自由态。本页的流是实际正向键 $j_e^b=b\sin(\theta_{e^+}-\theta_{e^-})$，温度变化时也改变前因子。不假设热场存在或磁场共形。

## 一个方差输入

在一列格距 $1/R$ 上，假设 $G(Re_1)\gtrsim A_R$，半径取整。只要沿该列有两枚支撑分离的磁窗协方差极限非零，这一条件就成立。确实位置压缩先给某个固定小 $c>0$ 处 $G(cR e_1)\gtrsim A_R$，又 $G(cR e_1/2)\lesssim_c A_R$，轴向正转移的对数凸性把下界推至任意固定倍数的 $R$。由[坐标比较](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，固定倍数盒内任一位移的 $G$ 都至少为 $c' A_R$。

固定 $T<\infty$，取
$$
         b=b_R(t)=\beta_c-tR^\epsilon/X_R,\qquad 0\le t\le T .
$$
设 $u$ 是有限支撑实边相位，$I$ 是无源 Fourier 整数流，$V_c(u)=\mathbb E_{c,I}(u\cdot I)^2$，记
$$
         D(u)=\sum_{i=1}^3\sum_{P\perp e_i}\sup_{e\pitchfork P}|u_e|,
       \qquad J_R^t(u)=\sum_e u_e j_e^{b_R(t)} ,
$$
其中 $P$ 跑遍各方向的半整数过键面。令 $F$ 是任意固定个 $C_c^1$ 磁窗的乘积，可有重叠。则
$$
 \boxed{\quad
 \big|\mathbb E_{b_R(t)}[J_R^t(u)F(\Phi_R)]
       -\mathbb E_{b_R(s)}[J_R^s(u)F(\Phi_R)]\big|
 \le C_{F,T}\big(D(u)+\sqrt{V_c(u)}\big)
       |t-s|^{1/[4(2-\epsilon)]}.
 \quad}                                                          \tag{1}
$$
常数还依赖上面的临界轴值下界。对于 $u_e=R^{-1}a_i(w_e/R)$，$w_e$ 是键中点，$a$ 固定光滑紧支，$D(u)=O_a(1)$。若每个这种测试的 $V_c(u)$ 沿原列有界，则 $t_R\to0$ 时实际单流与全部磁窗的配对保留原列上的极限。此处无需另选变温子列。甚至允许方差增长，只要 (1) 的右端趋零。

对全部 $t\in[0,T]$，可在已有临界磁矩及单流极限列中共同再抽一次，使全族的磁矩及单流配对同时收敛，逐窗对 $t$ 一致。的确先取可数稠密有理参数、窗及相位测试，再用 (1)、[磁矩估计 (2)](window.md)和[单键面积因子 (2)](../../../ising-to-o-n/work/ising-iii/current.md#单键的面积因子)。后者只用一致磁矩，对本页的齐次族成立，还使单流中心的任意固定阶导数在紧集等度有界。故测试极限也唯一确定流中心的 $C^\infty_{\rm loc}$ 极限，此处磁窗取光滑。由[保正 (3)](window.md)及坐标压缩，所有这些极限都有分离的正二点，因而单位电荷 Ward 强迫单流非零。

上述定量比较不要求平方泡图上界。关键是先在**开迹**上只保留承载流的一对磁腿，再反转这条迹。这样可以让其余磁腿在近对角任意集中。

## 只对一对端点估矩

记 $\mu^b_{xy}$ 为[一步列测度](window.md#多端路径上的删减)，$G_b(x-y)$ 为总质量。对从 $x$ 到 $y$ 的步列 $\gamma$，写 $L_u(\gamma)$ 为沿途相位 $u$ 的带方向总和。取 $p=4/3$。证明下列估计，$L$ 是固定的支撑半径，$H=D(u)+\sqrt{V_c(u)}$。
$$
   \sum_{x,y\in Q_{LR}}\left(\frac{|x-y|}{R}\right)^p
             \int |L_u(\gamma)|^p\,d\mu^b_{xy}
                   \le C_{L,T} H^p R^3 X_R .                       \tag{2}
$$
以下按 $H=1$ 论证，$H=0$ 时相位恒零。

先在有限自由盒取 $x-y$ 为源的整数流 $I_{xy}$。这里 $x-y$ 记一正一负两个单位外腿，箭头从 $x$ 向 $y$。给定唯一开迹，其余闭圈同时反向不改变权，故开迹线积分是 $u\cdot I_{xy}$ 的条件期望。设 $m_{xy}$ 为后者均值。由[面绝对和 (4)](../../../ising-to-o-n/work/ward/source.md#一阶响应的有限差商)，在齐次全格有 $|m_{xy}|\le D(u)$。该证明适用于每个 $b$，有限盒的均值只需在取极限后使用此界。

在两份无源流合成的无向重图上，用 $p_{xy}=N_{2(x-y)}/N_0$ 表示倍荷与零荷定向数之比，$S=I+I'$。由 Jensen 和[双定向恒等式 (4)](../../../ising-to-o-n/work/infrared/square.md#相位的三种读数)，
$$
 G_b(x,y)\int |L_u(\gamma)-m_{xy}|^p\,d\mu^b_{xy}
 \le G_b(x,y)^2\mathbb E |u\cdot (I_{xy}-I'_{xy})|^p
 =\mathbb E[p_{xy}|u\cdot S|^p].                                  \tag{3}
$$
此式先用有限盒的所有量。由[相位 Rayleigh 单调](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，$\mathbb E|u\cdot S|^2\le2V_c(u)$，把盒放大和把 $b$ 加至临界都可用这条序。取自由极限时 (3) 左边可用 Fatou，均值收敛由角流与有限个磁腿的局部期望得到。以下在有限盒估右侧。

## 小块内的跨块二点

对 $1\le r\le 2LR$，设
$$
          D_r=1+\log_+(R/r),\qquad
          h=\max(1,\lfloor c_0 r/D_r^2\rfloor)
$$
且 $c_0$ 充分小。用每边 $h$ 个格点的立方块覆盖全格。凡 $A,B$ 两块间有一对点 $r\le |x-y|<2r$，则所有 $x'\in A,y'\in B$ 有
$$
       G_b(x'-y')\asymp g,\qquad A_R\lesssim_{L,T}g\lesssim A_r,
       \qquad g=G_b(x-y).                                         \tag{4}
$$
上下界中的前一条由 [Jensen 保正](window.md#结论) 在足够大的一个固定倍数轴距及坐标压缩得到，后一条用临界增边和位置估计。

为说明可比常数对移动的 $b$ 一致，给出[相对平移](../../../ising-to-o-n/work/xy-cft/stress/mass.md#二点相对平移)在此所需的简化。$h=1$ 可直接处理。位移 $v$ 的模在 $[r/2,3r]$ 时，取最大坐标为时间。由[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)，沿任一坐标作复位移，在半径 $c r$ 的盘上有全纯插值，界为 $C A_r$。具体地，在两端各保留 $\lfloor r/16\rfloor$ 步普通时间转移，单端的反射平方是相应轴距的 $G_b$，中间一段仍为收缩。谱锥常数只用反射方向的几何，适用于这里的全部齐次自由态。将 $c_0$ 选小使 $h>1$ 已保证 $r$ 充分大。

从 $v$ 沿一坐标的绝对值增加方向，取长度 $c' r$ 的单侧区间，$c'$ 为固定小常数。区间整点值不超过 $G_b(v)$。截 Taylor 至 $n=\lceil C_1D_r\rceil$，实区间误差至多 $G_b(v)/16$，因为 $A_r/G_b(v)\lesssim_{L,T}\max(1,(R/r)^3)$。由 Markov 多项式导数不等式，取整点为区间两端，且 $c_0$ 相对于 $C_1$ 充分小，$h>1$ 保证 $n^2/r$ 足够小。故整个区间的多项式上确界至多为 $3 G_b(v)$，原函数在向外 $2h$ 步内的格点值至少为 $G_b(v)/2$。向内则从较小绝对坐标处出发，过零坐标时用反射。三个坐标依次比较得到 (4)。

## 有一个小跨块因子的三次合图

对这对 $A,B$，
$$
        \left\|\sum_{x\in A,y\in B}p_{xy}\right\|_3^3
                       \le C g^2 h^6 X_r^4.                        \tag{5}
$$
证明是[分离双窗的三次估计](../../../ising-to-o-n/work/non-gaussianity/contact/three.md#三次矩只用一个行和)保留两条真实跨块二点的版本。展开三次，给定各块各三枚标签。在两块各选一对最近标签，能将三个配对编号二分，使每个被选对分居两组。这个选择可随位置改变。[两次 Wick (4)](../../../ising-to-o-n/work/non-gaussianity/angular/split.md#合并两组定向)给两个六腿角色矩的配对上界。每个块内部在每份配对里至多一条边，被选对不能在两份中都出现。把每条同块边换成临界轴值 $G(|v|_\infty e_1)$。如有重边，将其中一条改成该块的最近对，上界只增。这样每块内部都是森林，跨块每条边保留上界 $C g$，由 (4) 和增边到全格。

对每个可能森林逐叶求和，每同块边至多给 $C X_r$，因临界轴值在半径 $O(r)$ 内按三维位移的行和受 $C X_r$ 控制，可将每层放到固定倍小壳。每根至多给 $h^3$。若同块边总数为 $k\le4$，合计至多 $C(g h^3)^{6-k}X_r^k$，又 $g h^3\lesssim X_r$，得 (5)。同址外腿仍保留标签。

对 (3) 在这两块相加，用 Hölder 指数 $3,3/2$，取极限并用 $|m_{xy}|\le1$ 和 (4)，得到
$$
 \begin{aligned}
 \sum_{x\in A,y\in B}\int|L_u|^p\,d\mu^b_{xy}
 &\lesssim g h^6+g^{-1/3} h^2 X_r^{4/3}\\
 &\lesssim_{L,T} h^3 X_r\,(1+D_r^2 R/r).
 \end{aligned}
$$
最后用 $X_r\lesssim_L X_R$ 和 $g\gtrsim_{L,T}A_R$。一层这样的块对数至多 $C_L(R/h)^3(r/h)^3$。乘 $(2r/R)^{4/3}$，再除以 $R^3 X_R$，本层费用至多 $C_{L,T} D_r^8(r/R)^{1/3}$。按二幂求和证明 (2)，$x=y$ 的项原为零。

## 反转被标记的一条迹

把 $F$ 按角色展开，只需考虑平衡字 $D$ 及各标签的光滑复窗 $f_i$。设 $\mathcal M_b$ 为全部开迹的联合测度，仍除以真空配分。对边相位 $s u$ 微分，有
$$
  \mathbb E_b\left[\sum_e u_e j_e^b\prod_i Z_{x_i}^{\sigma_i}\right]
        =-i\int\sum_{\gamma} L_u(\gamma)\,d\mathcal M_b .
$$
符号对应边指数 $b\cos(\theta_{e^+}-\theta_{e^-}+s u_e)$，余下闭圈的线积分均值为零。固定格距及有限相位支撑时，可用有限盒取极限，所需一致可积性也由有限条边上[有源重数的指数矩](../../../ising-to-o-n/work/large-charge/twotrail.md#单点次数与访问概率)给出。

对右端按被标记迹的正负标签 $i,j$ 分类。反转该迹，同时交换这两枚标签的位置，其他迹完全不动。由[步列权 (3)](../../../ising-to-o-n/work/large-charge/twotrail.md#一条和两条开迹的权)，$\mathcal M_b$ 不变，$L_u$ 反号。故在对磁位置求和时，可以将该对的窗乘积精确换为
$$
   \tfrac12\big(f_i(x/R)f_j(y/R)-f_i(y/R)f_j(x/R)\big)
                          =O_F(|x-y|/R).
$$
包括原始的磁窗同址项。对 $t,s$ 的两份正测度都作相同操作。

在所有磁点上乘 $(z_R R^{-3})^{|D|}$ 求和。由[开迹差的总变差](window.md#多端路径上的删减)及 (2) 所用的窗口优化，$\mathcal M_{b_R(t)}-\mathcal M_{b_R(s)}$ 在该总测度下的总变差至多 $C|t-s|^{1/(2-\epsilon)}$。另一方面，分别在两正测度下，指定标记迹的 $\big(|x-y|\,|L_u|/R\big)^p$ 积分至多为 $C H^p$。确实，先抽该迹，余下磁腿至多付未削弱字的 Wick 界，如[指定一条迹的计算](window.md#多端路径上的删减)，再用 (2) 和 $z_R^2 R^{-6}\asymp1/(R^3 X_R)$。对总变差用 Hölder，$1-1/p=1/4$，得 (1)。

单流中利用的反向抵消只作用于被标记开迹。二阶变化还会读到闭圈及同键接触，不能按这一证明直接把 (1) 提升为多流比较。
