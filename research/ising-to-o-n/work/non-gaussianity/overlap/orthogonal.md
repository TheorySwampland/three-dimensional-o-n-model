# 第一条弱起桥以后，分离真点的大值不能集中在很多位置

**研究推导，待复核。** 用[两真点的首达报告](couple.md#结论)的模型、极限次序、W 及 $3/2<\rho<2$ 宽纪录。把有号探针改为多枚真点的和，每枚都先减掉入点的一份响应。所有不同位置的项在反向实场界右侧恰好消去。等式中同点保留的一项可由[真实二荷](../fock/remove.md#结论)计算。

## 多枚预选探针

在开正侧取有限个相互分离的确定性真点 $x,z_1,\ldots,z_n$，相对于 $h$ 都满足[切向间隙](../fock/packet.md#表与参考计算)。按原文取确定性报告列，保留 $a>0$，真入点除以到 $h$ 的响应后为 $b$。记
$$
       p_j=(G*h)(z_j),\quad c_j=\ell(z_j),\quad
       g_j=G(x-z_j),\quad p_x=(G*h)(x),\quad c_x=\ell(x).
$$
单独的 $G=G(h,h)$ 仍指方差。令 $\delta=\lim b_R/(\sqrt2 g_R)$，由同号四点上界在 $[0,1]$。在当前图上用 $x\to h$ 未归一桥 $\mu_x$，扣完后用下标 $1$，写
$$
         Z=V_1(b,h),\qquad U_j=V_1(z_j,h),\quad
         C_j=V_1(z_j,b),\qquad P_1(s)=\langle e^{t X_h}\rangle_1 .
$$
$K_s$ 表纵场 $tX_h$ 下的横向二点，$t^2=2s>0$。对实数列 $d$ 取
$$
      g=\sum_j d_j(z_j-a c_j b),\qquad
      p_d=\sum_j d_jp_j,\quad
      A_j(s)=g_jp_j+\frac{a c_j(c_x p_j+g_j)}{1+a s}.
$$
这里 $z_j$ 在探针中表示该处磁点质量。则有
$$
 \boxed{\quad
   \limsup\int e^{-Gs}P_1(s)\,|K_{1,s}(h,g)-p_d|^2\,d\mu_x
        \le (1-\delta)\frac{1+a s}{s}\sum_j d_j^2 A_j(s).
       \quad}                                                       \tag{1}
$$
在任一共同聚点，特别得到
$$
 \boxed{\begin{aligned}
    &\int_{\{Z=0\}}\left(\sum_j d_j(U_j-p_j)\right)^2d\mu_x\\
    &\quad +a^2\int_{\{Z>0\}}
            \frac{\left(\sum_j d_j(C_j-Z c_j)\right)^2}{1+a Zs}\,d\mu_x
           \le (1-\delta)\frac{1+a s}s\sum_j d_j^2 A_j(s).
 \end{aligned}}                                                     \tag{2}
$$

## 指定配对中的相消

在[弱起腿有号界 (4)](distant.md#有号探针留下的直接桥项)改用 $g$，右端等于
$$
                 \frac{K_s(x,g) K_s(g,h)-R_s(x,g;g,h)}{s}.
$$
$R_s$ 仍是两条指定配对，在末图加同一场，除以当前图的场配分。此式对有号探针也成立，由对非负探针对应的多线性展开得到。由[分离中心的无活动端公式](../fock/remove.md#结论)和[带入点公式](../fock/packet.md#带活动腿)，
$$
           K_s(x,g)\to\sum_j d_j g_j,\qquad
                        K_s(g,h)\to p_d .
$$
用一份与场轴正交的复平面磁腿 $\zeta=(Y+\mathrm i W_3)/\sqrt2$。$R_s(x,j;k,h)+R_s(x,k;j,h)$ 可直接读 $\zeta_x\zeta_h\bar\zeta_j\bar\zeta_k$。特别同位置 $j=k$ 读一枚二荷，乘回两根磁腿的单位时比异处合点多一个 $\delta$。逐项代入，未混入 $b$ 以前有
$$
 \begin{aligned}
  R_s(x,z_j;z_j,h)&\longrightarrow\delta A_j(s),\\
  R_s(x,z_j;z_k,h)+R_s(x,z_k;z_j,h)
     &\longrightarrow g_jp_k+g_kp_j\\
     &\quad+\frac a{1+a s}
             [c_x(c_jp_k+c_k p_j)+g_j c_k+g_k c_j]\qquad(j\ne k),\\
  R_s(x,b;z_j,h)+R_s(x,z_j;b,h)
     &\longrightarrow (c_x p_j+g_j)/(1+a s),\\
  R_s(x,b;b,h)&\longrightarrow0 .
 \end{aligned}
$$
末行用[直接项相消 (5)](distant.md#有号探针留下的直接桥项)。其余各式中的 $\zeta_h$ 是横向窗，不能与纵场相接，因而分子只有普通配对与一次改边。由有、无活动腿的表先逐阶取限，再用实同向插入交错的紧集界；同处二荷保留[二荷的真单位](../fock/remove.md#一枚中心的有号报告)，此时乘回磁腿单位只付有界因子。代回后含 $d_jd_k$ 的异处部分全部精确消去，同处只余 $(1-\delta)A_j(s)$。这证明 (1)。聚点中用[两点余表式 (5)–(7)](couple.md#两个相反的零方向)，按 $Z=0$ 与 $Z>0$ 分别代入 (1)，再用下半连续性得到 (2)。

## 协同大值的平方和

设全部 $z_j$ 在一个与 $x$ 和终窗有正距的固定紧区内，$a$ 有正下界，$c_x,\sup_j c_j$ 有固定上界。可取[首达行的高频截断](../fock/register.md#逐行的高频)，不按点数付费。任取可读完整第一桥的事件 $E_R$，$\mu_x(E_R)\to0$。对 $d_j\ge0$ 有
$$
 \boxed{\qquad
    \limsup\int_{E_R}\left(\sum_j d_j U_j\right)^2d\mu_x
                         \le C(1-\delta)\sum_j d_j^2 .
            \qquad}                                                 \tag{3}
$$
常数与 $n$ 及各 $z_j$ 间相互间隙无关，但每次取极限时点数、相互间隙先固定。

确实在 $s=1$ 用交错，
$$
       \sum_j d_j U_j\le (1+V_1(h,h))
                                    \sum_j d_j K_{1,1}(z_j,h).
$$
右侧第二因子减去 $p_d+a(\sum d_j c_j)K_{1,1}(b,h)$ 后，用 (1) 和 $P_1(1)\gtrsim (1+V_1(h,h))^2$ 即可。减去的项乘第一因子后平方在 $E_R$ 上的积分趋零。事实上 $V_1(h,h)$ 有全部固定矩，而
$$
       \int P_1(1)\big|K_{1,1}(h,h)-a K_{1,1}(b,h)-G\big|^2d\mu_x
                                \longrightarrow0
$$
见[真点起桥 (5)](distant.md#有号探针留下的直接桥项)，$K_{1,1}(h,h)\le V_1(h,h)$。这也可对 (3) 中的常数先固定截断，再逐次放开。

例如另固定一枚 $z$，与 $x$ 分离，写 $U=V_1(z,h)$。设 $E_{j,R}$ 是任意一批各自质量趋零的事件，则
$$
       \limsup\sum_{j=1}^n
             \left(\int_{E_{j,R}} U U_j\,d\mu_x\right)^2
                                       \le C'(1-\delta).            \tag{4}
$$
证明时在 (3) 用这些事件的并，先对任意非负单位列 $d$ 乘加，用 Cauchy 和[单枚真点的二阶界 (4)](couple.md#先读第一条)。有限维取极值即可。在已经取到这些积分共同极限的表中，逃到小集的乘积质量超过给定正门槛的位置数因而有固定上界。这里没有把 (4) 解释为每个位置的乘积都一致可积。
