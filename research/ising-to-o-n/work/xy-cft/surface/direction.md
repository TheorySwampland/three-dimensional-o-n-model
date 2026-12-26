# 任意方向的荷比，历史指数小于三

**研究推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$。将[局部方向荷比](../../large-charge/directionalratio.md)从 $3/2<\rho<2$ 推到 $3/2<\rho<3$，以便只在一个母尺度的普通盒和历史上使用。以下给出所需的两次高矩替换。

## 比较式

用 $z=e^{i\theta}$，$C(S)=E[z^S]$，点名代表一枚正标签。用最大范数，记
$$
 \begin{aligned}
   G(p)&=C(p-0),& K(p)&=C(2p-2\cdot0),&
       H_{uv}(y)&=C(2y-u-v),\\
   g_t&=G(te_1), & b_t&=\sqrt{K(te_1)},&
       u_t&=t^{-3}\sum_{|x|\le t}G(x),\\
   U_t&=\max_{l\le t}(l/t)^\rho u_l,&
   B_t&=\max_{l\le t}(l/t)^\rho b_l,&
   Q_t&=B_t/U_t .
 \end{aligned}
$$
最大值从 $l=1$ 起。取整到相邻二进半径只改变固定倍数，使用 $b_t$ 单调、$u_t$ 固定倍数比较。令 $P(p)$ 是[普通单端链一访](../../large-charge/ordinarybubble.md)，$t=|p|\ge1$，
$$
       h_t=1+\log(g_{\lfloor t/4\rfloor}/g_{6t}).
$$
则
$$
  \boxed{\quad P(p)+\sqrt{K(p)}
                       \lesssim G(p)\, h_t^{2\rho} Q_t,\qquad
     \frac{K(p)+P(p)^2}{G(p)}
                       \lesssim g_{\lfloor t/4\rfloor}\,Q_t^2 .
             \quad}                                                  \tag{1}
$$
$Q_t$ 可以换成任何 $Q_s$、$s\le t$，用[平滑荷比 (2)](../drift/ratio.md#任意前两尺度的单向界)。另向有 $Q_s\lesssim(t/s)^\rho Q_t$，由 $B_s\le(t/s)^\rho B_t$ 和滑动红外 $U_t\lesssim U_s$。

以下均取充分大的奇数 $n$ 满足 $n(3-\rho)>3$，常数可依赖 $n,\rho$。所有开链不等式先在固定有限自由盒上求和，再取热力学极限。

## 第一处高矩

置 $A=G(p),\ T=c_0t/h_t^2$，按[局部比较 (3)](../../large-charge/directionalratio.md#结论)取 $c_0$，故 $G(w)\asymp A$ 于 $|w-p|\le T$。有
$$
       H_{uw}(0)\lesssim A B_d,\qquad
                |u|=d\ge1,\quad |w-p|+2d\le T .                    \tag{2}
$$
取 $Z$ 为这些左端与 $A B_d$ 比值的上确界和一的较大者。对固定 $p$ 它有限。有界 $d$ 由普通配对处理。对其余 $d$，取 $s=\lfloor d/M\rfloor$，$M\ge1024$ 固定，$E=\{y:s\le|y|<2s\}$。按[三次近距移动](../../large-charge/directionalratio.md#远端保留同方向的二点值)有
$$
 H_{uw}(0)\le C A B_d+
              C s^{-6}\sum_{y\in E,\ z\in w+[-8s,8s]^3} H_{0z}(y).
$$
该步只用 $\sqrt{K(\lfloor s/8\rfloor e_1)}\lesssim B_d$ 和普通二点在上述邻域内的比较。对 $a,a'\in E\cup\{0\}$ 不同，和上式中的 $z$，有
$$
     G(z-a)\lesssim A,\qquad H_{az}(a')\le Z A B_{|a-a'|}.
$$
这是因为 $|z-a'-p|+2|a-a'|\le|w-p|+18s\le T$。

在 $0$ 至 $z$ 的第一实色开链上记 $p_y$ 为在 $y$ 的接合数除以 $2+2d_y$，$d_y$ 是该点总配对数。将开链测度在上述 $z$ 上相加并除以 $s^3 A$，记为 $\mu$，其总质量有界，第二项为 $C s^{-3}\int\sum_E p_y\,d\mu$ 的极限。取直径至多 $s/64$、互距至少 $l\ge1$ 的 $n$ 枚不同标记，则
$$
    \limsup_{\rm vol}\int\prod_{j=1}^n p_{y_j}\,d\mu
               \lesssim Z B_d^n(s/l)^{n\rho}.                       \tag{3}
$$
按[任意奇数标记 (4)](../../embedding/association/residence-power.md#奇数个标记)在实际链上切开标记。逐个 $z$ 用该处交换，每枚近双荷付 $C B_d(s/l)^\rho$，两普通端的费用按 $\sqrt D,ZA/\sqrt D$ 分配，$D=g_{\lfloor l/M_1\rfloor}$，$M_1$ 为充分大的固定数。只有两处包含 $z$ 的比较，普通配对用 $C A$，与一枚双荷同组用 $C Z A B_d(s/l)^\rho$。后者对辅助位置也成立，在定义 $Z$ 时只需满足上述距离条件，移动不超过 $s/64$ 仍有余量。其余双荷比较只需 $B_{\lfloor l/(16M_1)\rfloor}\lesssim B_d(s/l)^\rho$ 及[逐腿反射 (1)–(2)](../../large-charge/pointmirror.md)。有界 $l$ 则只抽远边。远端仅出现一次，故 $Z$ 也只付一次，求和得 (3)。

由[同一分格](../../embedding/association/residence-power.md#选择阶数后分格)，
$$
           \limsup_{\rm vol}\int(\sum_E p_y)^n\,d\mu
                                      \lesssim Z (s^3 B_d)^n.
$$
事实上边长 $l'$ 的一级分离项除掉右端后至多为 $C(l'/s)^{n(3-\rho)-3}$，底格由 $B_d\gtrsim s^{-\rho}$，故可用同一大分割比。Hölder 给 $Z\lesssim 1+Z^{1/n}$，得 (2)。

## 第二处高矩

沿用[内半径选取及局部最大值](../../large-charge/directionalratio.md#内半径和一访)。为明确所需的替换，设
$$
 q=h_t^{2\rho} Q_t,\quad q_j=2^{j\rho}q,\quad
 S_j=2^{-j}T/1024,\qquad
 M_j=\max_{|w-p|\le(1-2^{-j})T/4} K(w).
$$
取 $r$ 在 $1\le l\le S_j$ 的二进半径中最大化 $l^\rho u_l$。则
$$
        a=u_r,\quad b=B_r,\qquad b/a\lesssim q_j,\qquad
                       u_l\lesssim a(r/l)^\rho\quad(1\le l\le r).
$$
首个比较因 $Q_r\lesssim Q_{S_j}$，再用 (1) 前后所列的反向幂界。若 $S_j<1$ 或最优 $r$ 有界，便有 $q_j\gtrsim1$，故 $M_j\lesssim A^2 q_j^2$。其余情形在 $r$ 的固定正倍率处 $G\asymp a$，只需普通历史 $X_l/X_r\lesssim(l/r)^{3-\rho}$，见[尺度准备](../../large-charge/gaussmark.md#尺度准备)。

在 $j=0$ 的 $r$ 上，由 (2)、$P(re_1)\lesssim B_r$ 和[无穷远三角 (2)](../drift/cone.md#小锥和两端)，有
$$
    P(w)/G(w)\lesssim q \qquad (|w-p|\le T/2).
$$
因此同一小盒内的两条位移在同根 $H$ 中至多付 $C A^2 q$。

用[局部最大值递推 (9)–(11)](../../large-charge/directionalratio.md#局部最大值的递推)，从 $M_j$ 的最大点沿坐标向零各移 $8r$（遇零即止）得 $x$，在 $u=2re_1,\ v=0$ 的第一实色开链上标记一次 $x$，记加权测度为 $\nu$。取 $E'=\{y:\epsilon r\le |y|\le2\epsilon r\}$，$\epsilon$ 固定充分小。只在指定标记以后计接合，记相应份额为 $p'_y$。则
$$
 \begin{gathered}
    M_j\le K(x-y)\le M_{j+1}\quad(y\in E'),\qquad
       \lim_{\rm vol}\nu(1)\lesssim A^2 q_j ,\\
    a M_j\lesssim A^2 q_j b+
               r^{-3}\liminf_{\rm vol}\int\sum_{E'}p'_y\,d\nu .
 \end{gathered}                                                       \tag{4}
$$
上式只用普通近端尺度比较、单一远端三点 (2) 和上述两条远位移的 $C A^2 q$ 上界。

令 $a[l]=a(r/l)^\rho,\ b[l]=b(r/l)^\rho$。在 $E'$ 上取 $n$ 个互距至少 $l$ 的标记，$1\le l\le\epsilon r$。有
$$
 \limsup_{\rm vol}\int\prod_{\alpha=1}^n p'_{y_\alpha}\,d\nu
     \lesssim b[l]^{n-1}\big(M_{j+1}a[l]+A^2 q_j b[l]\big).          \tag{5}
$$
为证此式，按实际顺序取奇位集 $I$、偶位集 $J$，$m=|I|$。在远标和近标处依次切开，待估的磁矩为
$$
                  C(S),\qquad S=2x-2\sum_I y+2\sum_J y-u+v .
$$
用[单远端及辅助偶极 (5)–(7)](../drift/visits.md#一条辅助远边和-n-1-枚短偶极)的交换。令 $D=g_{\lfloor l/M_1\rfloor}$，$w\in I$，$p_y=y+\lfloor l/M_1\rfloor e_1$，
$$
                   W=x-w+\sum_{y\in I\setminus\{w\}}(p_y-y).
$$
有 $D\lesssim a[l]$，$C(W)\gtrsim A D^{m-1}$。后者只用 $G(x-z)\asymp A$ 在近标和辅助点中成立，以及跨偶极边至多 $C D/M_1$。从差荷 $x$ 交换，得到
$$
\begin{array}{c|c|c}
 t' & C(S-x+t') & C(W+x-t')\\ \hline
 t'\in I & C A D b[l]^{n-1} &
         C(M_{j+1} D^{m-1}+A^2q_j b[l]D^{m-2})\\
 u & C A b[l]^n & C A^2 q_j D^{m-1}\\
 p_y & C A D b[l]^n & C A^2 q_j D^{m-2}.
\end{array}
$$

中列是上述单远端递推，含 $x$ 的三点在 (2) 中至多 $C A b[l]$，所有近腿移动相对 $T$ 留有充分余量。右列后两行从 $2x$ 抽出两名伙伴，用 $C A^2 q_j$。首行写成 $2x-2t'+E''$，$E''$ 有 $m-1$ 对普通腿。再同 $x-t'$ 交换，从 $x$ 出发。到 $t'$ 的输出用 $K(x-t')\le M_{j+1}$ 及普通 Wick。到 $E''$ 中的负腿用 $C A^2 q_j$ 及另一份单远端带一枚双荷的 $C A b[l]D^{m-2}$，除以 $G(x-t')\asymp A$。逐行相乘后除以 $C(W)$ 即得 (5)。有界 $l$ 用 $b[l]\gtrsim1$，直接抽出 $2x$ 及伙伴即可。

重复 (3) 后的分格，得
$$
 \limsup_{\rm vol}\int\Big(\sum_{E'} p'_y\Big)^n\,d\nu
         \lesssim r^{3n} b^{n-1}(M_{j+1}a+A^2 q_j b).
$$
底格的 $C r^3 A^2 q_j$ 由 $r^{3n-3}b^n\gtrsim1$ 吸收。用 Hölder 及 (4)，
$$
 M_j\lesssim A^2 q_j^2+
    (A^2q_j)^{1-1/n}
        \big(q_j^{n-1}M_{j+1}+A^2 q_j^{n+1}\big)^{1/n}.
$$
故 $Z_j=M_j/(A^2 q_j^2)$ 满足 $Z_j\le C(1+Z_{j+1}^{1/n})$。从充分大的 $j$ 反向归纳即得 $Z_0\le C'$。这就证明 (1) 的第一式，第二式用轴向对数凸性给出的 $G(p)h_t^{4\rho}\lesssim g_{\lfloor t/4\rfloor}$。
