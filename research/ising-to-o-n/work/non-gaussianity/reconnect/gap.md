# 跨越没有纪录的区间

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，固定有限整数 $N\ge3$，先送热力学极限。沿用[从外窗向内选壳](backward.md)的 $z,G(x)=V(0,x),g_R=G(Re_1),b_R,c_R,\epsilon_R,I_R,\mathcal H_R,a_k(h),m_k(R)$。以下只用固定整数 $k\ge2$。可将 $\mathcal H_R$ 的高度常数 $C_*$ 固定得充分大，除原有固定窗外，还允许一份支在开环带正第一轴附近小盒内的光滑非负归一窗。

## 没有中间条件的一步

对充分大的二进半径 $r\le s$，只要 $\epsilon_r+\epsilon_s$ 充分小，就有
$$
   \boxed{\qquad
        1+\log\frac1{m_k(s)}
              \ \lesssim_k\ \frac sr\left(1+\log\frac1{m_k(r)}\right).
     \qquad}                                                       \tag{1}
$$
不需要磁场 Wick 性、任一端的二荷纪录或中间尺度上的假设。特别地，隔 $l$ 个二进尺度直接跨越时，**负对数**至多放大 $C_k2^l$。这个估计没有给出跨长段的常数比较。

记
$$
  K_k(x)=\langle z_0^k\bar z_x^k\rangle,\qquad
  B_k(t)=K_k(te_1).
$$
整数 $t\ge1$。在有限图给定平面以外各分量，应用[整数电荷的二次幂下界](../../embedding/charge-axis.md#整数电荷的二次幂下界)于剩余的条件 XY 模型，再用 $0\le |z|\le1$ 和 Jensen 不等式，可得下式左边。右边用固定一侧标签后另一侧的同号 Rayleigh。取极限，
$$
               G(x)^{k^2}\le K_k(x)\le k!G(x)^k.                   \tag{2}
$$
$B_k(t)$ 由正转移不增且对数凸。取开环带内一点 $v e_1$，固定 $0<d<\min(a/10,v/10)$，$a$ 是内半径比例。置 $r_R=\lfloor dR\rfloor$。本节所需的端点比较为
$$
   q_k(R):=\frac{B_k(r_R)}{g_R^k},\qquad
   m_k(R)\lesssim \sqrt{q_k(R)},\qquad
                 q_k(R)\lesssim m_k(R)^\alpha                      \tag{3}
$$
其中 $\alpha>0$ 固定。对数的常数只依赖固定几何、模型及 $k$。$q_k(R)\lesssim1$ 由 (2) 及 $\epsilon_R$ 充分小保证。$m_k(R)\le1$ 由同号 Rayleigh 和归一得到。

第一项估计只需取一份支在 $v R e_1$ 附近小盒的归一窗，关于面 $x_1=r_R/2$ 反射 Cauchy。原点 $k$ 枚的反射平方是 $B_k(r_R)$。窗与镜像的支撑隔开正比 $R$，其反射平方至多 $C g_R^{-k}$，因为每个普通二点至多 $C g_R$，窗一次范数至多 $C/g_R$。

## 从一份厚窗得到一批小点

在有限支撑非负窗上，$a_k(h)^{1/k}$ 是凹的一次齐次函数。事实上按[两组平面源](../../continuity/cone-source.md#两个独立荷源及定向作用)固定 $k$ 枚正腿后，所得负源的齐次多项式实稳定，热力学极限保持此性质。任取严格正窗 $h$、实方向 $p$，$F(t)=a_k(h+tp)$ 只有实根。可先考察 $a_k(p+th)$，再将变量取倒数。按 $k$ 个根参数的 Cauchy 不等式，
$$
               F(0)F''(0)\le (1-1/k) F'(0)^2 .
$$
故所述凹性成立，由连续性到达正锥边界。这样任何 $h\in\mathcal H_R$ 都有
$$
   (k!\,a_k(h))^{1/k}
            \ge \sum_{y\in I_R} g_R h(y)
                          \left(\frac{K_k(y)}{g_R^k}\right)^{1/k}.
                                                                    \tag{4}
$$
这里用的是一次齐次凹函数的超可加性。由 $V(0,h)=1$ 及环带上 $G(y)\lesssim g_R$，权 $g_R h$ 的总质量有正下界，高度至多 $C_*R^{-3}$。因此至少 $\delta R^3$ 个格点有
$$
               f_R(y):=K_k(y)/g_R^k\le C\,a_k(h),
$$
其中 $\delta>0$ 一致。只保留所有反端重合的单项会损失 $R$ 的幂，这里用 (4) 避开这一损失。

## 从一批小点到轴值

取固定闭环带 $d/2\le |x|\le 2(b+1)$。当 $y/R$ 在此环带，$f_R$ 沿每个坐标方向在 $y$ 处都可插值为半径 $\eta R$ 复圆盘上的全纯函数，其模至多 $C$，$\eta>0$ 固定。具体取 $y$ 的最大坐标为正时间，使用[联合谱锥](../../ward/flux/cone.md#联合谱的下界)的延拓，模型的适用性同[整词平移](../plateau/spread.md#整体平移)。对时间或横坐标的复平移预留正比时间，所余乘子模至多一，插值上界为 $B_k(\lfloor d'R\rfloor)/g_R^k$，$d'>0$ 固定充分小。由 (2) 及 $g_{\lfloor d'R\rfloor}\lesssim g_R$ 得一致界。此处及前文所有有限个固定倍率的普通轴值比较都可由预先取 $\epsilon_R$ 充分小保证。

记录一个格点插值估计。在长 $L\asymp R$ 的坐标格段上，$L\le\eta R/8$，若至少 $\delta' L$ 个格点的函数值绝对值至多 $u$，则全段格点上有
$$
              |f_R|\le C_{\delta'}(u+e^{-\gamma R})^{\gamma'}
                                                                    \tag{5}
$$
其中 $\gamma,\gamma'>0$ 固定。的确对 $1\le n\le c_{\delta'} L$，可以从这些点中按顺序等间隔地抽取编号，得 $n+1$ 个位置，间距至少 $\delta'L/(4n)$。其 Lagrange 插值在全段的绝对值至多 $C_{\delta'}^n u$，因为第 $j$ 个分母的模至少为 $(\delta'L/(4n))^n j!(n-j)!$。用以左端为心、半径 $\eta R/2$ 的圆周积分估计余项，至多 $C2^{-n}$。选 $n$ 为 $\log(1/u)$ 的充分小固定比例，截在上述范围，便得 (5)。$u$ 不小时直接用一致上界。

在边长 $L$ 的格立方体上，若有固定正比例的格点满足此小值条件，先取含固定正比例好点的一批第一坐标行，按 (5) 得到这些行上的完整上界。再从这些行的两个剩余坐标中找固定正比例的第二坐标列，逐列应用 (5)，最后对第三坐标应用同一估计。这样 (5) 对整个立方体成立，常数与指数允许改变。

用固定有限个上述立方体覆盖 $I_R$ 和 $r_R e_1$，使各立方体均在所取较大环带内，且通过体积为固定正比例的相交部分连通。这可先在连续环带内取有限覆盖及连接路径，再在放大 $R$ 后取整。由 (4) 至少一处立方体有固定正比例的小点。沿交叠的立方体逐次应用 (5)，即有
$$
                    q_k(R)\le C(a_k(h)+e^{-cR})^\alpha .
$$
用[角流下界](../twoplane/current.md#结论)及 (2) 有 $g_R\gtrsim b_R\gtrsim R^{-3}$，故 $q_k(R)\ge g_R^{k^2-k}$ 不小于固定负幂。可吸收指数余项，再令 $h$ 取极小窗，得到 (3)。

## 对数凸的使用

设 $r'_r=\lfloor r_r/2\rfloor$。由轴向对数凸，
$$
 \log\frac{B_k(r_r)}{B_k(r_s)}
   \le \frac{r_s-r_r}{r_r-r'_r}
                    \log\frac{B_k(r'_r)}{B_k(r_r)}
   \lesssim \frac sr \left(1+\log_+\frac1{q_k(r)}\right).
$$
末步用 $B_k(r'_r)\lesssim g_r^k$。因 $g_s\le g_r$，右边也上控 $\log(q_k(r)/q_k(s))$。由 (3)，$1+\log_+ (1/q_k)$ 与 $1+\log(1/m_k)$ 两面可比，这就证明 (1)。

## 按缺少二荷纪录的次数计费

采用[递减磁振幅](../arrival/radial.md#结论)的 $R_j=2^j,\ a_j=R_jg_{R_j},M_j$，这里下标 $j$ 只用于尺度，$m_k(R)$ 的 $k$ 仍为固定荷数。写
$$
  u_j=c_{R_j},\quad \delta_j=1-M_{j+1}/M_j,\quad
  L(x,y)=\log(M_x/M_y),\quad H_j=1+\log(1/m_k(R_j)).
$$
固定 $1<\rho<3/2$ 和 $C_0\ge1$。若 $b_l\le C_0(R_j/l)^\rho b_{R_j}$ 对所有 $1\le l\le R_j$ 成立，称 $j$ 合格。令 $D(x,y)$ 为 $[x,y]$ 内不合格下标的个数。则有
$$
 \boxed{\qquad
     \log\log(3+J)
          \ \lesssim\ 1+D(0,J)+L(0,J)
                       \qquad(J\ge1).
     \qquad}                                                       \tag{6}
$$
特别，若 $D(0,J)\lesssim 1+L(0,J)$，即使普通磁振幅有无穷多个固定比例的突降，[逐级慢变时的双对数幂](../summable/logarithm.md#结论)仍成立。此处没有证明这一不合格次数上界。另有一个只用一对端点的计数式。取 $\tau>0$ 充分小，称充分晚、合格且 $\delta_j\le\tau$ 的下标为好点。则对任意好点 $x\le y$，
$$
 \boxed{\qquad
   H_y \ \le\
     \exp\{C[1+D(x,y)+L(x,y)]\}
            [H_x+\log_+(u_x/u_y)] .
       \qquad}                                                      \tag{7}
$$
式 (7) 对每个固定 $k$ 成立，式 (6) 只用 $k=4$。

### 每一段的代价

取 $\eta,\xi,\tau>0$ 足够小。对于连续的一段好点，从段首 $t$ 开始，选第一个 $j>t$ 使
$$
             L(t,j)\ge\xi
               \qquad\text{或}\qquad u_j\le (1-\eta)u_t .
$$
只在这段好点里选取。若有，就以 $j$ 为下个起点；若无，就用这段好点的末端作最后一步，称为余段。长度零的余段忽略。每一完整步及余段均有
$$
          H_i\le H_t+C\quad(t\le i\le j),\qquad L(t,j)\le C .
                                                                    \tag{8}
$$
每一完整步还有
$$
                   L(t,j)\ge c/\log(2+j-t).                         \tag{9}
$$

核对统一性。只要两端合格且 $\delta_t+\delta_i+L(t,i)\to0$，就有 $a_i/a_t\to1$，两端有牛顿核及磁场 Wick 四点，由[递减列 (2)](../arrival/radial.md#结论)给出。此时 $\limsup u_i/u_t\le1$，有界步数用[二荷余核消失](../plateau/selector.md)，无界步数用[两尺度的二荷比](../arrival/ratio.md#结论)。同样，当 $|u_i/u_t-1|$ 也趋零时可以使用[反向比较 (2)](backward.md#单步比较)。有界步数的反向比较不需两种比值接近。这里的 Wick 只限于所取的两端，见[所用 Wick 条件的范围](../summable/tower.md#所用-wick-条件的范围)。用反证先固定反向比较允许的误差，再取 $\eta$ 小于此误差，继而取 $\xi,\tau$ 足够小，就得到 $i<j$ 时 $H_i\le H_t+C$。余段包括右端。完整步的最后一个好点用 $j-1$ 到 $j$ 的有界步数比较即可，$L(t,j)\le\xi-\log(1-\tau)$。若 (9) 失败，必可取 $t\to\infty$ 且 $L(t,j)\log(2+j-t)\to0$，于是必须由 $u_j$ 的下降结束，由[相对整段估计 (4)](../arrival/relative.md#对二荷轴值的用途)矛盾。该处的 $1/2$ 可改为 $1-\eta$，推导见[每段下降的代价 (6)](../summable/logarithm.md#两种变化用同一批区间)。

相邻两段好点之间若有 $l\ge1$ 个坏点，前段末端 $t$、后段首点 $j=t+l+1$，便有
$$
                H_j\le C 2^l H_t,\qquad L(t,j)\lesssim 1+l .
                                                                    \tag{10}
$$
第一式用 (1)，第二式用 $M_i/M_{i+1}\lesssim1$。这里不读中间任何一处的二荷或四荷。

### 两端之间的响应

在 $[x,y]$ 划分如上。坏点个数 $B\le D(x,y)+L(x,y)/\tau$，余段至多 $B+1$ 个。满足 $L(t,j)\ge\xi$ 的完整步至多 $L(x,y)/\xi$ 个。其余完整步每步使 $\log u$ 下降固定正量。任意两个好点 $i\le j$ 都有 $u_j\le C u_i$，由[普通增长 (1)](../twoplane/regular.md#结论)取任一 $3/2<\rho'<3$。因此在余段、以磁振幅下降结尾的完整步及坏点间隙上，$\log u$ 最多各恢复一个固定量。总完整步数至多
$$
                C[1+B+L(x,y)+\log_+(u_x/u_y)] .
$$
用 (8)、(10)，所有加法的费用可先相加，再乘全部间隙的放大系数，得到 (7)。

### 用四荷接触控制步数

取 $k=4$。若好点有限，坏点数的估计已给 (6)。否则从第一个好点 $j_0$ 开始，在 $[j_0,J]$ 上上述划分。构造一个不减上界 $T$，初值是充分大的固定常数，以覆盖 $H_{j_0}+1+L(0,j_0)$。在每一完整步或余段令 $T\mapsto T+C_1$，在长 $l$ 的坏点间隙令 $T\mapsto C_1 2^l T$。由 (8)、(10)，选择 $C_1$ 充分大，可保证到达每一好端点 $j$ 后的 $T$ 满足
$$
    H_i+1+L(0,i)\le T\quad(j_0\le i\le j,\ i\text{ 好}),
     \qquad \#\{j_0\le i\le j:i\text{ 坏}\}\le T.
$$
只要 $\tau$ 充分小，在好点 $a_i\asymp M_i$。由[四荷接触 (1)](../summable/third.md#结论)按[宽窗下界](../summable/logarithm.md#对每个右端点使用接触和)求和，
$$
               \sum_{i\ \text{好}}\frac{M_i^8 m_4(R_i)^2}{\sqrt i}
                                  <\infty .
$$
故在每个上述端点均有 $\log(2+j)\lesssim T$。确实若 $j/2\le j_0+T$ 已足够，否则至少有 $j/2$ 个好点，每项至少 $c e^{-C T}/\sqrt j$。

现在看 $\log T$ 的增加。在一完整步 $[t,j]$ 内，终值 $T$ 与起值可比，故该步 $\log T$ 的增加由
$$
                C/T\lesssim1/\log(2+j)\lesssim L(t,j)
$$
支付，末步用 (9)。余段每段最多付常数。长 $l$ 的间隙由 $Cl$ 支付。因此到最后一个好点时 $\log T\lesssim 1+D(0,J)+L(0,J)$。从该点到 $J$ 的尾段只含坏点，长度也至多 $D(0,J)+L(0,J)/\tau$，与前式及 $\log(2+j)\lesssim T$ 合并便有 (6)。
