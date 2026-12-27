# 单轴 Walsh 变换排除任意有限分量的整核饱和

**研究推导，待复核。** 三维零场最近邻单位球面模型，固定有限整数 $N\ge3$。取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先取该温度的周期热力学极限。假定 W，即自身方差归一的磁场标度子列极限都有四点 Wick 式。沿 $3/2<\rho<2$ 宽二荷纪录取[混色磁链](../duplicate/mixed.md)的共同子列。则在穿孔空间
$$
                  \boxed{\qquad K\not\equiv4\alpha^2G^2 .\qquad}    \tag{1}
$$
这里 $G$ 是磁核，$K$ 是同号二荷的二点核，$\alpha$ 是一访系数。特别是[小盒稀疏的必要条件 (3)](../frame/saturation.md#只用宽纪录的必要条件)不可能成立。无需排除其它尺度有纯接触。

出发点是[留一根轴的四次式](../blocktilt/last.md#正侧的条件四次式)。在分隔面上，保持横向坐标的真值，只把纵向符号换成 Walsh 基。这样实根判别仍逐份成立，所有对角二荷的跨面内积也完整保留。比较两种纵轴时可以用同一枚负侧二荷测试，无需构造真实二次势。

## 只变换一根轴

取时间坐标为第一格轴，$\vartheta$ 表时间零面反射，不含复共轭。为定义变换用横向偶周期、时间无限的圆柱，固定所有局部位置后送柱宽趋于无穷。由[固定温度的态分类](../../continuity/sphere.md)，柱态的任何局部聚点是同一临界态。以下 $\limsup_R$ 含有先送柱宽的上极限。只在柱上使用 Walsh 坐标。

固定自旋坐标轴 $e$。每个点写
$$
          s^\perp=u,\qquad s^e=\sigma\sqrt{1-|u|^2},\qquad
                                \sigma\in\{-1,1\} .
$$
先验是 $u$ 的边缘乘独立公平符号。零幅点可略。沿用[单副本转移](../../large-charge/oddchannel.md#只在一份自旋上变换符号)，层内键在两边各取一半。记物理转移除以首特征值为 $T_0$，正单位首向量为 $\psi$。在一层的纵向符号上作正交变换 $\mathcal W$，基函数为 $\sigma_S=\prod_{i\in S}\sigma_i$，变换后参考测度 $d\lambda$ 是层上横向先验乘子集计数测度。令
$$
       T=\mathcal W T_0\mathcal W^{-1},\quad Z=\mathcal W\psi,\quad
       d\mu=Z^2\,d\lambda,\qquad \mathcal P f=T(Zf)/Z .
$$
$\mathcal P$ 只在 $Z>0$ 上使用。$T$ 有非负核，因所有横向作用给正因子，而纵向每条边的两种奇偶系数非负。它是正半定自伴算子。$Z\ge0$ 可由转移高幂作用于常数一得到。奇数大小的 $S$ 有 $Z=0$，偶数大小的 $S$ 几乎处处有 $Z>0$。确实同层连通，层内半键权的每个偶数符号系数都严格正，跨层纵边可全取偶项。故 $T$ 在偶指标之间有严格正核，且不混合奇偶。于是 $\mathcal P$ 是正谱可逆 Markov 转移，平稳律为 $\mu$。

对正侧读数 $H$，用 $[H]$ 表从远处的 $\psi$ 出发，按时间反序依次作乘法和转移，抵达零层后作 $\mathcal W$ 所得向量。写
$$
                          \nu_e H=[H]/Z\quad(Z>0).
$$
这里 $\nu_e$ 不必是自旋上的概率核。酉变换与反射给出
$$
 \begin{aligned}
    \mathbb E_\mu\nu_e H&=\langle H\rangle_{\rm cyl},\\
    \|\nu_e H\|_2^2&\le\langle H\,\overline{\vartheta H}\rangle_{\rm cyl},\\
    \mathbb E_\mu[(\nu_e H)(\nu_e U)]
                   &=\langle H\,\vartheta U\rangle_{\rm cyl}
                 \qquad(U\text{ 关于纵轴整体反号为偶}).
 \end{aligned}                                                       \tag{2}
$$
最后一式因为 $[U]$ 在奇指标为零。特别是各点坐标平方的乘法都与 $\mathcal W$ 交换，按 $\mathcal P$ 计算的这些量的任意时间矩就是物理矩。

## 同一枚二荷作测试

取另一坐标轴 $j\ne e$，记 $z=s^e+\mathrm i s^j$，
$$
   g_l=\langle z_0\bar z_{l e_1}\rangle,\quad
   b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle,\quad
   P=z/\sqrt{g_R},\quad B=z^2/b_R,\quad
                D_{ej}=\operatorname{Re}B .
$$
$g_l,b_l$ 在全空间原态中取值。取正侧时间 $R$ 的一张横向概率窗 $f_R$，由直径小于一的固定非负光滑概率密度 $f$ 按格距取样归一，置
$$
           U_R=\sum_y f_R(y)D_{ej}(R,y).
$$
对以 $e$ 或 $j$ 为纵轴的两种变换，都有
$$
                 \limsup_R\|\nu U_R\|_4<\infty .                    \tag{3}
$$
说明这一输入。取偶数 $p>4$ 充分大使 $\gamma=\rho-1<1-1/p$。在一层取 $q=b_R\sum_y f_R(y)D_{ej}(0,y)$，则 $\nu U_R=\mathcal P^R q/b_R$。用[多层物理矩递推 (1)–(2)](../../large-charge/mergepair.md#命题)，取
$$
                  A(t)=R b_R(R/t)^\gamma\|f_R\|_2
                  \qquad(1\le t\le R).
$$
同层与分离层的两个输入全是物理矩，由[横向权的计算 (2)](../frame/layer.md#单层内的实权)即得。对任意大内部层距的柱宽极限沿用[多层递推的柱态说明](../../large-charge/mergepair.md#三维临界球面模型)。确实固定 $R$ 后可令各层距固定或趋于无穷，后者把物理矩分解成若干串，因为中心化的第一串可先传播任意固定步数，用反射平方及全空间混合性。每串用同一逐腿权，故输入对所有层距一致。由 $\|f_R\|_2\lesssim R^{-1}$ 得 (3)。这一步选择一层的窗已足够。

## 每个偶指标上的实根性

正侧取互异宏观点 $x,y$，自旋位置一律作格点逼近。置 $a=G(x-y)$。距 $x$ 恰 $\epsilon$ 和距 $y$ 恰 $\epsilon$ 各放 $d\ge2$ 枚卫星 $x_l,y_l$，全在正侧且彼此及与中心互异。考虑
$$
  Q(u)=\nu_e\left[B(x)\bar B(y)
          \prod_{l=1}^d
           \left(1+\frac{\mathrm i u\bar P(x_l)}{dG(\epsilon)}\right)
           \left(1+\frac{\mathrm i u P(y_l)}{dG(\epsilon)}\right)\right].
$$
对 $\mu$ 几乎处处的记录，这是实根实多项式或零。

先在有限长的半柱验证，零面用半层内键，远端自由。固定零面全部横向坐标及偶指标 $S$。Walsh 系数正是半柱积分中在零面乘 $\sigma_S$。在所给横向坐标下，这等于在 $S$ 各点乘 $s_i^e$ 再除以固定的正幅。可以先用负平方 $-M|s_i^\perp-u_i|^2$ 钉住零面横向坐标，送 $M\to\infty$。固定横向值取球内点，极限由条件积分连续性得到。钉住的横向实场与负二次项均在[实锥定理 (1)](../../continuity/cone-source.md#实铁磁图)的范围内。

各个 $s_i^e$ 插入是纵向实场的固定偏导。$z,\bar z$ 的固定偏导以及可选一次腿，沿用[单轴条件四次式的实锥论证](../blocktilt/last.md#正侧的条件四次式)。具体地，给两荷源各自正的实部时，纵向场实部为两者之和，横向场虚部的模为两者实部之差的绝对值。固定偏导、[一次截取](../tensor/coarse.md#平面标签的根式交换)和其余场退到零皆保留右半平面无零或恒零。因此 $Q$ 在 $\operatorname{Im}u<0$ 无零或恒零。纵轴整体反号时 $\sigma_S$ 不变，$z$ 变成 $-\bar z$，故系数实，得实根性。固定柱宽送远端趋于无穷，有限多项的半柱向量在二阶空间收敛，抽子列逐项几乎处处收敛，除以正的 $Z$ 即得断言。

## 合点时的等式

反设 $K=4\alpha^2G^2$。沿用[单轴检验 (3)](../blocktilt/last.md#正侧的条件四次式)的实读数
$$
  F_{ej}=\operatorname{Re}\left[
           \frac{B(x)\bar B(y)-4\alpha^2a^2}{a}
                    -8\alpha^2(P(x)\bar P(y)-a)\right]
                   -2\alpha[D_{ej}(x)+D_{ej}(y)] .
$$
则
$$
       \lim_{y\to x}\limsup_R\|\nu_e F_{ej}\|_{4/3}=0 .              \tag{4}
$$

给出推导，特别说明哪些步骤只用 (2)。$\nu_e$ 逐系数作用在正侧多项式上。先取格距极限，再令 $\epsilon\downarrow0$，$Q$ 与
$$
   \nu_e\big[(B(x)+2\mathrm i\alpha uP(x)-\alpha(1-1/d)u^2)
       (\bar B(y)+2\mathrm i\alpha u\bar P(y)-\alpha(1-1/d)u^2)\big]
$$
逐系数之差在二阶范数趋零。由 (2) 第二行，只须作[两组卫星的反射平方](../blocktilt/satellite.md#两组近点)。本处保留两边卫星个数不等的项。每枚卫星须连到本组中心才抵消 $G(\epsilon)$，含磁腿的连通项用 $\alpha$ 倍的磁平方，同组至多留下两枚。固定间距下所用全部系数都有二阶上界，同样由 (2) 的反射平方及分离矩。故可取共同分布聚点，先后送 $\epsilon\downarrow0,d\to\infty$。按实根性闭合，所得首项 $\alpha^2u^4$ 的四次式几乎处处只有实根。

仍以 $\nu_e$ 表聚点中的读数。记
$$
 k=\nu_e[B(x)\bar B(y)],\quad h=\nu_e[P(x)\bar P(y)],\quad
 b=\nu_e[B(x)+\bar B(y)],\quad m=\nu_e[P(x)+\bar P(y)] .
$$
前三项实，$m$ 纯虚。按[根的平方和](../blocktilt/last.md#只用根的平方和)，四根平方和为 $4|m|^2+8h+2b/\alpha$。以四个平方的算术平均上控几何平均，得
$$
       \nu_e F_{ej}\le 4\alpha^2|m|^2+
         \frac{\alpha^2}{a}\left(2(h-a)+\frac b{2\alpha}+|m|^2\right)^2 .
$$
$h-a,b$ 在 $y\to x$ 时一致紧，由 (2) 及跨面磁配对和二荷二点可知。$m$ 只余第 $j$ 轴在两点之差乘 $\mathrm i/\sqrt{g_R}$，再用 (2) 和跨面核连续性知其趋零。由于 $a\to\infty$，任意 $\eta>0$ 都有
$$
       \lim_{y\to x}\limsup_R
                     \mu\{\nu_e F_{ej}>\eta\}=0 .
$$
此外 $\limsup_R\|\nu_e F_{ej}\|_2\le C$，常数对靠近的 $x,y$ 一致。确实 (2) 第二行只需[中心化二荷对的反射界 (5)](../frame/compress.md#用一阶奇性作单位)，其中的[四点上界 (1)](../duplicate/square.md#逐阶比较)适用全部这些分量数。减去 $16\alpha^4 a^4$ 后反射平方至多 $C(1+a^2)$，恰可除以 $a^2$。另两个单点只需跨面二点。于是正部在一次范数趋零。由 (2) 第一行及整核饱和，均值对每个固定 $x,y$ 趋零，故负部也在一次范数趋零。插值得 (4)。

## 交换纵轴

(2) 最后一行、(3) 及 (4) 给
$$
       \lim_{y\to x}\limsup_R
             |\langle F_{ej}\,\vartheta U_R\rangle|=0 .
$$
把纵向改成 $j$，用同一个 $U_R$，得到 $F_{je}$ 的同式。两次 Walsh 基可以不同，内积都严格等于原来的物理矩。逐格有
$$
         F_{ej}-F_{je}=-4\alpha[D_{ej}(x)+D_{ej}(y)] .
$$
因 $D_{ej}$ 的二点是 $K/2$ 的定标读数，左边与 $\vartheta U_R$ 的内积在同一极限为
$$
                -4\alpha\int_{\mathbb R^2}
                              K(x-(-1,u)) f(u)\,du\ne0 .
$$
这里面窗与正侧保持正间隔，最后用整核饱和与 $G>0$。这给出矛盾，证明 (1)。
