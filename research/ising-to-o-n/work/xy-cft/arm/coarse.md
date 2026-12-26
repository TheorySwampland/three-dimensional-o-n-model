# 稀疏体窗的二荷增压和无对数一臂界

**研究推导，待复核。** 三维最近邻 XY 在自由磁化率端点 $\beta_\chi$。假设[非零全格距磁极限](../normalization.md)。写
$$
  g_s=a_s^2=\langle z_0\bar z_{s e_1}\rangle,\qquad
  b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle,\qquad z_x=e^{\mathrm i\theta_x}.
$$
两个期望都在全格零场自由态取。[真谐波正则变化](../pole/harmonic.md)给 $a_s,b_s$ 的指数分别为 $-\Delta,-D_2$，且
$1/2<\Delta<3/4$、$2\Delta<D_2\le3/2$。取标准固定端柱曲率 $T_R$，$W_R,U_R$ 为 $Q_R=[-R,R]^3$ 外全固定零角时中心的一、二荷均值。

## 结论

任意 $\eta>0$ 有
$$
     \boxed{\begin{aligned}
       W_{5R}&\le C_\eta a_R(1+T_R)^{\Delta/D_2+\eta},\\
       U_{5R}&\le C_\eta b_R(1+T_R)^{1+\eta}.
     \end{aligned}}                                                  \tag{1}
$$
包含 $D_2=3/2$。若 $D_2<3/2$，第二行还可取 $\eta=0$，见末段。两个估计均不要求 $R$ 为纪录。

要点在于[一盒真二荷指数矩](../../non-gaussianity/radiallaw/charge.md)的交换可以直接对正窗重复标号。设 $L$ 为充分大的固定整数，例如 $2^{12}$，$s\ge1$ 为二进半径，$n\ge1$ 为整数。在粗格 $Q_n$ 上记
$$
    Z_i=\frac1{a_s |Q_s|}\sum_{x\in Ls i+Q_s} z_x .
$$
对 $2\Delta<\rho<D_2$ 和任意 $0\le \lambda_i\le n^{\rho-3}$，有与 $n,s$ 无关的 $c_\rho>0,C_\rho<\infty$ 使
$$
           \boxed{\quad\left\langle
             \exp\!\left(c_\rho\left|\sum_{i\in Q_n}\lambda_i Z_i^2\right|
                              \right)\right\rangle\le C_\rho .\quad} \tag{2}
$$
这里同时选择了两种尺度。格内实部 $\Re Z_i^2$ 是两枚同号普通荷的实部，格间按二荷单位求和。即使真单点二荷在 $b_R$ 单位会出现[发散的白噪声项](../integrated.md#两种情形)，(2) 仍成立。

## 零场初值

普通标签指 $Z_i$ 或 $\bar Z_i$。同处两枚同号标签可以注明为一个双荷端。令
$$
     D(r)=a_{Lsr}/a_s,\qquad B(r)=r^{-\rho}\qquad (1\le r\le n).
$$
粗格距离均取最大范数，下截到一。将上限放大到 $4n$ 也沿用此定义。$D(1)\asymp1$，$D$ 随距离不增，且对 $l\le r$，
$$
     c(r/l)^{\Delta-\delta}\le D(l)/D(r)
                   \le C(r/l)^{\Delta+\delta},
$$
取固定小 $\delta>0$ 使 $\Delta+\delta<\rho$。$B$ 及 $D$ 对固定倍率均可比。普通核 $G(i,j)=\langle Z_i\bar Z_j\rangle\asymp D(|i-j|)^2$，包括同点，后者用 $2\Delta<3$ 作盒内求和。

对 $t=1\vee|i-j|$ 有
$$
                 \langle Z_i^2\bar Z_j^2\rangle\lesssim B(t)^2 .    \tag{3}
$$
同点用普通 Wick。异点先关于两团主轴坐标的中垂格面作反射 Cauchy，把上界换成轴向同宽度两团相隔 $Ls t$ 的值。在两团不相交的偶数轴距上，此值随距离不增。确实中间格面的反射 Cauchy 给相邻三项的对数凸性，而由普通 Wick 有界。向下取相邻二进距离，用[两团同号四点 (2)](../exact.md#结论)，上界为
$C (b_{Ls t}/b_s)^2\lesssim B(t)^2$。该处用普通核的盒平均作定标，和 $g_s$ 只差常数倍。

一双荷和两普通腿有
$$
 H_{jk}(i)=\langle Z_i^2\bar Z_j\bar Z_k\rangle
       \lesssim B(r)D(u)D(v),\qquad
 u=1\vee|i-j|,\quad v=1\vee|i-k|,\quad r=\min(u,v).                  \tag{4}
$$
若 $i$ 与其中一点重合，普通 Wick 足够。否则在以 $i$ 为原点的粗格中，把 $j,k$ 各连到本点主坐标所在的有号轴上半径 $r$ 的点。两个轴点若正交用其和作中继，若相反另经垂直轴及两次正交中继。连成的每一段，两端的某个共同有号坐标都至少是 $r$。首段与末段该坐标分别可取 $u,v$ 和 $r$。

对一段 $a,b$，在上述有号坐标值 $Ls r/2$ 处反射。双荷侧的范数至多 $C B(r)$，由 (3)。另一侧反射后的两对普通腿用 Wick，范数至多 $C D(|a|)D(|b|)$，因为本段的两点在共同方向上的坐标各自等于本点的最大范数。对段上各点 $w$ 记 $G_w=G(i,w)$。量 $H_{ab}(i)/(G_aG_b)$ 满足带绝对常数的三角不等式，由下一段的标签交换，对 $Z_i^2\bar Z_a\bar Z_b$ 与 $Z_i\bar Z_w$ 冻结共有的一枚 $Z_i$，指定另一枚 $Z_i$。每段的比至多
$C B(r)/(D(u)D(v))$，因中间点半径均为 $r$。相加有固定段数，得 (4)。

下面零场与有场都用[任意标号同时换表 (3)](../../non-gaussianity/radiallaw/charge.md#任意标号同时换表)。两张表先冻结任意共有标签，指定未冻结的一枚，将它和另一枚未冻结标签分别移往相反的表。原两矩的乘积至多为所有这类输出乘积之和的固定倍数，标号总数有固定上界。普通标签可以是这里的整枚体窗，因为其格点展开系数非负，正半平面上的源代换和多仿截断仍适用。零场时两份各自需要总荷为零。

按粗格中心定义最近距离 $d_i$，上截到 $n$、下截到一，单独一个端用 $n$。令 $W(P)$ 为表内各普通端付 $D(d_i)$、双荷端付 $B(d_i)$ 的乘积。对至多两双荷两普通端的表 $P$，零场矩至多 $C W(P)$。一双荷时用 (4)。两双荷时须符号相反，若还有两普通端则将该表与 $Z_i\bar Z_j$ 交换，冻结两枚共有标签，指定第一个中心余下的 $Z_i$。用 $t=1\vee|i-j|$，得
$$
 \begin{aligned}
   &\langle Z_i^2\bar Z_j^2 Z_p\bar Z_q\rangle G(i,j)\\
   &\qquad\lesssim B(t)^2
         [G(i,j)G(p,q)+G(i,q)G(j,p)]
             +H_{jq}(i)H_{ip}(j).
 \end{aligned}
$$
最后一项由 (4) 至多为 $C D(t)^2 W(P)$。方括号中交换配对项同样满足所需界，因为
$$
         \frac{B(t)^2 D(d_i)D(d_j)}{D(t)^2}
                            \lesssim B(d_i)B(d_j).
$$
其余情形由 (3) 或普通 Wick 立即得到。

## 窗平方的正倾斜

令 $M=\sum\lambda_i\Re Z_i^2$，$F(t)=\langle e^{tM}\rangle$，以 $C_t(P)$ 表示按 $e^{tM}$ 归一后的矩。对 $t\ge0$，每个新项是非负倍数的 $\cos(\theta_x+\theta_y)$。所以 $C_t(P)\ge0$ 且 $F(t)C_t(P)\ge C_0(P)$，直接按 Fourier 展开。普通键的第一轴耦合增加某个 $J'\ge0$，第二轴耦合减少同一个 $J'$，同点项等于常数减去非负倍数的 $Y_x^2$。因此[实铁磁图 Lee–Yang 锥](../../continuity/cone-source.md#实铁磁图)适用，前述交换在整个正倾斜区间成立。先对有限自由图应用交换，再送全格。固定 $n,s$ 后都是有界连续局部读数。

令 $C_*$ 为零场初值上界的统一常数。在
$$
        F(t)\le2,\qquad C_t(P)\le 2 C_* W(P)
              \quad(\text{至多两双荷、两普通端})                      \tag{5}
$$
下有
$$
        C_t(P)\le C W(P)
              \quad(\text{至多三双荷、两普通端}).                     \tag{6}
$$
说明[三端退到两端的计价](../../non-gaussianity/radiallaw/charge.md#从三端退到两端)在此处的各项输入。短距离 $d_i<2/\kappa$ 的双荷从开始拆为两普通标签，$\kappa>0$ 充分小而固定。每个其它双荷在距离 $l_i=\lfloor\kappa d_i\rfloor$ 放一枚辅助反号标签，可在粗格盒内向内取。写
$$
               D_i=D(d_i),\qquad A_i=D(l_i)^2,\qquad B'_i=B(l_i).
$$
中心与其辅助标签的一对称为完整偶极。其零场矩 $\asymp A_i$，而两中心间普通标签的二点至多 $C D_i D_j$。有
$$
       A_i\gtrsim\kappa^{-2(\Delta-\delta)}D_i^2,\qquad
       B'_iD_i/\sqrt{A_i}\lesssim_\kappa B(d_i).
$$
故至多三对完整偶极的合表矩至少是 $c\prod A_i$。确实在零场以最后一对与此前各对作交换，非整对转移的输出按普通 Wick 必有至少两条跨中心配对，其合计与 $\prod A_i$ 之比为 $O(\kappa^{4(\Delta-\delta)})$。对偶极数归纳，取 $\kappa$ 足够小即可。有倾斜时用 $F(t)\le2$。

此后原计价证明只用已给的交换、该分母下界及 (5)。具体而言，完整偶极付 $A_i$，剩余一腿付 $D_i$，自带辅助腿的双荷付 $B'_i\sqrt{A_i}$，裸双荷付 $\max(B(d_i), B'_i D_i/\sqrt{A_i})$。孤立双荷的倾斜后矩也由 (5) 支付 $C B(n)$。普通表配空表逐对消去就用 (5) 的普通两端界，因此拆短端时无须假设窗标签有逐样本一致上界。将所有仍有双荷处的完整偶极放入第二表，冻结两表已共有的标签，移动指定中心的另一枚标签。首表少一双荷，次表除完整偶极与孤腿外至多两枚各带辅助腿的双荷或一枚裸双荷，按所引计价逐次消去。交换前后完整偶极的费用由分母抵消，得到 (6)。

添加一双荷 $j$ 后记表为 $P_j$。旧表各端除离 $j$ 最近的一端外，最近距至多缩短为原来的一半。若最近粗格距离为 $r$，上截到 $n$、下截到一，则该端权至多放大 $C(n/r)^\rho$，新端再付 $r^{-\rho}$。因此
$$
       \sum_j\lambda_j W(P_j)\le C W(P)
$$
由 $2\rho<3$，空表亦然。这给出在 (5) 的区间内
$|(\log F)'|\le C$ 和 $|\partial_t C_t(P)|\le C W(P)$ 对 (5) 中所有表同时成立。首次到达法给统一正区间。最后对实部正负号和虚部作整体旋转，再用 Hölder，得到 (2)。

## 从混合压强到一臂

在 $Q_{4R}$ 外全正固定，相应的原盒内场记作 $h$。若 $A$ 是 $Q_R$ 内任意非负系数的整荷余弦和，写
$$
      D(A,h)=\log\langle e^A\rangle_h-\log\langle e^A\rangle_0
$$
两项均在该有限盒内计算。则
$$
          \langle A\rangle_h
         \le \log\langle e^A\rangle_\infty+C T_R .                  \tag{7}
$$
右侧为全格自由零场。事实上将 $A$ 换成 $A+t\sum_{Q_R}X_i$ 后 $D$ 不减。微分得到两个磁化之差，非负性由整荷余弦的 Ginibre 不等式。送 $t\to\infty$ 后 $A$ 在全钉点取常数，恰好消去。剩余的混合压强按[相对角比较 (5)](../../large-charge/arm.md#分隔面两边各作一次反射)至多为 $2\log(2)$ 乘混合角曲率，该曲率至多 $6T_R$，由[内外环带估计](../../large-charge/arm.md#强场和软场各自的代价)。最后用 Jensen 及零场增边即得 (7)。

置 $w=W_{5R}$，选最小的二进半径 $s$ 使 $a_s\le\epsilon w$，$\epsilon>0$ 为充分小的固定数。若 $s>R/(2L)$，则 $w\lesssim a_R$ 已足够。否则取 $n=\lfloor R/(2Ls)\rfloor$。上面的每个小窗都在 $Q_R$ 内，每处磁化至少 $w$。于是
$$
      \langle\Re Z_i^2\rangle_h
        =\langle(\Re Z_i)^2\rangle_h-\langle(\Im Z_i)^2\rangle_h
                \ge w^2/a_s^2-C\ge1.
$$
这里横向核可撤场并用全格零场上界。对
$A=c_\rho n^{\rho-3}\sum_{i\in Q_n}\Re Z_i^2$
合用 (2)、(7) 得
$$
                  (R/s)^\rho\le C_\rho(1+T_R).
$$
由 $a_s\asymp w$，任取 $\delta>0$ 皆有 $w\lesssim a_R(R/s)^{\Delta+\delta}$。由[原半径二荷 (1)](calibrate.md#结论)还有 $U_{5R}\lesssim b_s\lesssim b_R(R/s)^{D_2+\delta}$。取 $\rho$ 充分接近 $D_2$ 再取 $\delta$ 充分小，即为 (1)。

若 $D_2<3/2$，可在 (7) 直接取
$A=c(R^3 b_R)^{-1}\sum_{Q_R}\cos(2\theta_i)$。
这里[一盒真二荷指数矩 (2)](../../non-gaussianity/radiallaw/charge.md#结论)的向内上界取 $D_2<\rho'<3/2$，所需的零场初值由[各自最近距离](../row.md#各点分别按最近距离定标的一荷二荷联合界)在自由态给出。该证明其余步骤仅在有限图作交换后送热力学极限。也可在上文改用单点标签 $Z_i=z_i$，$D(d)=a_d$，$B(d)=b_d$，导数求和用 $B(r)\le C B(n)(n/r)^{\rho'}$ 和 $\lambda_i=1/(n^3 b_n)$。由于 $Q_R$ 中各点二荷均值至少 $U_{5R}$，这就给出 $U_{5R}\le C b_R(1+T_R)$。
