# 矩形方柱上的两次热分解

**研究推导，待复核。** 三维最近邻各向同性 XY 在 $\beta_\chi$，不识别两个临界点。取[方柱三个幂迹](../intersect/pillow.md)的矩形版本。$x,y,t$ 周期为 $2d,2b,T$，$T=2L+2g$，$d,b$ 为八的倍数，$0<b\le d$。$b,g,L$ 均与 $d$ 成固定正比例，允许先取任意小的 $b/d,g/d$。

## 结论

内柱为空间 $d\times b$ 矩形乘整个时间圆周，中心取空间原点，切面穿过键中点。记内外振幅为 $k,e$，各自用[实 Gram 分解](face.md#结论和虚指标)，记
$$
        Z_1(T)=\|k\|^2,\qquad Z_2(T)=\langle e,k\rangle,\qquad
        Z_3(T)=\|e\|^2 .
$$
在时间圆周上留下两段长 $L$ 的活动区，两道缝各长 $g$，只在 $y=\pm b/2$ 两张面的活动区内用权。四个象限的共同虚腿记为 $C$。则
$$
 \boxed{\qquad
  \inf_{H=h^{\otimes4}}
    \sqrt{\langle k,Hk\rangle\langle e,H^{-1}e\rangle}
  \le e^{o(d)}\inf_{J>0}
    \sqrt{\langle k,Jk\rangle\langle e,J^{-1}e\rangle}.
        \qquad}                                                     \tag{1}
$$
$J$ 可为 $C$ 上任意正有界可逆权，$h$ 只用一象限，取实正有界可逆权，其余各份按 $y,t$ 反射识别。两边在未选虚腿均补恒等。次指数允许依赖所有固定比例。

## 热迹与端角

记 $Z_j(s)=\operatorname{Tr}T_j^s$，三个空间截面的正时间转移各为 $T_j$，$\lambda_j=\|T_j\|$。取 $s$ 也与 $d$ 成固定正比例，则
$$
 \begin{aligned}
    0\le\Psi(s)&=\tfrac12\log\frac{Z_1(s)Z_3(s)}{Z_2(s)^2}
                   \le Cs+o(d),\\
 \left|\log Z_1(s)-\tfrac12\log Z_2(s)\right|
 +\left|\log Z_3(s)-\tfrac32\log Z_2(s)\right|&\le Cs+o(d),\\
             \log\operatorname{Tr}(T_j/\lambda_j)^s&=o(d).
 \end{aligned}                                                      \tag{2}
$$
前两行的 $C$ 可与所选比例无关。

由[柱曲率幂界](../intersect/stiff.md)，取 $0<\delta<1$ 使 $\mathcal T_r\le Cr^{1-\delta}$。矩形拼合仍给 $Z_j=\operatorname{Tr}(K^*K)^j$，$K$ 为一柱的 $x$ 两面至 $y$ 两面振幅，不要求方阵。故 $Z_1^2\ge Z_2,\ Z_3\le Z_2^{3/2},\ Z_1Z_3\ge Z_2^2$。用[枕图的双盖](../intersect/pillow.md#双盖与四条棱)估计 $\log(Z_1^2/Z_2)$，把偏移放在较短的两张 $x$ 面。取 $l$ 为不超过 $\min(b,s)/128$ 的最大二次幂。每面沿边坐标距近端为 $[r,2r)$ 的部分用半径 $r/128$ 的小盒分片，共 $O(s/r)$ 片，其中 $r<l$ 取二次幂。距离有界处按裸二次型付 $O(s)$，中央剩余部分用 $O(bs/l^2)$ 片。锁定两端并补齐缺边，每片至另一端的代价至多为相应尺度柱曲率的固定倍数，见[曲率分片](../../lee/series.md)及[六面比较](../../os/vector/twist.md)。因此
$$
 \log(Z_1^2/Z_2)\le Cs\left(1+\sum_{r<l}r^{-\delta}\right)
                       +Cbs l^{-1-\delta}\le C's+o(d).
$$
以下同样只对二次幂求和。这给出前两行。

第三行左侧至多为 $\log(Z_j(s)^2/Z_j(2s))$，因为 $T_j/\lambda_j$ 是最大本征值为一的正收缩。在时间缝作双盖，按[横截面热迹的证明](../../ising-iii/cone.md#正交与对角周期的热迹)将一层锁成共同角，切开后只须估该层两端的曲率。两张枕图在每个空间块内均为方格，接边处平直，锥角只在四个角的像上。到角的距离在 $[r,2r)$ 的一组端点可用固定个半径 $r/128$ 的盒覆盖，$r<l$。更远处用 $O(db/l^2)$ 盒。八倍邻域能沿平直接边展开为普通格，时间侧由 $l\ll s$ 保证两端不相触。故所求量至多为
$$
       C\left(1+\sum_{r<l}r^{1-\delta}+db l^{-1-\delta}\right)=o(d).
$$
这里常数可依赖固定比例。$j=2$ 为普通平环面，直接用[正交热迹](../../ising-iii/cone.md#正交与对角周期的热迹)也可。

## 热展开的费用

记 $P,Q$ 为 $k,e$ 归一后在 $C$ 上的边缘。对一个镜面，若有分解
$$
      P=\sum_i\alpha_i X_i\otimes\overline{X_i},\quad
      0<\alpha_i\le1,\quad
      \sum_i\alpha_i^s\le e^{o_s(d)}\ (s>0),\quad
      \|X_i\|_1\le e^{Cd},                                         \tag{3}
$$
则在[谱约束](balance.md#四个象限) $e^{-Md}I\le h\le e^{Md}I$ 内，归一化的 $P_h$ 一致有[一次镜像展开](balance.md#一次镜像)的费用 $e^{o_M(d)}$。确实令 $D=(h\otimes h)^{1/2}$，新因子为 $Y_i=\sqrt{\alpha_i} D X_i D/\sqrt{\operatorname{Tr}PH}$，故其迹范数至多为 $\sqrt{\alpha_i}e^{(C+4M)d}$。又因 $P_h$ 为归一态，每个迹范数至多为一。固定 $A>4(C+4M+1)$，在 $\alpha_i<e^{-Ad}$ 上用前一界，和至多为 $e^{-d}\sum_i\alpha_i^{1/4}$。其余项对每个固定 $s>0$ 至多有 $e^{sAd+o_s(d)}$ 个。让 $s$ 趋零即可。

## 时间分半

对 $j=1,3$ 分别使用内外单份活动段振幅 $V$，从两时间端面空间映到全部侧面。$V^*V$ 为 $T_j^L$ 的重排。以 $B_Z$ 表示在两张 $y$ 面的活动腿用 $Z$ 后，将 $V^*(Z\otimes1)V$ 重排回时间方向的板核。Schatten Hölder 给
$$
          \|B_Z\|_2\le\|Z\|\,\|V^*V\|_2
                 =\|Z\|(\operatorname{Tr}T_j^{2L})^{1/2}.
$$
对另一半沿时间镜像编号。两板之间均有 $T_j^g$。在其实正交本征基 $\{v_i\}$ 中，$T_j/\lambda_j$ 的本征值记为 $\mu_i$。展开两个热隙，得到 $P$ 或 $Q$ 的 (3)，其中
$$
      \alpha_{ik}=(\mu_i\mu_k)^g,\qquad
      \operatorname{Tr}X_{ik} Z=
         \frac{\lambda_j^g}{\sqrt{Z_j(T)}}
                         \langle v_i,B_Z v_k\rangle .
$$
反射使两个时间端的次序同时反转，故同一对指标确给一个泛函与其镜像共轭的乘积。矩阵元的正规性来自 $V$ 的 Hilbert–Schmidt 性。由 (2) 末行，$\|X_{ik}\|_1\le e^{o(d)}$，所有固定正幂的系数和也是 $e^{o(d)}$。实幂可向下取整后用整数热迹控制。

## 空间分半

取 $y$ 方向正转移 $S$，截面周期 $2d,T$，$\lambda=\|S\|$。在内柱平方中，$x$ 两面处处用恒等，两张宽 $d$ 的条带合成一个 $x$ 圆。两张活动面间是一段长度 $b$ 的 $S$。在外柱平方中，两张活动面间的一个方向是 $x$ 补带与其副本拼成的圆，另一方向是两个各已完整的圆。因此两条路各长 $b$，合并后的转移为 $S^{\otimes3}$。统一写 $S_j=S^{\otimes j}$，用跨层 Gram 指标作开口，非零谱与普通转移相同。

为免把恒等矩阵当作 Hilbert–Schmidt 向量，在两端各留 $b/4$ 层转移，所得端向量记为 $w_Z$。一张活动面上放任意收缩 $Z$ 后，反射接回得
$$
         \|w_Z\|^2\le Z_j(T\,|\,b/2),
$$
竖线后写的是把 $b$ 换成 $b/2$ 的同一空间几何。确实，两端向量接回即在缩短的两份振幅之间放入 $Z$ 和镜像收缩的张量积，绝对值至多是无权振幅平方。$Z\mapsto w_Z$ 的各矩阵元正规，可由有限格点上的有界 Gram 向量积分得到。中段剩下 $S_j^{b/2}$。记 $S_j/\lambda^j$ 的实正交谱为 $(u_i,\nu_i)$，则 (3) 对应
$$
        \alpha_i=\nu_i^{b/2},\qquad
        \operatorname{Tr} X_i Z=
         \frac{\lambda^{jb/4}}{\sqrt{Z_j(T)}}\langle u_i,w_Z\rangle.
$$
普通热迹给出全部固定正幂界。又 $Z_2(T\,|\,b')=\operatorname{Tr}S^{2b'}$。用 (2) 前两行分别处理 $b$ 和 $b/2$，得到
$$
             \|X_i\|_1^2
                \le\lambda^{jb/2}\frac{Z_j(T\,|\,b/2)}{Z_j(T)}
                \le e^{C d}.
$$
这完成另一方向的 (3)。这里允许依赖 $b/d$ 的常数直接进入截断参数 $A$。

最后 $F(P,Q)\ge Z_2(T)/\sqrt{Z_1(T)Z_3(T)}\ge e^{-Cd}$，先取原内外两份纯化，再用 (2)。[两次保真度比较 (3)](balance.md#四个象限)和[无约束变分](face.md#只在角帽优化权)便给 (1)。

## 整数时间切口

要在伸长后放入 $t=0,T/2$ 的真实收缩，取 $g$ 为奇数，时间缝关于这两个整数层对称。在两个切口上，每条跨空间键可取两份 $\beta/2$ 的 Gram 指标，分属时间上、下半。确实由
$$
  \langle v_{\beta/2}(s)^{\otimes2},v_{\beta/2}(s')^{\otimes2}\rangle
    = e^{\beta s\cdot s'}
    =\langle v_\beta(s),v_\beta(s')\rangle
$$
知在 Gram 向量的闭线性包上这是实等距替换。这些腿不在 $C$ 中，故不会改变 $P,Q$、空图三个配分或任一活动权的目标值。按整数时间切口作反射时，半权恰好各在一侧，同一层的余下空间键也各按一半分配，由此能用[外插入的压缩](extend.md#两张平方图的伸长)。
