# 三点积项的主部抵消

研究推导，待复核。沿用[响应方程](response.md)的记号与假设，特别是 $\beta\in\mathcal D_N,\ \beta\le NG_0$，$N$ 充分大。这里把 $H$ 提高到略大于 $\sqrt N$，目的是在[多对数窗口](mass.md)之内读出常数量级的临界平移。关键恒等式是 $D^*_0-1$ 同时出现在一次和两次微分的方程中。若分别控制这两个项，半径限制在 $\sqrt N$ 附近。

## 结论

现在取
$$
  g(a)\ge N^{-19},\qquad H=\min(N^{51/100},|a|_\infty),\quad
  L=\log(2N),\quad r=\lfloor H/L^3\rfloor,\quad H\ge L^{10}.
$$
仍记 $d_p=\min(\langle p\rangle,r),\ \phi_p=1/d_p$。存在绝对常数 $c>0$，在所有移动标签属于 $Q_{cH}$ 时，[响应界 (1)](response.md#结论) 在新尺度上仍成立。再令
$$
         E_{pq}=(1-\delta-\mathbf1_{p=0})R_{pq}-W_p^{pq}.
$$
则
$$
 \boxed{\begin{aligned}
    |E_{pq}|&\le C L^{22}(\phi_p^{1+\omega}+\phi_q^{1+\omega}),
                   \qquad \omega=1/12,\\
    |D_z-D_z^*|&\le C L^{32}/(H\langle z\rangle)
                                      \quad(|z|_\infty\le r).
 \end{aligned}}                                                       \tag{1}
$$
第一式比三点积和二点积的分开估计多出 $1/12$ 个幂。下面先证明此式，随后将其用于[对不同远点作差](difference.md)。

## 初始界的半径

由[多对数窗口 (1)、(3)](mass.md)，对 $\varepsilon=C L^{30}/N$ 有
$$
  \|g-G\|_\infty+|1-\delta-(D_0^*-1)|\le\varepsilon .
$$
第一项由红外界的密度差积分得到。因此在 $|x|_\infty\le C H$ 上 $g(x)\le C'/\langle x\rangle$。远端仍有
$$
  |w_i-1|\le C|i|/H,\qquad
  |w_i+w_{-i}-2|\le CL |i|^2/H^2
                        \qquad (i\in Q_{2c_0 H})                    \tag{2}
$$
对充分小的固定 $c_0>0$ 成立。此处甚至允许 $g(a)\ge N^{-19.5}$。

说明跨过 $\sqrt N$ 时的局部估计。置 $v=g+N^{-19.8}$。在 $Q_{H/2}(a)$ 内有 $|\mathcal L v|\le Cv/H^2$。若 $H\le\sqrt N$，用原粗界即可。若 $H>\sqrt N$，二点至少 $N^{-20}$ 的位置用上述多对数窗口的两式，$\min(|x|_\infty,\sqrt N)$ 在此至少为 $\sqrt N/2$。更小的位置用 $|\mathcal Lg|\le C N^{-21}$ 即可。

对 $x\in Q_{H/4}(a),\ 1\le s\le c_1H$，有 $\sum_{y\in Q_s(x)}v(y)\le C s^3 v(x)$。确实把速率算子 $-\mathcal L$ 的连续时间游走杀在 $Q_{H/2}(a)$ 外。被杀半群在时间 $s^2$ 作用于 $v$ 后至多为 $e^{Cs^2/H^2}v$。其从 $x$ 到 $y\in Q_s(x)$ 的核至少 $c s^{-3}$，可先看全格核，再扣除出盒后返回 $y$ 的贡献。后者由强 Markov 性至多为
$$
    \sup_{t\le s^2,\,|l|_\infty\ge H/8}
          C(1+\sqrt t)^{-3}(1+|l|/(1+\sqrt t))^{-5}
       \le C' s^{-3}(s/H)^5 .
$$
这里上界把全格热核的 Fourier 积分分部五次即得，$t\ge1$ 时缩放变量，$t\le1$ 时导数有界。下界见[对角测试的热核估计](../../../ising-to-o-n/work/phase-diagram/diagonal.md#三修正截断造成的系数误差)。取 $c_1$ 小即可。

应用[局部一阶差分证明](../../../ising-to-o-n/work/phase-diagram/mass.md#二远端附近的相对变化)，将主项中 $N^{-1}$ 换为 $H^{-2}$，再用[二阶差分证明](bootstrap.md#未扰动图上的原点)，得 $v$ 的相应两式。由于 $v(a)\le 2g(a)$ 且常数项在差分中抵消，得到 (2)。这也说明[三标签平均 (1)–(2)](average.md#结论)可原样使用，所需条件仅为 $s\le H/L^3$、远端二点的多项式下界、局部比值和局部一次倒数界。

## 归纳时的局部估计

取[同步迭代 (8)](response.md#同步迭代)的 $A=L^{20},B=L^{21},C_*=L^{22}$、相同的盒和 $a_n$，但改用本页 $H,r$。仍有 $a_0\le C N$。对任意 $j,k$，由[全局估计 (6)](response.md#对角测试的权)单独以半径 $\lfloor\sqrt N\rfloor$ 作测试可取
$$
          |\lambda_i^{jk}|\le C(N^{-1/2}
                        +\langle i-j\rangle^{-2}+\langle i-k\rangle^{-2}).
                                                                       \tag{3}
$$
这里只用未归一的 $A^{jk}$ 粗界，$N^{-1}$ 误差在半径 $\sqrt N$ 贡献 $O(N^{-1/2})$。

固定 $z,j,k$ 在第 $n+1$ 个盒内，置
$$
 d=\min(d_z,d_j,d_k),\quad h=\lfloor d^{4/5}\rfloor,\quad
 s=\lfloor d^{7/10}\rfloor,\quad l=\lfloor d^{47/50}\rfloor .
$$
先设 $d$ 大于一绝对常数，使 $4h+2s+2l+10\le d/2$。以下允许每一位置在相应中心附近移动不超过这个距离的一部分。此时都不碰原点，所有权 $\phi$ 至多 $C/d$，估计所需的指标均在上一步的盒内。

### 两点积的梯度

由[响应方程 (2)](response.md#两次求导)和第 $n$ 步假设，在上述位置附近有
$$
   |\mathcal L_u R_{uv}|\le
       C a_n\left[\frac{B}{d^2\langle u-v\rangle}
                              +\frac{A+C_*}{Nd}\right].
$$
截断半径 $l$ 后以格林核的一阶差分求和，得
$$
   |\nabla_u R_{uv}|\le C a_n
          \left(\frac{A}{ld}+\frac{BL}{d^2}
                                 +\frac{(A+C_*)l}{Nd}\right).
$$
交换子项把差分移到截断及格林核，给第一项。其余用 $\sum_{x\in Q_l(u)}\langle u-x\rangle^{-2}\langle x-v\rangle^{-1}\le C L$，由 Hölder 的 $3/2,3$ 两指数得到。故在某一变量移动不超过 $2h+2$ 后，
$$
      |\Delta R|\le C a_n C_*\,d^{-1-1/10}.                          \tag{4}
$$
这里 $\Delta R$ 表示改变量。用到了 $d\le N^{51/100}$，特别 $hl/N\le d^{1.74-100/51}$。另一变量由对称性相同。因 $R_{uu}=0$，近对角处的 $R$ 自身也有此小界。

### 三点积的局部上界

对 $u,v\in Q_{h+1}(z)$ 证明
$$
                  |B^{jk}_{uv}|\le C a_n C_* d^{-3/10}.              \tag{5}
$$
在 $u,v$ 上用[平均 (1)](average.md#结论)的两份 $s$ 窗口，平均后的项至多 $C/\sqrt s$。确实[点积累积量 (2)](cumulant.md#结论)指定远腿 $a$，右端任意一项都至少保留一个平均窗的范数 $O(s^{-1/2})$，抵消分母的二点则由 (2) 支付。这里无需展宽第三个标签。

平均的两次误差由[响应方程 (3)](response.md#两次求导)给出上界
$$
 C a_n\left[\frac{C_*s}d+\frac{B s^2}{d^2}
             +\frac{A}d\left(L+\frac{s^2}{\sqrt N}\right)
             +\frac{s^2}N+\frac{A}d\right].
$$
依次是 $Wg,\ DA^{jk},\ \lambda R$、四点积等的 $O(N^{-1})$ 项、$U$ 所在的两个位置。其中用到
$\sum_{i\in Q_s(u)}\langle u-i\rangle^{-1}\langle i-j\rangle^{-2}\le C L$，
$U$ 中的 $B^{pq}$ 用全局部粗界。因 $s\le d^{7/10}$ 且 $N\ge d^{100/51}$，以上各项与 $s^{-1/2}$ 之和给出 (5)。

## 提取主部

以半径 $h$ 的 $T=T^z$ 测试[响应方程 (3)](response.md#两次求导)。左端由 (5) 及[测试 (5)](response.md#对角测试的权)至多花费 $C a_n C_* d^{-3/10}/h$。把含 $W$ 的 $g$ 换成 $G$ 后提取 $W_z^{jk}$。除去两个 $U$ 项，其余项总和绝对值连同左端至多为
$$
 C a_n\left[
   \frac{C_* d^{-3/10}}h+\frac{\varepsilon C_*h}d
     +\frac{Bh}{d^2}
     +C_*d^{-1-1/10}\left(1+\frac h{\sqrt N}\right)
     +\frac hN\right]
   \le C' a_n C_*d^{-1-1/10}.                                      \tag{6}
$$
这里 $\lambda_i^{jk}R_{iv}$ 已用 $|i-v|_\infty\le2h$ 和 (4)，再用 (3) 与
$\sum_i\langle i-z\rangle^{-2}\langle i-j\rangle^{-2}\le C$。

当 $j\ne k$ 时，$U$ 项的总费用至多 $C a_n A/d$，由两行各自的绝对和有界得到。故
$$
  |W_z^{jk}|\le C a_n(A/d+C_*d^{-1-1/10}).
$$
先选 $d$ 的固定门槛足够大，再取 $N$ 足够大，即得下一步所需的 $a_n C_*/(2d)$ 上界。门槛内直接用 $|W|\le C$。$j=k$ 时 $W=0$。

**取插入边的一个端点为测试中心。** 令 $z=j=p,\ k=q,\ p\ne q$。第 $p$ 行给
$$
 \begin{aligned}
    \sum_v T_{pv} U^q_{pv}
     &=\sum_v T_{pv}\left(
           R_{qv}-g(p-q)R_{pv}-g(p-v)R_{pq}-N^{-1}B^{pv}_{pq}
                     \right)\\
     &=(D^*_0-1)R_{pq}+O(a_n C_*d^{-1-1/10}).
 \end{aligned}
$$
确实 $R_{qv}$ 可由 (4) 换成 $R_{qp}$，$R_{pv}$ 本身就有小界。行和等于 $D_0^*+O(h^{-2})$，用 $g(p-v)$ 加权后的行和为 $1+O(\varepsilon)$。
若第 $q$ 行落入支撑，则 $p,q,v$ 彼此至多相隔 $2h$，用 (4) 即得该行也只有相同的误差。代入 (6)，再用 $1-\delta=D_0^*-1+O(\varepsilon)$，得到
$$
       |E_{pq}|\le C a_n C_* (\phi_p^{1+\omega}+\phi_q^{1+\omega}),
                 \qquad \omega=1/12.                                \tag{7}
$$
$p=q$ 时两边所需的左端为零，$d$ 在固定门槛内时用粗界。注意 (7) 只用了第 $n$ 步的估计和第 $n+1$ 步内的局部运算，故只要 $p,q$ 的邻域预留 $r+2$ 层就成立。

## 完成迭代

在半径 $r$ 的测试上，另用
$$
    \sum_{u,v}|T^z_{uv}|(\phi_u^{1+\omega}+\phi_v^{1+\omega})
                                                    \le C\phi_z^\omega .
$$
这由[行界和逐点界 (4)](response.md#对角测试的权)对两指标各取一次行绝对和，再以三维幂次求和得到。由 (7) 对 $D$ 重复原来的测试，
$$
 |D_z|\le C\left[a_n A/r^2+\phi_z^2
            +\varepsilon a_n B\phi_z+a_n C_*\phi_z^\omega/N\right].
$$
除以 $a_n B\phi_z^2$ 后所有项为 $o(1)$，最后一项用
$$
       L r^{2-\omega}/N\le L N^{(51/100)(2-\omega)-1}=o(1) .
$$

对 $R_{pq}$ 令 $d=\min(d_p,d_q)$。当 $d>4L^4$ 时取 $s'=\lfloor d/L^3\rfloor$，重复[两点积平均](response.md#同步迭代)，其中误差改用 (7)，得到
$$
 |R_{pq}|\le C L^9/d+
    C a_n\left(\frac{B s'}{d^2}
                       +\frac{C_* (s')^2}{N d^{1+\omega}}\right).
$$
除以 $a_n A/d$ 后仍为 $o(1)$。较小的 $d$ 直接用粗界。由于内缩预留了 $6(r+2)$ 层，(7) 在以上两个运算的所有位置均可使用。三行收缩完成，故在末盒及其外一轮已有 $a_n=1$。这给出 (1) 第一式。

最后，把 $D$ 测试的源项保留，按[多对数窗口 (4)](mass.md#对角读数与远点的关系)使用 (2)，有
$$
   |D_z-D_z^*|\le C\left[
      (1+A)/r^2+\frac1{H\langle z\rangle}
             +\varepsilon B\phi_z+C_*\phi_z^\omega/N\right].
$$
对 $|z|_\infty\le r$，有 $H\langle z\rangle^{1-\omega}/N=O(1)$，$\varepsilon H=o(1)$，遂得 (1) 第二式。证毕。
