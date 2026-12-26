# 以实际刚度作唯一长度条件的局部压强

**研究推导，待复核。** 临界三维最近邻自由 XY，假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md)一致有界。沿用[分块比较](cell.md)的 $P,D,V$。任意第一轴场强 $h>0$，可随尺度任意变化，记 $\rho=\rho(h)$。令
$$
             L\rho\to\infty,\qquad a/\rho\to0,\qquad a>0.
$$
给定紧支 Lipschitz 实向量窗 $F$ 和 Lipschitz 实剖面 $b$，$0<b_-\le b\le b_+<\infty$。令
$$
            h_x=h b(x/L),\qquad A_i(x)=a F_i((x+e_i/2)/L) .
$$
在全格自由极限，
$$
 \boxed{\qquad
        P(A),\quad D(A),\quad V(A)/2
            \ =\ \frac{a^2 L^3}2
                    \int \rho(h b(y))|F(y)|^2\,dy
                  +o(a^2 L^3\rho).
       \qquad}                                                       \tag{1}
$$
允许 $aL$ 趋零、有界或趋于无穷。无需 $\rho$ 与一份指定的磁尺度可比，无需控制真实指数长度。

特别取 $h=H_s$ 满足[盒和增长](helical.md) $X_{\lfloor\delta s\rfloor}\le(1-\eta)X_s$，此时 $\rho(h)\asymp 1/s$。于是只需 $L/s\to\infty$ 和 $as\to0$。在这个情形下也允许 $b$ 触零，只要求 $0\le b\le b_+$。证明会在末节说明该项。

## 自由块的常向量下界

取任意齐次强度 $t>0$，记 $\rho_t=\rho(t)$。$Q$ 为边长 $R$ 的格点立方块，块内的普通边速度恒为 $v$，自由边界。则
$$
 \boxed{\quad
    D^{\rm fr}_{Q,t}(v)\ge
        \tfrac12 R^3 \rho_t |v|^2
          -C R^2 |v|^2\big[1+\log(1+R\rho_t)+R|v|\big] .
       \quad}                                                        \tag{2}
$$
取 $t=0$ 时仍成立，置 $\rho_0=0$。

沿用[同一内核 (3)](cell.md#一只中间尺度的立方体)。$K^+$ 将块最外层壁全部正钉，保留内场，并以零延拓到块外。$u$ 是所有壁边给出的第一轴标签。$K_t$ 是齐次全格核。对每个内点 $x$，
$$
         K^+(x,y)\le K_t(x,y),\quad K^+(x,y)\le K_{Q,t}^{\rm fr}(x,y),
       \quad
         t\sum_y [K_t(x,y)-K^+(x,y)]\le K^+(x,u) .
$$
对 $x$ 到壁的距离 $d_x$，按二幂 $d\le d_x<2d$ 分档。$d\le1/\rho_t$ 的全部层及壁本身，考察
$$
                 t^2\sum_y [K_t(x,y)-K^+(x,y)]|x-y|^2 .
$$
每点至多 $6\rho_t$，合计 $O(R^2)$，因 $\rho_t\le\beta_\chi$。较大的每档中，$|x-y|\le d$ 时按行和差，整档付
$$
               t d^2\sum_{x:\ d\le d_x<2d} K^+(x,u)
                          \le C R^2.
$$
这是[混合端权的分片](cell.md#混合二阶矩)，按横向边长 $d/64$ 把这一档内场分成 $O((R/d)^2)$ 组，去掉其它内场后每组与所有壁标签间曲率有统一上界。$|x-y|>d$ 时，按[横色位移尾 (5)](../../../ising-to-o-n/work/xy-cft/screen/equation.md#内点与横向尾)，每点至多 $C/d$，故仍为 $O(R^2)$。于是
$$
     t^2\sum_{x\in Q,y\in\mathbb Z^3}
              [K_t(x,y)-K^+(x,y)]|x-y|^2
                   \le C R^2 [1+\log(1+R\rho_t)] .                \tag{3}
$$
在自由块把常边表换成磁场端的仿射相位。按[多端弦长界](arc.md)，下界为
$$
         \frac{t^2}2\sum_{x,y\in Q}K^+(x,y)
                                  (1-\cos(v\cdot(x-y))) .
$$
余弦展开的损失按[齐次三次余项](cubic.md#常边表)每点至多 $C |v|^3$。当 $|v|\ge1$ 直接放大常数。二次项用 (3) 换回全格，即得 (2)。小 $R$ 调整常数。这里无需将两枚壁端的短距离反应加入上界。

## 下界的拼接

选二幂 $R$ 满足
$$
                R\rho\to\infty,\qquad R/L\to0,\qquad aR\le1 ,
$$
例如在 $1/\rho$ 与 $\min(L,1/a)$ 间取几何平均再取二幂。把全格分成不交的 $R$ 格块，删去跨块普通边，磁场降到各块最小值。增边性保证这是各块实相位代价的下界求和。块中用常向量 $v_Q=a F(x_Q/L)$，$x_Q$ 为块心。误差相位 $U$ 在该块上有
$$
            |U|\le C a R/L,\qquad |\nabla U|\le C a/L
$$
的界。用同一公式在邻近一圈延拓，再乘尺度 $R$ 的光滑截断。自由块误差方差由补边后的全格值上盖，于是[齐次线性谱界](../../../ising-to-o-n/work/xy-cft/smoothing/symbol.md#任意场强的点态上界)给出
$$
          V_Q^{\rm fr}(U)
                 \le C a^2(R/L)^2 [R^3\rho+R^2] .                  \tag{4}
$$
刚度随场不减且 $\rho(t)/t^2$ 随场不增，故 $0\le t\le b_+h$ 时 $\rho_t\le C\rho$。常向量本身方差同理至多 $C a^2 [R^3\rho+R^2]$。按[实角代价的平方根比较](polarization.md#平行波与低频)，(4) 的误差在每块均为 $o(a^2R^3\rho)$。由 (2) 得到下界的 Riemann 和。确实 $\rho(hb(y))/\rho(h)$ 关于 $b$ 在 $[b_-,b_+]$ 上一致 Lipschitz，而 $\log(1+C R\rho)/(R\rho)\to0$。

## 给上界留出薄间隔

先取 $F$ 光滑。固定小的 $\delta>0$，取光滑 $\psi$ 支在 $(\delta,1-\delta)^3$，在 $[2\delta,1-2\delta]^3$ 上等于一，$0\le\psi\le1$。把原划分平移，平移量遍历 $R^3$ 种格点剩余类，记均匀平均为 $E_\tau$。相对于各自所处块的左下角 $z_Q$，在每条正向边的始点 $x$ 乘上
$$
        \psi((x-z_Q)/R)/\bar\psi_R,\qquad
        \bar\psi_R=R^{-3}\!\!\sum_{j\in\{0,\ldots,R-1\}^3}\psi(j/R).
$$
所得表记为 $A^\tau$，则 $A=E_\tau A^\tau$。每种平移的各块在壁附近都没有测试。先用凸性 $P(A)\le E_\tau P(A^\tau)$。把各块场升至块内最大值 $t_Q$，再把全部壁钉正，同一份 $P(A^\tau)$ 由各块独立求和上盖。$A^\tau$ 在每块都是 $O_\delta(aR)$ 倍的平滑测试，距壁至少 $c_\delta R$。若块中心的整个外接盒距离壁不足，可分成只依赖 $\delta$ 的小片，使每片有间隙。为保持二次主项，具体处理如下。

在齐次全格上按[平滑测试 (1)](spray.md)，$\tfrac12 V_{t_Q}(A^\tau|_Q)$ 到实增压的差为 $O_\delta((aR)^4)$。此处整份测试可用半径 $2R$ 的盒，不要求与壁的间隙。硬壁图上同样使用整份测试及 (1) 第一行。两图的方差差是半正定型，在任一上述小片上至多 $C_\delta(aR)^2$，用 (1) 第二行。按该半正定型的三角不等式，总差仍至多 $C_\delta(aR)^2$。全格方差再用[齐次公式 (3)](spray.md#齐次场和远处硬壁)，得到
$$
       P(A^\tau)\le
            \tfrac12 \sum_Q \rho(t_Q)\sum_{e\in Q}(A_e^\tau)^2
                         +O_\delta\big((L/R)^3(aR)^2\big).
$$
最后一项是 $o_\delta(a^2 L^3\rho)$。把 $\rho(t_Q)$ 换成各边中点的刚度，由 $R/L\to0$ 仅付相同误差。对 $\tau$ 平均，每边平方比原值多的因子至多 $1/\bar\psi_R=1+O(\delta)$。先在固定 $\delta$ 下取极限，再令 $\delta\downarrow0$，得到 (1) 的上界。全部增场、删边操作可在足够大的整块自由盒作，随后取全格极限。用 $D\le V/2\le P$ 即得三份量。

## Lipschitz 窗和退化剖面

把 $F$ 光滑化到固定精度 $\epsilon>0$，保留统一紧支及 Lipschitz 界。误差表 $U$ 有振幅 $C\epsilon a$、Lipschitz 常数 $C a/L$，可对 $P$ 用齐次 $b_+h$ 放大。对任一固定数 $t$ 有
$$
           P(tU)\le C t^2 \epsilon^2 a^2 L^3\rho                    \tag{5}
$$
在 $\epsilon$ 固定、尺度充分大且 $|t|\epsilon\le1$ 时成立，常数独立于 $t,\epsilon$。给出细节。在二幂 $l=R,R/2,\ldots,1$ 逐级平滑，以尺度 $R$ 的卷积为首项，随后依次取两级之差，末级取原表减尺度一平滑。可在连续空间延拓后取边中点值。首项至二阶差分上界为 $C v_R R^{-j}$，$v_R=\epsilon a$，因 $R/L<\epsilon$。其它各级为 $C v_l l^{-j}$，$v_l=C a l/L$。末尾原表误差也满足尺度一界。用[非梯度增压 (2)](cubic.md#非梯度增压)和全格方差的 Fourier 上界，给各级分配与 $\sqrt{l/R}$ 成比例的凸权 $\omega_l$，同尺度的固定重复项分摊该权。有 $|t| v_l l/\omega_l\le C$，故总代价至多
$$
                 C t^2 L^3\sum_l
                      (v_l^2/\omega_l)(\rho+1/l)
                       \le C' t^2\epsilon^2 a^2 L^3\rho .
$$
这证明 (5)。在 $P$ 的凸性比较中给误差分配权 $\sqrt\epsilon$，先送尺度再送 $\epsilon\downarrow0$ 即可。

若 $h=H_s$ 且 $\rho(h)\gtrsim 1/s$，则 $h M(h)\le C/s^3$，由[横向尾及二阶矩长度](../../../ising-to-o-n/work/xy-cft/screen/equation.md#内点与横向尾)，对 $0<t\le1$，
$$
                     \rho(th)\le C(th M(th))^{1/3}
                                    \le C' t^{1/3}\rho(h) .
$$
故 $\rho(th)/\rho(h)$ 在 $[0,b_+]$ 上一致等度连续，先去掉零附近再用正段上的一致 Lipschitz 即可。上述所有上下界及极限仍成立，故可让剖面触零。
