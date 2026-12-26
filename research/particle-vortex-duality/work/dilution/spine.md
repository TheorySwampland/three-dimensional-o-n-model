# 任意密度曲线的点荷有限部分

**分析引理，研究推导待复核。** 本文研究原 GG 的[恒磁密度费用](../convex/constant.md#结论)经缩放后可以出现的全部曲线，不要求原点有正幂律系数。固定 $m\ge2$ 个互异点 $x_i\in\mathbb R^3$ 和非零实数 $b_i$，$\sum_i b_i=0$。置
$$
    \rho=\sum_i b_i\delta_{x_i},\qquad
    g_i(x)=\frac{b_i(x-x_i)}{4\pi|x-x_i|^3},\qquad
    \Omega_r=\mathbb R^3\setminus\bigcup_i\overline B(x_i,r).
$$
在零处为零的有限非负非降凸函数 $B$，以下也写成径向函数 $B(z)=B(|z|)$。规定
$$
                      B(1)=1,\qquad B(2s)\le4B(s).                 \tag{1}
$$
取 $A(t,\cdot)$ 在任意正尺度的截面归一可得 (1)，这是[旋转不变性](../current/large.md#结论)和[双副本二差](../convex/constant.md#导数与平台)的推论。这里先不设其余的模型条件。由 (1) 与凸性有
$$
   \tfrac14\min(u,u^2)B(s)\le B(us)\le4\max(u,u^2)B(s).
                                                                    \tag{2}
$$
因此该函数族局部一致预紧，极限仍满足 (1)。

## 允许测度集中

写 $\ell_B=\lim_{s\to\infty}B(s)/s\in[1,\infty]$。若向量 Radon 测度 $v$ 的 Lebesgue 分解为 $u\,dx+v^\perp$，令
$$
    D_B(v;E)=\int_E B(u)\,dx+\ell_B |v^\perp|(E),\qquad
    W_{B,i}(r,R)=4\pi\int_r^R s^2 B\!\left(\frac{|b_i|}{4\pi s^2}\right)ds .
$$
约定 $0\cdot\infty=0$。在强缓增分布空间，对局部有限向量测度 $v$、$\operatorname{div}v=\rho$ 定义
$$
   \boxed{\qquad
     E_B(v)=\lim_{r\downarrow0}
          \left[D_B(v;\Omega_r)-\sum_i W_{B,i}(r,1)\right].
   \qquad}                                                         \tag{3}
$$
其余取 $+\infty$。以下结论中的有限费用场均能无歧义地在所有 Schwartz 一形式上积分。定义 (3) 时不要求总变差有限。若测度预先仅按紧支光滑窗等于一个缓增分布，则使用那个分布的取值。

对 $\operatorname{div}v=\rho$ 的局部有限向量测度，任一点都不带向量原子。确实在 $p$ 附近用 $\xi\cdot(x-p)\chi((x-p)/r)$ 作测试，其中 $\chi$ 紧支，原点附近为一。测试梯度有界，令 $r\downarrow0$ 得 $\xi\cdot v(\{p\})=0$。

取 $d\in(0,1/4)$，各 $2d$ 球互离。在 $0<|x-x_i|<2d$ 写 $s=|x-x_i|$，$\omega=(x-x_i)/s$。把 $\omega\cdot v$ 按半径推前得 $b_i\,ds$，由球心附近恒定的径向测试即知。取
$$
                    p_i(s)=\operatorname{sgn}(b_i)
                                    B'_+\!\left(\frac{|b_i|}{4\pi s^2}\right).
$$
在任意远离球心的子环，按 $p_i\omega$ 的支撑面减去线性项。因 $|p_i|\le\ell_B$，绝对连续部分及奇异部分的超额都非负，且线性项在整个子环积分为零。具体地，对 $0<r<R<2d$ 有
$$
         D_B(v;\{r<s\le R\})\ \ge\ W_{B,i}(r,R).                    \tag{4}
$$
故 (3) 是 $0<r<d$ 的上确界。每个 $E_B$ 都有统一有限下界。取[固定参考场](../current/end.md#端部的空间)，使之紧支、点外光滑、每点附近为相应 $g_i$，即得统一有限的上试值。

## 共同紧性与下界

若 $B_j\to B$ 局部一致，则
$$
                       E_{B_j}\xrightarrow{\ \Gamma\ } E_B          \tag{5}
$$
在强缓增分布拓扑成立，次水平集共同相对紧。特别地 $\min E_{B_j}\to\min E_B$，极小值均取到。上逼近需一条[端部逼近引理](insert.md)，此处先说明其余部分。

在 $E_B(v)\le M$ 上，$M\ge0$，$\Omega_d$ 上的 $D_B$ 至多 $M+C$。由 (2)，此处 $|u|\le1$ 的部分在 $L^2$ 有界，其余部分连同奇异测度的总变差有界。对任一端点在 $s\le d$ 切二进环 $R< s\le2R$，记该环的 (4) 左、右之差为 $H_R$。各端各环的 $\sum H_R\le M+C$。记 $z=R^{-2}\ge1$。由 (2) 及 $B(z)\ge z$，每个这样的环 $U$ 上有
$$
 \begin{aligned}
    |v|(U)
     &\le z\,|U|+\frac z{B(z)}D_B(v;U) \\
     &\le C R+\frac z{B(z)}H_R \le C R+H_R.
 \end{aligned}
$$
第一行把 $|u|\le z$ 的部分直接取体积界，另用 $B(q)/q$ 非降。于是 $v$ 可唯一积分配对 Schwartz 窗，且
$$
          \int(1+|x|)^{-4}\,d|v|(x)\le C(1+M).                    \tag{6}
$$
加权测度有共同总变差界。取弱星紧球，再用 Schwartz 有界集乘以逆权后在 $C_0$ 中预紧，即得所称强紧性。该球的弱星拓扑可度量化，在像上与强缓增分布拓扑一致。取极限不改变散度约束，亦不能出现点原子。

对开集 $O$，有
$$
        D_B(v;O)=
          \sup_H\left\{v(H)-\int_O B^*(H)\right\},                 \tag{7}
$$
$B^*$ 取径向凸共轭，$H\in C_c^\infty(O;\mathbb R^3)$，$\|H\|_\infty<\ell_B$。上界是 Fenchel 及奇异项的总变差界。反向先选 $a<\ell_B$，将测试限制在模至多 $a$ 的闭球。对紧部使用有限网格逐点取最大，奇异项支在体积零集上，可另选方向。零测试亦入网格，令网距趋零，得到受限共轭的积分加 $a$ 倍奇异质量。这里有界可测取值可由紧支光滑测试在 $dx+d|v|$ 下逼近，只在略大的相对紧开集内操作，先以紧开逼近作连续窗、投影回闭球后再卷积。$B^*$ 在该球上一致连续，故积分不变。最后穷尽 $O$ 并令 $a\uparrow\ell_B$，即得 (7)。

对固定 $a<\ell_B$，可取 $q>0$ 使 $B(q)/q>a$，故充分大 $j$ 时计算 $B_j^*$ 在该球上的值只需 $[0,q]$，于是局部一致收敛。对 (7) 的固定测试传下极限，用 $O=\Omega_r$，再对 $r$ 取上确界，得 (5) 的下界。

对每个紧支、点外光滑、端部纯径向的可行场，取 $r$ 小于各径向段的共同半径。(3) 在该 $r$ 已达到极限，所以 $E_{B_j}(v)\to E_B(v)$。由[保持点荷的逼近](insert.md)及对角选择，这给 (5) 的上界。上述可度量化也适用于全部对角逼近。常值列的下界和共同紧性给次水平紧性，径向试场及 (5) 即给极小值结论。

## 实倾斜

取实 Schwartz 一形式 $F$，$\|F\|_\infty<\ell_B$。则 (5) 和共同紧性对 $E_{B_j}-v(F)$ 在充分大的 $j$ 上仍成立。也可只要求某个 $\phi\in C_c^\infty$ 有 $\|F+d\phi\|_\infty<\ell_B$，两份读数只差常数。若 $\ell_B=\infty$，任意固定实倾斜都可。

确实先取 $\|F\|_\infty<a<\ell_B$，$a>0$。取 $q$ 使充分大 $j$ 时 $B_j(q)/q>a$。同时减小上文的 $d$，使内环上的 $z\ge q$。内环估计给
$$
           \int_U |F|\,d|v|\le C_F R
                         +(\|F\|_\infty/a)H_R .
$$
在 $\Omega_d$ 上用固定 $\|F\|_\infty/a<\theta<1$ 和 $F/\theta$ 的 Fenchel 界。$B_j^*(F/\theta)$ 由 (2) 在远处被 $C_\theta|F|^2$ 控制，在紧部则一致有界。合并得 $|v(F)|\le\theta E_{B_j}(v)+C$。倾斜只改连续项，故结论成立。特别
$$
       \sup_v\{v(F)-E_{B_j}(v)\}\longrightarrow
                      \max_v\{v(F)-E_B(v)\}.                        \tag{8}
$$
同样允许 $F_j\to F$ 于 Schwartz 空间，用 (6) 控制收敛列的窗差。

更一般地，若不要求倾斜满足上述余量，只作未倾斜的闭集上界与开集下界，(5) 及其共同紧性已足够。实际测度的应用见[大距定标](window.md)。
