# 任意磁词的相对损失与同号背景下的访问

**有限图推导，待复核。** 在[场路一对位置的损失](../../../ising-to-o-n/work/xy-cft/pressure/fractional.md#一对位置的损失)中保留全部复腿。任意固定磁词在选出一条场路后相对损失的积分至多为腿数，同号背景下还能读出每点的精确加权访问。这里不用磁标度极限。下文的路径是单份实色配对中的实际开路。

## 余图的归一化

有限铁磁 XY，纵场 $h\ge0$，$z_x=e^{\mathrm i\theta_x}$，$X,Y$ 为两实分量。给一张标号表 $P=(x_j,\epsilon_j)_{1\le j\le k}$，$\epsilon_j=\pm1$，允许同点同号或异号，记
$$
         Z_P=\prod_{j=1}^k e^{\mathrm i\epsilon_j\theta_{x_j}},
       \qquad C_h(P)=\langle Z_P\rangle_h>0 .
$$
按[真实实色路](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)取 $\mu=\mu_{hh,h}$，总质量 $\langle X_h\rangle_h$，$X_h=\sum h_i X_i$。给定路和余振幅 $p$，记 $T_x=1-p_x^2$。$C_h^p(P)$ 是把原边强换成 $p_i p_j J_{ij}$、纵场换成 $p_i h_i$ 后，在此图上取 $Z_P$ 的期望再乘 $\prod_j p_{x_j}$。即使同点异号也不去掉振幅。置
$$
           R_P=\frac{C_h^p(P)}{C_h(P)}\in[0,1],
$$
上界由接共同幽灵点后的余弦 Ginibre 比较。$\mathbb E_P$ 表按 $C_h(P)$ 归一的[带复腿实色配对](../../../ising-to-o-n/work/xy-cft/amplitude/source.md)。标号腿之间只能异号直配，每次收缩给二。标号腿还可以接到一枚真实场腿，收缩给一，令 $B_P$ 为接场的标号腿数。

有
$$
 \boxed{\quad
       \int(1-R_P)\,d\mu
        =\mathbb E_P B_P-
                \left.\partial_t\log C_{t h}(P)\right|_{t=1}
        \in[0,\mathbb E_P B_P]\subset[0,k].
       \quad}                                                       \tag{1}
$$
因为 $R_P\le1$，若 $h=u+v$，换成一份有序的 $\mu_{uv,h}$，上界可取 $k/2$。这里只对非负损失换测度，等式仍取全场。

**证明。** 令 $q=\sum\epsilon_j$。对 $Z_P$ 作整体旋转二次分部积分，
$$
          \langle Z_P Y_h^2\rangle_h
                 =\langle Z_P X_h\rangle_h-q^2 C_h(P).
$$
另一方面在左侧读两枚 $Y_h$ 腿。两者直配的项为 $\int C_h^p(P)\,d\mu$。没有直配时，它们只能各接一枚不同的标号腿 $i,j$。把这两个横色端还原为两枚场腿，标号的两段末端收缩由一变成 $\mathrm i\epsilon_i,\mathrm i\epsilon_j$。按有序两枚真实场副本计数，选副本正好消去场指数的下降阶乘。给定复腿配对后，接场的腿的符号和仍为 $q$，因为已直配的项每对符号相反。故第二部分恰为
$$
         C_h(P)\,\mathbb E_P
              \sum_{i\ne j:\ i,j\text{ 接场}}(-\epsilon_i\epsilon_j)
                     = C_h(P)(\mathbb E_P B_P-q^2).
$$
合并即得等式。场对数导数非负，由把全部 $h$ 增到 $th$ 的 Ginibre 单调性。全过程的标号区分同点标签；特别 $P$ 只含同点的一正一负时，$R_P=p_x^2$，左边就是原点的实际时间积分。

## 同号词不损失配偶

以下 $P$ 全为正荷，$P+2x$ 表追加两枚正标签。于是 $B_P=k$。有
$$
    \boxed{\qquad
          \int T_x R_P\,d\mu
                        =2\,\frac{C_h(P+2x)}{C_h(P)} .
            \qquad}                                                \tag{2}
$$
确实，在 $x$ 处把这条有序路的一次接合切成两枚正复腿，保留同一份时间，见[标记点的公式 (2)](../../../ising-to-o-n/work/xy-cft/pressure/marked.md#保留被选格点)。两枚新腿在切口外都到场，时间系数给上式的二。其余腿在余图按振幅取值，切开的同次停留只拆成两段，总消耗不变。所有标号同号时，强制新两腿到场自动满足，不留额外直配。另一种证明是逐对在 $C_h(P+2x)$ 中先抽指定的两条接场段，按该文的逆拼接只复原一条路。$P$ 中原有的 $x$ 标签没有被选作新腿。空表恢复 $\int T_x\,d\mu=2C_h(2x)$。

特别，对任何事件 $\mathcal A$、任意非负表 $f$ 及 $D_f=\sum f_x T_x$，
$$
 \begin{aligned}
  0&\le\mu(\mathcal A)-\int_{\mathcal A}R_P\,d\mu\le k,\\
  \int D_f R_P\,d\mu&=2\sum_x f_x\frac{C_h(P+2x)}{C_h(P)} .
 \end{aligned}                                                      \tag{3}
$$
这两项都使用原来的真空分母。第一式即使 $C_h(P)$ 极小也不放大损失。

## 横切与多次追加

设 $h=u+v$，路的两端位于两组互离标签，$T=K_h(u,v)$。$D$ 是一个顶点集，任一从一组到另一组的路径都含有 $D$ 中一点。边强的行和与场强至多为 $M$。令
$$
        \eta(P)=k-\left.\partial_t\log C_{th}(P)\right|_{t=1}.
$$
对任一同号表 $P$ 及 $0<\epsilon\le1$ 有
$$
     \boxed{\qquad
       2T\le (1+\epsilon)\eta(P)+C_{M,\epsilon}\sum_{x\in D}
                                 \frac{C_h(P+2x)}{C_h(P)} .
       \qquad}                                                     \tag{4}
$$
更一般地，可将右边的和换成 $\sum_x f_x C_h(P+2x)/C_h(P)$，只须 $f\ge0$ 确定且每条贯穿的不同点上权和至少一。

为证，先用未乘 $R_P$ 的 $\mu_{uv,h}+\mu_{vu,h}$，逐步列给定路径。对任一访问点 $x$，给定其它振幅，$p_x^2$ 的密度正比于 $(1-p_x^2)^{j_x-1} Z_p(h)$，$j_x\ge1$ 是出现次数，见[给定步列的标记律](../../../ising-to-o-n/work/large-charge/defect.md#三个精确读数)。固定其余振幅，改变 $p_x$ 的配分比至多为 $e^{2M}$。所以对 $0<t\le1$，$\Pr\{T_x\le t\mid\gamma\}\le C_M t$。若 $D_f\le t$，则访问集上的权至少一半落在 $T_x\le 2t$；这里先将只在访问集上的 $f$ 归一成概率。故 $\Pr\{D_f\le t\mid\gamma\}\le 4 C_M t$，无需不同点独立。对 $D_f>t$ 用 $1\le 1-R_P+t^{-1}D_f R_P$。取 $4 C_M t=\epsilon/(1+\epsilon)$，将后两项的积分放大到 $\mu_{hh,h}$，用 (3) 即证。没有给按 $R_P$ 倾斜后的时长另作有限能量假设。

这给出一个只用静态磁矩的迭代检验。固定 $f$ 如上，写 $V_f=\sum_x f_x z_x^2$。用 (4) 及 $\eta(P)\le |P|$，每次追加两枚同点荷。于是对 $j\ge1$，
$$
    \boxed{\quad
    \frac{\langle Z_P V_f^j\rangle_h}{C_h(P)}
      \ge c_{M,\epsilon}^j
         \prod_{i=0}^{j-1}\big(2T-(1+\epsilon)(|P|+2i)\big)_+ .
        \quad}                                                     \tag{5}
$$
任一中间表若矩为零直接从下界略去。还允许每一步根据过去选择不同的 $f$，只须各份 $f$ 都满足上述贯穿代价条件，再按生成树逐项求和。比如标准柱可取任意一整层的指示。对空表及 $j\le T/4$，取 $\epsilon=1$ 即有 $\langle V_f^j\rangle_h\ge(c_MT)^j$。这是单边同号矩，不是绝对值矩。

## 成簇背景的尺度检验

下面给 (1)–(2) 另一种用法。仍在同一个 $h$ 下，给定一个小区域 $B$ 和尺度 $s$。置 $N_B$ 为访问 $B$ 的不同点数，$D_B=\sum_{x\in B} T_x$。假设 $U>0$ 满足 $C_h(2x)\le U$ 于 $B$，$B$ 在每个 $1\le l\le s$ 可用至多 $C(s/l)^d$ 枚直径 $l$ 的集合分区。对每个非空子集 $B_j$，允许预选不同的同号表 $P_j$，至多 $k$ 腿，$k\ge1$，分母非零。所需的额外条件仅为
$$
         \sum_{x\in B_j}\frac{C_h(P_j+2x)}{C_h(P_j)}
                    \le C |B_j| U (l/s)^\alpha,
                    \qquad \alpha>0 .                              \tag{6}
$$
例如可试在每格的代表 $y_j$ 取 $P_j=k y_j$，不要求任何不同 $j$ 的矩同时分离。

对 $0<t\le1$，坏记录定义为至少一个 $R_{P_j}<1/2$。由 (1)，坏记录总质量至多 $2C k(s/l)^d$。在其它记录上用 (2) 求和，付 $C'|B| U(l/s)^\alpha$。从而
$$
 \begin{aligned}
    \int D_B\mathbf1_{\{D_B\le t|B|b\}}\,d\mu
      &\le C |B|\left[k b t (s/l)^d + U(l/s)^\alpha\right],
                         \qquad b>0 .
 \end{aligned}                                                      \tag{7}
$$
在 $N_B\le t |B|b$ 时，事件只依赖步列且 $D_B\le N_B$。给定步列时 $\mathbb E[D_B\mid\gamma]\gtrsim_M N_B$，故左边也可换成 $N_B$ 的对应式。若 $b=U$，取 $l=\lceil s t^{1/(d+\alpha)}\rceil$ 得
$$
    \int N_B\mathbf1_{\{N_B\le t|B|U\}}\,d\mu
         \lesssim_{k,M}|B|U \big(t^{\alpha/(d+\alpha)}+s^{-\alpha}\big).
$$
对 $N_B$ 的幂次可不受 (6) 在最小尺度只给幂次余项的限制，只须 $|B|U\lesssim s^{d+\alpha}$。这个条件在 $|B|\lesssim s^d,\ U\le1$ 时自动成立。确实非零档有 $t\ge1/(|B|U)$。结合 $\int N_B\,d\mu\lesssim_M |B|U$，分档给
$$
         \int N_B^p\,d\mu
                \lesssim_{p,k,M}(|B| U)^p,
                   \qquad d/(d+\alpha)<p\le1.                     \tag{8}
$$
此处 $p$ 是矩指数，和余振幅无关。特别在任意横切 $B$ 上，$2T\le\int N_B^p\,d\mu$。在标准柱中，取单层 $d=2$，(6) 若能对任意大的固定 $\alpha$ 各找一份有界腿数的表，就能推出 $T_R=R^{o(1)}$，只需 $s\asymp R,\ U=1$。用 $U$ 取实际的二荷上盖会更强。目前的[一枚近点](../../../ising-to-o-n/work/xy-cft/pressure/marked.md)只给固定的小融合幂且需相应的分母下界。没有在此假设或证明任意大荷的融合幂。
