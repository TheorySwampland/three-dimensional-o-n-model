# 真整层预测方差的振幅区间与普通磁盒的相对增长

**原格推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。用最大范数盒和
$$
     G(x)=\langle s_0\cdot s_x\rangle,\qquad
     Q_n=\{x\in\mathbb Z^3:|x|_\infty\le n\},\qquad X_n=\sum_{Q_n}G(x).
$$
以 $p_{\rm lo}$ 表所有使 $X_R/X_s\gtrsim(R/s)^p$ 的 $p$ 的上确界，$p_{\rm hi}$ 表所有使 $X_R/X_s\lesssim(R/s)^p$ 的 $p$ 的下确界。两项要求同时适用于全部整数 $1\le s\le R$，比只从 $s=1$ 起算强。由单调性和[滑动红外上界](../../infrared/scale.md)，
$0\le p_{\rm lo}\le p_{\rm hi}\le2$。由[每个分离点的下界](../axis/strict.md)还有 $p_{\rm hi}>3/2$。

## 预测读数与结论

取[一枚平面残差](../axis/plane.md#读数)的原格读数。$M_{j,D}$ 为时间 $j$ 在横截面方片 $D$ 上的复磁和除以 $\sqrt{|D|}$，$u_l$ 是由相邻层增量谱确定的[白化系数](../axis/current.md#平面的白化与两个正列)。置
$$
  P_n=\lim_{L\to\infty}\lim_{D\uparrow\mathbb Z^2}
    \left\|E\left[\sum_{l=0}^L u_l (M_{-l,D}-M_{-l-1,D})
                 \ \middle|\ \theta_{n,y},\ y\in\mathbb Z^2\right]\right\|_2^2,
  \qquad
  c_-=\liminf_n 2nP_n,\quad c_+=\limsup_n 2nP_n .
$$
条件期望给定时间 $n$ 的全部真自旋。记 $L(p)=\pi^{-1}\sin(\pi p/2)$。则
$$
 \boxed{\qquad
       c_-\le L(p)\le c_+
             \qquad(p_{\rm lo}\le p\le p_{\rm hi}).
       \qquad}                                                     \tag{1}
$$
对区间内的 $p$，若任一侧取等，存在一列整数 $n\to\infty$，使
$$
 \boxed{\qquad
      \frac{X_{\lfloor tn\rfloor}}{X_n}\longrightarrow t^p,\qquad
      X_n^{-1}\sum_xG(x)\delta_{x/n}\ \longrightarrow\
                   k_p|x|_2^{p-3}dx\qquad(t>0).
       \qquad}                                                     \tag{2}
$$
$k_p$ 使单位盒质量为一，$p=0$ 时右边改用 $\delta_0$。对 $0<p<2$，取等的同一列还有 $2\lfloor tn\rfloor P_{\lfloor tn\rfloor}\to L(p)$，在正紧段上一致。这里没有预设 $2nP_n$ 收敛。

* 若严格超一次相对增长不成立，必有
  $$
       c_-<1/(\sqrt2\,\pi),\qquad c_+\ge1/\pi .
  $$
  因而只要读数的振幅 $c_+-c_-$ 至多 $(1-1/\sqrt2)/\pi$，就足以得到严格超一次及其[全尺度比较](../pole/history.md)。若失去严格超一次但 $c_+=1/\pi$，必有一列无接触的倒数平方二点。
* 若 $c_+<1/\pi$，则 $p_{\rm lo}\ge 2-2\arcsin(\pi c_+)/\pi$。特别，$c_+<1/(\sqrt2\,\pi)$ 保证某个 $\delta>0$ 下 $X_s/X_R\lesssim(s/R)^{3/2+\delta}$，从而 $\sum_{Q_R}G^2\asymp X_R^2/R^3$。后一个推论只须用 $G(x)\lesssim X_l/l^3$ 于半径 $l$ 的二进壳上，再对各壳求和，下界用 Cauchy。
* 若 $c_->0$，则 $0<2\arcsin(\pi c_-)/\pi\le p_{\rm lo}\le p_{\rm hi}\le2-2\arcsin(\pi c_-)/\pi<2$。故在每个盒归一子列上均无接触项及无质量极点，见[质量谱表示 (3)–(4)](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)。

这些推论由 $p_{\rm hi}>3/2$ 和 $L$ 在 $[1,2]$ 上严格递减得到。目前没有从模型证明上述振幅上界。式 (2) 只识别二点，也不保证所取场的高阶矩非高斯。

## 从单残差到盒和

按[正更新式](../axis/current.md#平面的白化与两个正列)和[预测递推 (2)–(3)](../axis/plane.md#从真层回到一维方程)，有两条非负不增的矩序列 $C_j,v_j$，满足
$$
 \begin{aligned}
       P_n&=C_{2n},\qquad C_j\lesssim 1/(j+1),\\
       v_0&=1,\qquad v_j\to0,\qquad
       v_i=\sum_{j\ge0} C_{i+j}v_j,\qquad
       S_n:=\sum_{0\le j<n}v_j\asymp\sqrt{X_n}.
 \end{aligned}                                                     \tag{3}
$$
$C_j$ 是负向和正向两枚白化残差相隔 $j$ 层的内积。真实整层的 Markov 性和反射给第一项等式。按单调性，$(j+1)C_j$ 的下、上极限仍为 $c_-,c_+$。以下取 $S_0=0$。

在 $[0,\infty)$ 定义 $\sigma(\log n)=\log S_n$ 并线性插值。因 $v$ 不增，$\sigma$ 递增且 Lipschitz 常数至多一。置
$$
   \alpha_-=\lim_{B\to\infty}\inf_{u\ge0}
                 \frac{\sigma(u+B)-\sigma(u)}B,\qquad
   \alpha_+=\lim_{B\to\infty}\sup_{u\ge0}
                 \frac{\sigma(u+B)-\sigma(u)}B .
$$
分子分别取下、上确界后为超可加、次可加，按固定长度分段即可见两极限存在。由 (3)，它们分别是 $p_{\rm lo}/2,p_{\rm hi}/2$。确实任一统一相对幂界只在分子留下有界误差；反过来，取严格小于 $\alpha_-$ 或大于 $\alpha_+$ 的斜率，对充分长的段有相应界，有界长度内调常数即可。

## 两种倍率上的极值

给定 $\alpha\in[\alpha_-,\alpha_+]$，分别可选两列整数 $n\to\infty$，使 $S_{\lfloor nt\rfloor}/S_n$ 收敛至 $F(t)$，在 $t>0$ 的紧段上一致，并分别有
$$
                  F(t)\le t^\alpha,\qquad F(t)\ge t^\alpha .
                                                                    \tag{4}
$$
两列各用自己的 $F$。它们都非减、凹，$F(1)=1$，因原来的 $S$ 逐段线性插值后凹，且对数坐标给出局部紧性。

当 $\alpha$ 严格在两端之间时，$\sigma(u)-\alpha u$ 在任意起点以后都有任意大的上升段和下降段。事实上删去有界前缀不改两个极限。先上升至少 $m$ 再下降至少 $m$，在包含两段的闭区间取全局最大点。由 Lipschitz 性该点离两边均至少 $m$，所以沿 $m\to\infty$ 取极限即得上约束。反序并取最小值得下约束。选点时只须将指数取整，误差趋零。区间非退化时两端由内部逼近后对角选取。

若两端相同，$\sigma(u)-\alpha u$ 在 $[m,3m]$ 的振幅为 $o(m)$，由所有长段的统一斜率界及短段的 Lipschitz 性得到。在该区间取
$\sigma(u)-\alpha u-\epsilon_m|u-2m|$ 的最大点，其中 $\epsilon_m\to0$ 且 $\epsilon_m m/2$ 大于上述振幅。最大点在中间一半，平移每个固定距离时惩罚项的变化趋零。改加惩罚取最小点同理。这证明 (4)。

## 正核的总量

在 $i<n$ 上加总 (3)。对整数 $1\le d<n$，
$$
     \sum_{i=d}^{n-1}\sum_{j\ge0}\frac{v_j}{i+j+1}
       =\sum_{k\ge1}S_k\left(\frac1{d+k}-\frac1{n+k}\right).
                                                                    \tag{5}
$$
先用 $v_j=S_{j+1}-S_j$，再对 $i$ 作望远镜求和。无穷远端因 $v_j\to0$ 而消失，双方可取扩展非负值。

沿 (4) 的下约束列，取 $d=\lfloor\delta n\rfloor$，$0<\delta<1$。若 $c_->0$，(3) 的总量 $S_n$ 至少为 (5) 乘 $c_--o(1)$。除以 $S_n$（即各项用 $S_k/S_n$）并只读 $k/n$ 的正紧段，随后穷尽正半轴及令 $\delta\downarrow0$，得
$$
               1\ge c_-\int_0^\infty\frac{F(t)}{t(1+t)}dt
                   \ge c_-\int_0^\infty\frac{t^{\alpha-1}}{1+t}dt .
                                                                    \tag{6}
$$
$\alpha=0,1$ 时发散，故这两个端点只容许 $c_-=0$。

沿上约束列，取 $M>1,\ J=\lfloor Mn\rfloor$。原和中 $i<d$ 的部分等于 $S_d$。在每个余下的 $i$ 上，
$$
            \sum_{j\ge J} C_{i+j}v_j
              \le\sum_{l\ge0} C_{J+l}v_l=v_J\le S_J/J .
$$
这里要用原核移位，直接对整个尾用倒数上界会需要额外的增长条件。中段 $i\ge d,j<J$ 可用 $C_{i+j}\le(c_++o(1))/(i+j+1)$。截短 (5) 后保留 $k<J$ 的和，另有 $S_J\sum_{i=d}^{n-1}(i+J)^{-1}\le nS_J/J$。除以 $S_n$ 并取极限得
$$
        1\le F(\delta)+(1+c_+)F(M)/M
              +c_+\int_0^M F(t)
                 \left(\frac1{\delta+t}-\frac1{1+t}\right)dt .
$$
固定 $\delta>0$ 时零端由 $S_k/S_n\le1$ 控制。若 $0<\alpha<1$，令 $\delta\downarrow0,M\uparrow\infty$ 得
$$
                 1\le c_+\int_0^\infty\frac{F(t)}{t(1+t)}dt
                     \le c_+\int_0^\infty\frac{t^{\alpha-1}}{1+t}dt .
                                                                    \tag{7}
$$
末积分等于 $\pi/\sin(\pi\alpha)$，与 (6) 合用即 (1)。

## 取等时的定标

若 $0<\alpha<1$，(6) 或 (7) 取等都迫使对应的 $F(t)=t^\alpha$ 处处成立。在 $\alpha=0$ 时下约束已给 $F\equiv1$ 于 $(0,1]$，再用凹性和非减性即得全部。在 $\alpha=1$ 时下约束及 $S_n/n$ 不增给 $F(t)=t$ 于 $t\ge1$，再用凹性得全部。

设 $0<\alpha<1$，写 $c=L(2\alpha)$。在上述取等列，$n C_{\lfloor nt\rfloor}\to c/t$ 于任意正紧段一致成立。否则按单调性，有一个固定正长度区间上出现严格的同向亏损。具体地，在上约束时，$C$ 的上界排除高于 $c/t$ 的固定偏差，若低于，则向右稍移一段仍然低于；下约束时向左稍移。再选固定小矩形 $0<u<1,w>0$ 使 $u+w$ 落在这个区间。在 $i/n,j/n$ 属此矩形时，(6) 或 (7) 对 $C_{i+j}$ 的替代就多损失至少常数乘 $1/n$。由于 $v_j/S_n$ 在 $j/n$ 上的测度趋向 $d(t^\alpha)$，矩形的总损失在除以 $S_n$ 后有正下界，与取等矛盾。故也得到 (2) 后的预测读数。

最后由[单侧因子](../axis/plane.md#传回二点谱)
$$
     V(z)=\sum_{j\ge0}v_jz^j,\qquad
     A(z)=A_0(1-z)V(z),\qquad h(\omega)=|A(e^{i\omega})|^2
$$
恢复相邻平面增量谱。对 $0<\alpha<1$、$s>0$，
$$
      V(e^{is/n})/S_n
          \longrightarrow\int_0^\infty e^{ist}d(t^\alpha)
                =\Gamma(1+\alpha)e^{i\pi\alpha/2}s^{-\alpha}.
$$
确实用 $S_{\lfloor nt\rfloor}/S_n\to t^\alpha$ 处理有界区间，$j\ge Mn$ 的尾由分部求和至多为 $C_s n v_{\lfloor Mn\rfloor}/S_n$，上极限至多 $C_s M^{\alpha-1}$。$\alpha=0$ 时有界区间的测度集中于零，尾界仍成立，故极限为一。

$\alpha=1$ 时，正紧段差商夹逼给 $n v_{\lfloor tn\rfloor}/S_n\to1$。记 $a_l=v_{l-1}-v_l$，这是非增的概率列，非增性由 $v$ 的矩表示。用
$$
             A(e^{is/n})/A_0=\sum_{l\ge1}a_l(1-e^{ils/n}).
$$
以 $S_n/n$ 为单位，$l\le\delta n$ 的贡献上极限至多 $s\delta$，因为 $\sum_{l\le k}l a_l\le S_k$。在 $\delta n<l\le Mn$ 的质量趋零，$l>Mn$ 的常数部分则趋向一。最后的振荡尾至多 $C_s n a_{\lfloor Mn\rfloor+1}$，由 $a_{k+1}\lesssim v_{\lfloor k/2\rfloor}/k$ 知在该单位下其上极限为 $O_s(1/M)$。

各情形均得 $h(s/n)/h(1/n)\to s^{2-2\alpha}$。除回增量乘子 $2-2\cos(s/n)$，由[三维轴谱恢复](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)得所有二点聚点的谱为常量乘 $|k|^{-2\alpha}$，单位盒归一固定常量。反变换即 (2)，所有正半径盒边界质量为零。此推导没有在预测中把真层条件期望改成线性投影。
