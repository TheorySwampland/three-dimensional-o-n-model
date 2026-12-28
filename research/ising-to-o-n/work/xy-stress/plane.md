# 只用一格切向错位的整面读数

**研究推导，待复核。** 用[常数定标](unit.md)的 W 和上游结果。在同一三维零场自由 XY 全格态，取 $G(a,b)=E[s_a\cdot s_b]$，$q=2\Delta$。取如下两张切面，$\nu$ 是法向格矢量，$w$ 是切向格矢量。$X$ 用[一圈模板](../xy-cft/stress/fixed.md#两个测试)。$C_x$ 只看切面及其前方的相邻一层。

| 类型 | $\nu$ | $w$ | $X$ | $C_x$ |
| --- | --- | --- | --- | --- |
| $D$ | $e_1+e_2$ | $e_1-e_2$ | $J$ | $s_x\cdot(s_{x+e_1}-s_{x+e_2})$ |
| $F$ | $e_2$ | $e_1$ | $F_{12}$ | $s_x\cdot s_{x+\nu+w}-s_{x+w}\cdot s_{x+\nu}$ |

令 $\Pi=\{x\in\mathbb Z^3:x\cdot \nu=0\}$，$u=-R\nu$，$v=R\nu+w$，$R$ 为正整数。两型有同一公式
$$
 \boxed{\qquad
   P_\tau(R)=\frac1{G(u,v)}
       \sum_{x\in\Pi} E[C_x\,s_u\cdot s_v],
   \qquad
       R^2 P_\tau(R)\longrightarrow \frac{\Delta}{2}\,L_X .
       \qquad}                                                       \tag{1}
$$
若 $\lambda_X=0$，则对某个 $\eta>0$ 还有 $P_\tau(R)=O(R^{-2-\eta})$。故只要有 $\limsup_R R^{2+\eta}P_\tau(R)=+\infty$，就有相应严格正号。

[连续宽度的过面公式](../xy-cft/mirror/seam.md)取同步变长的切向位移和外腿间隔。这里二者都只需一个切向格步，还允许最近邻差的斜切面。在 $D$ 型，(1) 是**真最近邻边**的两组无源与有源压强导数之差。$F$ 型要读未加过的斜边的一次导数。

## 先居中再求和

每个 $E[C_x]=0$。在 (1) 内可以精确地用 $X(x)$ 代 $C_x$。为看清求和顺序，先取 $\Pi$ 中的有限矩形，变换 $x\mapsto w-x$ 时把矩形一同变换。对 $D$ 型，反演 $z\mapsto w-z$ 交换 $u,v$，将正向的两条边改为负向，平均即得 $J$。对 $F$ 型，该反演将从 $\Pi$ 出发的正向面元换为从 $\Pi-\nu$ 出发的正向面元，起点改为 $-x-\nu$。各层的两份切向平移求和相等，故得到四个入射面的平均。

这些和对固定 $R$ 绝对收敛。确实在 $|x|\gg R$，将 $s_u\cdot s_v$ 视作一枚固定局部读数。$X$ 的 $m_r$ 为 $O(r^{-3})$。$C-X$ 在两型中均是固定局部内部偶读数的有限个整体一阶差分，$m_r$ 为 $O(r^{-2-\alpha})$，某个 $\alpha>0$。后一项可先减均值，对各轴用[偶层预测及热谱差分](../xy-cft/copy/stress.md#格差与单镜的基本估计)，再用[单镜到六壁](../xy-cft/screen/crossbox.md#任意幂的传递)，或直接用[固定单态模板](../xy-cft/temperature/template.md)和[热键上幂](../xy-cft/temperature/unit.md#全轴相对幂)后取一阶差分。以 $r\asymp |x|$ 的内壁预测并切盒，得到所需绝对收敛。此处只在全格上对总和重排。

## 把外点移动一格

把 $v$ 暂换成 $v_0=R\nu$。关于法向为 $w$ 的镜面反射使 $X$ 变号，$u,v_0$ 固定，故整和为零。于是
$$
          P_\tau(R)=\frac{\sum_{x\in\Pi}
             E[X(x)\,s_u\cdot(s_{v_0+w}-s_{v_0})]}{G(u,v)} .         \tag{2}
$$
先用 $X$ 的三次预测界和单磁点的[原格一步差分 (4)](../xy-cft/stress/shortleg.md#先对每腿作差分)，得
$$
    \frac{|E[X(x)\,s_u\cdot(s_{v_0+w}-s_{v_0})]|}{G(u,v)}
                \le \frac{C}{R(R+|x|)^3} .                         \tag{3}
$$
确实给 $u,v_0$ 各取半径 $cR$ 的壁，给 $x$ 取半径 $c(R+|x|)$ 的壁，$c$ 充分小。三只四倍盒互离，用[多盒分离](../xy-cft/stress/fixed.md#用一阶预测控制全分离核)。磁点费用为 $z_R^{-1},C R^{-1}z_R^{-1}$，而 $G(u,v)\asymp z_R^{-2}$。若 $L_X=0$，由[统一余幂](../xy-cft/stress/ratio.md)可将分母最后一项的次数三改为 $3+\eta$，给出所说加强。

## 通量定标

以 $1/R$ 为格距，记 $n=\nu/|\nu|,\ t=w/|w|$，$c_D=2,c_F=1$。则 $T(A_\tau)=c_\tau T_{nt}$。切面格由 $w,e_3$ 生成，每胞面积 $|w|$。取实分量二点为 $g(a,b)=|a-b|^{-q}$，点积的两个分量在分子、分母相消。按[分离核和差商](unit.md)将 (2) 乘 $R^2$，用 (3) 作无穷平面尾，得到
$$
  -\frac{c_\tau L_X}{|w|\,g(a,b)}
       (w\cdot\nabla_b)
       \int_{n\cdot y=0}
           \langle T_{nt}(y)\Phi^1(a)\Phi^1(b)\rangle\,d^2y,
                  \qquad a=-\nu,\quad b=\nu .                     \tag{4}
$$
积分为 $-\partial_{a,t}g(a,b)$，因为在 $a$ 所在一侧取速度 $t$，另一侧取零，见[标准 Ward 式](../xy-cft/stress/diagonal.md#非零性与-ward)。也可直接用[一次平面三点通量](../xy-cft/mirror/seam.md#连续过面导数)。导数可进出积分，因在两点的固定小邻域内标准三点及其位置导数在无穷远皆为 $O(|y|^{-6})$。在给定两点
$$
       \frac{\partial_{b,t}\partial_{a,t} g(a,b)}{g(a,b)}
                       =\frac{q}{4|\nu|^2}.
$$
两型均有 $c_\tau=|\nu|^2$，故 (4) 等于 $q L_X/4$。这证明 (1)。

## 只用非负的有限图量

以 $\mathscr D_{ij}$ 记有限自由盒上 $G(u,v)$ 的对数对 $ij$ 耦合的导数，包括加一条新边后在零处的右导数。用[单位流的平方恒等式](../infrared/sharpness/flow.md#平方恒等式)有
$$
      \mathscr D_{ij}=\frac{2}{Z^2G(u,v)}\sum_k W(k)
       \left(\frac{A_{h-d_{ij}}(k)-A_{h+d_{ij}}(k)}2\right)^2 ,
       \quad h=\delta_u-\delta_v,\quad d_{ij}=\delta_i-\delta_j .
$$
$W(k)=\prod_e(2\beta_\chi)^{k_e}/k_e!$，$A_b(k)$ 为给定各边重数后独立公平定向，净出量恰为 $b$ 的概率，$Z$ 用先验概率归一。取有限个 $x$，各边导数以有限图协方差定义后送自由耗尽，最后在 $\Pi$ 求**配对后的差**。由全格立方对称，两项的真空均值相等。于是
$$
 \begin{aligned}
  P_D(R)&=\sum_{x\in\Pi_D}
            (\mathscr D_{x,x+e_1}-\mathscr D_{x,x+e_2}),\\
  P_F(R)&=\sum_{x\in\Pi_F}
            (\mathscr D_{x,x+\nu+w}-\mathscr D_{x+w,x+\nu}).
 \end{aligned}                                                       \tag{5}
$$
第一行的每项还可直接用带一对源的双副本流中该边逐标号条件方向均值的平方和除以 $\beta_\chi$。第二行使用共同的原图重数，无须引入正强度对角边。这里并未由每个平方非负得出两组平方的差非负。
