# 双盖的有源投影与周期一荷质量的指数误差

**研究定理，推导待复核。** 首节用于任意有限零场铁磁 XY 图。将接缝上另一份无源副本的角特征函数保留到有源双盖中，得到精确比较。用于三维最近邻自由 XY 时，在[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)一致有界的条件下，给出周期横截面一荷质量的双侧指数精度。不需要磁尺度、热预测、粒子原子或标度极限。

## 任意符号的双盖

取有限图 $D$，普通无向边耦合 $J_e\ge0$，允许平行边。选一批边 $S$。令 $Z$ 为无场配分，$Z_\pi$ 是在 $S$ 上加实角 $\pi$ 后的配分。双盖 $\widetilde D$ 有两份顶点，$S$ 上每条边的两份提升交换两张，其余边在原张，所有提升仍用正的 $J_e$，配分记为 $\widetilde Z$。以 $G(x,y)=\langle e^{\mathrm i(\theta_x-\theta_y)}\rangle$ 记点积，双盖同理。采用归一化 Haar 积分。有
$$
 \boxed{\quad
    \frac{\widetilde Z}{Z^2}
       \big[\widetilde G(x_0,y_0)+\widetilde G(x_0,y_1)\big]
              \ \ge\ \frac{Z_\pi}{Z}\,G(x,y).
       \quad}                                                       \tag{1}
$$
特别是括号内的投影二点至少为 $G(x,y)Z_\pi/Z$，因为[无源双盖](../../../ising-to-o-n/work/continuity/winding.md#双盖恒等式)给 $\widetilde Z\le Z^2$。没有从中删去右边的角代价。

取两份独立物理图，第一份加 $x-y$ 的单位荷，第二份真空。若 $G(x,y)=0$ 则 (1) 自动成立。其余情形先定向普通边，写 $\nabla_e$ 为首端角减末端角。两份物理角取 $u+v,u-v$，Haar 积分不变。合并指数为
$$
        2\sum_e J_e\cos\nabla_e u\,\cos\nabla_e v,
$$
两套角各有一对相同的外腿 $e^{\mathrm i(u_x-u_y)}$ 或 $e^{\mathrm i(v_x-v_y)}$。按边重数 $n_e$ 展开，记
$$
     A_n=\int e^{\mathrm i(u_x-u_y)}
                          \prod_e\cos^{n_e}\nabla_e u\,du,\qquad
     c_n=\prod_e(2J_e)^{n_e}/n_e! .
$$
$A_n\ge0$，总质量 $\sum_n c_n A_n^2=Z^2 G(x,y)$。按此归一抽 $n$。给定 $n$，两套角的 Fourier 方向分别独立均匀地满足外荷约束，即[双定向的原始变量](../../../ising-to-o-n/work/lee/phase/prefix.md#模型和首次命中)。令 $W_u,W_v$ 是各自对 $S$ 全部边副本的方向符号和，相对给定定向计 $\pm1$。

关键是即使有源也有
$$
                \frac{Z_\pi}{Z}
                 =\mathbb E_n
                        \left|\mathbb E[e^{\mathrm i\pi W_v/2}
                                                     \mid n]\right|^2 .
                                                                        \tag{2}
$$
确实只将**第二份物理图**在 $S$ 上的角差增加 $\pi$。合并后两份余弦里的角差分别增加 $\pi/2,-\pi/2$，外腿不变。双定向条件独立且同律，故展开给右边。原变量中则为第一份带源配分乘第二份扭转配分，再除以 $Z^2 G(x,y)$。无需把开路的绕数作任何集中估计。

在 $v$ 的每个顶点把外腿也计入，对满足平衡的入出半边独立作均匀匹配。忘掉方向后有唯一的开路和若干闭圈。给定未定向配对，开路方向由标签决定，闭圈可各自公平反向。理由是所有允许定向都有相同的局部匹配分母 $\prod_z k_z!$，$2k_z$ 是含外腿的度数。设 $F$ 为每条闭圈经过 $S$ 的次数均为偶数。若有奇圈，反转该圈使 $e^{\mathrm i\pi W_v/2}$ 改号，平均为零。因此
$$
       \left|\mathbb E[e^{\mathrm i\pi W_v/2}\mid n]\right|^2
                              \le \Pr(F\mid n)^2\le \Pr(F\mid n).
                                                                        \tag{3}
$$

在双盖上作同一角换元。$S$ 上的项变为
$2J_e\cos\nabla_e u\cos(v_{e^-}+v_{e^+})$，只在 $v$ 的收缩里多一次反射。对两种终点张别求和，$u$ 的外腿仍是 $e^{\mathrm i(u_x-u_y)}$，$v$ 的外腿变为
$$
                    e^{\mathrm i v_x}
                     \big(e^{-\mathrm i v_y}+e^{\mathrm i v_y}\big).
$$
给定 $n$ 和未定向配对，沿普通边两半边的 Fourier 符号相反，沿 $S$ 边相同，过顶点配对时两符号仍相反。若闭圈有奇数次反射则无法定向，否则仍有两种。开路从 $x$ 确定起始符号后，$y$ 的两种外腿**恰好一种**允许闭合，开路穿过接缝任意多次都无代价。反射前后各配对分母相同，故
$$
          \widetilde Z\,[\widetilde G(x_0,y_0)+\widetilde G(x_0,y_1)]
                        =Z^2 G(x,y)\,\mathbb E_n\Pr(F\mid n).        \tag{4}
$$
与 (2)–(3) 合并给 (1)。$x=y$ 时亦可始终保留两枚外腿标签，或直接用 $\widetilde G(x_0,x_0)=1$ 及无源 (2)–(3) 即可。

## 横向周期加倍

现在取三维最近邻 XY，横向为二维方格环面 $B$，一个横向周期加倍后记为 $\widetilde B$。一切耦合为 $b>0$。在 $B$ 上沿待加倍方向的接缝改实角 $\pi$，每个时间层都作同一改动。记
$$
           \lambda=\lambda_0(B),\qquad
           \lambda_\pi=\lambda_0^\pi(B),\qquad
           \widetilde\lambda=\lambda_0(\widetilde B)
$$
为沿时间正转移的最大本征值。横向实角只改动层内正的乘子，正转移和严格正积分核仍成立。令 $E(B)$ 为 $B$ 上零扭转相对于真空的一荷最低能量，$\widetilde B$ 同理。则
$$
 \boxed{\qquad
     E(\widetilde B)-E(B)
          \le 2\log\frac{\widetilde\lambda}{\lambda\lambda_\pi}
          \le 2\log\frac{\lambda}{\lambda_\pi}.
        \qquad}                                                     \tag{5}
$$
确实取时间周期 $2T$，$x,y$ 在同一空间点，时间差 $T$。此时 (1) 右边用的是 $Z_\pi$ 乘上原图带源的**未归一**二点，左边是两份未归一二点之和。在时间方向上，$Z_\pi^{1/(2T)}\to\lambda_\pi$。原图带源配分等于
$$
                    \operatorname{Tr}(K^T Z_x K^T Z_x^*),
$$
其中 $Z_x$ 在层上乘单点单位荷角色，$K$ 为正转移。其 $T$ 次根趋于 $\lambda^2 e^{-E(B)}$。它连接相邻电荷扇区，两个本征值之积至多为 $\lambda\lambda_1$，由[扇区凸性](../../../ising-to-o-n/work/lee/spectrum.md#傅里叶系数与凸性)及共轭对称。留固定步数取迹即可控制其余和。真空与一荷首态之间的单点矩阵元严格非零，由[层 Fourier 基的严格正性](../../../ising-to-o-n/work/lee/potential.md#零压区与一个温度判据)。左边两项的 $T$ 次根上极限至多 $\widetilde\lambda^2 e^{-E(\widetilde B)}$，跨张的横移用迹 Cauchy 即可。送 $T\to\infty$ 得 (5) 第一式，第二式用 $\widetilde \lambda\le\lambda^2$。此处先固定格距和整个横截面，单点重叠不必有一致下界。

## 真空角代价

假设 $\beta_\chi$ 的标准柱曲率一致有界，$\beta_\chi/2\le b<\beta_\chi$，$m=m_{\rm ax}(b)$。横向两边在 $[L,2L]$，$L$ 充分大，$Lm\ge1$。则
$$
                       0\le\log\frac{\lambda}{\lambda_\pi}
                              \le C L^{-1} e^{-cLm}.                 \tag{6}
$$
下界由任意实角的无源 Fourier 比不超过一。以 $Z(s),Z_\pi(s)$ 表时间周期 $s$ 的两份配分。对可比长宽的立方或矩形环面，[锁定一层及分片](../../../ising-to-o-n/work/continuity/winding.md#全部指数矩与固定端曲率)和[较远标准柱 (2)](../thermal/strip.md#较远标准柱)给各方向绕数方差至多 $C e^{-cLm}$。具体将对应方向一层接线，再将其分成固定个半径 $\lfloor L/64\rfloor$ 的小片；横向周期在比较的小盒内不绕回。故
$$
                    Z_\pi(2L)/Z(2L)\ge1-C e^{-cLm}.
$$
这里直接用整数绕数 $W$ 的 $1-\mathbb E(-1)^W\le2\mathbb E W^2$。同时[双盖热迹](../../../ising-to-o-n/work/continuity/winding.md#双盖恒等式)给
$$
                    0\le\log[Z(L)/\lambda^L]\le C e^{-cLm}.
$$
后一式也可将三个周期逐一加倍到无穷。每次由绕数方差控制对数配分差，用[真实双盖指数尾](../thermal/screen.md#用小环面上盖大环面)的求和；沿时间单轴送周期趋于无穷所得每点压强不低于三轴都送无穷的值。若用第一式取对数，需要 $Lm$ 充分大；其余 $1\le Lm\le C_0$ 直接用[实角代价的方差上界 (3)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)。

最后实扭转的时间核本身正，故
$$
   \lambda_\pi^L\ge\frac{Z_\pi(2L)}{Z_\pi(L)}
            \ge\frac{Z_\pi(2L)}{Z(L)}
            \ge \lambda^L \exp(-C e^{-cLm}).
$$
这证明 (6)。不能只从一个有限时间的下界把迹当成首本征值；这里用相邻两条时间长度消去余迹的影响。

## 一荷能量的双侧精度

令 $E_{\rm per}(L)$ 为横向边长 $L$ 的方环面一荷能量。按两轴依次加倍，用 (5)–(6) 并沿二幂求和，
$$
             E_{\rm per}(2^j L)
                  \le E_{\rm per}(L)+C L^{-1} e^{-cLm}.
$$
固定 $b$ 时 $E_{\rm per}(2^j L)\to m$，可用[固定横向周期的一荷估计 (3)](../thermal/winding.md#绕数等于一的概率)。该估计以固定整数质量单位 $R$ 传到 $R n$，此处可取 $R=1$，正下界常数允许依赖固定的 $b$，只用于识别极限。若欲避免小 $R$ 的起步，也可将 $R$ 固定为充分大的二幂，再取 $j$ 大于其对数。至此已得所需下侧指数精度，送 $j$ 后误差项中的常数始终是 (6) 的一致常数。

结合[周期能量上界 (1)](../thermal/lateral.md#横向周期的一荷上界与小电荷密度)，对任意 $0<a\le Rm\le A$，有
$$
           \boxed{\quad
           |R E_{\rm per}(nR)-Rm|\le C_{a,A}e^{-c_{a,A} n}
                  \qquad(n\ \text{充分大}).
                   \quad}                                          \tag{7}
$$
这里每个周期上时间先送无穷。没有要求有源绕数本身的方差在无限长时间上一致有界，也没有从无源双盖的压强序直接推出归一化有源量的序。
