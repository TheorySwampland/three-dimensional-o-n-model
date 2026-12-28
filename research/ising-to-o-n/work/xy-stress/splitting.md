# 流的原格点裂可以各自取任意中间长度

**研究推导，待复核。** 取[正向键流](noether.md)的三维临界自由 XY。用[原格行列式二次幂](../xy-cft/oddgain/determinant.md)和[逐场角流](../xy-cft/oddgain/fixed.md#真角流)。物理格距 $a$ 与点裂格长同时取极限，以下没有快慢次序要求。

## 直接的原格单位

记 $G(\xi)=E[s_0\cdot s_\xi]$，$n=\lceil|\xi|\rceil$，$d=\xi/|\xi|$。对任意非零格向量 $\xi$ 定义
$$
 C_{J,n}=-n^4E[j_1(0)j_1(ne_1)],\qquad
 K_\xi(x)=\frac{4\pi C_{J,n}}{|\xi|^2 G(\xi)}
                \det(s_x,s_{x+\xi}).
$$
$G(\xi)>0$ 由一条路径的增边比较。$C_{J,n}$ 最终严格正且有统一正上下界，由 [X1081](../xy-cft/equator/global.md#结论)、[X627 的紧集定标](../xy-cft/oddgain/fixed.md#统一常数与旋转筛选)及[正向键的原列极限](noether.md#三层量词)对任意子列取聚点即得。在 W 下 $C_{J,n}\to C_J$。

取自由盒的一阶预测及全格单镜范数
$$
  m_s(X)=E^{\rm free}_{Q_{4s}}|E[X\mid\partial Q_s]|,\qquad
  t_h(X)=E[X\,\theta_h X]^{1/2}
$$
用于实读数，$\theta_h$ 是任意固定坐标轴在高度 $h$ 的反射。则
$$
 \boxed{\begin{aligned}
     m_L(K_\xi)&\le C L^{-2}\qquad(L\ge16 n),\\
     L^2m_L(K_\xi-d\cdot j)&\longrightarrow0
                   \qquad(n\to\infty,\ L/n\to\infty).
 \end{aligned}}                                                     \tag{1}
$$
这里 $K_\xi$ 与 $j$ 均从原点出发。特别在[任一给定共形磁场的原列上](noether.md#三层量词)，只要 $|\xi|\to\infty,\ a|\xi|\to0$，便有
$$
           \boxed{\qquad a^{-2}K_\xi \ \longrightarrow\ d\cdot J .
                          \qquad}                                   \tag{2}
$$
即使 $d$ 变动，也指与右侧相应方向读数的差趋零。任意有限个流槽可独立取正向键或此式，磁点及各流中心互离，有全部联合核和各固定阶位置差商，互离紧集上一致。差商平移整个点对。支撑中心可用任一端或中点。因子 $C_{J,n}$ 使内层和外层允许选到不同的共形磁场。此结论使用每个内层聚点不动的 X1081，若有 W 则只需同一个极限场。宽度固定为一格时直接用 $\beta_\chi$ 那份键单位，(1) 第二行不以固定 $n$ 为前提。

## 预测的二次传递

对支在 $Q_r$ 的实有界 $X$，要求内部两色反射各奇，空间中心反演奇。则有
$$
        \boxed{\qquad m_L(X)\le C(r/L)^2 m_r(X)
                   \qquad(L\ge r\ge1).\qquad}                       \tag{3}
$$
先处理 $X$ 关于一张坐标镜奇的情形。[X602 的行列式上界 (1)](../xy-cft/oddgain/determinant.md)给出以 $\|X\|_{L^6(Q_{8r}^{\rm free})}$ 代 $m_r(X)$ 的估计。下述截断消去这个矩条件。

用[四臂高水平上界 (1)](../xy-cft/screen/low.md#一枚壳上的高水平)，记其指数为 $\nu>2$。取充分大固定整数 $b\ge256$，$s=br$。写 $p_s=E[X\mid\partial Q_s]$，概率取 $Q_{4s}$ 自由图。$m_s(X)\le C m_r(X)$ 见[预测比较](../xy-cft/screen/crossbox.md#任意幂的传递)。将 $p_s$ 奇截断至 $[-M m_r(X),M m_r(X)]$，得 $B$。由 Markov 不等式及高水平上界，
$$
   \|B\|_\infty\le M m_r(X),\qquad
   m_s(X-B)\le C (M^{-1}+b^{-\nu})m_r(X).
$$
零预测时等式直接成立。先取 $b$ 再取 $M$，使末式因子 $\theta$ 满足 $b^2\theta<1/2$。截断保持空间镜奇、内部两色各奇。重复此过程，第 $j+1$ 份截断支于 $Q_{b^{j+1}r}$，上确界至多 $M\theta^j m_r(X)$。传到 $L\ge2b^{j+1}r$ 时由 X602 再付 $C(b^{j+1}r/L)^2$。逐项求和，最后停在 $b^kr\le L/2<b^{k+1}r$，余项由 $C\theta^k m_r(X)$ 控制。$L<2r$ 只用预测比较。即得 (3)。

一般中心反演奇时，将 $1-M_1M_2M_3$ 写成 $(1-M_1)+M_1(1-M_2)+M_1M_2(1-M_3)$，$M_i$ 为坐标镜。三份各具所需的一张镜奇性，立方体对称使初始预测费用受 $2m_r(X)$ 控制。合并即证。

## 从居中反演奇部回到一条有向弦

记 $D=(1-\tau_{-\xi})/2$ 为作用于读数的平移差，$X=K_\xi$，$X^\circ=(1-D)X$。中心反演将 $X$ 变成 $-\tau_{-\xi}X$，故 $X^\circ$ 有 (3) 的对称性。则
$$
 \begin{aligned}
      m_L(X^\circ)&\le C L^{-2},\\
      m_L(X-X^\circ)&\le C L^{-2}(n/L)\qquad(L\ge16n).
 \end{aligned}                                                       \tag{4}
$$

先在 $L\asymp n,\ L\ge16n$ 处理 $X$ 及所用的有限个平移。围住各端点的两个小立方体取半径 $c n$，其五倍盒互离且各在 $Q_L$ 内。先将两磁腿预测到小壁，分别付 $C\sqrt{G(ne_1)}$，用[单点预测 (3)](../xy-cft/aperture/kernel.md#完整外部预测)和[互离盒切口 (1)](../xy-cft/screen/period.md)即可，外测可取大壁预测的符号。$G(\xi)\asymp G(ne_1)$ 由[轴值和盒和](../xy-cft/aperture/kernel.md)与[磁二点比较](../infrared/scale.md)给出。小 $n$ 用有界性。得初始 $Cn^{-2}$ 界，由 (3) 即有第一行。

第二行不能仅从居中平均直接倒推。使用有限恒等式
$$
              X=X^\circ+D X^\circ+D^2 X^\circ+D^3 X .
$$
当 $h\ge C_0n$ 时，[单镜位移界 (5)](../xy-cft/oddgain/mirror.md#大值先作稀疏平移平均)每次支付 $C n/h$ 并缩小一半间隙。由第一行及双盒切口 $t_h(X^\circ)\le C h^{-2}$，对未居中的 $X$ 暂只用 $t_h(X)\le C n^{-2}$。故 $t_h(X-X^\circ)\le C n h^{-3}$。在 $r=C_0 n$ 起步用[单镜传至壁 (11)](../xy-cft/screen/crossbox.md#任意幂的传递)，指数取四，得到第二行。小倍率由初始界处理。完全相同的证明对 $j_i$ 成立，取 $\xi=e_i$ 并改为不含 $C_{J,1}$ 的键系数 $\beta_\chi$。写 $j_i^\circ=(j_i+\tau_{-e_i}j_i)/2$。

## 只在点对自己的尺度上取共形极限

令 $Z_\xi=K_\xi^\circ-d\cdot j^\circ$。其空间中心反演奇、内部各色反射奇。取任意 $n\to\infty,\ L/n\to\infty$ 的列。取进一步子列使 $d\to v$，并使分辨率 $n$ 的方差单位磁律收敛。由 X1081 得到一份共形场 $P$，转为每实分量二点系数一。写 $z_n$ 为该磁点单位。于是 $z_n^2G(\xi)\to2$，$C_{J,n}\to C_J(P)$。对每个固定 $u\ge32$ 及 $h/n\to u$，用[混合核 (1)](noether.md#三层量词)在互离点展开反射平方，得到
$$
 n^2 t_h(Z_\xi)\longrightarrow \tau(u),\quad
 \tau(u)^2=\langle V\,\theta_u V\rangle_P,
$$
其中
$$
 V=\pi C_J(P)
     \big(\det(\Phi(0),\Phi(v))+\det(\Phi(-v),\Phi(0))\big)
                       -v\cdot J(0).
$$
这里按加法展开，单个点对与流处于相加的不同项，从不在同一点相乘。反射作用于流的向量指标。此极限在 $u$ 的每个紧区间上一致。

将各位置除以 $u$ 并把原插入乘 $u^2$。两个点对成为中心相距 $1/u$、各宽度 $h'=1/(2u)$ 的[两份标准点裂 (3)](noether.md#反对称化及定号)的平均，流成为 $v\cdot J(0)$。故 $u^2\tau(u)\to0$。为转回原格，固定整数 $K\ge32$，对 $Z_\xi$ 在 $16n$ 起步用[单镜传递 (11)](../xy-cft/screen/crossbox.md#任意幂的传递)，指数三。连同 (4) 得
$$
 \limsup_{n\to\infty}(Kn)^2m_{Kn}(Z_\xi)
     \le C K^{-1}+C\sup_{32\le u\le K}(u/K)u^2\tau(u)
               \longrightarrow0\qquad(K\to\infty).
$$
而 (3) 始终给 $L^2m_L(Z_\xi)\le C(Kn)^2m_{Kn}(Z_\xi)$，只需 $L\ge Kn$。先对给定子列取上极限再令 $K\to\infty$。由 (4) 去居中，得到 (1) 第二行。若原序列失败，可在失败列作同一取子列步骤，故 (1) 对所列全部向量和半径一致。

## 多枚及位置差商

对互离紧集分别在各中心取 $L\asymp 1/a$ 的盒，比例固定充分小。由 (1) 及[多盒分离 (3)](../xy-cft/stress/visitor.md#混合分离核)，在任意槽换成 $d\cdot j$ 只损失 $o(1)$。其余槽各只用有界的归一预测，包括原格磁点。有限次代换后用[原格流极限](noether.md)。各位置导数使用同一段[分离核解析图](../ward/flux/chart.md)，各槽支撑的物理半径趋零，所有正距反射平方由上述同一多盒界控制。故各阶差商相对紧，零阶核决定各阶极限。选择各中心相差 $o(1)$ 的另一套代表亦可，用同样的局部一致性。这里从未把 $o(1)$ 的替换误差直接除以格距。

在 W 下，若同时使用[固定应力](unit.md)或其移动长对形式，只要已知相应正距混合极限及每一正距处的归一预测界，上面的槽位替换原样成立。
