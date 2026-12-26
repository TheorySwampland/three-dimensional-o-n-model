# 真二荷中介的统一同壳范数

**研究推导，待复核。** 在[磁点裂](strong.md)的三维最近邻自由 XY、$\beta_\chi$ 和非零全格距磁场极限下，写 $q=2\Delta$，$D_2=q+\alpha\le3/2$。对任意趋于无穷的格点尺度 $N$，以
$$
          Z_N(a)=z_{[Na]}/\sqrt{g_N},\qquad
          Y_N(a)=z_{[Na]}^2/b_N,\qquad g_N=G_{0,Ne_1}
$$
为单位。$b_N=\sqrt{C(2\cdot0-2Ne_1)}$。由[全半径二荷比较](history.md)及[分离构形解析图](../../embedding/association/harmonic-array.md#解析图)，可进一步取全部一、二荷的分离矩和导数收敛的子列。记其极限为 $Z,Y$。不先假设 $Y$ 的伸缩律或唯一性。

## 记号及估计

在连续位置的电荷表中，单个点代表普通腿，$2z$ 在本页专指一枚真二荷 $Y(z)$。代数 $C$ 表由此约定的归一化分离磁矩。写 $F(P,Q)=C(P-Q)$。一团 $P$ 可以是宽度 $p>0$ 的同号普通两腿，或单枚真二荷。赋权
$$
                 w_P=p^\alpha\quad\text{或}\quad w_P=1
$$
分别对应两种情形。由[固定倍率的幂次](exponent.md#一个固定倍率序列决定真二荷指数)和[原格双端界](history.md#结论)，若 $P,Q$ 的异号间距都与 $r$ 可比，各自宽度至多 $C r$，则
$$
                 F(P,Q)\lesssim w_P w_Q r^{-2D_2}.                 \tag{1}
$$
若 $Q=v_1+v_2$ 为普通两腿，到 $P$ 的距离分别可比于 $r,R$，$r\le R$，且 $P$ 的宽度至多 $C r$，则
$$
                  F(P,Q)\lesssim w_P r^{-D_2} R^{-q}.
$$
后一式在真二荷时由[一访界 (1)](../../embedding/association/residence-power.md#结论)得到。并有 $F(2x,2y)\asymp |x-y|^{-2D_2}$。这些界对所有正实距离、所有所选子列共用同一组常数。这里固定每组几何先送 $N\to\infty$，因而可用每个固定倍率的比值界。

在下列开迹交换中，若一枚真二荷被拆到右侧的两个因子，必须检查归一化是否保留。这里每个用于交换的单腿都可以是同址双荷中的一个编号。若在每一项中同一真二荷仍在某一份输出中完整出现一次，普通腿总数也相同，则直接在原格交换再用上述单位取极限。若输出中的同号同址仍有一整对标签，就按真二荷读取。

## 同壳上界

取 $P$ 在原点附近，$Q$ 在 $e_1$ 附近。为明确各个位置，可取 $P=x+x'$ 的一枚腿 $x=0$，另一枚距它至多 $c_0s$，或 $P$ 为原点的真二荷。$Q=y+y'$ 同理以 $y=e_1$ 为一枚腿或真二荷中心，普通两腿宽度也至多 $c_0s$。下文 $s,c_0>0$ 充分小。取 $z,w$ 在 $s e_3$ 的 $c_0 s$ 邻域，$l=|z-w|>0$。则
$$
 \boxed{\quad
          C(P+Q-2z-2w)\lesssim
                 w_P w_Q s^{-2D_2}(l/s)^\alpha .
        \quad}                                                      \tag{2}
$$
关键是 $s$ 小时不多付 $s$ 的负幂，同时保留 $l/s$ 的增益。

由[两外腿远近不一的磁四点 (2)](lower.md#远端常数)，
$$
                  F(x+y,z+w)\gtrsim l^\alpha s^{-D_2}.              \tag{3}
$$
这是一条纯磁下界。即使 $P,Q$ 同为真二荷，辅助表仍各取一枚普通腿。两份表 $P+Q-2z-2w$ 和 $x+y-z-w$ 的差向从 $y'$ 出发只能到 $z$ 或 $w$。故
$$
 C(P+Q-2z-2w)F(x+y,z+w)
 \le C(P+y-z-2w) C(Q+x-2z-w)
                     +(z\leftrightarrow w).
$$
分母和每项输出均符合前述定标规则。以下证明
$$
 \begin{split}
        C(P+y-z-2w)&\lesssim w_P s^{-2D_2}(l/s)^\alpha,\\
        C(Q+x-2z-w)&\lesssim w_Q s^{-q}(l/s)^\alpha .
 \end{split}                                                        \tag{4}
$$
除去 (3) 即为 (2)。

为证第二式，在 $Q+x-2z-w$ 和 $y-z$ 中从 $y'$ 交换，有
$$
 G(y,z) C(Q+x-2z-w)
      \le F(Q,2z) F(x+y,z+w)+F(Q,z+w)F(2z,x+y).
$$
两项由 (1) 及单远腿版各至多 $C w_Q l^\alpha s^{-D_2}$。因 $G(y,z)\asymp1$，得到第二式。

为证第一式，取 $a=s e_3/4$，在 $P+y-z-2w$ 和 $a-w$ 中从 $y$ 交换，得到
$$
 \begin{aligned}
   G(a,w) C(P+y-z-2w)
     \le{}& C(P+a-z-2w) G(y,w)\\
           &+F(P,2w) F(y+a,z+w)
             +F(P,z+w) F(y+a,2w).
 \end{aligned}
$$
后两项各至多 $C w_P l^\alpha s^{-3D_2}$。第一项在 $e_3$ 坐标为 $s/2$ 的平面作反射。由[同号背景的乘积上界 (2)](../../embedding/association/harmonic-fold.md#结论)，写 $N_\theta$ 为反射平方范数，有
$$
 \begin{aligned}
 N_\theta(P+a)&\lesssim N_\theta(P)N_\theta(a)
                    \lesssim w_P^2 s^{-2D_2-q},\\
 N_\theta(z+2w)&\lesssim
       N_\theta(z+w)N_\theta(2w)/N_\theta(w)
                    \lesssim l^{2\alpha}s^{-4D_2+q}.
 \end{aligned}
$$
此处 $N_\theta(z+w)$ 取两枚分开的普通腿，$N_\theta(2w)$ 取真二荷。同号乘积式两边保留相同的定标因子。反射 Cauchy 后第一项仍至多 $C w_P l^\alpha s^{-3D_2}$。除去 $G(a,w)\asymp s^{-q}$ 就完成 (4)。

## 真中介向量

在[分裂中介内积 (1)](gram.md#有限图内积)中将一枚中介改为 $T=2z$。取极限时，$v_T$ 在内积中恰有两份 $T$，分别在 $F(T,S)$ 和 $C(P+Q-T-S)$ 内。因而从十二枚磁腿单位 $g_N^{-6}$ 出发，每一枚真端 $P,Q$ 再乘 $g_N/b_N$，每一个真中介向量再乘 $(g_N/b_N)^2$。正半定性保留。以后用
$$
    [v_T,v_S]=(w_P w_Q)^{-1} F(T,S)C(P+Q-T-S)
$$
表示还按两端宽度定标的内积。设 $\pi$ 为支在 $e_3$ 的 $c_0$ 邻域内的有界概率密度，令
$$
                 W_s=s^{2D_2}\int v_{2s u}\,d\pi(u).
$$
则
$$
                             [W_s,W_s]\lesssim_\pi 1 .                \tag{5}
$$
由 $F(2z,2w)\lesssim l^{-2D_2}$ 和 (2)，经过 $s$ 换元后只需积分 $|u-v|^{-2D_2+\alpha}$，指数严格大于 $-3$。

说明积分确实来自同一组原格 Gram 矩阵。只须每个固定 $s$ 下先取格距极限，故此处可付依赖 $s$ 的常数。在隔开 $z,w$ 与两端的平面上作反射，由[三边乘积](neutral.md#第三个宏观位置的测试代价)同一证明，
$$
  N_\theta(2z+2w)\lesssim
     N_\theta(2z)N_\theta(z+w)N_\theta(2w)/
                       (N_\theta(z)N_\theta(w)).
$$
当格点重合时，中间的 $z+w$ 仍以普通两腿单位计。由[原格相对指数 (2)](exponent.md#结论)及普通二点正规变化，在格距 $1/N$ 下右边至多为 $C_s(l+1/N)^{2\alpha-\epsilon}$，而格点 $F(2z,2w)$ 至多为 $C(l+1/N)^{-2D_2-\epsilon}$。$N_\theta(P+Q)$ 有固定几何常数界。取 $\epsilon$ 足够小，得到所需一致可积性。普通中介也放在与此小邻域分开的一个固定小块内即可，故同壳的真、普通两类之间无需处理混合接触。不同壳只用彼此分开的支撑。
