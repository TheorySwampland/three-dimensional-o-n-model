# 取平面内的三根腿检测三荷

三维最近邻铁磁 XY 的零场自由态，$\beta_\chi\le\beta\le\beta_m$。沿用[大信号的尺度密度](peak.md)的记号。写 $k_m(r)=c(mo-mre_1)$，$o=0$ 读作原点的单位荷，$g=k_1,\ k=k_2$。令
$$
     \overline g_R=X_R/R^3,\qquad r_j=2^j,\qquad
     V_j=r_j^3\sqrt{k_3(r_j)g(r_j)},\qquad
     w_j=r_j^3 k(r_j).
$$
总有 $V_j\le w_j$。确实取[带背景开迹](../../switch/background.md#定理)的背景为 $2o-2r_j e_1$，两个方向的核之积至多为一，即 $k_3(r_j)g(r_j)\le k(r_j)^2$。称 $j$ 为磁纪录若 $X_{r_j}/r_j^\rho$ 创历史纪录，允许平手。下文固定 $1<\rho<3/2$，例如 $5/4$。

## 结论

假设[全尺度 Wick 及次幂荷二盒和 (1)](peak.md#结论)。若
$$
          \limsup_{R\to\infty} \log_R X_R>3/2,                       \tag{1}
$$
则存在固定 $a,\varepsilon,c>0$ 和一列 $n\to\infty$，在 $[a n,(1-a)n]$ 内至少有 $c n$ 个指标 $j$ 同时满足
$$
 \boxed{\qquad
    g(r_j)\ge r_j^{-3/2+\varepsilon},\qquad
    V_j\ge 2^{-o(n)},\qquad
    \frac{k_3(r_j)g(r_j)}{k(r_j)^2}\ge 2^{-o(n)} .
 \qquad}                                                         \tag{2}
$$
小量在所选指标上一致。特别是这批指标必有 $k(r_j)=r_j^{-3+o(1)}$ 及 $k_3(r_j)=r_j^{-6+o(1)}/g(r_j)$。若要以三荷的额外衰减排除 (1)，只需在 $g(r)\ge r^{-3/2+\varepsilon}$ 的部分证明上式中最后一个比值有某个严格负幂的上界，允许例外指标的上密度为零。这里没有假设或得到有界非零的饱和常数。

## 有限异根损失

任取四个互异标签 $o,z,x,y$，有
$$
     G(x)G(y-z)
       \le c(o+z-x-y)+C\sum_w G(x-w)c(3w-o-z-y).                      \tag{3}
$$
先取从 $o$ 到 $x$ 的普通有限链，按时间读取 $F_{zy}=p_zp_y G^p(z,y)$ 的下降，余半径 $p_v=\sqrt{1-T_v}$。初值是 $G(y-z)$，末值的期望乘 $G(x)$ 是荷表 $o+z-x-y$ 中指定 $o$ 腿接到 $x$ 的贡献。与[有限端异根损失 (1)](finite-loss.md#有限端)相同，下降在 $w$ 的贡献为
$$
 G(w)\mathbb E_{ow}[F_{wx}\partial_{q_w} F_{zy}],\qquad q_v=p_v^2 .
$$
用 $F_{wx}\le p_w G(x-w)$ 及[同图合并 (4)–(6)](three-loss.md#同图内再放两枚荷)，键导数的余荷 $w+v-z-y$ 与反读的桥 $w-o$ 合并，再从邻点 $v$ 移至 $w$，便给 (3) 的单项上界。$w=z$ 或 $w=y$ 时还要计端点导数。以 $w=z$ 为例，消去分母后至多为
$$
         \tfrac12 G(x-w)G(w)\mathbb E_{ow}[p_y G^p(w,y)].
$$
仍按该处 (5)–(6) 补一枚 $p_w$，插入 $w-y$，得 $C G(x-w)c(2w-o-y)$，恰为 (3) 的单项。$w=o$ 的前桥为带标签根闭迹。无限格可先对固定的桥和切口用自由极限，再对非负损失求和，见[实际时间展开](three-loss.md#按实际时间展开)。

还将使用不含三荷二点的逐点界
$$
                c(3w-u-v-z)\le
                  4\sum_{\rm cyc}G(w-u) A(w-v) A(w-z).               \tag{4}
$$
事实上由[背景矩阵 (2) 的逐项非负性](../../switch/background.md#同时对所有端点的矩阵不等式)，
$$
         G(w-u)c(3w-u-v-z)\le H_{uv}(w) H_{uz}(w).
$$
从三个标签中选 $u$ 使 $t(w-u)=A(w-u)/G(w-u)$ 最小，再用[同号交换三角式 (3)](three-shell.md#不同根的一次损失)即得 (4)。

## 平面上的窗口

设 $s<t$ 均为磁纪录，$L=r_s,\ R=r_t,\ x=R e_1,\ y=-R e_1$。取
$$
      S=\{z: z_3=0,\ L/8\le |z|\le L/4\}.
$$
则存在固定 $c_1>0$，使只要 $t_t^*\le c_1 t_s^*$，就有某个 $z\in S$ 满足
$$
                  g(R)^2\lesssim\sum_w G(x-w)c(3w-o-z-y).             \tag{5}
$$
确实，$G\asymp\overline g_L$ 在任意固定倍率的 $L$ 壳上，$R$ 处同理，依旧由磁纪录及轴向对数凸性。并且
$$
               \sum_{v_3=0,\ |v|\le L}G(v)\ \lesssim\ X_L/L .        \tag{6}
$$
按半径 $l\le L$ 的二进壳，每壳至多 $C X_l/l\le C(X_L/L)(l/L)^{\rho-1}$，用到了 $\rho>1$。在[两个磁纪录间的二访证明](peak.md#两个磁化率纪录之间)中将其 $S$ 换成上述平面集合。所用核为 $D^y_{uv}=c(o+u-v-y)/G(y)$，有 $D^y_{oz}\ge A(L e_1)/2$，$D^y_{ox}\le C A(R e_1)$，$\sum_{u\in S}D^y_{uz}\lesssim X_L/L$。最后一式用 (6)。两次访问仍按 $1/D^y_{oz}$ 加权，平均时除以 $|S|\asymp L^2$。故
$$
      \operatorname{Avg}_{z\in S} c(o+z-x-y)
          \lesssim G(y) A(R e_1)\frac{X_L}{L^3 A(L e_1)}
          \lesssim g(R)^2\,t_t^*/t_s^* .
$$
取 $c_1$ 足够小，利用 $G(y-z)\gtrsim g(R)$ 及 (3) 得 (5)。这样 $o,z,x,y$ 四点都在同一个坐标平面上。

## 在窄带以外隔离三荷

令 $d=t-s$，固定 $0<q<1/4$，定义
$$
             B=1+\sup_{l\ge0}
                   2^{-q\,{\rm dist}(l,[s,t])}\alpha_l .
$$
以下只用 $B<\infty$。存在充分大的固定 $C_0$，设
$$
       m=\lceil C_0(1+d+\log_2 B)\rceil .
$$
对于满足 (5) 的上述窗口，只要 $s\ge2m$，就有
$$
           \boxed{\qquad V_j\ge 2^{-C m}
                          \quad(s-2m\le j\le s-m).\qquad}           \tag{7}
$$

先除去 $|w|>2^J R$，其中 $J=\lceil C_2(1+\log_2 B)\rceil$，$C_2$ 固定且充分大。由 (4)、轴向位置比较及[两尺度界](../../infrared/scale.md#结论与临界点)，在 $|w|\asymp 2^l R$ 的贡献除以 $g(R)^2$ 至多 $C B^2\, 2^{-(2-2q)l}$，$l\ge J$，因四个距离均与 $2^lR$ 可比。故这部分小于 (5) 所需下界的四分之一。

令 $r=2^{s-m}$。再除去 $|w_3|\le r$ 的窄带。距离四个标签均至少 $L/64$ 时，(4) 右侧及外面的 $G$ 共给两个 $G$ 和两个 $A$，每个 $G$ 至多 $C\overline g_L$，每个 $A$ 至多 $C B L^{-3/2}$。窄带点数至多 $C r(2^J R)^2$。在某个标签的 $L/64$ 以内，至多有一个因子需要换用求和。由于标签都在平面上，(6) 及逐坐标单调性给
$$
 \sum_{|u|\le L,\ |u_3|\le r} G(u) \lesssim (r/L) X_L,\qquad
 \sum_{|u|\le L,\ |u_3|\le r} A(u) \lesssim (r/L) B L^{3/2}.
$$
第二式按投影到平面的二进距离求和，用
$A(u)\lesssim B L^{-3/2}(L/(1+|u|))^{3/2+q}$，指数 $3/2+q<2$。因此窄带总贡献除以 $g(R)^2$ 至多
$$
           C B^2 2^{2J-m}\,(R/L)^2
                         (\overline g_L/\overline g_R)^2
            \le C' B^2 2^{2J-m+(8-2\rho)d}.
$$
先固定 $C_2$ 再固定 $C_0$ 充分大，使此项也小于所需下界的四分之一。

对每个剩余点，过高度 $w_3/2$ 的水平面反射。三荷 $3w$ 单独在一侧，另一侧仅有平面标签 $o,z,y$。故
$$
 c(3w-o-z-y)^2
    \le k_3(|w_3|)\ c(o+z+y-\vartheta o-\vartheta z-\vartheta y)
    \le 6 k_3(r)\,g(r)^3 .                                        \tag{8}
$$
最后使用[复 Wick 上界](../../sector/matching.md)及 $k_3$ 的轴向单调性。后者只需实、虚第三谐波的轴向转移正性。又 $\sum_{|w|\le 2^J R}G(x-w)\le C 2^{2J}X_R$，所以
$$
          \sqrt{k_3(r)g(r)}\ g(r)\,2^{2J} X_R
                           \ \gtrsim\ g(R)^2 .
$$
乘入 $r^3$ 并用 $g(r)/g(R)\lesssim(R/r)^{3-\rho}$，得
$V_{s-m}\gtrsim 2^{-2J}(r/R)^{6-\rho}$。往内其余 $m$ 个指标只须用 $g,k_3$ 的轴向单调性，证得 (7)。

## 记录下降的定位

取 $0<\sigma<1/2$ 使 $D_N/2^{\sigma N}$ 有无界的历史纪录，沿此列记 $n=N$。有
$$
              D_j\le 2^{-\sigma(n-j)}D_n\quad(j\le n),\qquad
              D_j\ge c\,2^{-(n-j)/2}D_n\quad(j\le n).
$$
后一式来自两尺度界。特别在 $[(1-\sigma)n,n]$ 都有 $D_j\gtrsim 2^{\sigma n/2}$。下面在这一段内重复[大信号的间隙定位](peak.md#把总下降定位在长间隙)，说明所需变动。

取 $a_0=\lfloor(1-3\sigma/4)n\rfloor$，$b_1=\lfloor(1-\sigma^2/4)n\rfloor$。则
$$
       \max_{j\le a_0} D_j\le C2^{-3\sigma^2 n/4} D_n,\qquad
       D_{b_1}\gtrsim 2^{-\sigma^2 n/8}D_n.
$$
最后一个不超过 $b_1$ 的磁纪录 $b$ 满足 $D_b\ge D_{b_1}$。第一个超过 $a_0$ 的磁纪录 $a$ 及此前的量均有 $D_j\lesssim 2^{-3\sigma^2 n/4}D_n$，因为无新磁纪录时 $D$ 受上一个纪录控制，最后一步增幅有界。故 $a<b$，由[跨壳比较 (1)](transit.md)从固定半径跳到 $a$，再用 $t_b^*\lesssim \alpha_b/D_b$，
$$
                     \log_2(t_a^*/t_b^*)\ge c_\sigma n .
$$
这里及以后 $\alpha_j\le 2^{o(n)}$ 对 $j\le n$ 一致，$B$ 以及[跨壳比较](transit.md)的加权平方和也都是 $2^{o(n)}$，由 $Y_R=R^{o(1)}$ 和[驻留时间 (1)](../../xy-threshold/dormant/residence.md#结论)。

[磁纪录间的比较 (5)–(6)](peak.md#两个磁化率纪录之间)同样适用于 $1<\rho<3/2$。其证明只用端点满足 $g(R)\gtrsim\overline g_R$。合并长度有界的相邻小间隙，便有内点不交的相邻磁纪录间隙 $I=[s,t]\subset[a,b]$ 满足
$$
            \sum_I (t-s)\ge c_\sigma' n,\qquad
            \log_2(t_s^*/t_t^*)\ge c_\sigma'(t-s),\qquad
            \min_I(t-s)\longrightarrow\infty .
$$
具体的合并与舍弃见该文 (10)–(11)。在每个这样的间隙，因 $D_j\lesssim D_s$ 对 $s\le j\le t$ 成立，[跨壳比较 (1)](transit.md)还给出 $t-s=o(n)$，一致于所选间隙。于是这些间隙均满足 (5)，所用 $m=o(n)$，并且 $s\ge2m$。

将每个 $[s-2m,s-m]$ 作五倍同心扩张便覆盖相应 $[s,t]$。按长度递减贪心选取不交的 $[s-2m,s-m]$，所选区间的七倍同心扩张仍覆盖全部 $[s,t]$。故 (7) 的指标总数至少为 $c n$，且都在 $[(1-\sigma)n,(1-\sigma^2/4)n]$ 内。对每段中的 $j$ 有 $g(r_j)\ge g(r_s)\gtrsim r_s^{-3/2}2^{\sigma n/2}$，其中 $s-j=o(n)$。再用 $w_j\le C Y_{r_j}\le 2^{o(n)}$ 及 (7)，得到 (2) 的全部断言。
