# 真二荷可由磁场的局部读数恢复

**定理，研究推导待复核。** 取三维最近邻临界自由 XY 在[二荷共同列](../companion.md#两套单位的复返)上的联合复返场 $\Phi,U$，用[中介比较](mediator.md)的 $\mathcal S,G_*,K_*,a(s),b(s),d(s)$。不要求场的伸缩协变或唯一性。以下从局部普通磁窗的二次多项式恢复 $U$。

## 一组只含普通磁矩的单位

取两个非负光滑概率密度 $\varphi,\psi$，分别支在 $e_1$ 附近两座互不相交的小闭盒，盒内的第一坐标大于 $1/2$，第三坐标为正。置
$$
 \begin{aligned}
    \varphi_{s,x}(z)&=s^{-3}\varphi((z-x)/s),\\
    B_s(x)&=\Phi(\varphi_{s,x})\,\Phi(\psi_{s,x}),\\
    B_s^-(x)&=\Phi(\check\varphi_{s,x})\,\Phi(\check\psi_{s,x}),
                     \qquad\check\varphi(u)=\varphi(-u),\\
    R(s,t)&=E B_s(0)\overline{B_t^-(e_1)} .
 \end{aligned}
$$
取 $s,t$ 在充分小的 $\mathcal S$ 内。定义正数
$$
   n_s^2=\lim_{t\to0} R(s,t)
                 \left(\lim_{u\to0}\frac{R(s,u)}{R(t,u)}\right),
                      \qquad t,u\in\mathcal S .                     \tag{1}
$$
先送 $u$。对任意 $f\in C^\infty_c(\mathbb R^3)$，有
$$
   \boxed{\qquad
      n_s^{-1}\!\int f(x)B_s(x)\,dx
                         \ \rightharpoonup\ U(f)
            \quad\text{在 }L^2(\Omega),\quad s\in\mathcal S,\ s\to0.
          \qquad}                                                   \tag{2}
$$
故可取确定的有限凸平均使 (2) 强收敛。对任一开集 $D\supset\operatorname{supp} f$，$U(f)$ 都是 $D$ 内磁场二次多项式的 $L^2$ 极限。特别
$$
     \sigma(U|_D)\subseteq \sigma(\Phi|_D)
                               \qquad\text{完备化后}.
$$
这只要求沿上述返回取得近点，未断言每份单独的 $B_s/n_s$ 都已强收敛。

## 去掉中介的权

记 $n_s'=E[B_s(0)\overline{U(e_1)}]$，在互离三点核内读取。由[远端一枚真二荷的下界 (3)](../exact.md#先打开远端)及[两个小盒的比较](mediator.md#局部磁点对)，$n_s'\asymp 1/d(s)$。对每个[中介式 (1)](mediator.md#局部磁点对)允许的外端 $Q$，用 $E[B_s(0)\overline Q]$ 表相应互离核的积分，有
$$
           E[B_s(0)\overline Q]/n_s'\longrightarrow F(P,Q),
                  \qquad P=2\cdot0 .                                \tag{3}
$$
确实 $h_s(u,v)$ 沿返回在两盒上一致收敛到严格正的光滑函数 $h$，由联合复返及[分离解析图 (7)](../../embedding/association/harmonic-array.md)。以 $\varphi(u)\psi(v)/h(u,v)$ 乘正常数作 $\pi$ 密度。因 $d(s)F(sE,Q)$ 一致有界，(1) 中的 $h_s/h$ 可换成一，误差趋零。除以 $d(s)n_s'\gtrsim1$ 即得 (3)。对于反向 $B_s^-$ 采用原点反演后相同的 (3)。

取 $s$ 固定，将 (3) 反向用在 $B_t^-(e_1)$，外端是 $B_s(0)$ 的两枚腿。两枚位置都在 $e_1$ 的负第一坐标侧，第三坐标同号。固定 $s$ 先过积分由互离上界即可。于是
$$
                    \lim_{t\to0} R(s,t)/n_t'= n_s'.
$$
先后用两次得到 (1)，且 $n_s=n_s'$。这里 $R(s,t)$ 严格正，由[分离磁矩的配齐下界 (6)](../../embedding/association/harmonic-array.md#任意分离构形)。

## 二次窗一致的近点控制

写 $M_s=B_s/n_s,\ M_s^-=B_s^-/n_s$。另以 $M_0=U$ 代表单个真二荷。任意固定紧集上对 $s,t\in\mathcal S\cup\{0\}$，$x\ne y$，若 $r=|x-y|\ge C_0\max(s,t)$，$C_0$ 足够大固定，则
$$
      0\le E[M_s(x)\overline{M_t(y)}]
             \lesssim (|x-y|+s+t)^{-3+\epsilon},                   \tag{4}
$$
其中 $s,t>0$ 的任意一侧均可反向，$\epsilon$ 用[共同历史 (1)](../companion.md#一列半径和两套单位)的值。

事实上，在原格用[外距不合格的上界 (1)](clasp.md#外距不必合格)。每枚普通点对的宽度按固定倍 $sR$ 或 $tR$ 取，真二荷取宽度一。普通点对的归一化因子是 $1/(g_R n_s)\asymp d_{sR}/b_R$，真二荷为 $1/b_R$，在此表示格点近似中的一致比较，对每个固定 $s$ 取 $R$ 足够大。两种情况下各团的 $d_{sR}$ 费用都消去。外距因子是
$$
               B_{rR}^2/b_R^2\lesssim r^{-3+\epsilon}
$$
由二荷历史与平滑指数 $\rho>3/2$ 得到。$r$ 大于一时只改紧集常数。于是 (4) 成立。

对 $s=t>0$，(4) 可去掉距离的限制。确实 $E|B_s(x)|^2\lesssim a(s)^2$，由普通 Wick 与返回尺度盒和上界，故 $E|M_s(x)|^2\lesssim b(s)^2\lesssim s^{-3+\epsilon}$。两侧都为 $U$ 时用二荷历史及[共同列无碰撞项](../companion.md#去掉碰撞带)。因此对任一小格块 $D_l$，
$$
        \sup_s\|M_s(\mathbf1_{D_l})\|_2^2
                    \lesssim l^{3+\epsilon},
           \qquad M_s(f)=\int f(x) M_s(x)\,dx .
$$
$U$ 的指示量按二阶平均延拓。任意两尺度的混合二点为正测度，故在固定紧集内用 $O(l^{-3})$ 个小格块及其三倍格块，逐座 Cauchy 得
$$
   \iint_{|x-y|\le l} E[M_s(x)\overline{M_t(y)}]\,dx\,dy
                       \lesssim l^\epsilon                          \tag{5}
$$
一致于 $s,t$，并包括所有反向。特别 $M_s(f)$ 在 $L^2$ 中有界。

另有
$$
                \| M_s^-(f)-M_s(f)\|_2\to0 .                        \tag{6}
$$
事实上对每对偏移 $u,v$ 有
$$
   \Phi(x-su)\Phi(x-sv)
     =\Phi(x'+sv)\Phi(x'+su),\qquad x'=x-s(u+v).
$$
这是平滑后的分布配对，换元只把 $f$ 换成 $f(x'+s(u+v))$，与原窗一致差为 $O_f(s)$。平方后用磁四点逐项非负及固定紧盒上 (4)–(5) 的质量界即可。

## 两次弱极限

先取固定紧支光滑窗 $f,g$。有
$$
 \begin{aligned}
    \lim_{s\to0} E M_s(f)\overline{U(g)}
              &= E U(f)\overline{U(g)},\\
    \lim_{t\to0}\limsup_{s\to0}
      \big|E(M_s(f)-U(f))\overline{M_t(g)}\big|&=0 .               \tag{7}
 \end{aligned}
$$
说明方向限制。先只对支撑沿第一坐标和第三坐标均有严格正间隙的两窗证明。必要时由 (6) 把 $M_s$ 换为反向，故对其余腿可用 (3)。第一行直接对 $x,y$ 积分；第二行先取 $t$ 小到不破坏两个方向的间隙，并把 $M_t(g)$ 分成两枚普通腿的积分。保持 $t$ 固定，此时远团紧，和 $x$ 的间距有统一下界，(3) 之前的逐点界允许支配收敛。

一般支撑先作有限个光滑非负单位分解，直径小于 $\delta$。在两组小窗之间任一指定坐标距离不超过 $2\delta$ 的项，都受 $|(x-y)_i|\le4\delta$ 的条带积分控制。先由 (5) 去掉 $|x-y|<l$，其余在 $s,t$ 充分小后有 (4) 支配，故先送 $\delta\downarrow0$ 再送 $l\downarrow0$ 可去掉全部条带。这证明 (7)。

取 $M_s(f)$ 的任一弱聚点 $W$。在 (7) 第一行取 $g=f$ 得 $W-U(f)$ 与 $U(f)$ 正交。第二行先沿给出此聚点的列送 $s$，再沿同一列送 $t$，得 $W-U(f)$ 与 $W$ 正交。因此 $W=U(f)$，即得 (2)。取越来越小的 $s$，尾部凸包的强闭包包含这个弱极限，而且每份 $M_s(f)$ 可在 $L^2$ 里由有限和逼近，这只用固定宽度磁窗关于平移的矩连续性。所有小窗最终支在给定的 $D$ 内，故局部恢复成立。
