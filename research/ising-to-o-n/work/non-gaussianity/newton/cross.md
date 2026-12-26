# 在一条桥上标两次，比较任意分量的两尺度二荷

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，任意固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。使用[两张条件圆周](../onset/planes.md#两枚近点只付一半的闭圈费用)的角矩估计。只需一张圆周和另一根实轴。不用 W。

## 结论

写 $z_i=s_i^1+\mathrm i s_i^2$，
$$
  G(i,j)=\langle z_i\bar z_j\rangle,\quad
  g_r=G(0,re_1),\quad X_r=\sum_{i\in Q_r}G(0,i),\qquad
  b_r^2=\langle z_0^2\bar z_{re_1}^{\,2}\rangle .
$$
$Q_r$ 是最大范数盒。固定 $3/2<\rho<2$ 及 $C_0,C_1<\infty$，令
$$
              B_r=\max_{1\le d\le r}(d/r)^\rho b_d,
                    \qquad m_r=r^3 B_r .
$$
取充分大的二进半径 $r\le s$，只要求
$$
               B_r\le C_0 b_r,\qquad X_s\le C_1 s^3g_s .
$$
则任给 $\epsilon>0$，有
$$
 \boxed{\qquad
            b_s\gtrsim_\epsilon
                        b_r (g_s/g_r)^{2+\epsilon}.
      \qquad}                                                        \tag{1}
$$
常数与两尺度和中间的情形无关。作为对比，[同一条件角图的比较](outer.md)允许内端 $\rho$ 取到 $9/4$ 以下，但为增长比 $b_r/g_r^2$ 付了固定幂损失。在 $15/8<\rho<2$ 且 $C_0\ge2^\rho$ 时，这里的内端条件可沿无穷多半径使用，因为[二荷时间下界](../returnpath/midpoint.md#二荷时间)给 $p\ge9/8$。

## 两座窗和一次换色

内端有[固定倍率比较及普通增长](../twoplane/regular.md#结论)。外端有 $g_{s/2}\lesssim g_s$，再用对数凸性得 $g_{2s}\gtrsim g_s$。$s/r$ 有界由内端固定倍率比较即得 (1)，以下取它大于充分大固定常数。

取内端壳下界的两个常数 $0<a<A$，即 $a r\le|i|_\infty\le A r$ 的厚壳满足[一访壳和 (2)](../twoplane/regular.md#结论)。取 $D=Q_{\lfloor c r\rfloor}$，$0<c<a/8$。令 $U$ 是 $a r/2\le|i|_\infty\le 2A r$ 上的均匀概率，$V$ 是 $(1+4\eta)s e_1+Q_{\eta s}$ 上的均匀概率，$\eta=1/100$，中心第一坐标向上取整。令 $L=U,V$ 对应 $t=r,s$。于是
$$
 G(L,L)\lesssim g_t,\quad G(i,L)\asymp g_t\quad(i\in D),\qquad
                         G(U,V)\asymp g_s .
$$
用的是 $g_{|x|_1}\le G(0,x)\le g_{|x|_\infty}$ 及盒和。令 $T_E$ 为[真实普通桥](../traceaxis/active.md#普通链的绝对时间)在 $E$ 的总停留。对 $H_i(F,J)=\langle z_i^2\bar z_F\bar z_J\rangle$，有
$$
 H_i(U,U)\gtrsim b_r g_r,\quad H_i(V,V)\lesssim b_s g_s,\quad
 H_i(U,V)\gtrsim b_r g_s \qquad(i\in D).
$$
第一项对每个 $i$ 以它为心取厚壳，第二项在 $i$ 右侧 $s/2$ 的面反射，$\bar z_V^2$ 的反射范数按普通四标签比较上控。第三项用
$2 H_i(U,V)G(i,U)\ge H_i(U,U)G(i,V)$，见[弱腿下界 (5)](../twoplane/weak.md#第二端放到固定倍数的大胞)。因此
$$
 \begin{aligned}
   \int T_D^2\,d\mu_{UV}
          &\ge\frac{(\int T_D\,d\mu_{UV})^2}{G(U,V)}
                             \gtrsim m_r^2 g_s ,\\
   \int T_D\,d\mu_{VV}&\lesssim m_r g_s b_s/b_r .
 \end{aligned}                                                       \tag{2}
$$
这里和以下含路径的公式均在充分大的偶周期图使用，下界取热力学下极限，上界取上极限。

令 $X_i=\sqrt2\,s_i^3$。给定前两轴平面长度、第三轴绝对值和其余坐标。角图与第三轴的符号图条件独立，分别为铁磁圆周和无场 Ising。以帽号表条件平均，令
$$
          K_{ij}=\widehat{X_i X_j},\qquad
                           h_i(L)=\widehat{z_i\bar z_L}.
$$
$K$ 非负且半正定。令
$$
                 E(L)=\mathbb E\sum_{i,j\in D}
                                 h_i(L)K_{ij}h_j(L).
$$
则
$$
     m_r^2 g_s\ \lesssim\
       \mathbb E\sum_{i,j\in D}h_i(U) K_{ij} h_j(V)
                        \le\sqrt{E(U)E(V)} .                       \tag{3}
$$
确实，保留 $K_{ij}$，将 $h_i(U)h_j(V)$ 中两条角桥改为同表先后读，质量只会变小，因余表角二点由 Ginibre 和显式半径受初图控制。放入 $K_{ij}$ 后，对振幅取平均就是一份指定配法，按 $U\to i\to j\to V$ 的次序作两次时间切口。这里用到[两块共表的换色](../traceaxis/color.md#一份公共的底层测度)，三条桥的端腿内积都为二。按 $i,j$ 合计得到 (2) 第一行的一半，重合时仍按两个时刻取序。末步是 Cauchy。

## 两份平方

按 $h\le 1\vee |i-j|_\infty<2h$ 分二进档。令 $\sum_h'$ 在该档对 $D$ 内的 $i,j$ 求和。由[双角 Gram (3)](../onset/planes.md#两枚近点只付一半的闭圈费用)，
$$
 \mathbb E\sum_h' h_i(L) K_{ij} h_j(L)\ \le\sqrt{I_h(L) J_h(L)},
$$
其中
$$
 \begin{aligned}
      I_h(L)&=\sum_h'\langle X_i X_j z_i z_j\bar z_L^2\rangle
                   =\int\sum_h' T_i T_j\,d\mu_{LL},\\
      J_h(L)&=\sum_h'\langle X_i X_j z_i\bar z_j |z_L|^2\rangle .
 \end{aligned}                                                       \tag{4}
$$
具体地，圆周上把 $h_i h_j$ 上控为 $\widehat{z_i z_j\bar z_L^2}$ 与 $\widehat{z_i\bar z_j|z_L|^2}$ 的几何平均，取 $K_{ij}$ 乘位置计数与振幅律作 Cauchy，再以条件独立恢复物理矩。$I_h$ 中两枚同号腿只能分别去窗，两个配对正给两种时间次序。

在 $J_h$ 中可把 $X_i,X_j$ 分别换成 $z_i,\bar z_j$ 作上界，因为原来两枚 $X$ 必须互配，换后仍有此项，系数不变。用[分离多点 (1)](../twoplane/envelope.md#分离多点)给 $i,j$ 各付 $C B_h$，两根普通窗标签各自距 $D$ 至少 $c' t$，若彼此更近只按自身间距计价。两标签平均费用至多 $C X_t/t^3\lesssim g_t$，含两标签重合。故
$$
             J_h(L)\lesssim r^3 h^3 B_h^2 g_t
                  \lesssim m_r^2 g_t (h/r)^{3-2\rho}.              \tag{5}
$$

给 $I_h$ 使用任意大固定奇数 $k$。每座直径 $O(h)$ 的子胞 $F$ 与 $D$ 相遇时，取 $T_{D\cap F}$，有
$$
              \int T_{D\cap F}^k\,d\mu_{LL}
                    \lesssim_k (h^3 B_h)^k g_t .                   \tag{6}
$$
为核对这个次数，先在边长 $d\lesssim h$ 的更小格胞中取 $k$ 个相距至少 $d/M$ 的点。按[奇数个时间切口](../twoplane/weak.md#分格自洽)，用两个负磁腿和交替双荷上控有序标记及全部次序。由同一分离多点界，所有标记各付 $C_M B_d$，普通端平均合付 $C g_t$，因为它们与所有实际标记均分离。常数可依赖 $k$。有界 $d$ 时直接用 $T_i\le1$。

各坐标把小格胞等分成 $M$ 份，允许相差一格。若按时间独立抽取 $k$ 次，合格分离概率不到一半，则某个子胞占当前时间的固定正比例，只依赖 $k$。这是因为某一对抽样点距离小于 $d/M$ 的概率有正下界，且对应邻域只遇常数个子胞。因此 $k$ 次矩至多为 $C_k$ 乘子胞的 $k$ 次矩之和，加上分离部分的上界 $C_{k,M}g_t (d^3B_d)^k$。第 $j$ 层至多 $M^{3j}$ 胞，$d^3B_d\lesssim M^{-(3-\rho)j}h^3 B_h$。取 $k(3-\rho)>3$，再令 $M$ 大到 $C_k M^{3-k(3-\rho)}<1$，迭代到底得 (6)。对整个 $D$ 亦有 (6)，此时 $h=r$。

以 $T_h^*$ 记将 $D$ 按 $h$ 格胞划分后，每胞向外加厚 $2h$、与 $D$ 取交的时间最大值。则 $\sum_h' T_i T_j\le T_D T_h^*$，由 (6)
$$
         \int (T_h^*)^k\,d\mu_{LL}
                 \lesssim_k (r/h)^3 (h^3 B_h)^k g_t .
$$
令 $\omega=(k-2)/(k-1)$，按 $T_D,\ T_D^k,\ (T_h^*)^k$ 依次取权 $\omega,1/(k(k-1)),1/k$。由 (2) 第二行及 $\int T_D\,d\mu_{UU}\lesssim m_r g_r$ 可得
$$
           I_h(L)\lesssim_k
               m_r^2 g_t (b_t/b_r)^\omega (h/r)^{3-\rho-3/k}.
                                                                    \tag{7}
$$

## 合计

将 (5)、(7) 的几何平均按二进档合计。只需
$3-3\rho/2-3/(2k)>0$，故 $k$ 可任意充分大。得到
$$
                     E(L)\lesssim_k
                           m_r^2 g_t (b_t/b_r)^{\omega/2}.
$$
代入 (3) 并平方得 $g_s/g_r\lesssim_k (b_s/b_r)^{\omega/2}$，故可令 $k$ 充分大使 $2/\omega<2+\epsilon$，证明 (1)。

这里仅有内端 $\rho<2$，不能据此在[宽纪录之间的空档](../summable/strict.md#宽纪录之间的空档)直接取 $\rho>2$。未合计的形式 (5)–(7) 仍适用于 $2\le\rho<3$，此时近点档可能支配上界。
