# 区间释放中角增量的平方和

**研究推导，待复核。** 沿用[场腿桥](../fieldpower/bridge.md)和[交换权](cross.md)。三维齐次偶周期图，$N\ge3$，逆温在正紧区间。$M$ 是真实磁化，$G_{ij}$ 为正场下的横向二点，$u=M^{1/5}$，$h\asymp u^{11}$。本页不在任何一步固定 $m_i/u$ 的水平。

## 结论

在场腿桥 $\sigma=(x_0,\ldots,x_n)$ 的概率 (1) 上，对 $0\le k<l\le n$，沿 $v\in[0,b_l]$ 记
$$
        i=x_k,\qquad j=x_l,\qquad
        a=a^{[k,l)}+v e_j,\qquad g_{ij}=G_{ij}/M^2 .
$$
以下 $i\ne j$ 的限制按空间位置解释。$m_i(a)$ 是条件角磁化，$Q_j(a)$ 是去掉半径的二次谐波。则
$$
 \boxed{\quad
     \mathbb E_\sigma
        \sum_{k<l,\ i\ne j}\int_0^{b_l}
        \frac{(\partial_j m_i^2)^2}{Q_j}\,
                \frac{dv}{(1+g_{ij})^{6/5}}\le C .
       \quad}                                                       \tag{1}
$$
反向同样成立。特别，由单调性及每段 $b_l\le1$，
$$
    \mathbb E_\sigma\!
       \sum_{k<l,\ i\ne j,\ G_{ij}\le K M^2}
       \frac{[m_i(a^{[k,l]})^2-m_i(a^{[k,l)})^2]^2}
            {Q_j(a^{[k,l]})}
                 \le C(1+K)^{6/5}.                                \tag{2}
$$
这在任一固定 $K$ 上控制了以 $\sqrt{Q_j}$ 为输入、以 $m_i^2$ 为输出的归一增量。它没有把分母替换为 $m_j^4$。另外，若采用再小一个端点的区间作分母，也还需要处理端点的影响。

## 指定跨线数

对[倾斜时间轴](../disorder/tilt-current.md#角度和倾斜分别处理两个方向的失衡)用任意固定阶。原有限图取正实场 $h_i X_i$，可非齐次。对两点 $i,j$ 的 $p,q$ 枚外腿作实配对，要求恰有 $d$ 条 $i,j$ 之间的连线，其余 $p+q-2d$ 枚外腿各自接到真实场腿。每条跨线按一根单位色计价。没有同组内连接。以实际配分归一的质量为 $D_{p,q}^{[d]}$，包含所有符合要求的标号选择。对 $0\le d\le\min(p,q)$ 有
$$
         D_{p,q}^{[d]}\le C_{p,q}
                      M_i^{p-d} M_j^{q-d} G_{ij}^{d}.               \tag{3}
$$
这里 $M_i=\langle X_i\rangle$。此步不需要 $G_{ij}$ 大于 $M_iM_j$。

确实取两根空轴 $Y,Z$，取 $v_1=e+\mathrm i a_1,v_2=e+\mathrm i a_2$，各向量 $e,a_1,a_2$ 都为实单位向量，$a_l$ 垂直于 $e,X$。设 $e\cdot X=\alpha>0$，$1-a_1\cdot a_2=\eta>0$。当 $M_iM_j\le 2G_{ij}$ 时取 $e=X$，用两根空轴实现 $\eta=M_iM_j/G_{ij}$。否则取 $a_1=-a_2=Y$，在 $X,Z$ 平面取 $\alpha=\sqrt{2G_{ij}/(M_iM_j)}$。两种选择都有
$$
             \eta G_{ij}=\alpha^2 M_i M_j .
$$
零值先在正耦合下作再取极限。置 $B=v_1\cdot s_i/(\alpha M_i)+v_2\cdot s_j/(\alpha M_j)$，同一[左半平面实因子比较](../disorder/tilt-current.md#只有左半平面根时的系数)逐系数给
$$
        \langle e^{tB}\rangle\le_{\rm coeff}
          \exp(t\langle B\rangle+t^2\langle B^2\rangle/2).
$$
$\langle B\rangle=2$，$\langle B^2\rangle\le6$，后者由两枚场连接的同号上界和所选平衡式得到。配对中同类收缩为零，跨类为 $\eta$，接真实场端为 $\alpha$。保留 $p+q$ 次项中的指定匹配，得到
$$
      \frac{D_{p,q}^{[d]}\eta^d\alpha^{p+q-2d}}
              {p!q!(\alpha M_i)^p(\alpha M_j)^q}
                     \le [t^{p+q}]\exp(2t+3t^2).
$$
这就是 (3)。

回到[前缀](../fieldpower/prefix.md#前缀测度)，取 $P_i^\circ$ 为去掉末端因子的测度。写 $C(p,-q)=E_a(\omega_i^p\bar\omega_j^q)$，$\omega$ 是单位角，$R_{p,q}^{[d]}$ 为其中恰有 $d$ 条实际跨线的部分。这里用条件圆周的实配对，$z,\bar z$ 收缩为二。对 $q\ge2$ 有
$$
       P_i^\circ\big(w_j r_j^{-3} R_{p,q}^{[d]}\big)
           \le C_{p,q} M^{p+q+2-2d} G_{ij}^{d},
           \qquad r_j=\sqrt{a_j}.                                \tag{4}
$$
按[接回前缀和正交补路径](cross.md#原模型中的指定跨线)的证明，接回的两枚外腿各自通到场，已有跨线数不变。因此可用 (3) 的 $p+1,q+1,d$，取固定倍数吸收各条跨线的收缩及局部度数。局部放大后的 $M_i,M_j,G_{ij}$ 与原值的上界比较也由同一处的符号展开给出。这里不除以 $P_i(1)$。

特别说明更大负半径幂的可积性。在 $j$ 处同号的 $q$ 枚外腿不可互接，故其配对的活动普通端数至少为 $q$，计入场腿。乘回半径后的活动总次数至少为 $2q$。逐项 Beta 积分在除去 $r_j^{q+3}$ 后，第一参数至少还剩 $(q-1)/2>0$。$i$ 处只去掉 $r_i^p$。故即使用 $r_j^{-3}$，额外代价也只含固定的局部度数多项式。在条件角实配对的给定项上，外腿收缩可先算完，所有跨线及场连接的权均非负。

## 对全体区间求和

沿用[反号比较](cross.md#两处的反号比较)的两点记号，置
$$
    X=C(1,0),\quad B=C(0,2),\quad U=C(1,-1),\quad W=C(1,-2),
    \quad V=C(2,-2),\quad Q=C(3,-3).
$$
上标 $-$ 表示减去两处同号的相应角矩。由双角 Gram，
$$
           X^2 W^2\le B V,\qquad V\ge U^4,\qquad Q\ge U V^2 .
$$
因此 $UV\le V^{4/5} Q^{1/5}$。按该处 (3)，$U^-/U\le V^-/V,Q^-/Q$。由[角半径导数](../fieldpower/volume.md#条件角上的四个读数) $\partial_j m_i\le C r_i r_j^{-2} W$，并用 $2T_{ij}=r_i r_j U^-$，
$$
      T_{ij}\frac{(\partial_j m_i^2)^2}{Q_j}
          \le C r_j^{-3} U^- V
          \le C r_j^{-3}(V^-)^{4/5}(Q^-)^{1/5} .                   \tag{5}
$$
两项差都是至少含一条实际跨线的和，故对 $p=q=2,3$，用 (4) 得
$$
      P_i^\circ\big(w_j r_j^{-3}[C(p,-p)-C(p,p)]\big)
                  \le C M^{2p+2} g_{ij}(1+g_{ij})^{p-1}.
$$
在 (5) 乘 $w_j$，再用 Hölder，即
$$
      P_i^\circ\left(T_{ij}w_j\frac{(\partial_j m_i^2)^2}{Q_j}\right)
          \le C M^{32/5} g_{ij}(1+g_{ij})^{6/5}.
$$

[相反的释放顺序 (5)](../fieldpower/bridge.md#相反的释放顺序)第一行在左侧用任意非负函数 $f_{ij}(a)$ 沿 $dv$ 积分，右侧相应把 $\partial_j F$ 换成 $f_{ij}$，等式仍成立。实际切开访问时，新增坐标对的分配长度给出的正是 $dv$，不需要它是某个共同 $F$ 的导数。取 $i\ne j$ 和 (1) 中的被积式，按平移除去体积，所余上界为
$$
     \frac{C M^{32/5}}{hM}\sum_j g_{ij}
         =\frac{C M^{22/5}}{h^2}\asymp 1 .
$$
这里用了 $\sum_j G_{ij}=M/h$。这证明 (1)，逐段 Cauchy 给 (2)。式 (1) 仍在 $G_{ij}\gg M^2$ 处损失权重。在靠近 $i$ 的短段上，直接去掉 (5) 中 $V$ 的双跨项尚无依据。
