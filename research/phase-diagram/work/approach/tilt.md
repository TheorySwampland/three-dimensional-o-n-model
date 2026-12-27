# 场路步数与单点时间的同一指数变量

研究推导，待复核。取[临界斜率](site.md)的 $h\downarrow0$、$\kappa\to\beta$ 有序、$q/h\to v$、$u/h\to l$，$q,u\ge0$。写
$$
      a=a_2,\quad d=3\beta b_1,\quad B=6 b_1v+2a l,\quad
                    \alpha=m/(2d).
$$
先在偶周期立方体上取实配对图。每个格点有 $k$ 对腿时，在各对腿和全部 $N$ 个颜色之间分配总量一，Dirichlet 参数给每对腿一、给每个颜色 $1/2$。设 $s_{i,c}$ 是点 $i$ 留给颜色 $c$ 的份额再加上所有该色配对所占份额。若有单点势，再按
$$
                    \exp\Big(u\sum_i(s_{i,X}+s_{i,Y})\Big)
$$
乘权归一。此表示正是球面平方坐标的 Dirichlet 积分，因为给定配对颜色后每根轴的形状参数增加该色配对数。

### 两种路

* 场路先按场腿数乘权，再均匀选一枚场腿作起点。沿它走到另一场腿，记步数 $D$、所有经过配对的 Dirichlet 份额总和 $U$。有 $D+1$ 次配对，重访各有一份。起点平移到零，含零步。
* 活动路插两枚 $X$ 标签，一枚置零，一枚按全环面计数求和，除以原配分及横向行和 $\chi_L$ 后取样。两腿必互连，仍按上面读 $D,U$。

若 $B\le m$，沿上述参数有
$$
           \boxed{\qquad
               (hD,h U)_{\rm 场路}\Longrightarrow
                     (T,(a/d)T),\qquad T\sim\operatorname{Exp}(\alpha).
                  \qquad}                                          \tag{1}
$$
若 $B<m$，还有
$$
           \boxed{\qquad
               (hD,h U)_{\rm 活动路}\Longrightarrow
                     (T',(a/d)T'),\qquad
                          T'\sim\operatorname{Exp}((m-B)/(2d)).
                  \qquad}                                          \tag{2}
$$
取极限顺序先送周期体积再撤场，允许内极限取任意聚点。$\operatorname{Exp}$ 的参数指率。此处 $U$ 以单点可用的全部时间为一，不含普通路表的 $\beta/2$ 因子。

### 场路的 Laplace 变换

给[实轴最强的辅助图](probe.md#一份辅助图)增加单点势 $-\sum_i w_i X_i^2$，$w_i\ge0$。在本页的联合记录上只需乘 $\exp(-\sum_i w_i s_{i,X})$。同一位置可能有多条场路经过，份额分属各条，另留给颜色的部分不改。式 (1) 的熵比较原样成立，测试 $W_\sigma$ 中每条场路再乘
$$
                \exp\left(-\sum_{p\in\omega} w_{i(p)}s_p\right)
$$
其中 $p$ 逐次取沿路的配对，$s_p$ 是分到该对的份额。事实上将 $Z$ 色场路改为 $X$ 只改这一部分份额的归属，因而乘积公式仍成立。锥管允许这一非正二次项。$0\le w_i\le C h$ 时，该文 (2) 也不变，在该文 (3) 一起带上 $-X_i^2$，其在 $\nu_n$ 中的均值相对 $\nu_Z$ 改变 $-a n_X^2\le0$。

现在取常数 $\sigma_e=\lambda h,\ w_i=\eta h$，$\lambda,\eta\ge0$。参考图 $\mathbb R$ 在各向同性 $\kappa$ 上只将 $X$ 键乘 $e^{-\lambda h}$，且加单点 $-\eta h X_i^2$。用常数一表与[两份图的熵](probe.md#一个可以变化的测试)得
$$
       m_{\mathbb Q_1} E^{\rm 场路}_{\mathbb Q_1}
                    e^{-h(\lambda D+\eta U)}
                   = F_{\mathbb R}(1,1)+o(1).
$$
$\mathbb Q_1$ 是所求真实易面图，$\mathbb Q_0$ 是同场各向同性图。具体地，二者到参考图的单位体积相对熵均为 $o(h)$，直接用该文 (1)。右侧主项是参考图自己加上 $t h\sum X_i$ 后，**每点压强除以 $h$** 在 $t=0$ 的二阶导。这来自该文的场路乘积公式，也即参考图的 $h\chi_X$。

由[同温变分选向](profile.md#任意固定比例的极限)的证明，参考图对实 $t$ 的这个压强减去 $t=0$ 的值，极限为
$$
   \max_{n\in S^{N-1}}\{m(n_Z+t n_X)-(d\lambda+a\eta)n_X^2\}-m .
$$
常数方向无关部分已消去。最优 $n_Z=\sqrt{1-n_X^2}$，故二阶导为 $m^2/[m+2(d\lambda+a\eta)]$。参考图的最强轴是 $Z$，由[该文的均匀解析界](probe.md#一份辅助图)正规族可传二阶导。因 $m_{\mathbb Q_1}\to m$，得到
$$
                 \lim E^{\rm 场路} e^{-h(\lambda D+\eta U)}
                            =\frac m{m+2d\lambda+2a\eta}.
$$
这证明 (1)，无需先用各向同性极限路径定理。

### 换回未削弱的活动路

将场路上全部 $Z$ 色换成 $X$，包括各配对份额的归属，抽去两枚对应的场系数。对任何保持几何及配对份额不变的测试 $F$，有
$$
       h\chi_L E^{\rm 活动路}F
            = m_{\mathbb Q_1} E^{\rm 场路}
                       \Big[F\exp\{D\log(\gamma/\kappa)+u U\}\Big].
                                                                    \tag{3}
$$
若 $B<m$，右端的指数因子在 (1) 下收敛到 $\exp(B T/(2d))$，期望 $m/(m-B)$。其期望确实收敛，由[磁化率的值](site.md)即可。也可独立证明：只在 $h\chi_L$ 有界的序列上，$hD>R$ 对右端 $F=1$ 的贡献由[切开一步 (6)](entropy.md#换色随后截断步数)至多为 $C(h\chi_L)^2/R$，而 $U\le D+1$。故 (1) 直接给 $h\chi_L\to m^2/(m-B)$，在 $B=m$ 不能有有界列。再照[第一次到达](slope.md#不预设行和有界)作一次中间值，得到所需上界。这一途径无需使用旋转余项或整层预测。

于是任意有界连续测试可直接在 (3) 右端取极限，指数倾斜将终止率从 $m/(2d)$ 改为 $(m-B)/(2d)$，得 (2)。这也给出沿几何临界斜率读取的一个概率量
$$
                    \frac{m}{6 b_1}=\beta\alpha .
$$
若有序分支以退序结束，则 $\alpha\to\infty$。本页识别每个有序点内的指数尺度，尚未证明某个靠近退序端点的统一场尺度。
