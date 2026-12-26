# 用外窗的两份角流直接保留外端二荷

**研究推导，待复核。** 取[条件一访的两尺度比较](width.md)的三维零场最近邻铁磁单位球面，固定整数 $N\ge3$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限。写
$$
 \begin{gathered}
 z_i=s_i^1+\mathrm i s_i^2,\qquad
 G(i,j)=\langle z_i\bar z_j\rangle,\quad g_l=G(0,le_1),\qquad
 b_l^2=\langle z_0^2\bar z_{le_1}^{\,2}\rangle,\\
 X_l=\sum_{j\in Q_l}G(0,j),\quad Q_l=[-l,l]^3\cap\mathbb Z^3,\qquad
 B_l=\max_{1\le h\le l}(h/l)^\rho b_h ,\qquad 3/2<\rho<9/4 .
 \end{gathered}
$$
设 $C_0,C_1<\infty$ 为固定常数。取充分大的二进半径 $r\le s$，只要求
$$
                 B_r\le C_0 b_r,\qquad X_s\le C_1 s^3g_s .
$$
有
$$
 \boxed{\qquad
         \frac{b_s}{g_s^2}\ \gtrsim\
                   \left(\frac{b_r}{g_r^2}\right)^{1/3}.
       \qquad}                                                       \tag{1}
$$
常数与两尺度及其比值无关。这里用实际 $b_s$，固定倍率的 $s/r$ 也允许。不用 W 或振幅格条件。三、四分量时[逐项积 (3)](../reconnect/product.md#任意两尺度的二荷下界)已有幂一，这里保留幂 $1/3$ 以处理更高分量。

## 在角图上用两枚可能不同的外腿

在充分大的偶周期图上先给定平面平方振幅 $a_i=|z_i|^2$，$\mathbb E$ 表对原振幅取平均。记角图的含半径矩为
$$
 G_a(i,j)=\langle z_i\bar z_j\rangle_a,\qquad
 H_a(o;i,j)=\langle z_o^2\bar z_i\bar z_j\rangle_a .
$$
允许非负窗线性延拓。给定非负窗 $V$，写 $h_i=G_a(i,V),\ Z=G_a(V,V)$。对任意非负列 $u_i$ 有
$$
 \left(\sum_i u_i H_a(o;i,V)h_i\right)^2
    \le H_a(o;V,V)
          \sum_{i,j}u_i u_j G_a(i,j)
            \langle z_o^2\bar z_i\bar z_j |z_V|^2\rangle_a.         \tag{2}
$$
具体地，先给定 $v,w$，以[双定向数 (1)](../../switch/identity.md#定向数)的正内积，取向量
$$
      \sqrt{a_o}(a_v a_w)^{1/4}N_{2o-v-w},\qquad
      \sqrt{a_o}(a_v a_w)^{1/4}
               \sum_i u_i a_i N_{2o-2i-v+w}.
$$
两列的内积为 $\sum_i u_i H_a(o;i,v)G_a(i,w)$，范数平方分别给 $H_a(o;v,w)$ 及 (2) 右侧第二项把 $|z_V|^2$ 换成 $\bar z_v z_w$。先对 $v,w$ 取直和，内积权为 $V_vV_w$，再用 Cauchy 即可。即使 $v=w$，两枚半径仍保留。

有
$$
 \langle z_o^2\bar z_i\bar z_j |z_V|^2\rangle_a
  \le Z H_a(o;i,j)+ H_a(o;i,V)h_j + H_a(o;j,V)h_i .                \tag{3}
$$
在共同时间的角桥展开中看 $z_V$ 连到哪枚负标签。将该桥最后读，余图质量按角图 Ginibre 及显式半径用初始二点上控即可。这里 $u_i$ 可以同时依赖 $a,o$，因为 (2)–(3) 在每张角图上成立。

## 位置和尺度

取 $s/r$ 足够大，$D$ 为原点附近边长 $r$ 的格胞，$D'$ 为[弱腿时间 (4)–(5)](../twoplane/weak.md#第二端放到固定倍数的大胞)所需的固定倍率同心放大。以 $p_i$ 表 $D'$ 上的均匀概率，$o$ 取遍 $D$。令 $V$ 为 $(1+4\eta)s e_1+Q_{\eta s}$ 上的均匀概率，$\eta=1/100$，取整时中心第一坐标向上取整。由 $X_s\lesssim s^3g_s$、[轴值与盒内和](../../large-charge/tensorhardy.md#轴值和与盒内和)和轴向对数凸性，$g_{s/2}\lesssim g_s$、$g_{2s}\gtrsim g_s$。因而在热力学极限有
$$
    G(i,V)\asymp g_s\quad (i\in D'),\qquad
    G(V,V)\lesssim g_s,\qquad
      \mathbb E H_a(o;V,V)\lesssim b_s g_s .                        \tag{4}
$$
最后一项在 $o$ 右侧 $s/2$ 的面反射，两枚窗腿的反射范数以[四标签三角式](../../large-charge/labelexchange.md#三角不等式)上控即可。

以下的常量上界取热力学上极限，下界取下极限。令
$$
     Q=(g_r b_r)^{2/3},\qquad
     d_a=\sum_{i,j}p_i p_j G_a(i,j)^2,\qquad m_r=r^3B_r .
$$
则
$$
 \begin{aligned}
       \mathbb E d_a&\lesssim Q,\\
       |D|^{-1}\sum_{o\in D}\sum_{i,j}
          p_i p_j\mathbb E[G_a(i,j) H_a(o;i,j)]&\lesssim b_r Q .
 \end{aligned}                                                       \tag{5}
$$
对第一行，按 $1\vee|i-j|_\infty\in[l,2l)$ 分二进档。由[角图的一次与四次](width.md#条件核和停留)插值，单对上界为 $C(g_l b_l)^{2/3}$。又由[内端二荷纪录 (1)](../twoplane/regular.md#结论)，
$$
       g_l\lesssim g_r(r/l)^\rho,\qquad
       b_l\lesssim b_r(r/l)^\rho \qquad(1\le l\le Cr).
$$
乘位置费 $(l/r)^3$ 后可和。第二行按[两窗各自的上界 (6)](width.md#内外两窗各自的上界)的同一 Hölder 计算。写 $\int_l$ 为在上述档按 $p_i p_j$ 合计初始振幅和 $i\to j$ 的未归一角桥，$T_D$ 为总停留。现在用
$$
    \int_l 1\lesssim(l/r)^{3-\rho}g_r,\quad
    \int_l G_a(i,j)^3\lesssim(l/r)^{3-2\rho} b_r^2,\quad
    \int_l T_D^k\lesssim_k g_r m_r^k .
$$
末项是对整座 $D'$ 的[弱腿时间上界 (1)](../twoplane/weak.md)，用 $X_r\lesssim r^3g_r$。依次取三项的权 $2/3-1/k,1/3,1/k$，得到
$$
     r^{-3}\int_l T_D G_a(i,j)\lesssim_k
          b_r Q\,(l/r)^{3-4\rho/3-(3-\rho)/k}.
$$
取固定大 $k$ 使末项的幂为正。对 $l$ 求和，按[一访 (5)](../traceaxis/active.md#普通链的绝对时间)即得 (5)。

## 看过初图再删内点

在 $D'$ 上记
$$
                   e_i=\sum_j p_j G_a(i,j) h_j .
$$
每张角图内有
$$
                   \sum_i p_i h_i e_i\le d_a Z .                 \tag{6}
$$
确实 $T=(\sqrt{p_i}G_a(i,j)\sqrt{p_j})_{ij}$ 和 $v=(\sqrt{p_i}h_i)_i$ 满足
$vv^{\mathsf T}\preceq Z T$，这是把外窗并入协方差矩阵后作 Cauchy。对 $T$ 取迹便得 $v^{\mathsf T} T v\le Z\operatorname{tr}(T^2)$。

对任意 $\delta>0$ 可依次选小 $c>0$、大 $K,L$，取
$$
            u_i=p_i\mathbf1_{\{h_i\ge c g_s,\ Z\le K g_s,\
                                      e_i\le L Q\}},
$$
使
$$
                  \mathbb E\sum_i (p_i-u_i)h_i\le\delta g_s .      \tag{7}
$$
首个筛选至多损 $c g_s$。再由角图上两个余弦的 Ginibre，$h_i Z$ 至多为同一份角图上 $\langle z_i \bar z_V |z_V|^2\rangle_a$。
回到物理图用普通四腿上界及 (4)，$\mathbb E[h_i Z]\lesssim g_s^2$，故第二项至多损 $C g_s/K$。在保留的 $Z$ 范围由 (6) 和 (5) 知第三项至多损 $C K g_s/L$。这就得到 (7)。

对 $i\to V$ 的未归一角桥，按 $p_i$ 求和并含原振幅平均。由[共同表](../traceaxis/color.md#一份公共的底层测度)及[弱腿两阶时间 (4)–(5)](../twoplane/weak.md#第二端放到固定倍数的大胞)，有
$$
 \begin{gathered}
   |D|^{-1}\sum_{o\in D}\mathbb E\sum_i p_i H_a(o;i,V)
                       \asymp b_r g_s,\\
     \mathbb E\sum_i p_i\int T_D^2\,d\mu^a_{iV}
                       \lesssim m_r^2 g_s .
 \end{gathered}
$$
用 (7) 和第二行作 Cauchy，取 $\delta$ 充分小，以 $u_i$ 代 $p_i$ 后第一行仍有一半下界。因此
$$
      |D|^{-1}\sum_{o\in D}\mathbb E\sum_i u_i H_a(o;i,V)h_i
                           \gtrsim b_r g_s^2 .                      \tag{8}
$$

将 (2) 开方后作平均，再用 Cauchy。第一项用 (4)。第二项展开 (3)，其中首项用 $u\le p$、$Z$ 截断和 (5)，其余两项的和至多为
$$
                    2L Q \sum_i p_i H_a(o;i,V)
$$
因为 $u_i\ne0$ 的每个点都有 $e_i\le LQ$。于是 (8) 给出
$$
                  b_r^2g_s^4\lesssim
                       b_s g_s\, b_r Q g_s .
$$
代入 $Q$ 即为 (1)。若 $s/r$ 有固定上界，内端的轴值对数凸性及二荷纪录给 $b_s\gtrsim b_r$，故只要 $b_r/g_r^2\gtrsim1$。后者也由上面的证明得到，取 $s=L_0r$ 为充分大的固定二幂倍数，普通轴值及盒和由内端纪录和轴值对数凸性仍有 (4)，外端普通比较的常数此时可依赖 $L_0$。于是 $b_r/g_r^2\gtrsim b_s/g_s^2\gtrsim(b_r/g_r^2)^{1/3}$。此处 $L_0$ 只用来容纳原点附近的 $D'$，在选取外端普通比较常数以前已经固定。

这个比较保留了外端的真实二荷。在内端，(5) 仍使用角二点四次幂与一份实际二荷的插值。若能在同一内窗把这两行中的 $Q$ 都换成 $g_r^2$，则证明会给出幂一的跨尺度比较。
