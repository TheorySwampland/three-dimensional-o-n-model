# 平滑整数流的四阶矩与平方泡图

取三维零场最近邻铁磁 XY，无限体积自由态，$0<\beta\le\beta_m$。令 $g(x)=\langle s_0\cdot s_x\rangle$，$X_R=\sum_{|x|_\infty\le R}g(x)$，$B_R=\sum_{|x|_\infty\le R} g(x)^2$。对整数 $R\ge2$ 和固定实光滑紧支切向测试 $\xi$ 有

$$
 \boxed{\qquad
 \mathbb E\left|\sum_z \xi(z/R) I_0(z)\right|^4\le C_{\beta,\xi} R B_R .
 \qquad}                                                                 \tag{1}
$$

$I_t(z)$ 是[平滑缝流](seam.md)的时间向整数净流。本文没有假定平方泡图与最外壳可比，也不要求任一标度极限。常数只需控制测试的支撑及二阶以内的导数。因而对固定光滑紧支向量场 $u$，

$$
 \mathbb E\left|R^{-1}\sum_{x,i} u_i((x+e_i/2)/R) I_i(x)\right|^4
    \le C_{\beta,u} R B_R .                                               \tag{2}
$$

只需将每个方向按平行缝分层再用三角不等式。与[高阶标记](seam.md#触面迹的高阶标记)相比，这里的重点是保留二标记中的系数一，得到触面迹访问数的方差上界。以下为研究推导，尚待复核。

## 边副本的二次计数

取关于 $t=0$ 镜面 $\vartheta$ 对称的有限自由盒。用[顶点面折叠](wall.md#顶点面折叠与两处标记)，保留 $\alpha$ 的无向配对。对正时间两内点间的底边 $e=uv$，记 $M_e$ 为它在触面迹上的副本数，带号副本各计一次。对 $f=wz$ 同样。以下 $G$ 和 $C(p)=\langle e^{ip\cdot\theta}\rangle$ 先取当前有限图。记 $\mathcal D_e=\{(u,v),(v,u)\}$。则

$$
 \begin{aligned}
 \mathbb E M_e &= 2\beta G(u,\vartheta v),\\
 \mathbb E[M_e(M_f-\mathbf1_{e=f})]
 &\le \beta^2
   \sum_{(a,b)\in\mathcal D_e,(c,d)\in\mathcal D_f}
       C(a-\vartheta b-c+\vartheta d).
 \end{aligned}                                                            \tag{3}
$$

首式即[一次触面公式](sharpness/terminal.md#应用到立方环面)的自由盒版本。为核对两式，删掉一个带标号副本，保留它在两个内点的半边作为有标签外端。按重数求和时，每次有序选择并删除一个副本付 $\beta/2$，原配对的半度阶乘不变。在 $\alpha$ 层，把该副本的两个半边改成同一符号。若原副本在触面迹上，剩下两段都通向镜面，可依需要反向。反过来，同号的两个外端不能直接相接，所以都到镜面。指定原 $\alpha$ 方向的两种选择均可还原。$\eta$ 层只须指定删掉的同一副本的原方向，两个选择给原图的荷 $u-\vartheta v$ 与 $v-\vartheta u$。由镜像对称即得首式。

对有序的两个不同副本，要求第一个在 $\alpha$ 的两个外端同为正，第二个的同为负。若原来是两条不同触面迹，四段分别通面。若同在一条触面迹上，中间一段连接第一个和第二个标记，另两段通面。在两种情形都可把每段定为外端所要求的方向。保留两个副本原来的两个 $\alpha$ 方向，可能性至多四种。给定所得记录及这两个方向，接回被删副本，原无向迹和标记次序确定，每条被触及的迹的方向由一个指定副本确定，故可逆。这里不须再按同迹、不同迹额外乘二。所得记录中若全部四个外端都在面外直接接成两对，原事件未必存在，所以写上界。上述配对也允许两个标记的半边在同一点直接接合。$\eta$ 的两个原方向各有两种选择，分别给 (3) 中的两个有向点对。每次删除的 $\beta/2$ 合同 $\alpha$ 的四种选择恰给 $\beta^2$。这就得到 (3)。

[复 Wick 界](../sector/matching.md#二洞与四洞)给
$$
 C(a-\vartheta b-c+\vartheta d)
 \le G(a,\vartheta b)G(c,\vartheta d)+G(a,c)G(b,d).
$$
第一项求和乘 $\beta^2$ 恰为 $\mathbb E M_e\,\mathbb E M_f$。故对任意有限组正时间内边 $D$，记 $M(D)=\sum_{e\in D}M_e$。若 $D$ 位于边长 $C_0 R$ 的盒内，则
$$
 \boxed{\qquad
 \operatorname{Var} M(D)\le C_{\beta,C_0}|D| B_R .
 \qquad}                                                                 \tag{4}
$$
这里对第二项用 $2ab\le a^2+b^2$，再以全格二点放大有限自由二点。$B_{C_0 R}\le C B_R$ 可由[坐标压缩](scale.md#自由态与两个方向的反射)把格点分别缩至 $Q_R$，每个像有有界多个原像。对角的额外项用 $B_R\ge1$ 即可。

## 薄层代价的逐壳版本

写 $a(h)=X_h/h^2$，下文 $h$ 的求和均按正整数二次幂。由[滑动红外与压缩](sharpness/extension.md)，

$$
 a(s)\le C a(r)\quad(s\ge r\ge1),\qquad
 \sum_{h\le R} h a(h)^2\le C B_R .                                         \tag{5}
$$

第二式的证明如下。以 $u_h$ 记半径 $(h/2,h]$ 的格壳上 $g$ 的二范数，把原点列入最小壳。则 $\sqrt h a(h)\le C\sum_{l\le h}(l/h)^{3/2}u_l$。对二进指标使用几何核的 $\ell^2$ 有界性即得。另有
$$
 |K_{ef}|\le C r^{-3}a(r),\qquad
 r=\max(1,|x_e-x_f|_\infty),                                               \tag{6}
$$
$x_e$ 是边中点，非整数半径用向上取整。此处 $K_{ef}=\mathbb E I_e I_f$ 在无限自由态取值。可用[共同下降中的点态上界 (8) 第一式](../ward/step.md#从平面绝对和到各向点态上界)。它在这里仅使用[平面绝对和](plane.md#平面不等式)、谱锥、反射及 $a(r/5)\le C a(r)$，均适用于上述温区。也可直接从平面绝对和作平滑估计，见末节。

保持[平滑缝流的记号](seam.md#薄层的二阶估计) $S_k=F_k+F_{-k-1}$、$F_k=\sum_z\xi(z/R)I_k(z)$，$S=S_0$。对 $1\le H\le 2R$，$1\ge b_1\ge\cdots\ge b_H\ge0$，有
$$
 \mathbb E\left|\sum_{k=1}^H b_k(S_k-S_{k-1})\right|^2
 \le C\sum_{h\le 2H} h a(h).                                              \tag{7}
$$
确实，沿[薄层的证明](seam.md#薄层的二阶估计)用半径 $H$ 的截断梯度。以 (6) 替代该处的点态幂次假设，近处半径 $h$ 的壳贡献至多 $C h a(h)$。半径与 $H$ 同阶的截断梯度部分至多 $C H a(H)$。远处半径 $q\ge H$ 的壳至多贡献 $C H^2 a(q)/q$，由 (5) 总计 $C H a(H)$。固定 $R$ 先取无限自由态得到 (7)。实际只需用它估计有限多个指定前缀，故在充分大的对称盒中同时成立，允许常数放大两倍。

## 分离可控的二阶误差

沿用[二进分层](seam.md#估计方向方差在任意事件上的质量)，取 $L\le R$ 是最大二次幂。写
$$
 S=\overline S-\sum_{h\le L}U_h,\qquad
 U_h=\sum_{h\le k<2h} b_k(S_k-S_{k-1}),\qquad
 \overline S=\frac1L\sum_{L\le k<2L} S_k .
$$
这里 $b_k=L^{-1}\#\{L\le j<2L:j\ge k\}$。给定无向重数及 $\alpha$ 无向配对 $\mathcal F$，令 $V=\mathbb E[S^2\mid\mathcal F]$。对每段取 $D_h$ 为 $U_h$ 所用的正侧切向边。在 $h=L$ 时把 $\overline S$ 所用的正侧时间边也加入。由独立方向及 $S$ 在每个触面迹上的系数有界，
$$
 |\mathbb E[S U_h\mid\mathcal F]|
 +\mathbf1_{h=L}|\mathbb E[S\overline S\mid\mathcal F]|
 \le C M(D_h)/R .
$$
下文取定这个常数 $C$。$D_h$ 有 $O(R^2 h)$ 条边，高度在 $[h,2h]$。由 (3) 和 (4)，

$$
 R^{-1}\mathbb E M(D_h)\le C' R a(h),\qquad
 Z=\frac{C}{R}\sum_{h\le L}|M(D_h)-\mathbb E M(D_h)|,
 \quad \|Z\|_2\le C'\sum_{h\le L}\sqrt{h B_R}\le C''\sqrt{R B_R}.           \tag{8}
$$

取任一 $\mathcal F$ 事件 $B$ 及任意 $1\le H\le L$ 的二次幂。用 (7) 及 Cauchy–Schwarz 控制 $h<H$ 的前缀，$h\ge H$ 则用 (8)，得

$$
 \mathbb E[V\mathbf1_B]\le \mathbb E[Z\mathbf1_B]
     +C' R\Pr(B)\sum_{H\le h\le L}a(h)
     +\left(C'\,\mathbb E[V\mathbf1_B]\sum_{h<H}h a(h)\right)^{1/2}.
$$
前缀终点 $H-1$，(7) 允许末壳乘固定倍数，故最末项只改常数；$H=1$ 时前缀为空。吸收末项，置 $W=(V-2Z)_+$，将上式用于 $B\cap\{W>0\}$，得到
$$
 \mathbb E[W\mathbf1_B]\le
 C\bigg( R\Pr(B)\sum_{H\le h\le L}a(h)+\sum_{h<H}h a(h)\bigg).                \tag{9}
$$

## 按事件概率求平方

以 $W^*(q)=\inf\{w:\Pr(W>w)\le q\}$ 为非增重排，$0<q<1$。在 (9) 中取 $B=\{W>w\}$，从下方令 $w$ 趋向 $W^*(q)$，用 $\Pr(B)>q$，得
$$
 W^*(q)\le C R\left[\sum_{H\le h\le L}a(h)
                     +\frac1{qR}\sum_{h<H}h a(h)\right] .
$$
当 $H/(2L)<q\le H/L$ 时取对应的二次幂 $H$；$q\le1/(2L)$ 也取 $H=1$。于是
$$
 \mathbb E W^2\le C R\sum_{H\le L} H\left(
          \sum_{H\le h\le L}a(h)+\sum_{h<H}\frac{h}{H}a(h)
                                  \right)^2\le C' R B_R .                 \tag{10}
$$

最后一式是因为括号乘 $\sqrt H$ 后，正好是 $\sqrt h a(h)$ 在二进指标上与 $2^{-|j|/2}$ 的卷积，应用 (5)。由 (8)、(10) 及 $V\le W+2 Z$ 得 $\mathbb E V^2\le C R B_R$。独立方向给 $\mathbb E S^4\le3\mathbb E V^2$，零层误差 $2F_0-S$ 由[单层切向梯度](seam.md#估计方向方差在任意事件上的质量)有一致有界的四阶矩。送盒穷竭即得 (1)。

## 另一种点态证明

为使 (6) 不依赖磁谱代表，可直接对[平面和的远尾证明](plane.md#严格低于磁化阈值时的绝对可和性)作每壳的比较。仅用该节把对角项向离开零面的方向移动并在小盒平均的一步。记 $D(R)=\sup_{|x|_\infty\ge R,i}|K_{ii}(x)|$，三维距离改变固定格步时可放宽常数。取小固定 $\epsilon$，在距原点最大坐标距离 $r$ 的点，得
$$
 |K_{ii}(x)|\le C_\epsilon r^{-3}a(r)+C\epsilon D(c r)
$$
其中前项用 $\sum_{\epsilon r\le t\le3r}g(2t)\le C_\epsilon a(r)$，直接由轴向压缩及 $X_{3r}\le C X_r$。对 $r\ge R$ 取上确界，第一项由 (5) 放大到 $C'_\epsilon R^{-3}a(R)$，第二项放大到 $C\epsilon D(c R)$，$c>0$ 与 $\epsilon$ 无关。因 $a(c R)\le C_c a(R)$，取 $\epsilon$ 充分小后以 $R$ 归纳即得 (6) 的对角情形。非对角用最大坐标中垂面的反射 Cauchy–Schwarz。
