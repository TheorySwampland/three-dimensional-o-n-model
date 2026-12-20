# 高斯反设下镜面根本身的跨尺度命中

**研究稿，待复核。** 取三维最近邻零场铁磁 XY，$\beta=\beta_\chi$，自由态。记 $z_x=e^{\mathrm i\theta_x}$，$G_{xy}=\langle z_x\bar z_y\rangle$，$g(l)=G_{0,le_1}$，$Q_l=[-l,l]^3\cap\mathbb Z^3$，$X_l=\sum_{Q_l}G_{0x}$，$A_l=X_l/l^3$。以下距离用最大范数。记 $C(U)=\langle z^U\rangle$，点名兼作单位荷。

取格点镜面 $\{x_1=0\}$，$a=ne_1$，$b=\vartheta a=-ne_1$，撇号也表示该反射。在反射对称有限自由盒内按[单份折叠](../sector/fold.md)取 $\alpha$ 配对。用[局部时间](../sector/residue/fold-moment.md)的记号，每条触面迹 $p$ 在点 $x$ 有非负份额 $L_p(x)$，总和 $\Lambda_x\le1$。在根 $a$ 定义选迹概率律
$$
 \mathbb E_* f=\frac{\mathbb E\sum_p L_p(a) f(p,\text{构型})}
                         {G_{ab}^{\rm box}} .
$$
这由 $\mathbb E\Lambda_a=G_{ab}^{\rm box}$ 归一。先固定全部位置和尺度，取自由盒穷竭，下述概率取下极限即可。无须假设整条迹在无限体积中有限。

## 结论

假设按方差归一的磁场所有标度子列极限的四点均满足 Wick 分解。取
$$
 p_0=13/10,\qquad
 \mathcal R=\{r=2^i:\ r^{5/2}g(r)=
 \max_{0\le j\le i}2^{5j/2}g(2^j),\quad g(2r)\le 2^{-p_0}g(r)\}.
$$
则 $\mathcal R$ 无界。存在 $d,r_0<\infty$ 与 $\epsilon>0$，对所有 $r\in\mathcal R$、$r\ge r_0$，以及 $n\ge dr$ 满足 $g(2n)\ge\kappa A_n$，有
$$
 \boxed{\quad
 \liminf_{\rm box}\Pr_*\left\{
      \sum_{r/2\le |x-a|\le 3r} L_p(x)\ge\epsilon X_r
                           \right\}\ge\epsilon .
 \quad}                                                           \tag{1}
$$
常数只依赖模型和固定 $\kappa>0$。可取模型常数 $\kappa$ 使所有充分大的 $n\in\mathcal R$ 都合格。半径比 $n/r$ **没有上界**。(1) 读的是按根选出的同一条迹。将每点局部时间换成是否被这条迹访问也成立。相同尺度上，[同荷重配](pairedmoment.md)的两条开迹亦满足 (1)，用其总份额 $L_x$ 代替 $L_p(x)$，用 $\mu/G_{ab}^2$ 作概率。

特别地，任取 $m$ 个这样的内半径及同一合格外半径，按根选出的迹以一致正概率在至少 $c m$ 个壳上达到 (1) 的质量。此处只得常数概率，下文没有在旧壳回避条件下重复使用 (1)。

## 半径和常数

由[临界格点界](../infrared/scale.md)有 $g(r)\gtrsim r^{-2}$ 和 $A_s\lesssim(r/s)A_r$（$s\ge r$）。由[四点行列式 (1)](conedrop.md)，四点 Wick 反设给 $g(r)\lesssim_\delta r^{-4/3+\delta}$。因此 $r^{5/2}g(r)$ 沿二进半径趋于无穷，而 $r^{p_0}g(r)$ 趋于零。从任意前者的纪录开始，向后找到第一步 $g(2r)\le 2^{-p_0}g(r)$。此前每一步均使前者增加，故所找到的 $r$ 仍为纪录。

以下单尺度论证只用 $r\in\mathcal R$ 和一个局部四点亏损小的条件。由纪录和轴向单调，对 $1\le s\le r$ 求和得
$$
        X_s\le C s^{1/2} r^{5/2} g(r),\qquad
        u:=g(r)\asymp A_r,\qquad X_s/X_r\le C(s/r)^{1/2}.            \tag{2}
$$
下界用 $G_{0x}\ge g(|x|_1)$。对充分大的 $n\in\mathcal R$，$g(n/2)\le 2^{5/2}g(n)$，由轴向对数凸性 $g(2n)\gtrsim g(n)\gtrsim A_n$。这也说明外端条件可满足。

记 $B=G_{ab}=g(2n)$，$v=g(2r)$。设
$$
  x\in D_2=a+2r e_2+Q_{\lfloor h r\rfloor},\qquad
  y\in D_1=a+r e_2+Q_{\lfloor h r\rfloor}
$$
其中 $0<h<1/20$ 固定。由 $g(|z|_1)\le G_{0z}\le g(|z|)$、轴值凸性和 (2)，
$$
 G_{ay},G_{xy}=u+O(hu),\qquad G_{ax}=v+O(hu).
$$
这里及下文并列的等式分别适用于各项。$a,x,y$ 中任一点到任一镜像点的二点均为 $B+O_\kappa((r/n)B)$。这是因为在距离 $2n+O(r)$ 的区间，轴向一格差至多 $C g(n)/n$。还用到 $B/u\lesssim r/n$。

## 一个远端的四点检验

对任意小的固定 $\eta>0$，先把 $h$ 取足够小，再把 $d$ 取足够大。则只要 $r$ 充分大，在 $D_2\times D_1$ 中至少半数点对满足
$$
                T=C(a+x-y-b)\ge(2-\eta)uB .                        \tag{3}
$$
需要注意 $b$ 与 $a$ 互为镜像，而[远端四点估计](outerleg.md)中的三个近端原本要一起平均。

取非负光滑窗在 $Q_{6r}$ 的连续对应盒上为一，支在 $Q_{7r}$ 的对应盒内，中心移至 $a$。以下固定形状，按点积方差一归一化得 $M=\sum f_i z_i$。记 $\Delta_r=1-\langle |M|^4\rangle/2$。由[固定同号插入 (1)](uniformtilt.md)及复 Wick 上界，非负误差
$$
  E(i,j,k;b)=G_{ib}G_{jk}+G_{jb}G_{ik}-C(i+j-k-b)
$$
满足
$$
 \sum f_i f_j f_k E(i,j,k;b)
     \le 2\sqrt{\Delta_r}\,\langle M\bar z_b\rangle
     \le C_\kappa\sqrt{\Delta_r}\, B/\sqrt u .
$$
内盒中 $f_i\asymp r^{-3}/\sqrt u$，由 (2) 和倍增即得。取 $t$ 均匀于 $Q_r$，$x,y$ 分别均匀于 $D_2,D_1$，相互独立。三元组 $(a+t,x+t,y+t)$ 不重复，故
$$
              \mathbb E_{t,x,y} E(a+t,x+t,y+t;b)
                      \le C_{\kappa,h}\sqrt{\Delta_r}\, uB .         \tag{4}
$$

平移回去后末端为 $b-t$。记 $b_t=b-t$，在零坐标镜面用反射 Cauchy–Schwarz，得
$$
 |C(a+x-y-b_t)-C(a+x-y-b)|
                         \le C_\kappa u B\sqrt{r/n} .               \tag{5}
$$
具体地，近侧三腿 $z_a z_x\bar z_y$ 的反射范数平方按复 Wick 至多 $C_\kappa B u^2$，因为每种配对至少有一对跨面。远侧 $z_{b-t}-z_b$ 的反射范数平方是两个自反射二点减去两倍混合反射二点，至多 $C_\kappa B r/n$。近端与远端二点本身的移位误差同样由轴值夹逼控制。结合 (4) 并利用 $\Delta_r\to0$ 得 (3)。此处四点收敛只用于固定窗，矩一致可积性见[磁场矩界](../os/field.md)。等价地，单个合格半径只需 $\Delta_r$ 小于依赖 $\kappa$ 的固定正常数。

## 不假定六点收敛

记 $F(U)=C(U-\vartheta U)$。由反射 Cauchy–Schwarz，
$$
                 F(a+x-y)\ge T^2/B .
$$
另一方面，设 $\zeta=h+r/n$。由复 Wick 逐项上界，
$$
 F(a-x+y),\ F(a-x-y)\ \le\
           B(u+v)^2+2B^3+O_\kappa(\zeta B u^2).                     \tag{6}
$$
例如第一项中，单次跨面的配对在近侧将 $x$ 与 $a$ 或 $y$ 配，镜像侧有同样两种选择；余下的跨面因子是 $B+O_\kappa((r/n)B)$。三次跨面恰有两种选择。第二项在近侧把 $a$ 配给 $x$ 或 $y$，计数相同。

关键是 $2^{-13/10}<\sqrt2-1$，故 $4-2(1+v/u)^2$ 有绝对正下界。先取 $\eta$ 充分小，再按上述次序取 $h,d,r_0$。由 (3)、(6) 及[两开迹换向 (7)](pairedmoment.md)，在至少一半点对上有
$$
 4\mathbb E[\Lambda_a\Lambda_x\Lambda_y]
        \ge F(a+x-y)-F(a-x+y)-F(a-x-y)\ge c B u^2.                  \tag{7}
$$
这里和下文当左边依赖有限盒而右边用全格读数时，意指充分大有限盒上的估计，常数可减半。证明先在有限图使用换向公式，再取有限多个 Fourier 矩的极限。无须将六点读数换成 Wick 等式。

同样，$C(a-x+y-b)$ 和 $C(a+b-x-y)$ 都至多 $B(u+v)+O_\kappa(\zeta Bu)$。代入[同荷重配 (1)](pairedmoment.md)，得到其 (5) 所需的正下界，环带可改为 $r/2\le |x-a|\le 3r$。由 (2) 及该文 (6) 即得同荷版本。

## 从二访下界到同一条迹

以下用 $\mathbb E_*$ 时，若变量与选中的迹无关，等价于用 $\Lambda_a$ 偏置。令 $V=\{x:r/2\le |x-a|\le 3r\}$，$N=X_r^{-1}\sum_{x\in V}\Lambda_x$。由 (7)，$\mathbb E_*N^2\ge c_0>0$。而[触面三标记 (10)](../sector/residue/third.md)给
$$
 \mathbb E_*(\Lambda_x\Lambda_y)\le C_\kappa(A_r^2+A_r G_{xy})
 \qquad(x,y\in V).
$$
取 $s=\lfloor\delta r\rfloor$，$Q=X_r^{-2}\sum_{x,y\in V,\ |x-y|\le s}\Lambda_x\Lambda_y$，由 (2) 有
$$
          \mathbb E_* Q\le C_\kappa(\delta^3+\sqrt\delta).
$$
取 $\delta>0$ 充分小而固定，令 $\mathcal E=\{Q\le N^2/12\}$，则 $\mathbb E_*[N^2;\mathcal E]\ge c_0/2$。

对 $V$ 内四个两两相距大于 $s$ 的点，有
$$
 \mathbb E[\Lambda_a\Lambda_{x_1}\Lambda_{x_2}\Lambda_{x_3}\Lambda_{x_4}]
                       \le C_{\kappa,\delta} B A_r^4 .              \tag{8}
$$
事实上，按[标号插入](../sector/residue/fold-moment.md)在这五个点各放一枚标记。对五枚都在触面迹上的构型，逐条按迹上的先后给标记交替指定正负号。剪开后相邻标记间的段两端异号，最外段通面。逐段改变 $\alpha$ 方向使每枚标记的两个端头都具有指定符号，保留 $\eta$ 不动。给定原标签的连接及顺序可以反向恢复，分类数只依赖五。输出是某个 $F(\sum_i \pm x_i\pm a)$ 的子事件。每点只有一个内侧自旋，五个内点两两分离；因五为奇数，复 Wick 上界中每项至少含一个跨面因子，其余四个因子至多 $C_\delta A_r$。这证明 (8)。

在 $\mathcal E$ 上，$N^4$ 展开中有近对的项至多 $6 QN^2\le N^4/2$。分离项由 (8) 求和，故 $\mathbb E_*[N^4;\mathcal E]\le C_{\kappa,\delta}$。用 Cauchy–Schwarz 得 $\Pr_*(N\ge c_1)\ge c_1$，其中 $c_1>0$ 一致。

最后由[不同触面迹恒等式 (1)](../sector/residue/fold-moment.md)，
$$
 \mathbb E_*(\Lambda_x-L_p(x))
    =\frac{\langle z_a z_x\bar z_{a'}\bar z_{x'}\rangle}{G_{ab}^{\rm box}}
    \le C_\kappa B,\qquad x\in V .
$$
求和除以 $X_r$ 至多 $C_\kappa B/A_r\le C_\kappa r/n$。再增大 $d$ 后，用 Markov 不等式即得 (1)。对任意有限多个壳，成功壳数的均值至少为 $\epsilon m$（下极限意义），且至多为 $m$，故有结论所述的正概率。

本页去掉了[触面根单壳下界](foldsplit.md)所需的荷二比值下界和普通二点的全局幂律比较，改用普通磁窗四阶亏损小及明确的二点纪录。临界性用于滑动估计、两种纪录的存在和四点行列式推论。仍需控制在外壳已经回避的样本上损失了多少 (7) 的正差，或给出另一种排除低分样本的论证。单靠命中壳数的正比例期望不能排除正概率的低分分支。
