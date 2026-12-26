# 独立窄带上的真空平方与一枚根

**研究推导，待复核。** 保持[三条光锥](cone.md)的三维零场自由 XY、$\beta_\chi$、W，$\kappa=\Delta-1/2>0$。在[按弧取块](../atlas/beam.md#反射平方中按弧切块)中，低频截断和撤去紧支时原来用了对数损失。这里直接估计整份块的有序分布，并保留一枚指定腿上的真空谱限制。后一项用于[带准确幂的复图](conormal.md)。

## 独立测试

在 $2+1$ 维取 $u=(1,-n_0),v=(1,n_0)$，$n_0$ 为单位方向。每枚靠锥腿有 $B_j\ge1$，取 $T_j(\theta)$ 先将 $u,v$ 和横向分别按 $1,B_j^{-1},B_j^{-1/2}$ 伸缩，再以空间转动将 $n_0$ 送到 $n(\theta)$。对其余腿直接取 $T_j=1,B_j=1$，没有角变量。各 $g_j$ 是 $z_j$ 坐标中固定小盒内的光滑紧支测试。记
$$
          A_j(\theta,g_j)=\int \phi_j(T_j(\theta)z) g_j(z)\,dz .
$$
要求不同腿的物理支撑在各自角弧上始终互为严格类空，且独立作固定大小的小实时间平移后仍如此。每个角取独立 $L^2$ 权 $f_j$，二范数至多一，写 $A_j[f_j]$ 表示积分后的算子。无角时省略积分。场算子的乘积可在[光滑能量域](../modular/local.md#两端留白)上理解。

按 $\exp(i z\cdot \eta)$ 合成，其中点积取 Lorentz 型。令
$$
 \begin{aligned}
   D_m(g)&=\max_{|\beta|\le m}\|\partial^\beta g\|_\infty,\\
   P_m(g)&=\sup_{\eta\in\overline V}(1+|\eta|)^m
                       \left|\int g(z)e^{i z\cdot\eta}dz\right|.
 \end{aligned}
$$
$\overline V$ 为闭未来锥。只有 $P_m$ 限制在锥内。

在三枚测试之间任意位置放入根场 $\phi(0)$，任取实磁分量，记相应真空矩为 $J$。置 $B_1\ge B_2\ge B_3$，按宽度重新编号，不改变实际词序。则有固定 $l,m$ 使
$$
 \boxed{\quad
           |J|\le C B_1^\Delta B_2^\kappa B_3^{\kappa/2}
                                   \prod_j D_l(g_j) .
       \quad}                                                      \tag{1}
$$
若所指定的 $j$ 在根的右侧，右边 $D_l(g_j)$ 可换成
$$
                       D_l(g_j)^{3/4} P_m(g_j)^{1/4}.                \tag{2}
$$
在根的左侧则将 $P_m(g_j)$ 换为 $P_m(\bar g_j)$。这里只要求一次指定一枚。根可先按近似恒等测试读出，下面用能量界直接取点。

## 单腿的压缩

暂略腿号，记 $\Pi_D=\mathbf1_{[0,D]}(H)$，$D\ge1$。令
$$
    K_B(b)=\sum_{U=1,2,4,\ldots}
                  U^\Delta(1+U/B)^{-4}(1+\sqrt U b)^{-4}.
$$
对 $\theta,\theta'$ 在小弧上，$b=|\theta-\theta'|$，有
$$
      \|\Pi_D A(\theta',g')^* A(\theta,g)\Pi_D\|
                \le C D^C K_B(b)\, D_l(g') D_l(g).                  \tag{3}
$$
若右端输入只取真空，$D_l(g)$ 可直接换成 $P_m(g)$。无角时 $K_B$ 换为常数。$K_B$ 的行列和至多 $C B^\kappa$，因为 $\Delta>1/2$。

在两枚场之间按能量 $E\asymp U$ 分带，首带含零。再将 $g$ 在 $z$ 的 Fourier 变量按 $|\eta|\asymp R$ 光滑二倍分带，首带 $R=1$。固定大数 $M$，取 $l$ 充分大。$R$ 带测试的 $L^1$ 范数至多 $C R^{-M}D_l(g)$，先在 Fourier 侧缩到单位带再用有限次导数即可。转移给定的输入能量至多 $D$，则输出 $k$ 满足
$$
       0\le u_\theta\cdot k\le C(R+D),\qquad
       E\le C B(R+D), \qquad u_\theta=(1,-n(\theta)).
$$
这是因为转移动量经 $T$ 的对偶变换后落在所取带。于是 $U\gg R+D$ 时，空间输出方向在 $-n(\theta)$ 的 $C\sqrt{(R+D)/U}$ 以内。将 $u_\theta\cdot k$ 乘 $\sqrt{U/(R+D)}$，将另一零坐标乘倒数，输入和输出的能量都至多 $C\sqrt{U(R+D)}$。由[点能带界](../modular/local.md#两端留白)，这个输入输出间的算子范数至多
$$
                 C R^{-M}D_l(g)\,(U(R+D))^{\Delta/2}.
$$
当 $U\lesssim R+D$ 时将最后一因子换为 $(R+D)^\Delta$ 即可。

在输入为真空时，直接由[一次谱](../atlas/mass.md#交叉谱的加权平方)得到同样的界，$D_l(g)$ 换为 $P_m(g)$。确实此时 Fourier 测试只取在未来锥内，$m$ 可取大于 $M$。$U\gg R$ 时输出质量至多 $C\sqrt{UR}$，角宽至多 $C\sqrt{R/U}$。由谱密度 $\mu^{2\Delta-2}d\mu\,d\mathbf k/E$，该片的谱质量至多
$$
                         C(UR)^\kappa U\sqrt{R/U}
                                    =C(UR)^\Delta .
$$
$U\lesssim R$ 用全带谱质量 $C R^{2\Delta}$。不靠锥的腿直接取 $U\le C(R+D)$ 即可。

将两侧频带记为 $R,R'$，配对要求两个输出相交，故
$$
          1+U/B\le C(R+R'+D),\qquad
          1+\sqrt U b\le C(R+R'+D) .
$$
乘上 $K_B$ 中两枚衰减因子的倒数也只多付 $R+R'+D$ 的固定幂。取 $M$ 充分大先求和 $R,R'$，再求和 $U$，得到 (3)。

## 整块的平移参数

取任意非空子表 $I$。先不积分角度，置
$$
    C_j=A_j(\theta'_j,g'_j)^* A_j(\theta_j,g_j),\qquad
    C_j(t)=e^{itH}C_j e^{-itH}.
$$
对各个排列考虑 $G_\pi(t)=\langle\Omega,\prod_\pi C_j(t_j)\Omega\rangle$。令
$$
               M_0=\prod_{j\in I} K_{B_j}(b_j) D_l(g'_j)D_l(g_j) ,
$$
仍约定无角时省略核。对某个固定 Schwartz 半范数 $Q$，
$$
                      |\langle G_\pi,h\rangle|\le C M_0 Q(h).       \tag{4}
$$
若 $j$ 在最右，$M_0$ 中对应的 $D_l(g_j)$ 还可改成 $P_m(g_j)$，改后的量记作 $M_1$。

为证，块与块之间按整数单位能带分开，真空端的带号为零。在带号 $a,b$ 之间的 $C_j(t_j)$ 有因子 $e^{i(a-b)t_j}$，去掉这个因子后每次求导只需左右两个范数至多一的压缩能量。由 (3)，每一固定阶的导数界由该块的因子乘 $(1+a+b)^C$ 给出，幂与求导次数无关。用到真空端的改进时，最右侧本身是零能量，不会增加问题。最大带号若为 $D$，必有一步差至少为 $D/|I|$。在这一步的时间变量分部积分足够多次，总和即绝对收敛，得到 (4)。这也给出用有限带截断证明等式后的去截断依据。

在原点一份固定小盒内各个排列相同，取支在此盒且在原点附近等于一的光滑截断 $\chi$。则对每个固定 $k$ 有
$$
             |\widehat{\chi G}(\omega)|
                   \le C_k M_0(1+|\omega|)^{-k}.
$$
事实上全局各份 $G_\pi$ 的 Fourier 支撑都要求总频率零且最右块的频率非负，锥交为零。离某一个锥有固定相对距离时，用该排列的 (4) 作用于 $\widehat\chi(\omega-\cdot)$ 乘锥的固定厚度截断，即得所述快降。另取使指定的 $j$ 最右的排列，则 (4) 也给
$$
             |\widehat{\chi G}(\omega)|
                    \le C M_1(1+|\omega|)^C .
$$
将两式取几何平均后积分，$k$ 可取充分大。故 $|G(0)|\le C\sqrt{M_0M_1}$，不用额外谱限制时则有 $C M_0$。

因为不同腿互相类空，原点的 $G$ 恰为两份内词的 Gram。对角变量积分，在每一份角弧上用 (3) 后的行列和，得
$$
         \left\|\prod_{j\in I} A_j[f_j]\Omega\right\|
                          \le C\prod_{j\in I} B_j^{\kappa/2} D_l(g_j).
                                                                    \tag{5}
$$
保留一枚真空谱限制时可作 (2) 的替换。具体先在两份相同的测试上应用 $|G(0)|\le C\sqrt{M_0M_1}$，将角权取绝对值，最后开平方。用这种次序，一枚测试只须在一个极端次序的真空上很小，所有其它块之间均使用一般能带界。

## 根的两侧可以都有词

令 $\delta=\sqrt{B_2/B_1}$，先将第一枚角限制到长度至多 $\delta$ 的一段，中心方向记为 $n_*$。取正能量
$$
     H_*=\tfrac12(\delta^{-1}u_*\cdot P+\delta v_*\cdot P),
        \qquad u_*=(1,-n_*),\quad v_*=(1,n_*),
        \qquad \Lambda=\sqrt{B_1 B_2}
$$
其中 $P$ 为时空平移的谱变量。若第一腿无角，$B_1=1$，直接用 $H$。对任意固定整数 $k$，在 (5) 左侧的词向量前加 $(1+H_*/\Lambda)^k$ 后估计仍成立，只需按 $k$ 增大 $l,m$ 和记号中的常数。

确实一次能量作用可分到任一测试的平移导数。除第一腿外，换回 $z$ 后导数的系数至多 $C\delta^{-1}B_2=C\Lambda$。在第一腿，$u_*$ 在 $u_\theta$、横向和 $v_\theta$ 上的三个分量分别为 $O(1),O(\delta),O(\delta^2)$，所以在 $z$ 中的导数系数至多
$$
            C\big(\delta^{-1}(1+\delta\sqrt{B_1}+\delta^2 B_1)
                                      +\delta B_1\big)\le C'\Lambda.
$$
每项的角系数除以 $\Lambda$ 后有界，可以收入各自的 $f_j$。测试的导数在 Fourier 端只多付固定次多项式，故保留 (2)。在根左侧取伴随词时同理。

$H_*$ 是经 Lorentz 变换后的能量，根位于原点且为标量。由[点能带界](../modular/local.md#两端留白)分二倍带，$k>\Delta$ 时
$$
       \|(1+H_*/\Lambda)^{-k}\phi(0)(1+H_*/\Lambda)^{-k}\|
                                               \le C\Lambda^\Delta .
$$
这也对 $L^1$ 范数有界的根的近似恒等测试一致，故配对得到的确是根固定在零的分布值。将根两侧分别用带权 (5)，在每段保留第一角的实际 $L^2$ 范数。合并至多 $C/\delta$ 段按 Cauchy 不等式只损失 $C\delta^{-1/2}$。总因子为
$$
      \Lambda^\Delta\delta^{-1/2}\prod_j B_j^{\kappa/2}
                             =B_1^\Delta B_2^\kappa B_3^{\kappa/2}.
$$
这证明 (1) 和 (2)。若直接给根付最高能量的 $\Delta$ 次幂，会丢失 $(B_1/B_2)^{\kappa/2}$，特别影响只命中一枚光锥时的读数。
