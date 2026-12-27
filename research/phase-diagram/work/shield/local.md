# 给定全表后的任意活动读数只需附近表

研究推导，待复核。三、四分量[无序带的好参数](volume.md#结论)，无限格零场。原表为 $a$，$\lambda$ 表其律。给定表后角图取全格自由极限。$D\subset Q_{C R}$，$U$ 含 $D$ 的 $cR$ 邻域。$\mathcal A_U$ 为该处的半径表记录。任取只读 $P_D$ 的实函数 $|g|\le1$，可随 $R$ 及参数变化。记
$$
                 f(a)=E[g\mid a].
$$

## 结论

对任意 $\epsilon>0$，
$$
     \boxed{\qquad
                 E_\lambda\operatorname{Var}(f\mid\mathcal A_U)
                                     \lesssim_\epsilon R^{-1+\epsilon}.
            \qquad}                                                 \tag{1}
$$
常数只读几何和参数。于是对相隔至少 $cR$、均在 $Q_{C R}$ 的两组活动记录 $g_1,g_2$，各自模长至多一，有
$$
             \left|\operatorname{Cov}_\lambda
                      (E[g_1\mid a],E[g_2\mid a])\right|
                                \lesssim_\epsilon R^{-1/2+\epsilon}. \tag{2}
$$
包括任意表依赖的角测试，但依赖表的部分须在相应记录区内。误差对单个测试一致，没有把上确界移到抽表之后。

## 条件方差的比较

只需取有限 $U$，可缩到指定邻域。记 $p_D(a)$ 为给定表的角图在 $D$ 各点**只钉零角**时相对于角 Haar 先验的密度。$H(a)=\log p_D(a)$。在每个固定 $D$ 上它是有界非降函数。若两张表在 $U$ 一致，外部有序 $a\le a'$，则
$$
       |f(a')-f(a)|\le2\big(1-e^{H(a)-H(a')}\big)
                                      \le2[H(a')-H(a)].              \tag{3}
$$
给定 $D$ 的角，增加其余振幅时所改变的任一边，其点积期望以 $D$ 全对齐为最大值。由[增边最大密度](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#增边只需检查对齐观测)，角密度比逐点至多 $e^{H(a')-H(a)}$，给出总变差界。增加 $D$ 中振幅对 $H$ 本身的单调性也是同一证明。可先在自由盒作，再取极限，对固定 $D$ 的角密度有一致的连续性模与严格正底。

固定 $a_U$，写 $\xi=\lambda(\cdot\mid a_U)$，$\xi^*$ 为其按 $e^H$ 上倾斜的律。由 (3)，$H\pm f/2$ 随其余表递增，故由条件 FKG，
$$
             \operatorname{Var}_\xi f\le4\operatorname{Var}_\xi H .
$$
分组使用 $D$ 邻域内的原表角环带。在 $a_U$ 的概率除去任意幂小的集合后，$H$ 随 $U$ 外表的振幅至多有固定常数的振荡。事实上最小值可用 $U$ 外全零，即保留 $U$ 内自由角图。最大值由外端全齐向半径一上盖。两值之差至多 $2\log(2)$ 乘 $D$ 与 $U$ 外端间的角曲率。按[原表环](../enhancement/beam.md#结论)和[已证的前提](../passage/scale.md#结论)，将 $D$ 划到固定数目的半径 $cR/16$ 小盒后用各自四倍壳曲率，一致有界。若 $D$ 不规则仍可按这批小盒内的任意子集分片，每个四倍盒都放在 $U$ 内。

故在好 $a_U$ 上，由两份独立样本和指数函数在该振荡区间的割线，
$$
            \operatorname{Var}_\xi H\le C\,
          \frac{\operatorname{Cov}_\xi(H,e^H)}{\xi(e^H)}
                         = C(\xi^*H-\xi H).                         \tag{4}
$$
坏 $a_U$ 只用 $\operatorname{Var}_\xi f\le1$，而 (4) 右端对每个条件都非负。

## 从上倾斜返回真实硬端

$\xi^*$ 正是钉 $D$ 的角为零时再给定 $a_U$ 的条件律。钉角后的整表有格条件，因为活动角配分将 $D$ 角固定，仍有 Ginibre，另块不动。其在 $U$ 上的边缘随机支配原律。故按 $a_U$ 的原边缘平均 $\xi^*$ 所得律，被直接钉角的整表律随机支配。再把 $D$ 的半径提到一，得到真实的 $X_D$ 硬端律 $\lambda^{X_D}$，进一步上升。原律及钉角律所用的格条件也可由有限周期先取任意固定柱的密度极限，条件于 $a_U$ 时固定这有限个半径再取不等式。于是有一份耦合 $(a,a')$，先对 $\xi,\xi^*$ 取有序耦合，再按 $a_U$ 原律平均，使
$$
       a\le a',\quad a_U=a'_U,\quad
         \mathcal L(a')\preceq\lambda^{X_D},\qquad
              E(a'_i-a_i)\lesssim d_i^{-3}\log^{18}(2d_i)
                       \quad(i\notin U),                            \tag{5}
$$
$d_i=\operatorname{dist}_\infty(i,D)$。最后一项用 $i$ 附近半径 $\lfloor d_i/2\rfloor$ 的两种极端外界夹逼与[体积倒数 (1)](volume.md#结论)。给定未来外角的冲突未用于这里的夹逼，所涉及的是未给定外角的正耦合图和硬端图。

## 位置导数

取 $l_i=\lfloor d_i/8\rfloor$，$B_i$ 是在 $i+Q_{l_i}$ 全正角外界下 $i$ 及其邻点的最大单位角磁化。在 $a\le b\le a'$ 时
$$
             0\le \partial_{b_i}H(b)\le
                                C B_i(a')\qquad(i\notin U).         \tag{6}
$$
确实给定表的导数为
$$
       \frac{\beta}{2\sqrt{b_i}}\sum_{j\sim i}\sqrt{b_j}
             \left(\langle\cos(\theta_i-\theta_j)\rangle_{D+}
                           -\langle\cos(\theta_i-\theta_j)\rangle\right).
$$
如[远壁导数](radial.md#远壁的局部导数)，括号至多为两点的局部全正单位角磁化之积。除以 $\sqrt{b_i}$ 时，对 $i$ 用一次[单点割边式](../xy/envelope.md#热核的单边和割边)，其单位角磁化至多 $C\sqrt{b_i}$ 乘邻点的最大单位角磁化。故实际上 (6) 右端可换成 $C B_i(a')^2$。先在大自由盒微分，若局部盒超出当前角图，则在两点积比较中先用相交部分、只接现有外边的全正界，再补边至整个局部盒。

按 (5) 及[硬端局部正矩 (4)](radial.md#两种硬壁单点)，对每个固定 $p$ 有 $E B_i(a')^p\lesssim_{p,\eta}d_i^{-p(1/2-\eta)}$，因为真实 $X_D$ 端距此小盒有正比例间隙。于是对任意 $\eta>0$，除去 $O_\eta(d_i^{-10})$ 的概率，平方版导数至多 $C d_i^{-1+4\eta}$。坏事件取常数。沿坐标积分，(5) 给
$$
 \begin{aligned}
   E[H(a')-H(a)]
      &\lesssim \sum_{i\notin U}
          \big[d_i^{-4+4\eta}\log^{18}(2d_i)+d_i^{-10}\big]\\
      &\lesssim_\eta R^{-1+5\eta}.
 \end{aligned}
$$
第一步先在自由盒计算再送极限即可。由 (4) 得 (1)。取两处互离的较大邻域，可用有界数目的盒并成。将 $f_1,f_2$ 换成各自邻域的表条件期望，再用[整盒表的总变差](radial.md#结论)即得 (2)。
