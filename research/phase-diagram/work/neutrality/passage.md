# 双反射、条件平面与近三次化学势下界

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定任意有限 $N\ge2$。取 $\beta\in\mathcal D_N$，$G(x)=\pi(s_0\cdot s_x)$ 是零场偶周期立方盒极限，$P(t)=G(te_1)$。用[体压强](plateau.md)中的单平面化学势增压 $g$ 和单位面积定荷能 $e=g^*$。有
$$
 \boxed{\quad
      g(\mu)\ge |\mu|^3 \exp\{-C\sqrt{\log(1/|\mu|)}\},\qquad
      e(v)\le |v|^{3/2}\exp\{C\sqrt{\log(1/|v|)}\}.
      \quad}                                                        \tag{1}
$$
取充分小的非零自变量，常数可在任一正紧逆温区间统一。这给每个 $\epsilon>0$ 的 $g(\mu)\gtrsim_\epsilon|\mu|^{3+\epsilon}$，不要求发散集连通。有序点另有[二次首项](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)，XY 另有[更小的对数损失](../../../ising-to-o-n/work/lee/series.md#化学势压强与横向质量)。

这里的格点输入是把带有局部事件的两个相隔自旋同时送到反射平方中。事件恰在两个自旋之间时，先后用两张法向正交的面对角镜。再用真实的平面半径表，在每个方盒内按该表找一对可传荷的端点。

## 夹在两磁点之间的事件

设 $i=0,\ j=2D e_1$，$D,L$ 为充分大整数且 $D\ge8L$。记 $a=D-2L-1$。取 $Q_D$ 的六个面，将第一坐标为 $D$ 的面按第二坐标正负分成两块，零可归入任一块，得到七块 $S$。若 $E$ 为支在 $S+Q_L$ 上的任意事件，置 $X=s^1$，则
$$
  \boxed{\qquad
       |\pi(X_i X_j\mathbf1_E)|\le C P(a)\,\pi(E)^{1/4}.
        \qquad}                                                     \tag{2}
$$
这里不要求条件角事件本身有任何单调性。反射正性均用零场偶周期态的整面和面对角镜。由[轴向比较 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)和[四腿式 (2)](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)，两两最大范数距离至少 $a$ 的四个 $X$ 的乘积期望至多 $C P(a)^2$，将三个配对类型分别估计即可。

后面及四个侧面，取平行于该面的镜，距原点 $D-L-1$，直接将两个磁点同事件分开。两磁点及其镜像两两距至少 $a$，反射 Cauchy 给 (2)，甚至可将 $1/4$ 换成 $1/2$。

对于前面的半块，记其符号为 $\eta=\pm1$，令 $u=e_1+\eta e_2,\ w=e_1-\eta e_2$。记 $\theta$ 为 $u\cdot x=a$ 的镜射，$\vartheta$ 为 $w\cdot x=2D-a$ 的镜射。整个事件支撑满足
$$
          u\cdot x\ge a+1,\qquad w\cdot x\le 2D-a-1 .
$$
先将 $i$ 同其余读数分开。因 $w\cdot\theta x=w\cdot x$，第二次可以把 $j,\theta j$ 一起同 $E,\theta E$ 分开。故
$$
 \begin{aligned}
  |\pi(X_i X_j\mathbf1_E)|^2
     &\le \pi(X_i X_{\theta i})\,
                    \pi(X_j X_{\theta j}\mathbf1_E\mathbf1_{\theta E})\\
     &\le C P(a)\,
          \pi(X_j X_{\theta j} X_{\vartheta j}X_{\vartheta\theta j})^{1/2}
             \pi(E)^{1/2}.
 \end{aligned}
$$
确实 $|\theta i-i|_\infty=a$，四点中每对距离至少 $a$，因为两张镜的法向正交，镜像的 $u,w$ 坐标各有两种值，相应差为 $2(2D-a),2a$。这就给 (2)。

## 真实振幅表中有一对端点

取 $r_x=\sqrt{(s_x^1)^2+(s_x^2)^2}$。给定平面外全部坐标，在有限无场环面上角度是耦合 $J_{xy}=\beta r_x r_y$ 的铁磁 XY。对顶点集 $U$ 令
$$
     T_U(x,y)=r_x r_y\langle\cos(\theta_x-\theta_y)\rangle_{J|U}
$$
用诱导子图的自由边界。整张环面则写 $T$。称 $x$ 成功，若
$$
             \max_{y\in x+\partial Q_L} T_{x+Q_L}(x,y)\ge L^{-12},
$$
$\partial Q_L$ 取内边界。记 $p_L$ 为 $\pi$ 下 $Q_{2L}$ 内至少一点成功的概率。则对 $8L\le D\le L^{3/2}$，
$$
 \boxed{\qquad
       p_L\ \gtrsim\ (L/D)^2 [P(2D)/P(a)]^4 .
      \qquad}                                                       \tag{3}
$$

事实上，按[XY 首次越界 (6)](../../../ising-to-o-n/work/infrared/scale.md#首次越界与临界下界)，或直接将[两图差 (1)](../../../ising-to-o-n/work/non-gaussianity/newton/duhamel.md#一枚负标签的换迹)用于断开跨割边，对 $x\in U,\ y\notin U$，
$$
       T(x,y)\le \frac\beta2
         \sum_{v\in U,\,b\notin U,\,v\sim b} T_U(x,v)\,T(b,y).
                                                                    \tag{4}
$$
右边两段端点的半径恰由被切边的实际强度给出，不需半径离零。对每个 $S$ 取事件 $E_S$ 为 $S$ 中有一点成功。如果七件事都不发生，那么在足够大的环面上，对 $x\in \partial Q_D$ 用 $U=x+Q_L,\ y=i$ 可得 $T(x,i)\le C L^{-10}$。再用 $U=Q_D,\ x=i,\ y=j$，由 $T_{Q_D}(i,v)\le T(i,v)$ 的 XY 增边性得
$$
                         T(i,j)\le C D^2 L^{-10}.
$$
在其余表上只用 $T(i,j)\ge0$ 和成功事件的并。乘回零场半径律，利用任一此类表事件 $E$ 都有 $\mathbb E[T(i,j)\mathbf1_E]=2\mathbb E[X_i X_j\mathbf1_E]$，得到
$$
       P(2D)/N\le C D^2 L^{-10}+\sum_S\pi(X_i X_j\mathbf1_{E_S}).
$$
这里先在有限图求平均，再送偶周期极限。成功事件在 $N>2$ 时只涉及有限张连续半径表，阈值等号为零测，因为有限窗有正密度，正半径内读数实解析且非常数。$N=2$ 时事件是确定的。因而无须先描述无限环境中的条件角 Gibbs 态。

[周期发散与零场不可和](../../../ising-to-o-n/work/phase-diagram/susceptibility.md)及[轴下界 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)给 $P(2D)\gtrsim D^{-2}$，故小量可吸收。每块 $S$ 可用 $C(D/L)^2$ 个 $Q_{2L}$ 的平移覆盖。于是 $\pi(E_S)\le C(D/L)^2 p_L$。把 (2) 代入即得 (3)。

## 按同一表平铺与增边

置 $R=1/|\mu|$，取 $L=\lceil 200 R\log R\rceil$，实场 $h=R^{-10}$ 指向 $X$。则
$$
      \boxed{\qquad
             3\,[g(1/R)+h]\ \gtrsim\ p_L\,\frac{L/R}{L^3}.
              \qquad}                                               \tag{5}
$$
取大的偶环面，按相同立方体 $Q_{3L}$ 平铺，容许余条。给定零场表，写 $Z_r(\mu,h)$ 为角模型的配分函数，每点有项 $h r_x\cos\theta_x$，时间正向边有共同纯虚偏移 $-\mathrm i\mu$。在固定表上，
$$
       \log\frac{Z_r(\mu,h)}{Z_r(0,0)}
                \ge\log\frac{Z_r(\mu,h)}{Z_r(0,h)}
                \ge \sum_{U}\log\frac{Z_{r,U}(\mu,h)}{Z_{r,U}(0,h)} .
$$
第一步用正 Fourier 展开，第二步用[纯虚偏移逐边比较 (2)](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)删掉盒间键，场腿接到公共零角点，故乘积仍按盒分解。各盒的对数比均非负。

若 $U$ 内对应的 $Q_{2L}$ 有成功点，则有一对端点 $x,y\in U$ 满足 $|x-y|_\infty=L,\ T_U(x,y)\ge L^{-12}$。后一步用角模型增边。对使 $|x_k-y_k|=L$ 的任一格轴选为时间时，角模型的荷守恒将盒内偏移移到两端。分子只取这两处各一枚异号场腿，选择增长方向，得到
$$
 \frac{Z_{r,U}(\mu,h)}{Z_{r,U}(0,h)}
        \ge e^{-h|U|}\frac{h^2}4 e^{L/R} T_U(x,y)
        \ge e^{L/(2R)} .
$$
最后一步对充分大 $R$ 成立。对三种时间轴求和，同一表同一对端点至少被用一次。

对全部配分取对数，用零场表的实际律作 Jensen，所以上述条件对数的平均给下界。上界对每个方向由[时间转移](../response/opposite.md#以转移范数付出化学势)逐步取范数，实场乘子至多付每点 $h$，无场时读出 $g(\mu)$。在偶立方体的迹中留一步用迹范数，其余用算子范数，所留一步的每点误差趋零。按平移不变性和前述有限窗收敛，送体积极限即得 (5)。比较全程没有改变对零场振幅的抽样律。

## 在一个短尺度区间选择 $D$

取 $D_k=8L\cdot 4^k$，$0\le k\le K=\lfloor\sqrt{\log R}\rfloor$。此时 $D_K\le L^{3/2}$，且 $D_k-2L-1\ge 2D_{k-1}$ 在 $k\ge1$ 成立。由轴向单调性、$P\le1$ 与 $P(2D_K)\gtrsim D_K^{-2}$，
$$
       \sum_{k=1}^K\log\frac{P(D_k-2L-1)}{P(2D_k)}
                                \le C\log R .
$$
故有一步比值至多 $\exp(C\sqrt{\log R})$，将 (3) 代入 (5)，$h$ 可吸收，得到 (1) 首式。对偶化时，$0<\mu\le |v|$ 的正贡献至多 $v^2$，在 $\mu>|v|$ 时由首式及 $g(\mu)\le |v|\mu$ 得 $\mu\le\sqrt{|v|}\exp(C\sqrt{\log(1/|v|)})$，故次式成立。

(5) 中的两次对数损失来自端点的逆幂阈值及每盒只取一对端点。(1) 中较大的损失来自 (3) 所用的轴向比值。若在 $D\asymp L$ 上已有 $P(2D)\gtrsim P(D-2L-1)$，则直接得到 $g(\mu)\gtrsim |\mu|^3/\log^2(1/|\mu|)$。现有推导不预设这种倍增。它也未给出二次下界或有序相的起点。
