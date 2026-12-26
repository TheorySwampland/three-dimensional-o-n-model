# 法向角流的四次下界具有有界的平均对数损失

研究推导，待复核。取三维最近邻零场单位球面，任意固定有限 $N\ge2$。在任意正紧逆温区间，取 $\beta\in\mathcal D_N$ 的偶周期立方盒极限。改写格点为 $(n,z)\in\mathbb Z\times\mathbb Z^2$，第一轴记 $e_0$。记
$$
 \begin{aligned}
    A(x,y)&=s_x^1s_y^2-s_x^2s_y^1,\qquad j_i(x)=\beta A(x,x+e_i),\\
    g(r)&=\langle s_0\cdot s_{r e_0}\rangle,\qquad
    J(r)=-\langle j_0(0)j_0(r e_0)\rangle\quad(r\ge1).
 \end{aligned}
$$

## 结论

有常数 $c,C>0$ 使
$$
  \boxed{\qquad
   \sum_{j=1}^m\log_+\frac1{2^{4j}J(2^j)}
             \le C m,\qquad
   J(R)\ge c R^{-4}\exp(-C\sqrt{\log R}).
  \qquad}                                                         \tag{1}
$$
尤其给定任意 $\epsilon>0$，在前 $m$ 个二进尺度中，至少 $(1-\epsilon)m$ 个满足 $R^4J(R)\ge c_\epsilon$。这里是**法向点值**，与[切向谱的同类估计](phase.md)独立。

沿用[任意分量薄层法](../../../ising-to-o-n/work/ward/peak.md)的内外 Ward 等式，替换其最后的实轴多项式估计。该文以 $\beta_*$ 陈述，其中只用零场铁磁有限图逼近、轴及面对角反射正性、对称性和磁化率发散。这些对这里的 $\beta$ 成立，见[周期极限](../../../ising-to-o-n/work/continuity/sphere.md)和[发散区切面](phase.md#只取一条频率轴)。下文先用其旧下界 $J(r)\ge c r^{-5}$，以及 $g(r)\ge c r^{-2}$。两者均不增，至多常数。旧下界可在所述温区一致使用，其证明中四腿和谱锥常数、$g$ 的下界常数均可一致选取。

## 两种复平移

固定 $T=2^m$，令 $D=2^b T$，其中 $b$ 为足够大的固定整数。取 $x=0,\ y=4D e_1$，$e_1$ 是切向轴。写
$$
  P_k=A(x+k e_0,y+k e_0),\qquad G=2g(4D)/N,\qquad
  v(n,z)=\mathbf1_{\{|n|\le3T\}}\chi(z_1/D)\chi(z_2/D).
$$
这里 $\chi$ 为光滑截断，在 $[-1,1]$ 为一，在 $[-2,2]$ 外为零，取值在 $[0,1]$。在
$$
       -G^{-1}\sum_e (\nabla_e v)\langle j_eP_k\rangle
         =\mathbf1_{\{|k|\le3T\}}                                  \tag{2}
$$
中按边方向分出切向项总和 $M(k)$ 与法向两缝总和 $B(k)$。差分按终点减起点。令
$$
            I_-=[-3T-1,-3T],\qquad I_+=[3T,3T+1],
                  \qquad I=I_-\cup I_+ .
$$

第一，$M$ 有全纯插值于 $|\operatorname{Im} w|<32T$，绝对值至多 $C D^2/G\le C D^4$。逐条切向边，沿其自身坐标轴读转移。该边的两个端点沿此轴离每个磁点均至少 $D-1$。若两个磁点在同侧，将它们一起作横移，在长度至少 $D-1$ 的空带中插入 $e^{\mathrm i w p}$。若在异侧，则在各自与边之间插入各自的横移，共轭线性槽相应共轭参数。中间的 $j_i$ 是两个单层自旋乘子夹一个单步转移的两项之差乘 $\beta$，范数至多 $2\beta$。单层实自旋乘子在过该层的反射空间范数至多一，因为该层固定，乘子平方可直接放入反射积，用其非负补的平方根。由[整个联合谱的格点锥](../erosion/cone.md#转移能量和格点动量的显式下界)，$E\ge c|p|$。只要 $2^b$ 足够大，空带中 $e^{-l E+\mathrm i w p}$ 都是收缩。故每条边的未归一读数一致有界，求和用 $\sum|\nabla_e v|\le C D^2$。

第二，$B$ 在 $\operatorname{Re} w\notin I$ 的三个分支上各有全纯插值，绝对值至多 $C D^2/G$。在实部到 $I$ 的距离至少 $r$ 时，对二进数 $16\le r\le T$ 有更好的
$$
      |B(w)|\le \Delta_r,\qquad
      \Delta_r=C_0D^2\sqrt{J(r/2)}\,g(r/2)/g(4D).                   \tag{3}
$$
这里沿 $e_0$ 轴读转移。以缝的近端格点和磁点层为两端的反射面，两个向量间插入转移的复幂，幂次实部等于该缝到 $\operatorname{Re}w$ 的距离。两端各留 $l=r/4$ 步，余下仍为收缩。缝上单键一端的反射平方是 $J(2l+1)$，磁点一端反射平方至多 $C g(2l)^2$，由[四腿比较 (2)](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)，四腿的任意间距至少 $2l$。汇总两缝 $O(D^2)$ 个读数给 (3)。在三个分支上分别读转移，不需穿过接触层。

## 从离散 Ward 等式得到竖线估计

写 $w=u+\mathrm i v'$。在 $|u|\le8T,\ |v'|\le16T,\ u\notin I$ 有
$$
   |M(w)+B(w)-\mathbf1_{\{|u|<3T\}}|
                  \le C D^4 e^{-c\,\operatorname{dist}(u,I)}.       \tag{4}
$$
为此考虑将一个分支的实部区间截在 $[-10T-1,10T+1]$，虚部取 $(-24T,24T)$。除以 $T$ 并平移后是固定矩形，宽六或七，高四十八。左边绝对值内的函数除以 $C D^4$ 后在矩形内有界于一，由 (2) 在实轴中段有至少 $T$ 个互异零点。将该矩形共形映到单位圆盘，除去相应的有限 Blaschke 积，余函数仍有界于一。各零点的像在一个固定紧子圆盘内，故每个因子的模至多 $\exp[-c(1-|\zeta|)]$，其中 $\zeta$ 是评价点的像。对 $|v'|\le16T$，$1-|\zeta|$ 至少为到矩形左右边距离除以 $T$ 的常数倍。这由紧性和直边处共形映射及其逆的 Schwarz 反射延拓即得，所用区间离四角有固定距离。外侧截边在 $|u|\le8T$ 时距离至少 $2T$，可把该下界换成 $c\,\operatorname{dist}(u,I)/T$。相乘即得 (4)。

## 递减缝宽

令
$$
    H_r=16T-4r,\qquad
    E_r=\sup_{|u|\le8T,\ |v'|\le H_r}\log_+|M(w)|,
        \qquad 8\le r\le T
$$
只取二进数。对 $16\le r\le T$，有一个固定 $\theta<1$ 使
$$
   E_r\le C+\log_+\Delta_r+[C\log D-c r]_+ +\theta E_{r/2}.           \tag{5}
$$
在到 $I$ 的距离至少 $r$ 时，前三项由 (3)、(4) 给出。其余区域分为两条宽 $2r+1$ 的竖带，在每条上把高度延到 $|v'|\le H_{r/2}$。两条竖边仍有前三项的上界，两条横边以 $E_{r/2}$ 为上界。对 $|v'|\le H_r$，到横边至少 $2r$，横边调和测度之和至多绝对常数 $\theta<1$。例如在评价点高度上下各 $2r$ 截成小矩形，只要先从小矩形的竖边离开便在原矩形的竖边离开，该概率有正的一致下界。用 $\log_+|M|$ 次调和即得 (5)。

由 $E_8\le C\log D$ 和 (5)，
$$
       E_T\le C+\sum_{l=0}^{m-4}\theta^l\log_+\Delta_{T/2^l}.          \tag{6}
$$
事实上误差项只对 $T/2^l\le C\log D$ 出现，总和至多 $C(\log D)(C\log D/T)^{-\log_2\theta}$，一致有界。这一步将原来的大体积上界限制在最窄的缝内。

## 从闭曲面到法向点值

由 (2)、(3)，$|M(0)|\ge1-\Delta_T$。由 (3)、(4)，在 $u=\pm8T,\ |v'|\le H_T$ 上有
$$
                 |M(w)|\le\Delta_T+C D^4 e^{-c T}\le2\Delta_T
$$
对全部充分大 $T$ 成立，末步只用 $J$ 的已有粗下界。若 $\Delta_T<1/4$，在矩形 $|u|\le8T,\ |v'|\le12T$ 中用 $\log|M|$ 次调和。中心看两条竖边的调和测度之和是一个固定正数，横边以 $E_T$ 控制。故
$$
              \log_+(1/\Delta_T)\le C(1+E_T).
$$
当 $\Delta_T<1/4$，还可用
$$
    \log_+\Delta_{T/2^l}
        \le \tfrac12\log \frac{J(T/2^{l+1})}{J(T/2)}
              +\log\frac{g(T/2^{l+1})}{g(T/2)} .
$$
结合 (3)、(6)，并计入 $\Delta_T\ge1/4$ 时直接从 (3) 得的估计，有
$$
 \begin{aligned}
   \log_+\frac1{T^4 J(T/2)}
      \ \le\ &C+C\log\frac{g(T/2)}{g(4D)}\\
         &+C\sum_{l=0}^{m-4}\theta^l
           \left[
             \log\frac{J(T/2^{l+1})}{J(T/2)}
             +\log\frac{g(T/2^{l+1})}{g(T/2)}
           \right].
 \end{aligned}                                                       \tag{7}
$$
注意 (7) 保留过去各间距的实际法向振幅。若只在 (5) 取一个宽度，再把 $E_{r/2}$ 换回 $C\log D$，固定比例的 $D/T$ 不能给出下面的求和结果。

对 $T=2^m$ 求和到 $m=M$。右边第一行的对数至多覆盖每个相邻尺度下降量 $b+3$ 次。第二行中固定 $l$ 时，每个相邻下降量至多覆盖 $l$ 次。由 $J,g$ 不增和粗多项式下界，各自的总对数下降量都是 $O(M)$，又 $\sum l\theta^l<\infty$。这给 (1) 首式。对 $m\le j\le m+\lfloor\sqrt m\rfloor$ 中的某个 $j$ 必有 $2^{4j}J(2^j)\ge\exp(-C\sqrt m)$，再用 $J$ 不增即得次式。

此证明允许少数尺度上的损失很大。尚无全尺度 $J(R)\ge c R^{-4}$，也没有从法向点值得到任何无序温区上角刚度为正。
