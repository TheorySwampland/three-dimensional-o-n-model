# 折叠后的标记生存与换向

接续[镜面折叠](fold.md)的点镜面记号。有限图左右反射相同，共有镜面 $S$，左内区为 $L$。折叠有向边在红层与蓝层合并时，原方向记 $\eta$，蓝反向后记 $\alpha$。在 $L$ 两套方向均按外端平衡，镜面只有 $\eta$ 平衡。全图配分函数为 $Z$。

## 两个核

固定 $W\subset L$，取 $a,b\in L\setminus W$。插入红层 $z_a$、蓝层 $\bar z_b$，即全图读数 $G_{a,\vartheta b}$。此时 $\alpha$ 外端同号，$\eta$ 外端异号。

* 定义 $M_W(a,b)$ 为在 $L$ 给 $\alpha$ 逐点均匀配对后，所有经过 $W$ 的分支都是不碰面、没有外端的闭迹的质量。两条带外端的 $\alpha$ 迹必各自通面。
* 定义 $Q_W(a,b)$ 为在 $L$ 改给 $\eta$ 逐点均匀配对后，所有经过 $W$ 的分支都是不碰面、没有外端的闭迹的质量。外端间可以直接连通，也可以分别通面。这里仍暂不在面上配对。

两核的外腿都保留标签，即使 $a=b$ 也这样处理。质量均以 $Z$ 为分母。以 $\Lambda=1-t$ 表示[触面局部时间](residue/fold-moment.md)，有

$$
\boxed{
M_W(x,x)=\mathbb E\left[\Lambda_x\,\mathbf1_{\Lambda|_W=0}\right],
\qquad M_W\preceq Q_W,\quad Q_W\succeq0 .}
\tag{1}
$$

第一式由在 $x$ 放一条红色标记自环、切开并反转负端至镜面的 $\alpha$ 段得到。标记位于触面迹的条件概率为 $\Lambda_x$。反向保留所有触面段所在点。$\Lambda|_W=0$ 几乎处处等价于没有触面迹访问 $W$。

证明两个矩阵不等式。披露所有碰到 $W$ 的闭迹，要求它们没有外端且不碰面。在 $M_W$ 中这些是 $\alpha$ 闭迹，记录它们的 $\eta$ 方向，已披露 $\eta$ 散度记为 $2q$。如[折叠推导](fold.md)式 (4) 拆配对因子，对 $W$ 处未披露半边禁止出现，故在 $W$ 令 $p_v=0$，在其余点令 $p_v=\sqrt{t_v}$，在面上令 $p_v=1$。这里的 $t$ 是此次披露的新积分变量。收纳所有披露权与 $1/Z$ 为正测度 $\rho$。设 $A(k;\tau)$ 为在左半、边界角 $\tau$ 给定时耦合 $pJp$ 并插入荷 $k$ 的未归一化角积分。记

$$
B_a=p_a A(q+a;\tau),\qquad C_a=p_a A(-q+a;\tau).
$$

对 $M_W$，余下两份图需承担相同荷 $q$，故

$$
M_W(a,b)=\int B_a\overline{C_b}\,d\rho\,d\tau.
\tag{2}
$$

对 $Q_W$，交换上述披露部分的两套方向。指定闭迹改在 $\eta$ 配对，$\alpha$ 获得散度 $2q$，故余下两份图分别承担 $q,-q$。披露只用内边，交换保权，也没有改变余图在镜面所需的 $\eta$ 平衡。于是

$$
Q_W(a,b)=\int B_a\overline{B_b}\,d\rho\,d\tau.
\tag{3}
$$

对全部披露的非配对方向反向，$q$ 变为 $-q$。故 $B,C$ 同律，两矩阵对称且实。因而

$$
Q_W-M_W=\tfrac12\operatorname{Gram}(B-C).
\tag{4}
$$

没有要求余图角积分对固定 $\tau$ 为实数，也没有把 (4) 误用为逐项比较。

## 平滑端点的单访

在 $Q_W$ 的同一 $\eta$ 有源展开上再给镜面点各自均匀配对。因 $\eta$ 在面上平衡，得到一条从 $a$ 到 $b$ 的带外端开迹 $\gamma$。不加任何回避要求时的质量记 $\nu_{ab}$，总质量为 $G_{a,\vartheta b}$。$Q_W$ 的回避事件必使 $\gamma$ 不碰 $W$，因此

$$
Q_W(a,b)\le G_{a,\vartheta b}-\nu_{ab}(\gamma\cap W\ne\varnothing).
\tag{5}
$$

这个限定只要求单侧不穿过 $W$。补上面配对后是否进入 $W$ 不可能改变一个已经在内侧闭合的分支。

记 $F_{ac;bd}=\mathbb E[z_a z_c\bar z_b\bar z_d]$。拆去一点 $w$ 的 $\eta$ 配对，若 $a,b$ 直接相连则不开到 $w$，否则两端都达 $w$。沿从 $b$ 到 $w$ 的段反向，$\eta$ 荷由 $a-b$ 变为 $a+b-2w$，$\alpha$ 未改仍为 $a+b$。还原红蓝两层，得到精确式

$$
\nu_{ab}(w\in\gamma)=F_{ab;w\,\vartheta w}.
\tag{6}
$$

在面点配对只使用 $\eta$，反向保持其平衡。该式的计数与[双副本开迹](../ising-i/trace.md)中的单访相同。

对非负 $f$ 在 $a,b$ 上各自加权，并记 $u_w=G_{fw}$、$v_w=G_{f,\vartheta w}$、$V_0=G_{ff}$。有

$$
\boxed{\quad
\nu_{ff}(w\in\gamma)
\ \ge\
\frac{u_w^2v_w^2}{V_0 G_{w,\vartheta w}+u_wv_w} .
\quad}
\tag{7}
$$

零分母时取右端零。事实上，[两套定向数恒等式](../switch/identity.md)把 $G_{aw}G_{b,\vartheta w}$ 写成无向边重数上
$N_{a+b-w-\vartheta w}$ 与 $N_{a-b-w+\vartheta w}$ 的内积。取 $f_af_b$ 的加权直和后 Cauchy–Schwarz 给出
$u_w^2v_w^2\le F_{ff;w\,\vartheta w}F_{f\,\vartheta w;f w}$。后一因子由[四点配对上界](matching.md)至多为 $V_0 G_{w,\vartheta w}+u_wv_w$。

## 一层标记的收缩

令 $\nu_{ff}$ 表示非负混合后的有限测度，$V=G_{f,\vartheta f}$。对给定的非负标记权 $\lambda$，记
$N(\gamma)=\sum_{w\in W}\lambda_w \mathbf1_{w\in\gamma}$。则

$$
\boxed{
M_W(f,f)\le Q_W(f,f)\le
 V-\frac{(\nu_{ff} N)^2}{\nu_{ff}(N^2)} .
}
\tag{8}
$$

这由 (1)、(5) 和 Cauchy–Schwarz 立即得到。二矩的六腿估计见[有源双访](residue/source.md)。

举出一条充分条件。若 $f$ 总质量为一，记 $G_{w,\vartheta z}=r_{wz}$、$g_{wz}=G_{wz}$。存在两个正数 $A\ge B>0$，在标记集 $W$ 上有 $V_0\le C A,\ V\asymp B,\ u_w\asymp A,\ v_w\asymp B,\ r_{wz}\le C B$，且

$$
|W|^{-2}\sum_{w,z\in W}g_{wz}^2\le C A^2 .
$$

则取等权 $\lambda_w=1/|W|$，(7) 给 $\nu_{ff}N\ge c A B$，有源双访给 $\nu_{ff}(N^2)\le C' A^2 B$，得 $M_W(f,f)\le(1-c')V$。也可改用独立 Bernoulli 标记，平均标记数至少 $1/A$ 时，额外对角项仍在这个二矩上界内。该陈述只涉及单层反馈，且 $f$ 需在标记尺度具有适当平滑。若退回单个端点 $x$，通常 $V_0=1$，(7) 会比平滑版本多损失一个 $A$。
