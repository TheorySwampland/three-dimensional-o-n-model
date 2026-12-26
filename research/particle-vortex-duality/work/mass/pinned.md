# 一枚真实流的磁逼近保住原格层原子

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，假定[临界标准柱曲率](../thermal/strip.md#较远标准柱)一致有界。取 $b_R<\beta_\chi$，整数 $R\to\infty$，轴向质量 $m=m_{\rm ax}(b_R)$ 满足
$$
                           0<c_0\le Rm\le C_0 .
$$
记 $v_R^2=X_R/R^3$ 为临界盒平均点积，$H_l=\sum_{z\in\mathbb Z^2}G_{b_R}(l,z)$ 为当温整层和，[层原子](inversion.md#整层谱的原子)为 $a(b_R)=\lim_{l\to\infty}e^{ml}H_l\ge1$。本页给一个单流条件，推出
$$
  \boxed{\qquad
             a(b_R)\asymp R^2 v_R^2,\qquad \chi(b_R)\asymp X_R .
         \qquad}                                                     \tag{1}
$$
这次允许在每个格距**先送距离到无穷**。[同一片的论证](fixed.md)不加单流条件，仅在分离磁场非零时保住极限可见谱底的原子。

## 局部输入

写 $X=\cos\theta,\ Y=\sin\theta$，$j_e=b_R\sin(\theta_{e^+}-\theta_{e^-})$。取 $l=\lfloor R/100\rfloor$。在以 $e^-$ 为中心的当温 $Q_{4l}$ 自由盒，用 $\mathcal N_l$ 记给定 $\partial Q_l$ 后预测的一阶范数。假定给定所需的一个小常数 $\epsilon>0$，有支在 $Q_{\lfloor l/2\rfloor}(e^-)$ 的磁多项式 $P_e$，使三个正方向的每一枚键均有
$$
  \boxed{\qquad
               \mathcal N_l(R^2 j_e-P_e)\le\epsilon .
          \qquad}                                                    \tag{2}
$$
多项式中每项有奇数个 $X$ 和奇数个 $Y$，次数有固定上界，$q$ 腿项的每组有序格点系数模至多 $C_P(R^3 v_R)^{-q}$。可随键的方向平移选取，反向键统一取负号。$C_P$ 和次数可以依赖 $\epsilon$，所需 $\epsilon$ 只依赖 $c_0,C_0$ 和柱曲率上界。这里只需一枚键，其他方向由格子对称性得到，若反射导致中心偏一格，可在输入的支撑半径中稍留余量。

**已有充分条件。** 在[临界磁流投影取等传给升温](../radial/purity.md)的全部条件和真实升温列上，(2) 对任意 $\epsilon>0$ 成立，不加[平面小块的所有奇函数预测](../thermal/visibility.md#一个精度的输入)。取该文 (2) 的磁包 $J_{h;R}$，物理半径 $h$，只用固定高精度制备。内部行列式给两色各奇，固定 $h$ 后系数符合上界。取 $0<s<1/1000$，$h\ll s$，令 $Z=R^2 j_e-J_{h;R}$。在物理半径 $s$ 的预测 $\limsup_R\mathcal N_{\lfloor sR\rfloor}(Z)\le C s^{-2}$，用[磁包 (3) 第二行](../radial/field.md#单镜传到自由盒)及[单键壳预测](sharp.md#单端在临界时的整壳预测)。在距镜的物理高度 $u\in[2s,1/100]$，按[真空逼近 (6)](../radial/purity.md#正时间的真空逼近)，平面反射范数至多 $C_s h^\zeta$。这是固定 $h,s$ 后的格距上极限，移动镜距取最大项子列即可，因磁包内部和镜像各腿互离。按[单镜到自由盒 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)由 $\lfloor sR\rfloor$ 起步取幂四，得
$$
                     \limsup_R\mathcal N_l(Z)\le C s^2+C'_s h^\zeta .
$$
该传递在移动温度的用法见[单端预测](sharp.md#单端在临界时的整壳预测)。先选 $s$ 再选 $h$，即得 (2)。所以在这一热列的任何正质量紧段，(1) 成立。该说明没有将热态纯磁空间自有的单位流自动认作原键流。

## 硬钉扎与横向远腿

沿用[整面命中 (4)](fixed.md#平面命中和全对齐)的 $D=\{0\}\times\{0,\ldots,R-1\}^2$。把 $D$ 全钉在第一色正方向，记期望为 $\mathbb E_+$。取 $k=20R$，$n>k$。则
$$
            R\sqrt{H_{2n}}
                    \le\sqrt2\sum_z\mathbb E_+ X_{(n,z)}.             \tag{3}
$$
在 $Q_{10R}$ 的每条出边沿外向取 $j_e$。对该盒外部的全部角同时转动，在 $x=(n,z)$ 读 $Y_x$，得到
$$
               \mathbb E_+ X_x=
                    \sum_{e\ {\rm 出边}}\mathbb E_+[j_eY_x] .         \tag{4}
$$
可在任一足够大的有限自由盒先做角换元，外部没有固定角。只有穿出 $Q_{10R}$ 的边出现导数，继而送自由耗尽。保留远腿为第二色至关重要。

对上述出边有
$$
             \sum_z|\mathbb E_+[P_eY_{(n,z)}]|
                              \le C_P' H_{n-k}/v_R .                 \tag{5}
$$
给出细节。任意两色单项式 $U(X),V(Y)$，系数一且无负次幂，均有
$$
           0\le\mathbb E_+ U V
                   \le \mathbb E_+ U\ \mathbb E_+ V
                   \le \mathbb E_+ U\ \mathbb E_0 V .
$$
这里 $\mathbb E_0$ 是当温零场。先在 $D$ 加任意有限非负纵场。给定全部 $Y_i^2$ 后，两色符号独立，条件均值都非负，分别递减、递增，由条件 Ising 的 Griffiths 比较。振幅满足 [FKG 格条件](../../../ising-to-o-n/work/xy-cft/amplitude/ward.md#一个逐窗估计)，故中间不等式成立。取 $U=X_i$ 又给出 $\mathbb E V$ 随纵场不增。将 $D$ 上的场送至无穷即可。

对系数取绝对值后，所有近腿可在键附近半径 $R$ 内各自求和。若有 $p$ 枚第一色腿，其总矩至多 $C_p(R^3v_R)^p$。事实上在 $D$ 周围的 $\partial Q_{5R}$ 用[局部钉扎密度](fixed.md#平面命中和全对齐) $B=W+1$ 换回零场，$0\le B\le C$，零场的和取绝对矩用 Wick 及固定倍率盒和即可。对 $q-p$ 枚第二色近腿和 $Y_x$ 用同色零场 Wick，远腿必配其中一枚。该对在 $z$ 上求和至多 $H_{n-k}$，近端位置求和至多有 $C R^3$ 个。其余各对付 $C(R^3 v_R)^2$。乘回系数即得 (5)。本步没有用远腿接到固定角的概率下界。

## 一阶壳误差在横向求和后仍小

令 $Z_e=R^2j_e-P_e$。仍用零场的局部钉扎密度 $B$，令 $F=B Z_e$。$B$ 只读 $\partial Q_{5R}$，$F$ 支在 $Q_{12R}$，在第二色反号下奇。证明
$$
       \left|\sum_z\mathbb E_+[ Z_eY_{(n,z)}]\right|
                    \le C\epsilon R\sqrt{H_{2n-2k}} .               \tag{6}
$$
对每个 $z$，读数为 $\mathbb E_0[FY_{(n,z)}]$。在时间 $k$ 作反射 $\vartheta_k$。与[零动量反射内积 (5)](fixed.md#一个固定向量同时控制所有时间)同样对两个向量作切向大方片归一平移和。由 Cauchy，只须证明
$$
         \sum_{z\in\mathbb Z^2}
            |\mathbb E_0[F\,\tau_{(0,z)}\vartheta_k F]|
                               \le C R^2\epsilon^2 .                \tag{7}
$$
对每个 $z$，两份读数由时间分隔。每份 $Z_e$ 均距本组及另一组的钉扎密度支撑至少 $3R$。用[分盒预测 (3)](../thermal/pair.md#用自由盒一阶范数预测多个标签)，对两份 $Z_e$ 在各自半径 $l$ 的盒中先预测，再用切盒后的自由预测一阶范数及 $B$ 的一致上界，得 $C\epsilon^2$。$\vartheta_k$ 所反射的整份 $Z_e$ 在其镜像盒中的预测范数相同，包括反向边的号。切盒只用临界柱上盖。

若 $|z|_\infty>50R$，沿实现该距离的切向坐标作转移。在两组各自距中心 $20R$ 的镜面准备，二者各自反射平方仍由同一分盒给 $C\epsilon^2$，相应向量都去真空。由[原格正交补谱底 (2)](threshold.md#谱的下限)，中间的转移再给 $e^{-m(|z|_\infty-40R)}$。因此可求和得 (7)。这个步骤用的是分离双份的一阶预测乘积，未把 (2) 加强成普通二阶范数。对每个固定格距的绝对可和性也由转移隙给出。于是 (6) 成立。

## 先送距离

出边数 $O(R^2)$，把 (5)、(6) 代入 (3)、(4)，得到对全部 $n>k$
$$
          R\sqrt{H_{2n}}
            \le C\epsilon R\sqrt{H_{2n-2k}}+C_P''H_{n-k}/v_R .       \tag{8}
$$
常数 $C$ 与 $P$ 无关。先在每个格距乘 $e^{mn}$，让 $n\to\infty$，得
$$
       R\sqrt{a(b_R)}
            \le C\epsilon e^{mk}R\sqrt{a(b_R)}
                      + C_P'' e^{mk}a(b_R)/v_R .
$$
取 $C\epsilon e^{20C_0}<1/2$。固定温度的层原子严格正，故可除以其平方根，得 $a(b_R)\gtrsim R^2v_R^2$。再用 $\chi(b_R)\ge a(b_R)\coth(m/2)$ 及[实际磁化率上界](limit.md#同一格距和磁单位)，即得 (1)。

沿 $Rm\to\mu>0$ 的任何磁收敛列，(1) 给 $a(b_R)\coth(m/2)/X_R\gtrsim1$，故[层谱 (4)](limit.md#一个二阶矩与一个层谱检验)在 $\mu$ 有原子且 $M=\mu$。系数随 $\mu$ 离零的紧段一致。若另有欧氏协变，$\Sigma(\{\mu\})$ 在该段一致正。本页尚未证明 $\mu$ 与更高磁谱严格分离，亦未确认原格该处一颗原子的归一权重等于极限整颗原子的权重。
