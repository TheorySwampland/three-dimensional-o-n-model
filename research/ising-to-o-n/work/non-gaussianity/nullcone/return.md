# 从活动点出发的全部返程切口

**研究推导，待复核。** 把[钉点的总时间](../reconnect/pin.md#真实时间在钉点的分配)用作一根闭迹内部的时间。相对于这份闭迹过程，真实桥在原点各次返回处的密度只用一份归一化响应。结合[两场亲和度](probe.md#带局部场的亲和度)，这给出一个不含历时因子的估计。自选一枚真实停点以后，原桥在以后**每次回到该格点时**，同窗磁二点与停下时的值一致接近。返回之间允许有很长的游程。

## 根闭迹的时间

有限零场铁磁球面图，整数 $N\ge3$，$\alpha=N/2$。实际全色向量 $X_i=\sqrt{2q_i}\,s_i$，初始平方半径 $q_i>0$，记 $V_q(g,h)$ 为单色二点。按[普通桥时间](../traceaxis/active.md#普通链的绝对时间)取 $\mu^q_{ab}$，质量 $V_q(a,b)$。固定格点 $i$。取归一的 $i\to i$ 普通桥，总计在 $i$ 的时间为 $x q_i$。以 $K_i(x;q)$ 表给定这份总时间的桥概率，包括全部游程及停留，记末表为 $q(x)$，$0<x<1$。此处 $x$ 的密度是 $\alpha(1-x)^{\alpha-1}$。

给定 $x$ 在 $i$ 的各次停留中累计至 $yq_i$ 时切开，$0<y<x$。前段律就是 $K_i(y;q)$，给定前段后，后段是
$$
                  K_i\left(\frac{x-y}{1-y};q(y)\right).
$$
事实上，未归一的 $\mu^q_{ii}$ 按总时间 $s$ 分解时，密度是 $(1-s/q_i)^{\alpha-1}$。切开时前后两份密度相乘，恰给该密度。前段和后段在一次停留内部切开，前段的总根时间固定，后段的总根时间也固定。按各自除最后一个根停留以外的时间坐标直接作变量代换，切口在 $i$ 的零步停留也一样，Jacobian 为一。等价地，先在 $yq_i$ 处标记并积切口，再按两个总根时间取条件。固定有限图的密度公式允许在开区间按这些坐标取连续版本。故可用同一个过程读全部 $x<1$，初值为 $q$，读到一次完整游程的两端时按右连续取该游程结束后的表。任一紧子区间内几乎处处只有有限次这样的跳。

令 $\Gamma$ 为在剩余图上任取的一批指定普通桥，端窗非负，测度记 $\Pi$。以 $H_i(\Gamma)$ 表其中访问 $i$ 的桥数，$T_i=T_i(\Gamma)$ 为这些桥在 $i$ 的总停留。对任意可积的非负整路测试 $B$ 有
$$
 \boxed{\quad
   \mathbb E_K\int B\,d\Pi^{q(x)}
       =\int B
          \left(\frac{(1-xq_i/(q_i-T_i))_+}{1-x}\right)^{\alpha-1}
                             d\Pi^q .
       \quad}                                                       \tag{1}
$$
确实把指定桥先读完，额外的根闭迹仍须有固定的总根时间 $xq_i$，除回原来的密度即可。对只看哪些编号访问 $i$ 的测试，(1) 的乘子可换为
$$
                         (1-x)^{H_i(\Gamma)} .                       \tag{2}
$$
给定访问编号，$H_i=k>0$ 时，$T_i/q_i$ 服从 $\operatorname{Beta}(k,\alpha)$，见[钉点时间 (4)](../reconnect/pin.md#真实时间在钉点的分配)。在 (1) 中令 $u=T_i/q_i$，相应积分为
$$
  \frac{\int_0^{1-x}u^{k-1}(1-x-u)^{\alpha-1}\,du}
                   {(1-x)^{\alpha-1}\mathrm B(k,\alpha)}
                    =(1-x)^k .
$$
$k=0$ 时直接取一。对非负 $B$，(1) 的右边也不会超过初图积分。

## 磁二点和同点多荷

以下用非负终窗 $f$。记 $P(q)=V_q(f,f)$，$H(q)=\mu_{ff}^q\{T_i>0\}$，$c(q)=V_q(i,f)/q_i$，$z_j=(X_j^1+\mathrm i X_j^2)/\sqrt2$。按同一过程，以下都是非负鞅，
$$
 \boxed{\begin{gathered}
      P(q(x))-H(q(x)),\qquad \frac{H(q(x))}{1-x},\\
      \frac{\langle z_i^k\bar z_f^k\rangle_{q(x)}}
                                {k!\,q_i(x)^k}\qquad(k\ge1).
 \end{gathered}}                                                     \tag{3}
$$
第一行把一条 $f\to f$ 的桥分为不访与访问，第二行由 $k$ 条指定 $i\to f$ 桥必全访，$q_i(x)=(1-x)q_i$，再用 (2) 及切口相容性。特别第二行在 $k=1$ 就是 $c(q(x))$。还有
$$
    \mathbb E_K P(q(x))=P(q)-x H(q),\qquad
    H(q)=\frac{\alpha+1}{2q_i}\langle z_i^2\bar z_f^2\rangle_q
                          \le(\alpha+1)\frac{V_q(i,f)^2}{q_i}.
                                                                    \tag{4}
$$
后式用单桥访问的条件时间和[一访的同号界](../traceaxis/active.md#一访的矩阵)。即使在 $q(x)$ 上 $P$ 有正负两种路径变化，按根时间读仍是上鞅。

## 回到活动桥

取归一的真实桥 $i\to f$，$c(q)>0$。仍用在 $i$ 的累计时间比例 $x$，桥在该点的总时间比例记 $U$。则给定 $U=x$，从出发直到**末次离开 $i$ 之前**，包括末次在 $i$ 的停留，整份路径的律是
$$
 \boxed{\quad
                   \frac{c(q(x))}{c(q)}\,dK_i(x;q).
       \quad}                                                        \tag{5}
$$
$U$ 的边缘仍为 $\operatorname{Beta}(1,\alpha)$。若 $i$ 就是真实终点，前段取完整桥。

确实，把已选末次离开的前段接完时，需要乘
$$
           f_i+\tfrac12\sum_j J_{ij}
                    \mu_{jf}^{p}\{T_i=0\},
                 \qquad p=q(x).
$$
对任一 $p$，这恰是 $\alpha c(p)$。因为在 $i\to f$ 的未归一测度下，根总时间在零处的右密度为 $\alpha V_p(i,f)/p_i$。其中两次或更多停留的项在零处消失，只剩直接终止和第一步以后不再返回的项。零处极限可按[实际时间密度](../traceaxis/active.md#普通链的绝对时间)逐步列取，固定有限图其所有非根时间的单纯形及其余根停留的单纯形给阶乘尾。乘根闭迹密度再归一得到 (5)。

故在 $U\ge x$ 时只读到根时间 $x$，条件律也由 (5) 给出，因 $c$ 是鞅。可先独立抽 $U$，再用 $c$ 作密度改变根过程，最后只读到 $U$。在这份改变后的过程中 $1/c(q(x))$ 和 $P(q(x))/c(q(x))$ 分别为鞅和上鞅。只须取 $i$ 所在分量确有正终窗的情形，所有有限步表仍有正响应。

## 从根闭迹到真返程的统一二阶界

设 $q_j\le1$，每点入边强度和一致有界，常数可依赖该界及 $N$。将 $K_i$ 连同独立的 $U\sim\operatorname{Beta}(1,\alpha)$ 积分到 $U$，所得根闭迹概率记 $\mathbb Q$。则
$$
             \mathbb E_{\mathbb Q}\frac{c(q(U))^2}{c(q)^2}
                                \lesssim1.                          \tag{6}
$$
由[任意弱探针的相对二阶界](../overlap/relative.md#先不追求小量)以 $i$ 作两端、$f$ 作探针，有
$$
           \mathbb E_{\mathbb Q} V_{q(U)}(i,f)^2
                                 \lesssim V_q(i,f)^2 .
$$
右侧所引公式给出的全局有界结论无需小四点亏损。为去掉剩余根半径，用[活动点换元](../continuation/budget/response.md#消去任意固定次数的逆端点因子)的简化形式。固定步列，将所有在 $i$ 的停留减半。记旧余表为 $p$，新余表为 $r$，$r_i=(p_i+q_i)/2$。配分比因只动一颗星而有常数界，半径幂项只增。由 $Z(p)c(p)$ 关于 $p_i$ 的非负幂级数，$c(p)\lesssim V_r(i,f)/q_i$。逆 Jacobian 为 $2^{m_i}$，$m_i$ 是在 $i$ 的停留次数。

将触及 $i$ 的各边强度加倍。每次非末停留都有一枚出步，于是付掉 $2^{m_i-1}$。放开换元像集，余表中 $V_r(i,f)$ 在加倍前至多为加倍后值的常数倍，用配对分子非负及星上有界的配分比。根桥在新图的归一化常数仍为 $q_i/\alpha$，故用上面的相对二阶界于新图即可。最后初图 $V_q(i,f)$ 在加倍后至多增大常数倍。确实将 $q_i$ 增至四倍，再给每枚显式 $i$ 腿乘 $1/2$ 即实现同一改边。用[双窗导数 (1)](../returnpath/drift.md#结论)于 $V_q(i,f)$，得到其对 $q_i$ 的对数导数绝对值至多 $C_N/q_i$。积分即可。这证得 (6)。

## 任意弱响应时根闭迹上的磁方差

设 $P(q)\le K$，记
$$
      b=V_q(i,f)/\sqrt{q_i},\qquad P_x=P(q(x)),\quad P_0=P(q).
$$
对每个 $0<\theta<1$，
$$
       \mathbb E_{\mathbb Q}
              \sup_{0\le x\le U}|P_x-P_0|^2
                       \lesssim_{K,\theta} b^\theta .                \tag{7}
$$
在 $\mathbb Q$ 下尚未作 (5) 的改变。先证只取 $x=U$。以 $p=\delta_i/\sqrt{q_i}$ 作磁窗，固定一根实轴，$\mathcal P(v)$ 为实磁场 $v$ 的配分比，撇号表示 $q(U)$，$R_v=\mathcal P'(v)/\mathcal P(v)$。取
$$
                 A=p+s f,\qquad D=-p,\qquad 0\le s\le1 .
$$
对[磁场亲和度 (2)](probe.md#带局部场的亲和度)取微分端 $p$，记
$K_{uv}(B)=\int R_B\,d\mu_{uv}^q$。由 $A-D=2p+sf$，实磁化按所接磁腿展开，有
$$
 \begin{aligned}
   \int(\sqrt{R_A}-\sqrt{R_D})^2\,d\mu_{pp}^q
     &\le s\big[\sqrt{K_{pf}(A)K_{pf}(D)}-K_{pf}(A)\big]\\
     &\le s K_{pf}(D)/4\le b/4 .
 \end{aligned}                                                       \tag{8}
$$
$R_D$ 按每条桥重新计算。最后用 $u v-u^2\le v^2/4$ 及单腿交错。这里是改变大窗一侧，不能把大窗的总作用当作有界常数。

局部 $p$ 总作用有界，故 $R_D$ 有固定正底，$\mu_{pp}^q=\mathbb Q/\alpha$。记
$$
        L=\log\mathcal P(A)-\log\mathcal P(p)-\log\mathcal P(sf),
$$
$L'$ 同理。由[两场分开 (3)](probe.md#分开两份配分)，
$$
      |L|\lesssim b,\qquad |L'|\lesssim V_{q(U)}(p,f),
         \qquad |L|+|L'|\lesssim1 .
$$
最后一式直接用局部场有界。因 $R_{sf}=(R_A/R_D)\exp(L-L')$，(8) 及 (6) 前的相对二阶界给
$$
        \mathbb E_{\mathbb Q}
              |\sqrt{\mathcal P'(sf)}-\sqrt{\mathcal P(sf)}|^2
                                    \lesssim_K b.                    \tag{9}
$$
用到了 $\mathcal P(sf)\le\exp(Ks^2/2)$，由单轴根乘积。又对每个正整数 $k$，
$$
     \mathbb E_{\mathbb Q}\mathcal P'(sf)^k
            \le \mathbb E_{\mathbb Q}\mathcal P'(ksf)
            \le \mathcal P(ksf)\le e^{K k^2/2}.
$$
中间一步对配分正系数展开的每一批普通桥用 (1)。故由 (9) 和 Hölder，两配分之差的平方均值对任意 $\theta'<1$ 至多 $C_{K,\theta'} b^{\theta'}$。

要读二次系数，在变量 $s^2$ 上取节点 $0,\eta,\ldots,m\eta$，$m$ 固定，$m\eta\le1$。由 Lagrange 插值在零处求导，估计每份配分的一次系数时权的绝对值之和至多 $C_m/\eta$。因非负系数，$m$ 次以后的误差至多 $C_m\eta^m$ 乘该配分在 $s=1$ 的值。因此
$$
           \mathbb E_{\mathbb Q}(P_U-P_0)^2
              \lesssim_{m,K,\theta'} b^{\theta'}/\eta^2+\eta^{2m}.
$$
先取 $\theta<\theta'<1$，小 $b$ 时取 $\eta=b^{(\theta'-\theta)/2}$ 及充分大的固定 $m$，较大 $b$ 用原来的磁矩界。

最后，$\mathbb E_{\mathbb Q} H(q(U))\le H(q)\lesssim b^2$ 由 (3)–(4)，且 $H(q(U))\le P_U$ 有任意固定阶矩。所以 $\mathbb E_{\mathbb Q}H(q(U))^2\lesssim_K b$，用一、三次插值。给定 $U$，对 (3) 的前两个鞅分别用二阶极大不等式。第一个减去初值，第二个在取极大以前乘以 $1-U$ 只能控制末值附近，故另按下式处理。非负上鞅 $H(q(x))$ 的极大值超过 $z$ 的概率至多 $H(q)/z$。该极大值的高阶矩对 $U$ 平均也有界，理由如下。

固定 $U$，把 $[0,U]$ 分为 $1-x$ 在相邻二进值之间的各段，最后一段截断。在每段上用 $H(q(x))/(1-x)$ 的极大不等式，恢复 $1-x$ 至多付二倍，故三次极大矩受段末三次矩的常数倍控制。在任意确定的段末 $x$，后者由 $P_x$ 三次矩控制，按 (1) 及磁指数界一致有界。段数至多 $2+\log_2(1/(1-U))$，对 $U$ 平均有限。于是用上述弱一阶界与三次矩界积分，得到
$\mathbb E_{\mathbb Q}\sup_{x\le U}H(q(x))^2\lesssim_K b$。合并两项即得 (7)。

## 真实路段的用途

由 (5)–(7) 和 Cauchy，在 $i\to f$ 归一桥上有
$$
   \boxed{\quad
      \mathbb E_{if}\sup_{t:\ I_t=i}
                     |V_{q_t}(f,f)-V_q(f,f)|
                           \lesssim_{K,\theta} b^{\theta/2}.
     \quad}                                                         \tag{10}
$$
上确界包括停留内部和每次停留结束的左极限，按根过程取各个游程前后两端即可。该式对任意真实前缀停时后的活动点 $i$ 条件成立。没有假设该点以后仍有正的首根。

特别在[临界宽纪录](duration.md#结论)的条件下，任意由主桥挑出的单个真实停时 $\sigma$，对任意 $\epsilon>0$，
$$
   \sup_{\sigma\le t<\zeta:\ I_t=I_\sigma}
     |V_{q_t}(f,f)-V_{q_\sigma}(f,f)|
                             =O_{\Pr}(R^{-5/396+\epsilon}).
$$
确实当前方差在全程紧，且 $b\le c_\sigma=O_{\Pr}(R^{-5/198})$。先限制这些已在停时知道的量再用 (10)。即使从该停点到重访用了很长的真实时间，结论也不变。这一式可以同时用于任给的 $o(R^\lambda)$ 个预先列出的停法所选点，要求误差幂相应减小，$0<\lambda<5/396$。这里不对一条路上的全部格点同时取并，也未控制不再回到旧停点的路段。
