# 真实荷比下两侧同号腿的统一尺度代价

**研究推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$。使用[两侧裂腿](envelope.md)的 $C(P),G_{uv},K(v),a_s,r(p,q)$，$r(p,q)=1+|p-q|_\infty$。以下不要求二荷盒和次幂增长。固定 $3/2<\rho<3$，在二进半径 $s$ 记
$$
 A_s=\max_{2^j\le s}(2^j/s)^\rho a_{2^j},\qquad
 B_s=\max_{2^j\le s}(2^j/s)^\rho\sqrt{K(2^j e_1)},\qquad
 \Theta_s=\max_{2^j\le s} A_{2^j}/B_{2^j}.
$$
任一实半径 $\ge1$ 向下取到二幂。以下常数只依赖模型与 $\rho$。由[历史比 (2)](../drift/ratio.md#任意前两尺度的单向界)及滑动红外，
$$
 \Theta_s\asymp A_s/B_s,\qquad
      A_l/A_s\lesssim s/l,\qquad
      1\le\Theta_l/\Theta_s\lesssim(l/s)^{\rho-1}
                                       \quad(l\ge s).               \tag{1}
$$
这里 $A_l/A_s$ 也至少为 $c(s/l)^\rho$。又有 $\Theta_l\gtrsim l^\delta$，某个 $\delta>0$。确实以 $b_u=\sqrt{K(ue_1)}$ 记真二荷，由[严格荷比](../drift/power.md)，$b_u\lesssim u^{-\eta}a_u$。在 $u\ge l^\epsilon$ 的指标取此界，在较早处直接用 $(u/l)^\rho b_u\lesssim l^{-\rho(1-\epsilon)}$，以[严格三半下界](../growth.md)的 $A_l\gtrsim l^{-3/2}$ 除回，取 $\epsilon$ 充分小。

## 定向两端

置 $g(s)=G(0,se_1)$，$P(v)$ 为原点出发的普通无限臂的一访。对 $p\ne0,\ t=|p|_\infty$，令
$$
     h_t=1+\log\frac{g(\lfloor t/4\rfloor)}{g(6t)},\quad
     T=c_0 t/h_t^2,\quad W=G(0,p).
$$
取足够小的固定 $c_0$。则
$$
 \boxed{\qquad
     P(p)+\sqrt{K(p)}
           \lesssim W/\Theta_{\max(1,T/1024)}
           \lesssim W h_t^{2(\rho-1)}/\Theta_t .
       \qquad}                                                      \tag{2}
$$
这是[任意方向的荷比](../../large-charge/directionalratio.md)从 $\rho<2$ 到 $\rho<3$ 的延伸。给出需要更换的两个矩估计。取固定奇整数 $m\ge3$，满足 $m(3-\rho)>3$。记 $H_{uv}(x)=C(2x-u-v)$。

首先对 $d=|u|_\infty\ge1,\ |w-p|_\infty+2d\le T$ 有
$$
                         H_{uw}(0)\lesssim W B_d .                 \tag{3}
$$
沿用该文[远端保留同方向](../../large-charge/directionalratio.md#远端保留同方向的二点值)的三次反射。$G(0,w)\asymp W$，$s=\lfloor d/1024\rfloor$，$E_s=\{y:s\le|y|_\infty<2s\}$。有界的 $d$ 直接用 Wick，否则该处反射只需 $\sqrt{K(\lfloor s/8\rfloor e_1)}\lesssim B_d$，给出
$$
   H_{uw}(0)\lesssim W B_d+
          s^{-6}\sum_{y\in E_s,\ z\in w+Q_{8s}} H_{0z}(y).
$$

令 $U$ 是 (3) 中比值 $H_{uw}(0)/(W B_d)$ 对全部准许 $u,w$ 的上确界与一的最大值，固定 $p$ 时有限。取 $0$ 到 $z$ 的第一实色开链，对 $z\in w+Q_{8s}$ 求和并除以 $s^3 W$。总质量一致有界。在 $y$ 的接合数除以 $2+2d_y$ 所得份额记作 $P_y$，$d_y$ 为该点全部接合数，按[实色标记](../../large-charge/orderhit.md#单链的次序恒等式)有未归一积分 $H_{0z}(y)/8$。

对 $E_s$ 中互距至少 $l$、直径至多 $s/32$ 的 $m$ 个位置，沿用[单个远腿的多标记估计 (4)](../../embedding/association/residence-power.md#奇数个标记)，在上述混合测度上有
$$
             \int\prod_{i=1}^m P_{y_i}
                            \lesssim U B_d^m (s/l)^{m\rho}.          \tag{4}
$$
所有此类式子可先用固定位置在自由盒的积分上极限。说明替换。该文的每一枚双荷付 $C B_d(s/l)^\rho$。唯一远普通腿从 $z$ 出发，和任一近点 $a$ 的二点至多 $C W$。若它是某个双荷的最后两位伙伴之一，则所用
$$
       H_{az}(a')\le U W B_{|a-a'|}
                  \lesssim U W B_d(s/l)^\rho .
$$
确实近点 $a,a'$ 包括辅助点都在 $Q_{4s}$ 中，互距至少固定比例的 $l$，且 $|z-a'-p|+2|a-a'|\le |w-p|+28s\le T$。故[单远腿递推](../../large-charge/onefar.md#固定倍率和多标记比较)里近普通腿仍赋权 $\sqrt{g(\lfloor l/M\rfloor)}$，远普通腿只需 $C U W/\sqrt{g(\lfloor l/M\rfloor)}$，$M$ 足够大固定。只出现一次 $U$。有界 $l$ 用远腿的一次 Wick 及 $B_d(s/l)^\rho\gtrsim1$。

按该文[选择阶数后分格](../../embedding/association/residence-power.md#选择阶数后分格)，(4) 给出 $\int(\sum_{y\in E_s}P_y)^m\lesssim U(s^3 B_d)^m$。增量的尺度幂为 $m(3-\rho)-3>0$，底层由 $B_d\gtrsim d^{-\rho}$ 支付。反射式第二项因而至多 $CW B_d U^{1/m}$。由 $U\lesssim1+U^{1/m}$ 得 (3)。

令 $S_j=2^{-j}T/1024$，$q_j=1/\Theta_{\max(1,S_j)}$，$j\ge0$。若 $S_j\ge1$，取达到 $A_{S_j}$ 的二进半径 $r$，置 $a=a_r,b=B_r$。则
$$
          b/a\lesssim q_j,\qquad
          a_l\lesssim a(r/l)^\rho\quad(1\le l\le r),
          \qquad g(c r)\asymp_c a\quad(c>0\text{ 固定}).
                                                                    \tag{5}
$$
第一式用 $B_{S_j}\ge(r/\lfloor S_j\rfloor_2)^\rho B_r$ 和 (1)，$\lfloor\cdot\rfloor_2$ 向下取二进半径。末式因普通历史还有 $3-\rho>0$，取足够小的固定内盒并用轴值对数凸外推。$S_j<1$ 或所取 $r$ 有界时 $q_j$ 有正下界。用 $j=0$ 时所取的 $r$，按[无限臂三角 (7)](../../large-charge/directionalratio.md#内半径和一访)在 $re_1$ 处分解，用 (3) 及[无限臂上界 (1)](../../embedding/association/residence-power.md#结论)，有
$$
            P(w)\lesssim W q_0\qquad(|w-p|\le T/2).
$$
故任意 $x-u,x-v\in p+Q_{T/2}$ 时 $H_{uv}(x)\lesssim W^2 q_0$。

## 补齐另一侧的真二荷

置 $M_j=\max\{K(w):|w-p|\le(1-2^{-j})T/4\}$。固定 $j$ 取上节的 $r$，可只考虑 $r$ 足够大的情形。在[局部最大值的递推 (9)–(11)](../../large-charge/directionalratio.md#局部最大值的递推)使用 $W,a,b,q_j$。其几何只用 $r\le S_j$、(5) 及刚证的两项三点上界。取该文的 $x$，$u=2re_1,v=0$，$D_r=\{y:\epsilon r\le |y|\le 2\epsilon r\}$，$\epsilon>0$ 充分小。按 $u$ 到 $v$ 的第一实色开链上一次 $x$ 接合作加权标记得 $\nu$，标记后的接合份额为 $P'_y$。则
$$
 \begin{gathered}
     M_j\le K(x-y)\le M_{j+1}\quad(y\in D_r),\qquad
      \int d\nu\lesssim W^2 q_j,\\
      a M_j\lesssim W^2 q_j b+
                         r^{-3}\int\sum_{y\in D_r}P'_y\,d\nu .
 \end{gathered}                                                       \tag{6}
$$

对互距至少 $l$ 的 $m$ 枚近标，$1\le l\le\epsilon r$，置 $a[l]=a(r/l)^\rho,\ b[l]=b(r/l)^\rho$。有
$$
        \int\prod_{i=1}^m P'_{y_i}\,d\nu
          \lesssim b[l]^{m-1}
                     \left(M_{j+1}a[l]+W^2 q_j b[l]\right).         \tag{7}
$$
具体地，按[任意奇数次近访 (4)–(7)](../drift/visits.md#一条辅助远边和-n-1-枚短偶极)用 $n=(m+1)/2$，短偶极轴值 $D=g(\lfloor l/M\rfloor)\lesssim a[l]$。所用两表为
$$
   S=2x-2\sum_{y\in I}y+2\sum_{z\in J}z-u+v,\qquad
   Q=x-w+\sum_{y\in I\setminus\{w\}}(p_y-y)
$$
其中 $I,J$ 是近标顺序的奇、偶位置表，$w\in I$，$p_y$ 是 $y$ 旁的短偶极另一端。$C(Q)\gtrsim W D^{n-1}$，因唯一远腿与所有近点的普通二点都可比于 $W$。从差荷 $x$ 交换，原文三行改成
$$
 \begin{array}{c|cc}
     t & C(S-x+t)& C(Q+x-t)\\ \hline
     t\in I & C W D b[l]^{m-1}
       & C(M_{j+1}D^{n-1}+W^2q_j b[l]D^{n-2})\\
     t=u & C W b[l]^m & C W^2 q_j D^{n-1}\\
     t=p_y & C W D b[l]^m & C W^2 q_j D^{n-2}.
 \end{array}
$$
中列对单远腿的三点用 (3)，与 (4) 的递推相同。右列首行再与 $x-t$ 交换，直接配回时的 $K(x-t)$ 用 (6)，余项三点分别用 $W^2 q_j$ 和 (3)。余两行直接从 $2x$ 抽两位伙伴。各行乘起除以 $C(Q)$ 即得 (7)，有界 $l$ 则直接用 $W^2 q_j$ 与 $b[l]\gtrsim1$。

同一分格给
$$
   \int\left(\sum_{D_r}P'_y\right)^m d\nu
         \lesssim r^{3m} b^{m-1}(M_{j+1}a+W^2q_j b).
$$
底层至多 $C r^3 W^2 q_j$，由 $r^{3m-3}b^m\gtrsim1$ 即可。用 Hölder 代回 (6)，由 $b/a\lesssim q_j$ 及 $q_{j+1}\lesssim q_j$，对 $Z_j=M_j/(W^2 q_j^2)$ 得
$$
                   Z_j\lesssim 1+Z_{j+1}^{1/m}.
$$
固定 $p$ 后充分大的 $j$ 有 $S_j<1$，可用复 Wick 终止，反向归纳得 $Z_0\lesssim1$。这就证明了 (2)。
