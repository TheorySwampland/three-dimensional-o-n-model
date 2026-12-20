# 有限桥的任意阶估计与磁窗普通链的交点

**研究稿，待复核。** 取三维零场最近邻铁磁 XY，$\beta=\beta_\chi$。用最大范数，$Q_R=\{|x|\le R\}$，$z_x=e^{\mathrm i\theta_x}$，$C(S)=\langle z^S\rangle$。没有上标时均为全空间自由极限。记
$$
 \begin{gathered}
 G(x)=C(x-0),\quad K(x)=C(2x-2\cdot0),\quad g(r)=G(re_1),\quad k(r)=K(re_1),\\
 X_R=\sum_{Q_R} G,\quad Y_R=\sum_{Q_R}K,\qquad
 a_R=X_R/R^3,\quad D_R=X_R^2/R^3.
 \end{gathered}
$$
取有限自由子图 $\Lambda$，边强可任意削弱到 $[0,\beta_\chi]$。用一份有向流，给定源 $u-v$，逐点均匀配对入出半边及外腿，开链访问次数 $L_x$ 计首尾和重复访问。写 $\mu_{uv}$ 为只除以真空配分的链测度，质量 $G^\Lambda_{uv}$，允许 $u=v$。

## 结论

存在只依赖模型的常数 $C$，使任意整数 $p\ge2$，任意有限端点和支于 $Q_R$ 的权 $h$ 满足
$$
 \boxed{\quad
 \int\left|\sum h_x L_x\right|^p d\mu_{uv}
 \le (Cp)^{Cp}\,g\!\left(\left\lfloor\frac{|u-v|}{Cp}\right\rfloor\right)
                 Y_R^{p/2}\|h\|_2^p .
 \quad}                                                              \tag{1}
$$

再设 $f\ge0$ 支于 $Q_R$，$M=\sum f_x z_x$，$\langle |M|^2\rangle_\Lambda=1$，
$\|f\|_\infty\le C_0/(R^3\sqrt{a_R})$。按概率 $\sum f_u f_v\mu_{uv}$ 独立抽两条链，各自保留原配对。设共同访问的不同点数为 $N$，只计 $Q_R$ 内，写
$$
    H_x=\langle z_x^2\bar M^2\rangle_\Lambda,\qquad
    P=\sum_{x\in Q_R}H_x^2=\mathbb E N .
$$
有仅依赖于模型与 $C_0$ 的 $C,\nu$，使
$$
 \boxed{\quad
       \mathbb E N^2\le C P Y_R\,[1+\log_+(D_R/P)]^\nu .
 \quad}                                                              \tag{2}
$$
这里 $\log_+t=\max(0,\log t)$。例如同窗的 $\mathbb P\{N>0\}\gtrsim (P/Y_R)[1+\log_+(D_R/P)]^{-\nu}$。原[普通链的单行估计](wirebubble.md#三维-xy-的荷二版本)和[荷二场矩](hardycharge.md)组合损失的是 $|Q_R|/P$ 的对数幂。式 (2) 将体积换成普通二点的末尺度量，可以比体积小很多。

下文还证明每个 $E\subseteq\Lambda$，$s=\lceil |E|^{1/3}\rceil\ge1$，整数 $p\ge4$，
$$
 \boxed{\quad
 \int\left(\sum_{x\in E} L_x\right)^p d\mu_{uv}
 \le (Cp)^{Cp} g\!\left(\left\lfloor\frac{|u-v|}{Cp}\right\rfloor\right)
                   (s^3 b(s))^p ,
 \quad}                                                               \tag{3}
$$
其中
$$
 b(s)=s^{-3/2}\max_{0\le i\le \lfloor\log_2 s\rfloor}
              2^{-(\lfloor\log_2 s\rfloor-i)/4} 2^{3i/2}\sqrt{k(2^i)}.
$$
式 (3) 与 $E$ 的直径及形状无关，并且不需要 $Y_s$ 来吸收重合标记。

## 在最长边断开欧拉路

对两个普通端 $u,v$ 及 $m\ge1$ 枚双荷 $x_i$ 的任意中性符号组合 $S$，令
$$
 d_i=1\vee\min\{|x_i-u|,|x_i-v|,\min_{j\ne i}|x_i-x_j|\}.
$$
将证明
$$
 C(S)\le (Cm)^{Cm}
       g\!\left(\left\lfloor\frac{|u-v|}{Cm}\right\rfloor\right)
               \prod_i b(d_i).                                        \tag{4}
$$
有限自由削弱图的同一矩由 Ginibre 单调性受左边控制。

先加强[普通端与双荷的欧拉路估计 (5)](eulermoment.md)中的一条边。若长距中心 $i,j$ 的中心距为 $d$，本地腿距分别为 $r_i,r_j\le d/64$，则
$$
 C(2x_i-u_i-2x_j+u_j)\lesssim
       b(r_i)b(r_j) g(\lfloor d/16\rfloor).
$$
在该式反射范数证明中只须把 $s=8\max(r_i,r_j)$ 改成 $s=\lfloor d/2\rfloor$。第一项用 $g(\lfloor s/4\rfloor)$，第二项用
$g(s-\max(r_i,r_j))^2/g(s)\le g(s-2\max(r_i,r_j))$，均满足所需上界。

作[同一辅助偶极展开](eulermoment.md#辅助偶极与最终留下的配对)，以 $u,v$ 为两个带标签的端中心，即使同点仍各占一个顶点。每个长距中心的本地距离仍是 $r_i=\lfloor d_i/M_*\rfloor$，$M_*=\lceil C_*(m+2)^4\rceil$，$C_*$ 充分大。短距中心照旧拆成两根普通腿。取出各长距中心的 $b(r_i)$ 后，图上连接任意两个中心、中心距为 $d$ 的边，都可按 $C g(\lfloor d/16\rfloor)$ 支付。普通配对用两端偏移均不超过 $d/M_*$。特别六点边刚已处理。若边由 $H_{ab}(x_i)$ 产生，两伙伴间距离至少为 $d/2$，故较远者距 $x_i$ 至少 $d/4$，较近者至少 $r_i$，用[短移 (1)](shortshift.md)。$d=0$ 用原来的同中心上界，重合位置的短距腿权始终为一。

两普通端为仅有的奇度顶点。在二者之间取不重复顶点的简单路，其长度至多 $m+1$。路上有一条边的中心距至少 $|u-v|/(m+1)$。**这条边不定向，单独以刚才的距离上界付费。** 其余路段分别从两个普通端向该边定向。余图每点偶度，沿回路定向。每个非端中心的入度仍为度数的一半，两个普通端均无入边。因此原来的分母全部抵消。计算打断本地偶极的排列时至多有一条普通边失去 $C/M_*$ 的额外小因子，只增加多项式代价。由[欧拉路计数](eulermoment.md#按欧拉路支付分母)即得 (4)。

对于 $m$ 个不同位置和整数 $p_i\ge1$，$\sum p_i=p$，同[有源次数估计](eulermoment.md#从任意多点到算子范数)用每处一枚异色切口及有源边指数矩，得
$$
 \int\prod_i L_{x_i}^{p_i}d\mu_{uv}
 \le (Cp)^{Cp} g(\lfloor |u-v|/(Cp)\rfloor)\prod_{i=1}^m b(d_i).         \tag{5}
$$
这一步先在有限图上将坐标外腿展开成带符号 Fourier 矩再以 (4) 放大，只需要全格上界。重复标签、指向最近邻的树和圈的求和也同所引证明，两个普通端都可以是固定树根。任意固定根 $w$ 都满足
$\sum_{x\in Q_R} b(1\vee |x-w|)^2\lesssim Y_R$。若 $|w|\le 4R$ 用固定倍率求和，若更远用 $b(t)\lesssim b(R)$ 对 $t\ge R$ 和 $R^3 b(R)^2\lesssim Y_R$。这证明 (1)。

## 任意集合

写 $n=|E|$，$F(E)=\int(\sum_E L_x)^p d\mu_{uv}$。取大整数 $B=\lceil C_1 p^{C_2}\rceil$，先设 $s\ge 2B$。按边长 $l=\lfloor s/B\rfloor$ 的半开格盒分割 $E$ 成 $E_j$。逐样本按 $L_x$ 权在 $E$ 上独立抽 $p$ 点，总量为零时不必抽。若有两点相距小于 $l$，或有抽样点距任一外端小于 $l$，这两种情形的并的概率至少为一半，则有某一盒占总量的 $1/(C p^2)$ 以上。这用并集界和任一半径 $l$ 小球最多交 $27$ 个盒。

余下样本上，总量的 $p$ 次方至多为分离有序组加权和的两倍。其期望以 (5) 估计，每点权 $b(d_i)\le C B^{7/4} b(s)$，故
$$
 F(E)\le (Cp^2)^p\sum_j F(E_j)
        +(Cp)^{Cp} g(\lfloor|u-v|/(Cp)\rfloor) (s^3 b(s))^p.
$$
若 $E_j\ne\varnothing$，$s_j=\lceil |E_j|^{1/3}\rceil\le l$，则
$$
 \sum_j\left(\frac{s_j^3 b(s_j)}{s^3 b(s)}\right)^p
     \le C^p \sum_j(s_j/s)^{5p/4}\le 8 C^p B^{3-5p/4}.
$$
因为 $\sum_j s_j^3\le 8n$，$p\ge4$，可取 $C_2,C_1$ 充分大使乘递推系数后至多 $1/2$。当 $s<2B$，用 (5) 及 $b(t)\lesssim1,\ b(s)\gtrsim s^{-7/4}$，直接展开即可，$B$ 仅为 $p$ 的固定次幂。以集合大小归纳证得 (3)。

## 在磁窗上切开

对每个 $x\in Q_R$，令 $J_x(y)$ 表示普通链首次访问 $x$ 以后（含当次）访问 $y$，没有访问 $x$ 时为零。由单访恒等式，$\Pr\{\text{访问 }x\}=H_x$。以下常数也允许依赖 $C_0$。对 $h\ge0$ 支于 $Q_R$，
$$
 \mathbb E\left(\sum_y h_y J_x(y)\right)^p
          \le a_R (Cp)^{Cp}Y_R^{p/2}\|h\|_2^p .                       \tag{6}
$$
确实，按[反读切开](stopcluster.md#切一条入边并保留两侧不同的限制)，左边至多为
$$
 \left(f_x+\frac{\beta_\chi}{2}\sum_{z\sim x}\sum_u f_u G^\Lambda_{uz}\right)
          \sum_v f_v\int\left(\sum_y h_y L_y\right)^p d\mu_{xv}.
$$
$f_x$ 项保留了从 $x$ 出发的桥。第一括号至多 $C\sqrt{a_R}$，用 $X_{3R}\le C X_R$。第二因子用 (1) 及
$$
        \sum_{v\in Q_R}g(\lfloor |x-v|/(Cp)\rfloor)
             \le C' p^3 X_R
$$
即得 (6)，这里按缩放后的整数壳计数，再用[反射位置比较](pointmirror.md)。同一单访的普通配对还给 $H_x\le(\sum f_u G^\Lambda_{xu})^2\le C a_R$。

以 $F_x(y)=\mathbb E J_x(y)$ 在 (6) 作测试权，并在 Hölder 的另一个因子中保留访问 $x$ 的指示。令 $p$ 为 $\max(2,\log(Ca_R/H_x))$ 向上取整，$H_x=0$ 的行跳过。由[单行估计 (4) 的证明](intersection.md)得
$$
                  \sum_y F_x(y)^2\lesssim H_x^2 Y_R
                       [1+\log(Ca_R/H_x)]^\nu.
$$
左边限于 $Q_R$。两种首访次序合并，按 $H_x^2/P$ 混合时 $\log(Ca_R/H_x)$ 超过
$\tfrac12\log(C^2 |Q_R|a_R^2/P)+t$ 的概率至多 $e^{-2t}$，从而得 (2)。

(1) 与 (3) 对削弱图无需另作有限尺寸假定。临界性由欧拉路估计的平滑荷比、短移反射及偶极隔离进入。对原图的等权磁窗，固定 $R$ 后在充分大的自由盒归一化即满足这里的 $C_0$ 条件。式 (2) 中 $P$ 正是[差方向相遇实验 (4)](encounter.md)中出现的融合平方和，然而二阶矩仍只对各自独立配对的链成立。
