# 任意保留区域外的前缀与内部端点的平滑

**研究推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$，记
$$
    Q_r=[-r,r]^3\cap\mathbb Z^3,\quad
    X_r=\sum_{z\in Q_r}G(0,z),\quad a_R=X_R/R^3 .
$$
$G$ 是点积二点。取保留集 $S$，$a\notin S$，$x+Q_R\subset S$。在双副本开迹 $M_{ax}$ 上，从 $a$ 朝前读至任一不晚于首次抵达 $S$ 的停时。停时可依赖起点和已读记录，不用未知的目标 $x$。停在第一次抵达时，该次配对时间尚未读。保留集的形状完全任意。记 $\lambda_a$ 为[前缀权 (3)](prefix.md#读出一段)中未合上终点的测度。给定前缀，$Y$ 是停止位置，$K$ 是此时随机背景的有向核，则指定目标 $x$ 时读到的前缀权正是 $K_{Yx}d\lambda_a$。以下可先在有限自由盒内推导，对绝对误差取穷竭上极限。

## 结论

若 $x'+Q_R\subset S$，$1\le d=|x-x'|_\infty\le R$，则
$$
 \boxed{\quad
      \int |K_{Yx}-K_{Yx'}|\,d\lambda_a
               \le \frac{C a_R}{\sqrt{1+\log(X_R/X_d)}} .
   \quad}                                                         \tag{1}
$$
这是保留全部已读步列、辅助方向和绝对时间的总变差上界。无需四点 Wick、柱曲率或二点幂律假设。证明先在**指向 $x$ 的全程**上取多尺度访问数，再在**指向邻点 $z$ 的前缀**上比较一条短腿。

可先看较强的卷积式。设 $1\le r_1<\cdots<r_m\le R/8$，$X_{r_{j+1}}\ge2X_{r_j}$，置
$$
       p_r(w)=\mathbf1_{Q_r}(w)\,G(0,w)/X_r,\qquad
                     \bar p=\frac1m\sum_{j=1}^m p_{r_j}.
$$
则
$$
 \boxed{\qquad
      \int\left|K_{Yx}-\sum_z \bar p(z-x) K_{Yz}\right|d\lambda_a
                                       \le C a_R/\sqrt m.
     \qquad}                                                       \tag{2}
$$
对[真实前缀的入口公式](incoming.md)，由此能去掉半空间几何。

## 整条路径在端点附近的访问数

记
$$
        L_r=\frac1{X_r}\sum_{z\in x+Q_r}\mathbf1_{\{z\in\gamma\}},
          \qquad \gamma\text{ 为 }M_{ax}\text{ 的开迹}.
$$
每处至多计一次。下文 $M_{ax}[1]=G_{ax}$，全部估计都未除以这个可能很小的二点。由[两尺度比较](../../infrared/scale.md)，$X_t/X_l\le C(t/l)^2$ 对 $l\le t$ 成立；$u$ 离 $a$ 至少 $R/2$ 时 $G_{au}\le C a_R$。由[谱锥一阶差分](../../large-charge/densityfree.md#任意方向的单端与双端)，
$$
           |G_{az}-G_{ax}|\le C (r/R)a_R
                      \qquad(z\in x+Q_r,\ r\le R/8).
$$
结合[单访](../../ising-i/trace.md#单访)立即得
$$
                 |M_{ax}[L_r]-G_{ax}|\le C(r/R)a_R.
$$

对 $1\le s\le r\le R/8$ 有
$$
       M_{ax}[L_r L_s]\le G_{ax}
              + C a_R\big[(X_s/X_r)^{1/8}+r/R\big].                \tag{3}
$$
为见首项系数一，保留[双访](../../ising-i/trace.md#双访)中的几何平均项，
$$
   M_{ax}[z,w\in\gamma]\le G_{zw}
         \big(\sqrt{G_{az}G_{xw}}+\sqrt{G_{aw}G_{xz}}\big)^2.
$$
若 $z=w$ 直接用单访。按 $z\in x+Q_r,w\in x+Q_s$ 求和再除以 $X_r X_s$。第一项至多 $G_{ax}+C(r/R)a_R$，因 $G$ 在各坐标关于原点对称且单侧递减，故 $\sum_{z\in x+Q_r}G_{zw}\le X_r$。第二项所需的是
$$
         \frac{\sum_{z,w}G_{zw}G_{xz}}{X_r X_s}
                           \le C (X_s/X_r)^{1/4}.                 \tag{4}
$$
取 $l\in[s,r]$ 使 $X_l\asymp\sqrt{X_r X_s}$，存在性由相邻尺度的有界比值。$|z-x|_\infty\le2l$ 时以 $X_s$ 控制对 $w$ 的和，费用至多 $C X_l/X_r$。其余 $z$ 处，$t=|z-x|_\infty>2l$，则
$$
    \sum_{w\in x+Q_s}G_{zw}\le C s^3 X_t/t^3
                        \le C(s/l) X_s .
$$
又 $s/l\le C\sqrt{X_s/X_l}$，得 (4)。交叉项用 Cauchy 即得 (3)。

现在 $r_j/R\le C\sqrt{X_{r_j}/X_R}\le C2^{-(m-j)/2}$。将 (3) 对各对半径求和，结合均值估计，便有
$$
                M_{ax}\left[
                  \left(1-\frac1m\sum_{j=1}^m L_{r_j}\right)^2
                        \right]\le C a_R/m .                      \tag{5}
$$
这里以累积磁化率翻倍来选半径，所以 $X$ 增长慢的区段无需单独估计。

## 按前缀换目标

$x+Q_r$ 在停时之前没有读过。在任一现态，$p_z=1$ 的位置 $z$ 被从 $Y$ 到 $x$ 的剩余开迹访问的未归一质量恰为 $K_{Yz}K_{zx}$。确实按[单访](../../ising-i/trace.md#单访)在 $z$ 外配对，将通到 $x$ 的段反向，$\eta$ 不变，两物理源由 $P+Y-x,-P$ 变为 $P+Y-z,-P+x-z$。端点振幅为 $p_Yp_x$，$p_z=1$，即得所述乘积。故
$$
     L_r\,dM_{ax}\quad\hbox{在前缀上的边缘为}\quad
                  \frac1{X_r}\sum_{z\in x+Q_r} K_{Yz} K_{zx}\,d\lambda_a .
                                                                    \tag{6}
$$
由 (5) 和 Cauchy，将 $K_{Yx}$ 换为 (6) 的多尺度平均，所付一阶误差至多 $C a_R/\sqrt m$。

再对每项取 $z$ 为实际终点。按[未读区短腿 (5)](prefix.md#未读区域的有向短腿)，
$$
     \int K_{Yz}\,|K_{zx}-G_{zx}|\,d\lambda_a
            \le \sqrt{8G_{zx}(G_{zx}-G^S_{zx})}\,G_{az}.
$$
由于 $x+Q_R\subset S$，用同页小盒比较及坐标压缩有 $G_{zx}-G^S_{zx}\le C a_R$。在有限盒上先用仅含 $z$ 周围半径 $\lfloor R/2\rfloor$ 小盒的自由二点作下界，再取穷竭极限即可。故 (6) 中把 $K_{zx}$ 换成 $G_{zx}$，所付误差至多
$$
        C a_R\sqrt{r^3 a_R/X_r}\le C a_R\sqrt{r/R}.
$$
按所选半径求平均得 (2)。

## 平移代价

若 $1\le d=|v|_\infty\le r$，则
$$
             \|p_r(\cdot-v)-p_r\|_1
                         \le C(X_d/X_r)^{1/4}.                     \tag{7}
$$
仍选 $l\in[d,r]$ 使 $X_l\asymp\sqrt{X_r X_d}$。$|w|_\infty\le 8l$ 的部分至多 $C X_l/X_r$。更远位置由一阶差分，半径 $t$ 到 $2t$ 的一档，平移二点本身付 $C(d/t)X_t/X_r$。从 $8l$ 起按二进求和至 $r+d$，得 $C d/l$。窗边界的对称差若在所述远处，还付 $C d/r$。故得 (7)。

从 $d$ 开始每次取首个使 $X$ 至少翻倍的半径，取至 $R/8$ 为止。每次跳过的倍数一致有界，故 $1+m\gtrsim1+\log(X_R/X_d)$。若 $m=0$ 直接估两端总量。否则对 $x,x'$ 分别用 (2)，两张卷积的差由 (7) 及 $\int K_{Yz}d\lambda_a=G_{az}\le C a_R$ 控制，费用至多 $C a_R/m$。这就证明 (1)。


## 任意保留集上的入口公式

设 $E,D$ 都含于固定倍的 $Q_R$，彼此不交，$E\cap S_R=\varnothing$，$D+Q_{\lfloor cR\rfloor}\subset S_R$，$c>0$ 固定。取[无接触的四点 Wick 子列](stability.md#三维无接触的-wick-子列)。在 $M_{ab}$ 上取上述任意前缀读数 $|A|\le1$，允许依赖 $a$。写 $N=R^3,\ X=X_R,\ g=G|_{D\times D}/X$，$V$ 为 $D$ 上非负有界实表 $v$ 的乘法算子。对 $|h|\le 1$ 置
$$
     F_s^A(h)=\frac1{NX}\sum_{a\in E,b\in D}
                  h_b M_{ab}\!\left[
                     A \exp\!\left(-sX^{-1}\sum_{i\in D}v_i T_i\right)
                              \right].
$$
则
$$
             F_1^A(h)=F_0^A\big((I+Vg/2)^{-1}h\big)+o(1).          \tag{8}
$$
与[半空间证明](incoming.md#均匀点和被选端点)相同，误差只依赖上述固定间隙、外部半径和上界。半空间几何仅在该文 (5) 使用，以下说明如何替换。

可取格步 $\lfloor cR/10\rfloor$ 的不交小盒，将 $D$ 扩大为所有与它相交的小盒之并，新增位置补零测试与速率。扩大后保留间隙仍至少 $cR/2$，预解式用于原来支撑上的输入时不变。现在把这些盒分成边长与 $\delta R$ 可比的更小盒，$0<\delta<c/20$ 固定。令 $\lambda=N^{-1}\sum_{a\in E}\lambda_a$，$k_0(Y,x)=K_{Yx}/X$。把 $k_0(Y,x)$ 换成同一更小盒上关于 $x$ 的平均，按 (1)，在 $d\lambda$ 和 $x$ 计数测度乘积下的一阶误差至多
$$
            C_c\left(1+\log
                 \frac{X_{\lfloor cR/2\rfloor}}
                      {X_{\lceil 3\delta R\rceil}}\right)^{-1/2}.
$$
无接触使其上极限随 $\delta\downarrow0$ 趋零。盒平均逐记录至多 $C_\delta N^{-1}\sum_x k_0(Y,x)$，于是得该文 (5)。其余各步只需所有测试及杀死势在未读区内，路径及删圈次序仍能交换，行和及缺损估计都可用同一固定大盒覆盖，故得到 (8)。

特别对倒数平方连续核，[半空间入口](overshoot.md)中的筛选还可先在任意开集外面停止，再测试任意紧含于开集的区域。对这一扩展，(8) 给出的是正预解式的全部不等式，仍需在相应开集内识别无筛选时的入口测度。
