# 在弱桥上留一枚旧位置并计以后的响应变化

**研究推导，待复核。** 先在有限零场铁磁图取 $N=3,4$，平方半径 $0<q\le1$，$\sup_i\sum_j J_{ij}\le L$。取非负 $W,f$，只假设 $G(f,f)\le1$，$G=V_q$ 仍用实际长度的 $z=s^1+\mathrm i s^2$ 计。桥 $\mu^q_{W,f}$ 不归一化。此节时间 $t,r$ 尚未定标，$q_r$ 是读到 $r$ 的平方半径，$I_r$ 是位置。固定旧点 $x$，记 $P_r=V_{q_r}(x,f)$。对另一点 $i$，写
$$
       k=G(i,x),\qquad p_i=G(i,f),\quad p_x=G(x,f),\qquad
       k_*=k+p_i p_x,\qquad K=\langle z_i^2\bar z_x^2\rangle_q .
$$

## 保留当前旧点响应的小值

设 $0<\tau<\infty$。则
$$
 \boxed{\begin{aligned}
 &\int d\mu^q_{W,f}\int_{t<r}
     \mathbf1_{\{I_t=x,I_r=i,\ P_r\le\tau p_x\}}\,
                       dt\,|dP_r|\\
 &\quad\lesssim_L
       \frac{G(W,x)}{q_i^2}
          (K p_i)^{3/4}\,[p_i^2 k_*^2]^{1/5}
                       [\tau p_x\, k_* p_i^2]^{1/20}.
 \end{aligned}}                                                     \tag{1}
$$
不使用 $W$ 的自配方差。也可以把 $|dP_r|$ 换成
$B_i^{q_r}(x,f)\,dr/q_r(i)^2$，其中
$B_i^Q(x,f)=\langle z_i^2\bar z_x\bar z_f\rangle_Q/2$。与[固定真起点的变化](../harmonic/priced.md#一个环带上的负幂范围)相比，旧点现在是同一条弱桥上的一枚时间，允许 $W$ 在全部图内任取。无需尺度小幂。

按[双向半径导数](../traceaxis/slope.md#普通两点和一枚标记)和标记切口，先读 $W\to x$ 及 $x\to i$ 的两段，余图称 $Q$，$h=V_Q(i,f)$ 是未读段的质量。所需上界对应的被积量为 $B h/Q_i^2$，$B=B_i^Q(x,f)$。置
$$
 F_+(Q)=\langle z_i^3\bar z_x\,E\rangle_Q,\quad
 F_-(Q)=\langle\bar z_i^2\bar z_x\,E\rangle_Q,\quad
 E=\exp(5(z_f+\bar z_f)).
$$
由[尖端角场合并](../harmonic/variation.md#在余图的角平面加场)，在给出平面振幅后用双角不等式，再用两块格条件和 Hölder，有
$$
                 Bh\lesssim B^{3/4}F_+(Q)^{1/5}F_-(Q)^{1/20}.
$$
其中格条件用在给定半径的 $B,h$ 随平面振幅同增。若 $P_r\le\tau p_x$，对同号 $\bar z_x$ 用[实场中的同号插入](../overlap/meeting.md#反号腿与有限图比较)与零场响应上界，
$$
     F_-(Q)\le 5 V_Q(x,f)\langle \bar z_i^2 E\rangle_Q
                     \le 5\tau p_x\,\langle \bar z_i^2 E\rangle_Q .
                                                                    \tag{2}
$$
确实实场下的 $\bar z_x$ 均值等于五倍从 $x$ 到 $f$ 的指定横桥质量，分块后按实场所在块和横向平面之间的格条件，该质量不超过零场值。条件在图 $Q$ 上判断，所以这一替换在对前两段积分以前完成。

## 先接回带时间的两段

先用 (2) 再作 Hölder。须分别对 $B,F_+,\langle\bar z_i^2E\rangle_Q$ 付前两段的共表质量，每项除以 $Q_i^2$。可把分母换为 $q_i^2$ 并付固定倍数。确实按[单腿逆余量](../rise/variation.md#接回前臂)展开每个插入为一批指定桥，点 $i$ 在这批桥上至少有一次访问。固定步列及 $i$ 之外的时间，若前两段在 $i$ 合计 $n$ 次访问，插入在该处合计 $l\ge1$ 次，则 $Q_i/q_i$ 在固定倍数内服从 $\mathrm{Beta}(N/2+l,n)$，二次逆矩至多 $C(1+n)^2$。在不含逆幂的读数中，把前两段分别放到最后，用[首末删段](mutual.md#不许增加公共点的删段)的指数尾支付 $n^2$，该界对任一余表成立。所付常数不依赖场展开的次数。

三项都将 $x\to i$ 给同一个角平面，给 $W\to x$ 留另一块的一根轴。放开角平面的配法，再由[两块比较](../saturation/weak/passive.md#一份正实部不等式)提出 $G(W,x)$。接回 $x\to i$ 的符号可逐项选。因此去掉这份公共因子以后，余下各项依次至多为常数乘
$$
 \begin{aligned}
 &\langle z_i^3\bar z_x^2\bar z_f\rangle_q
                                      \lesssim K p_i,\\
 &\langle z_i^4\bar z_x^2 E\rangle_q
                                      \lesssim p_i^2 k_*^2,\\
 &\langle\bar z_i^3 z_x E\rangle_q
                                      \lesssim p_i^2 k_* .
 \end{aligned}                                                      \tag{3}
$$
首行是[同号抽取](../frame/orient.md#同号端撤场)，直接从 $f$ 的那条桥开始即可。其余两行按[任意平衡表的异号配对上界](../rise/variation.md#初图只留到一枚窗的响应)，真腿之间每条边付 $k$，剩下各腿付至场端的响应，场自配给固定常数。第三行特意**先去掉旧点的那根腿**才接回中段。否则在三分量上会有本点的反号自配。合用即得 (1)。

另有不筛选的版本。在 (1) 的右端先把 $G(W,x)$ 吸收到三项各自的幂内，然后仅将末项的底数换成
$$
     k\left[G(W,x)p_x p_i^2+G(W,i)p_i p_x^2
                               +G(W,f)p_x^2p_i^2\right].           \tag{4}
$$
此时直接对 $F_-$ 使用上述的逆余量，把 $W\to x$ 加在角图内，$x\to i$ 给补块。两块比较的上界是
$$
                 k\,\langle z_W\bar z_x^2\bar z_i^2 E\rangle_q .
$$
对 $W$ 的负伙伴分别取 $x,i$ 或场端，再用同一配对估计，就得到 (4)。

## 在旧桥后的合格区域求和

采用[合格初表](../frame/restart.md#结论)的三维零场三、四分量，偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录 $3/2<\rho<2$、向外条件与有效尺度。$G(W,f)=1$，$f$ 是非负光滑磁窗。$x,i$ 限于 $sK$，$K$ 为 $f$ 正集内的紧盒。$G(f,f)$ 只须有常数上界，可先缩放 $f$ 再还原。令 $g=g_s,\ b=b_s,\ d=b/g,\ m=s^3 b$。$t$ 改为定标时间，$r$ 上仍取整个实际变化的变差。记 $\mathcal E_\delta(\tau)$ 为 (1) 左侧把 $x,i$ 求和，限 $|x-i|_\infty\ge\delta s$，再除以 $\sqrt g$。$\mathcal E_\delta(\infty)$ 表不筛选。则每个固定 $\delta>0$ 均有
$$
    \boxed{\qquad
       \mathcal E_\delta(\tau)
                \lesssim_{\delta,K} \frac{s^3g^{8/5}}d
                                \min\{1,\tau^{1/20}\}.
          \qquad}                                                  \tag{5}
$$
从旧点到发生变化的位置不需法向间隙，也未要求中间一段留盒。

事实上 $p_x,p_i\lesssim_K\sqrt g$，$K(i,x)\le2k^2$，此处以两参数 $K(i,x)$ 表 (1) 的二荷。令 $w_z=G(W,z)/\sqrt g$、$D_{xi}=1+G(x,i)/g$。两种估计分别给出 (5) 右边所示的系数，尚需乘上
$$
       \frac1{s^6}\sum_{x,i}^{\rm 限制}
                  (1+w_x+w_i)D_{xi}^{39/20}.
$$
例如在 (1) 中 $K p_i\lesssim g^{5/2}D_{xi}^2$，$p_i^2 k_*^2\lesssim g^3D_{xi}^2$，$p_x k_* p_i^2\lesssim g^{5/2}D_{xi}$。连同 $G(W,x)$ 合计 $g^{31/10}$。再付 $s^6/(m\sqrt g)$ 即得 (5) 的倍率。上述和由弱行的总质量及[每根普通行的二阶误差](../frame/array.md#一次付出整张表的二阶范数)有界。固定一端后，原周期核在给定间距外只付 $C_\delta g$。若要保留各档，可把归一行的误差在全部距离一次计入，原核的距离档 $|x-i|_\infty\asymp a s$ 另付 $C a^{3-39\rho/20}$，用[向内增长](../twoplane/regular.md#结论)。

在 $d$ 有正底且 $s^3g^{8/5}$ 有界时，(5) 将小响应部分的远距离绝对变差压成小量。不过 $\tau^{1/20}$ 不能按 $\tau$ 作分母求和，仍未控制旧点响应的对数损失。位置 $i$ 靠近 $x$ 或落到合格区域以外的费用也须另计。
