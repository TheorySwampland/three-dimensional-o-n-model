# 一个自由流频率和一张平面的中性磁密度控制固定端曲率

**原格比较，研究推导待复核。** 取三维最近邻零场 XY 在 $\beta_\chi$ 的全格自由态。本页不预设标准柱曲率有界。记 $K$ 为无源 Fourier 净流 $I$ 的协方差，沿用[自由流频率](../bound/selection.md)
$$
        Y_R= R\left(\widehat K_{00}(0,1/R,0)+2-2\cos(1/R)\right).
$$
记 $\mathcal T_R$ 为截面 $[-4R,4R]^2$、两固定端相距 $2R+2$ 的[标准自由侧壁柱曲率](../../../ising-to-o-n/work/lee/spectrum.md)。以下用 $z$ 表第三坐标，以 $\zeta_x=e^{\mathrm i\theta_x}$ 表示自旋。

## 一张平面上的输入

只取充分大的整数 $R$，令
$$
       s=\lfloor R/10^5\rfloor,\qquad m=\lfloor R/10^3\rfloor,\qquad
       C=Q_s(0),\qquad M=\{z=m\}.
$$
将 $C$ 内自旋锁到共同的**自由角**，只观察 $M$ 上自旋。令 $P^M,P_{\rm w}^M$ 为原态和接线态在这张平面上的边缘，写
$$
                 N_R=\left\|\frac{dP_{\rm w}^M}{dP^M}\right\|_{L^4(P^M)} .
$$
也可只锁 $C$ 的最外一层，因给出该层后内配分函数对共同角无依赖。密度在固定格距总存在，见下文。这里不作外角对齐的条件化。密度是旋转中性的。

有绝对几何常数和模型常数，使
$$
              \boxed{\qquad \mathcal T_R\le C_0(1+Y_R N_R^8).\qquad}       \tag{1}
$$
这只在一个半径上用两项输入。若 $Y_R$ 在一列上有界，平面密度的四阶界就足以在同一列控制 $\mathcal T_R$。特别，若在同一列 $\mathcal T_R\to\infty$，必须有 $N_R\gtrsim(\mathcal T_R/Y_R)^{1/8}$。反方向，若全尺度 $\mathcal T_R$ 一致有界，则该平面密度甚至在 $L^\infty$ 一致有界，由[自由角接线 (3)](../../../ising-to-o-n/work/xy-cft/stress/hole.md#自由角的接线)及固定比例盒比较即可。先观察有限平面片，再用有界鞅。且全尺度 $Y_R$ 也有界，由[周期正弦模](../insertion/period.md)与[周期到自由态](../insertion/single.md)。因此在全部尺度上，这两项输入合在一起是等价判据。尚未由 $Y_R$ 单独得到 (1) 左边有界。

## 外权及其平面投影

对小盒 $A=Q_s(a)$ 用非负权
$$
    W_A=\frac{\exp(t\sum_{x\in A\setminus\{a\}}\cos(\theta_x-\theta_a))}
               {\mathbb E\exp(t\sum_{x\in A\setminus\{a\}}\cos(\theta_x-\theta_a))},
                \qquad t>0 .
$$
其 Laurent 系数非负。把上文的 $N_R$ 暂换成 $N_R(t)=\|\mathbb E[W_C\mid s_M]\|_4$。给定 $C$ 的一圈外邻后，将星形边各除以 $\mathrm I_0(t)$，得到根角均匀、其它角相对根独立且集中到零的参考律。原盒内外的其余边权在固定盒上连续正且一致有界。故条件积分关于全部外邻一致收敛到接线积分，分母同理且极限严格正。于是再给定 $M$ 后密度在固定 $R$ 的 $L^\infty$ 中收敛，特别 $N_R(t)\to N_R$。

若二或四只这样的盒在 $z$ 坐标上依序排列，中心间隙至少 $4m$，则
$$
                  \mathbb E\prod_{j=1}^l W_{A_j}
                          \le N_R(t)^l,\qquad l=2,4 .                    \tag{2}
$$
记 $U_j^\pm$ 为把 $W_{A_j}$ 投影到距其中心 $m$ 的上方或下方平面。由[无限格整面分隔](../../../ising-to-o-n/work/continuity/glue.md)，给定整张坐标面后两侧条件独立，与另一侧读数配对可作此替换。$U_j^\pm$ 的四阶范数都为 $N_R(t)$。两盒用两个内向投影和 Cauchy 即得。四盒时先把最外两盒换为 $U_1^+,U_4^-$，再按中间因子 $W_{A_2}W_{A_3}$ 加权用 Cauchy。以第一项为例，
$$
 \begin{aligned}
 \mathbb E (U_1^+)^2 W_{A_2} W_{A_3}
    &=\mathbb E (U_1^+)^2 W_{A_2} U_3^-\\
    &\le \big(\mathbb E (U_1^+)^3 W_{A_2}\big)^{2/3}
          \big(\mathbb E (U_3^-)^3 W_{A_2}\big)^{1/3}
     \le N_R(t)^4 .
 \end{aligned}
$$
最后两项把 $W_{A_2}$ 分别换为 $U_2^-,U_2^+$。另一端同理。这里不要求一次投影同时估计两只盒。

## 两次反射下的实相位增量

把 $A$ 的中心移到零，$B$ 的中心取 $(0,0,2R+2)$。令 $|F|\le W_A$，$|G|\le W_B$，分别只读对应盒。按正向格边定向，实背景 $a$ 有有限支撑，记
$$
    U_a=\exp\sum_e\beta_\chi
                  [\cos(\nabla_e\theta+a_e)-\cos\nabla_e\theta],
                  \qquad \Lambda(a)=\mathbb E[F G U_a] .
$$
令 $b$ 为一份额外的实边表，支在一只半径 $R/1000$ 的小盒内，盒中心 $x$ 满足 $R/32\le|x|_\infty\le R/16$。则
$$
       |\Lambda(a+b)-\Lambda(a)|
                     \le C N_R(t)^2\,\big(\mathbb E(I,b)^2\big)^{1/4}.       \tag{3}
$$
背景可与全部观测和 $b$ 重叠，上界与之无关。

选横轴 $i$ 和符号 $\sigma$ 使 $|x_z-\sigma x_i|\ge R/32$。用两张正交的面对角镜面
$$
   H:\ z+\sigma x_i=R+1,\qquad
   L:\ z-\sigma x_i=\operatorname{sgn}(x_z-\sigma x_i)\lfloor R/64\rfloor .
$$
等式右侧用的是已选小盒中心的坐标，左侧为动点坐标。$H$ 将 $B$ 与 $A,b$ 分开。$L$ 将 $A,HA$ 与 $b,Hb$ 分开，因为 $H$ 保持第二个投影。所有相关支撑与镜面间有固定比例空隙。反射边表时随有向边搬运。

沿 $H$ 用反射 Cauchy。背景相位在两半分别放置，面内边按指数等分，反射拼回时恢复普通格边强度。含 $G$ 的反射平方至多 $\mathbb E W_B W_{HB}$。确实，先逐点取模，保留非负的实相位权比；再将实相位去掉，因两个 $W$ 的 Laurent 系数非负，角 Fourier 展开逐项取模即可。另一侧保留相位增量及镜像的增量。再沿 $L$ 作同样的反射，把 $F$ 和首镜像放在一侧。含它们的平方至多 $\mathbb E\prod_{D\in\mathcal R}W_{DA}$，其中 $\mathcal R=\{1,H,L,HL\}$。两盒 $B,HB$ 的中心高度差为 $R+1$；四盒 $DA$ 的中心高度为 $0,R+1,\pm\lfloor R/64\rfloor,R+1\pm\lfloor R/64\rfloor$，符号相同，故两处均可用 (2)。

余下的平方含某个反射后的实背景 $a'$ 及四次相位增量。展开这四个差，读数为
$$
           \mathbb E_I e^{\mathrm i (I,a')}
                       \prod_{D\in\mathcal R}(e^{\mathrm i(I,Db)}-1).
$$
这里用的是 $U_{a+b}-U_a$ 逐项展开，不将它写成 $U_a(U_b-1)$。各镜像增量支撑互离，取模及 Hölder 给上界 $\mathbb E|e^{\mathrm i(I,b)}-1|^4\le4\mathbb E(I,b)^2$。两次开根得 (3)。不含 $W$ 的版本只须 $|F|,|G|\le1$，右侧的 $N_R(t)$ 直接换成一。

## 自由大荷与全钉曲率

取实光滑 $\xi$ 在 $Q_{1/32}$ 为一，在 $Q_{1/16}$ 以外为零。把 $\nabla[\xi(\cdot/R)]$ 写成固定有限份线积分窗之和，按支撑分拆连续梯度，每份支在上节所用小盒内。每份边表 $b_l$ 均有
$$
                        \mathbb E(I,b_l)^2\le C Y_R ,
$$
由[自由乘子界 (6)](../bound/heating.md#二次型比较给逐温度的紧性)保留 $Y_R$ 因子，再用 Parseval 即可。线积分与中点的差所付 $O(R^{-3})$ 可由 $Y_R\gtrsim1/R$ 吸收。若 $F$ 的整体荷为 $k\ge1$，取 $u=\pi/k$。将全部内角作 $\theta_x\mapsto\theta_x+u\xi(x/R)$ 后有 $\Lambda(u\nabla\xi)=-\Lambda(0)$，此处 $\nabla\xi$ 略去尺度。逐片加入 $u b_l$ 用 (3)，得到
$$
       |\mathbb E F G|\le C N_R(t)^2 Y_R^{1/4} k^{-1/2}.                   \tag{4}
$$

给定任意两只小盒，中心高度差为 $2R+2$，横向偏移任意。取 $F=W_A\zeta_a^k$、$G=W_B\bar\zeta_b^k$，$a,b$ 为根点。先在两盒正中高度作一次坐标反射 Cauchy。两份反射平方都是轴向对齐的 (4)，故原上界不变。送 $t\to\infty$，再除以 $\mathbb E W_A W_B\ge1$（Ginibre）。所得为两盒分别接成自由角 $\phi_A,\phi_B$ 后的
$$
       |\mathbb E e^{\mathrm i k(\phi_A-\phi_B)}|
                     \le C N_R^2 Y_R^{1/4} k^{-1/2}.                       \tag{5}
$$
令 $T(A,B)$ 为两盒改成全钉端的相对转角曲率，$\tau=\mathbb E\cos(\phi_A-\phi_B)$。由[角度与双幽灵比较 (4)](../../../ising-to-o-n/work/lee/phase/angle.md#反向控制与等价判据)，$1-\tau\le2/(2+T(A,B))$。故 (5) 左侧至少为 $1-2k^2/(2+T(A,B))$。曲率大时取 $k=\lfloor\sqrt{T(A,B)}/3\rfloor$，得到 $T(A,B)\le C(1+Y_R N_R^8)$。

最后将标准柱的两张端面分别分成固定个数、每片可放入半径 $s$ 小盒的片。按[两端分片次加 (2)](../../../ising-to-o-n/work/lee/series.md#串联与分片)，标准柱曲率至多为全部片对曲率之和。对每对片补到全格、再扩大到相应两只小盒，按[相位 Rayleigh 比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md)只会增大。两中心高度差均为 $2R+2$，即得 (1)。
