# 真角上有界而二阶趋零的复次数球内读数

**研究推导，待复核。** 用[可积的非零调和输入](../pairball/affine.md#结论)、[不变事件 (1)](orbit.md#结论)和[不变尺度读数 (1)](../fixed/clock.md#结论)。空间是单个非平凡三次底荷，图为 $L^2(\rho)$。下文的上确界也在这个角图中读取。记 $B$ 为开单位球，$\kappa=|B|$，$U_g$ 是保球群的正酉，$J_{z,s}$ 是严格内球的仿射子球算子。$u$ 为正单位底态，$u_z=e^{z\cdot P}u$，保留[保球积分 (1)](../fixed/weight.md#积分与保测变换)的归一。$D$ 是径向能量。

## 结论

给充分小的任一固定实数 $\omega\ne0$，令 $\delta=3+i\omega$。存在对复测试 $\phi\in C_c^\infty(B)$ 线性的角函数 $V_N[\phi]$，$N$ 取趋于无穷的正整数，具有以下性质。每只测试只从充分大的 $N$ 起使用。

* 记 $\mathcal U[\phi]=\kappa^{-1}\int_B \phi(y)u_y\,d^3y$。则
  $$
     |V_N[\phi]|\le2\mathcal U[|\phi|]+o(1)
                                \quad\text{于 }L^\infty(\rho).     \tag{1}
  $$
  $o(1)$ 为可取趋零的正常数。给定任一 $\phi\ge0$，若 $\kappa^{-1}\int\phi=1$，则对所有充分大的 $N$ 有
  $$
              \inf_{N\le t\le 2N}
               \Re\left(e^{-i\omega t}
                 \int p_{e^t} V_N[\phi]\,d\rho\right)\ge1/2 .       \tag{2}
  $$
  特别对这种测试，读数的上确界不趋零。
* 对全部固定有限阶词 $\mathcal L$，其字母可取 $D$ 和保球实李代数生成元，有同一个 $c>0$ 使
  $$
        \|\mathcal L V_N[\phi]\|_2\le C_{\phi,\mathcal L}e^{-cN},
             \qquad
        \|\mathcal L V_N[\phi]\|_\infty\le C_{\phi,\mathcal L}.
                                                                      \tag{3}
  $$
* 取任一固定 $g\in\mathsf G=SO_0(3,1)$，或严格内球变换 $g(y)=a+r y$，用 $R_g$ 表 $U_g$ 或 $J_{a,r}$。记其长度因子为 $\ell_g(y)$，置
  $$
              \phi^g(gy)=\ell_g(y)^{i\omega}\phi(y)
  $$
  并在像外取零。则
  $$
           \|R_g V_N[\phi]-V_N[\phi^g]\|_\infty
                                   \le C_{\phi,g}/N .               \tag{4}
  $$
  还可取固定阶的群参数导数，尤其对同心和保球变换可在恒等元微分。

这些是复次数 $\delta$ **在上确界误差下的近似变换式**。$\mathcal U[\phi]$ 满足 $\omega=0$ 的精确版本。由 (3)，不产生物理 Hilbert 空间上的新本征态。

## 构造和两种尺度

用[固定的保球不变整数读数](../fixed/clock.md#结论) $\tau$，令
$$
           \Phi=e^{i\omega\tau}
                      -\int e^{i\omega\tau}\,d\sigma ,
                     \qquad \sigma=(u\,d\rho)|_{\mathcal I}.
$$
于是 $|\Phi|\le2$，$\int u\Phi\,d\rho=0$，且每个保球变换都保持 $\Phi$。取光滑非负概率密度 $b$，紧支在 $(1/4,1/2)$，写
$$
     b_N(s)=N^{-1}b(-\log s/N),\qquad
     V_N[\phi]=\int b_N(s)\frac{ds}{s}
            \int\frac{d^3 z}{\kappa}\phi(z)s^{-\delta}J_{z,s}\Phi .
                                                                    \tag{5}
$$
$J_{z,s}$ 的作用由非负单调极限及线性性给出。此法和[平滑的球分割](../pairball/regular.md)都用到球心及对数半径的平均。这里另要求球心测试可以任意改动，以便求导和读取 (3)。

先用[子球概率 (3)](../fixed/weight.md#任意子球及推进)，在右端取绝对值。对每个 $s$，内层上盖为
$$
      2\,\mathcal U\left[
                  y\longmapsto\frac1{\kappa s^3}
                    \int_{|y-z|<s}|\phi(z)|\,d^3z\right].
$$
其中 $|\phi|$ 延为球外零。小球平均与 $|\phi|$ 的一致误差至多 $C_\phi s$。又 $\mathcal U[1]=1$，故有 (1)。各处有界角函数的积分可在弱星下进行，也可在二阶中作出，二阶估计见下节。

用[仿射传递 (2)](../pairball/affine.md#结论)，若 $\kappa^{-1}\int\phi=1$，则
$$
        \int p_{e^t}V_N[\phi]\,d\rho
           =\int b_N(s)s^{-i\omega}
                           \int p_{s e^t}\Phi\,d\rho\,\frac{ds}s .
$$
撤去 $\Phi$ 中的常数项只差 $o(1)$，因为对固定 $\omega\ne0$，$\int b_N(s)s^{-i\omega}ds/s$ 趋零。$N\le t\le2N$ 时 $t+\log s\ge0$。按 $\tau-(t+\log s)$ 在 $p_{s e^t}\,d\rho$ 下的一致紧性，取一份固定的 $\omega_0>0$ 后，
$$
  \inf_{a\ge1}\Re\int p_a
             \exp(i\omega(\tau-\log a))\,d\rho\ge3/4
                                         \quad (|\omega|\le\omega_0).
$$
代入得 (2)。

## 有隙的指数小量

对每个紧集 $K\Subset B$，存在 $s_0>0,\gamma>0$，使
$$
           \sup_{z\in K}\|s^{-3}J_{z,s}\Phi\|_2
                                      \le C_K s^\gamma
                       \qquad (0<s<s_0).                            \tag{6}
$$
确实 $J_{z,s}=J_{z,r_0}(s/r_0)^D$，取 $r_0$ 小到 $|z|+r_0<1$。外项为二阶收缩。内项可先走固定的 $2^{-D}$，由 $|\Phi|\le2$、$2^{-D}1\in L^2(\rho)$ 得二阶向量，同 $u$ 正交，因 $2^{-D}u=2^{-3}u$。其余同心步用三次底层以上的谱隙，取 $s_0<r_0/2$ 即得。$\gamma$ 可对所有紧集取同一值。故 (5) 的二阶范数至多 $Ce^{-\gamma N/4}$。

## 把所有微分移给试验

允许 $g$ 为一段固定有限次复合的保球运动和严格内球仿射嵌入。在 $\phi$ 支撑的一只固定紧内邻域里，取 $N$ 充分大，令
$$
               g(B_s(z))=B_{s'}(z').
$$
按保球作用和[子球分解](../fixed/weight.md#任意子球及推进)，
$$
             R_g J_{z,s}=J_{z',s'} U_k
                        \quad\text{某 } k\in\mathsf G .
$$
两边作用在 $\Phi$ 上可直接删去 $U_k$，先在非负输入上用单调延拓即可。用 $(z',\log s')$ 作积分变量。几何公式为
$$
 \begin{aligned}
           z'&=g(z)+O(s^2),\\
           \log s'&=\log s+\log\ell_g(z)+O(s^2),\\
           d^3 z'\,d\log s'
                 &=\ell_g(z)^3(1+O(s^2))\,d^3 z\,d\log s .
 \end{aligned}
$$
这些界对任意固定阶的群参数导数和 $(z,\log s)$ 导数成立。实际可将保球变换分解为转动与沿一轴的双曲平移，或直接用反演将不经过极点的球送到球。反演 $y\mapsto y/|y|^2$ 的球心及半径恰为 $z/(|z|^2-s^2),s/(|z|^2-s^2)$，故给出上述展开，逆式同样成立。参数在恒等元附近也可用一组固定的避极点反演、平移和相似变换，例如将特殊共形运动写作两次关于支撑外同一极点的反演中间加平移。

这样 $R_g V_N[\phi]$ 具有 (5) 的形式，而代替 $\phi(z')b_N(s')$ 的系数为
$$
       \phi^g(z')\, b_N(s')+\mathcal E_N(z',s').
$$
因为 $(s'/s)^\delta$ 和逆雅可比相乘留下 $\ell_g(z)^{i\omega}$。余项在某个固定紧内集及 $-\log s'\in[N/4-C,N/2+C]$ 内，且
$$
             |\mathcal E_N(z',s')|
               \le C(N^{-2}+{s'}^2 N^{-1}).
$$
这里 $N^{-2}$ 来自 $b_N$ 的对数导数，固定阶群参数导数也有相同上盖。对上确界误差仍用 (1) 的正球平均，在固定紧支上将误差系数按 $z'$ 的上确界取出，再积对数长度 $O(N)$，得 (4)。对二阶误差用 (6)。换元后在两个范数中都可按测试系数直接求导，因同一论证控制再高一阶的微分余项。

特别对一参数群的几何速度 $X$ 及相应算子生成元 $\mathcal L_X$，取
$$
         \mathcal D_X\phi=-X\cdot\nabla\phi+
                        \tfrac{i\omega}3(\operatorname{div}X)\phi .
$$
则 $\mathcal L_X V_N[\phi]-V_N[\mathcal D_X\phi]$ 的上确界至多 $C/N$。对 $X(y)=y$ 只须由收缩侧求导，得到的生成元是 $D$。对有限次序乘积先作多个独立参数的复合，再逐参求导。对同心收缩的右导数按强连续半群的定义确认算子域，其余用酉群即可。于是同一误差式对任意固定阶词成立，二阶上盖仍由 (6) 给出，得 (3)。

例如以 $\mathcal L=D^j$ 代入，说明在这份物理荷上，对任何固定正数 $s$，$e^{-sD}$ 都不能从二阶有界地送到上确界。确实取任意非负积分为 $\kappa$ 的紧支 $\phi$，有
$$
     e^{-sD} V_N[\phi]
        = e^{-i\omega s}V_N[\phi(e^s\,\cdot)]+O_{L^\infty}(N^{-1}).
$$
右侧主项的上确界下极限至少为 $e^{-3s}/2$，由 (2) 得到，左侧的输入二阶范数趋零。同理，固定有限阶的 $D$ 图范数都不能控制上确界。以上只是非零调和输入的必要条件，没有在本荷证明这样的正时间上界。
